from __future__ import annotations

# Locate the repository from this file or the notebook working directory.
import sys as _workspace_sys
from pathlib import Path as _WorkspaceNativePath
_workspace_start = _WorkspaceNativePath(globals().get("__file__", ".")).resolve()
_workspace_candidates = (_workspace_start, *_workspace_start.parents,
                         _WorkspaceNativePath.cwd(), *_WorkspaceNativePath.cwd().parents)
_workspace_code = next(p for base in _workspace_candidates for p in (base, base / "code")
                       if (p / "rule_parsing").is_dir() and (p / "attribution").is_dir()
                       and (p / "utils" / "code" / "workspace_paths.py").is_file())
for _workspace_import_dir in (_workspace_start.parent, _workspace_code):
    if str(_workspace_import_dir) not in _workspace_sys.path:
        _workspace_sys.path.insert(0, str(_workspace_import_dir))
from utils.code import workspace_paths as _workspace


Path = _workspace.WorkspacePath

from PIL import Image, ImageDraw, ImageFont
import pandas as pd


BASE = _workspace.WorkspacePath(_workspace.resolve_path('code/data/market_data'))
SHANXI = BASE / "SHANXI"
PLOTS = SHANXI / "plots"

WIDTH = 1800
HEIGHT = 720
MARGIN_LEFT = 92
MARGIN_RIGHT = 38
MARGIN_TOP = 70
MARGIN_BOTTOM = 92
PLOT_W = WIDTH - MARGIN_LEFT - MARGIN_RIGHT
PLOT_H = HEIGHT - MARGIN_TOP - MARGIN_BOTTOM


def iter_files(folder: str) -> list[Path]:
    return sorted((SHANXI / folder).glob("*/*.csv"))


def load_csv_folder(folder: str) -> pd.DataFrame:
    frames = [_workspace.mapped_call(pd.read_csv, [0], path, encoding="utf-8-sig") for path in iter_files(folder)]
    data = pd.concat(frames, ignore_index=True)
    data["datetime"] = pd.to_datetime(data["datetime"], format="%Y-%m-%d %H:%M")
    return data.sort_values("datetime").reset_index(drop=True)


def font(size: int) -> ImageFont.ImageFont:
    candidates = [
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/Library/Fonts/Arial.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            try:
                return ImageFont.truetype(candidate, size=size)
            except OSError:
                pass
    return ImageFont.load_default()


def downsample(data: pd.DataFrame, max_points: int = 2200) -> pd.DataFrame:
    if len(data) <= max_points:
        return data
    step = max(1, len(data) // max_points)
    sampled = data.iloc[::step].copy()
    if sampled.index[-1] != data.index[-1]:
        sampled = pd.concat([sampled, data.iloc[[-1]]])
    return sampled.reset_index(drop=True)


def scale_points(values: pd.Series, vmin: float, vmax: float) -> list[float]:
    if vmax == vmin:
        return [MARGIN_TOP + PLOT_H / 2.0] * len(values)
    return [MARGIN_TOP + (vmax - float(value)) / (vmax - vmin) * PLOT_H for value in values]


def x_points(n: int) -> list[float]:
    if n <= 1:
        return [MARGIN_LEFT]
    return [MARGIN_LEFT + i / (n - 1) * PLOT_W for i in range(n)]


def draw_polyline(draw: ImageDraw.ImageDraw, xs: list[float], ys: list[float], color: str, width: int) -> None:
    pts = [(round(x), round(y)) for x, y in zip(xs, ys)]
    if len(pts) > 1:
        draw.line(pts, fill=color, width=width, joint="curve")


def draw_axes(draw: ImageDraw.ImageDraw, data: pd.DataFrame, vmin: float, vmax: float, title: str, ylabel: str) -> None:
    axis_color = "#30343b"
    grid_color = "#d9dde3"
    label_color = "#30343b"
    title_font = font(26)
    label_font = font(18)
    small_font = font(15)

    draw.text((MARGIN_LEFT, 24), title, fill=label_color, font=title_font)
    draw.text((MARGIN_LEFT, HEIGHT - 34), "datetime", fill=label_color, font=label_font)
    draw.text((18, MARGIN_TOP + PLOT_H / 2 - 12), ylabel, fill=label_color, font=label_font)

    draw.rectangle(
        [MARGIN_LEFT, MARGIN_TOP, MARGIN_LEFT + PLOT_W, MARGIN_TOP + PLOT_H],
        outline=axis_color,
        width=1,
    )

    for i in range(6):
        y = MARGIN_TOP + i / 5 * PLOT_H
        value = vmax - i / 5 * (vmax - vmin)
        draw.line([(MARGIN_LEFT, y), (MARGIN_LEFT + PLOT_W, y)], fill=grid_color, width=1)
        draw.text((12, y - 9), f"{value:.1f}", fill=label_color, font=small_font)

    if len(data) > 1:
        tick_count = 8
        for i in range(tick_count):
            idx = round(i / (tick_count - 1) * (len(data) - 1))
            x = MARGIN_LEFT + idx / (len(data) - 1) * PLOT_W
            label = data.loc[idx, "datetime"].strftime("%Y-%m")
            draw.line([(x, MARGIN_TOP + PLOT_H), (x, MARGIN_TOP + PLOT_H + 6)], fill=axis_color, width=1)
            draw.text((x - 28, MARGIN_TOP + PLOT_H + 12), label, fill=label_color, font=small_font)


def draw_legend(draw: ImageDraw.ImageDraw, actual_col: str, forecast_col: str) -> None:
    small_font = font(17)
    x = WIDTH - 500
    y = 30
    draw.line([(x, y + 10), (x + 42, y + 10)], fill="#1f77b4", width=4)
    draw.text((x + 52, y), actual_col, fill="#30343b", font=small_font)
    draw.line([(x + 220, y + 10), (x + 262, y + 10)], fill="#d62728", width=3)
    draw.text((x + 272, y), forecast_col, fill="#30343b", font=small_font)


def plot_pair(
    data: pd.DataFrame,
    actual_col: str,
    forecast_col: str,
    title: str,
    ylabel: str,
    output_name: str,
) -> Path:
    sampled = downsample(data[["datetime", actual_col, forecast_col]].copy())
    actual = pd.to_numeric(sampled[actual_col], errors="raise")
    forecast = pd.to_numeric(sampled[forecast_col], errors="raise")
    vmin = float(min(actual.min(), forecast.min()))
    vmax = float(max(actual.max(), forecast.max()))
    pad = max((vmax - vmin) * 0.06, 1.0)
    vmin -= pad
    vmax += pad

    img = Image.new("RGB", (WIDTH, HEIGHT), "#ffffff")
    draw = ImageDraw.Draw(img)
    draw_axes(draw, sampled, vmin, vmax, title, ylabel)
    xs = x_points(len(sampled))
    draw_polyline(draw, xs, scale_points(actual, vmin, vmax), "#1f77b4", 3)
    draw_polyline(draw, xs, scale_points(forecast, vmin, vmax), "#d62728", 2)
    draw_legend(draw, actual_col, forecast_col)

    output_path = PLOTS / output_name
    img.save(output_path)
    return output_path


def main() -> None:
    PLOTS.mkdir(parents=True, exist_ok=True)
    price = load_csv_folder("price")
    load = load_csv_folder("load")

    outputs = [
        plot_pair(
            price,
            actual_col="da_price",
            forecast_col="changed_forecast_da_price",
            title="changed_forecast_da_price vs da_price",
            ylabel="price",
            output_name="changed_forecast_da_price_vs_da_price.png",
        ),
        plot_pair(
            price,
            actual_col="rt_price",
            forecast_col="forecast_rt_price",
            title="forecast_rt_price vs rt_price",
            ylabel="price",
            output_name="forecast_rt_price_vs_rt_price.png",
        ),
        plot_pair(
            load,
            actual_col="load(MW)",
            forecast_col="forecast_load(MW)",
            title="forecast_load(MW) vs load(MW)",
            ylabel="load(MW)",
            output_name="forecast_load_vs_load.png",
        ),
    ]
    for output in outputs:
        print(output)


if __name__ == "__main__":
    main()
