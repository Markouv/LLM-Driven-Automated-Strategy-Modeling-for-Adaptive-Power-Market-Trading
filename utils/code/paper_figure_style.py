"""Shared styling and vector export for the accepted Shanxi paper figures."""
import re
import xml.etree.ElementTree as ET
import fitz
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Rectangle

OUT = None  # Set by each figure script before export.
BLUE, RED, GRAY = "#3D8FBD", "#F08A78", "#4D4D4D"
PALE, LIGHT, GRID = "#DFEFF8", "#B8DCEC", "#B3B3B3"
SVG_NS = "http://www.w3.org/2000/svg"
INK_NS = "http://www.inkscape.org/namespaces/inkscape"
ET.register_namespace("", SVG_NS)
ET.register_namespace("inkscape", INK_NS)

def configure():
    from utils.code.plot_fonts import paper_font_family
    family = paper_font_family()
    for style in ("normal", "italic"):
        font_manager.findfont(font_manager.FontProperties(
            family=family, weight="bold", style=style), fallback_to_default=False)
    plt.rcParams.update({
        "font.family": [family], "font.weight": "bold", "font.size": 8.5,
        "axes.labelweight": "bold", "axes.titleweight": "bold",
        "axes.titlesize": 9.3, "axes.labelsize": 8.8,
        "axes.linewidth": .65, "text.color": "black",
        "axes.labelcolor": "black", "xtick.color": "black", "ytick.color": "black",
        "figure.facecolor": "white", "axes.facecolor": "white",
        "savefig.facecolor": "white", "svg.fonttype": "none", "pdf.fonttype": 42,
        "mathtext.fontset": "custom", "mathtext.rm": family + ":weight=bold",
        "mathtext.it": family + ":style=italic:weight=bold",
        "mathtext.bf": family + ":weight=bold",
        "mathtext.bfit": family + ":style=italic:weight=bold",
        "axes.unicode_minus": False, "path.simplify": False,
        "xtick.major.width": .6, "ytick.major.width": .6,
        "xtick.major.size": 3, "ytick.major.size": 3,
    })

def axis(fig, bounds, name):
    ax = fig.add_axes(bounds)
    ax.set_gid("panel_" + name)
    return ax

def clean(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(labelsize=8)

def heading(ax, text, y=1.03):
    ax.text(0, y, text, transform=ax.transAxes, ha="left", va="bottom", fontsize=9.3)

def rect(ax, xy, w, h, **kwargs):
    patch = Rectangle(xy, w, h, linewidth=.65, edgecolor="black", **kwargs)
    ax.add_patch(patch)
    return patch

def group_svg(path):
    q = lambda tag: f"{{{SVG_NS}}}{tag}"
    tree = ET.parse(path); root = tree.getroot()
    for group in list(root.iter(q("g"))):
        ident = group.get("id", "")
        if not ident.startswith("panel_"):
            continue
        group.set(f"{{{INK_NS}}}groupmode", "layer")
        group.set(f"{{{INK_NS}}}label", ident.replace("_", " "))
        parents = {child: parent for parent in group.iter() for child in parent}
        texts = ET.Element(q("g"), {"id": ident + "_text", f"{{{INK_NS}}}label": "Text"})
        for item in list(group.iter(q("g"))):
            if not re.fullmatch(r"text_\d+", item.get("id", "")):
                continue
            transforms = []; parent = parents[item]
            while parent is not group:
                if parent.get("transform"):
                    transforms.insert(0, parent.get("transform"))
                parent = parents[parent]
            parents[item].remove(item)
            if transforms:
                ET.SubElement(texts, q("g"), {"transform": " ".join(transforms)}).append(item)
            else:
                texts.append(item)
        graphics = ET.Element(q("g"), {"id": ident + "_graphics", f"{{{INK_NS}}}label": "Graphics"})
        for item in list(group):
            group.remove(item); graphics.append(item)
        group.extend([graphics, texts])
    for element in root.iter(q("g")):
        if element.get("id", "").startswith("connector_"):
            element.set(f"{{{INK_NS}}}label", "Connections")
    assert not list(root.iter(q("image")))
    ids = [e.get("id") for e in root.iter() if e.get("id")]
    assert len(ids) == len(set(ids))
    tree.write(path, encoding="utf-8", xml_declaration=True)

def export(fig, name):
    fig.savefig(OUT / (name + ".pdf"), metadata={"Title": name.replace("_", " "), "Creator": "Matplotlib"})
    fig.savefig(OUT / (name + ".svg"), metadata={"Date": None})
    fig.savefig(OUT / (name + ".png"), dpi=600)
    plt.close(fig)
    group_svg(OUT / (name + ".svg"))
    doc = fitz.open(OUT / (name + ".pdf")); page = doc[0]
    assert len(doc) == 1 and not page.get_images(full=True)
    fonts = page.get_fonts(full=True)
    assert all("TimesNewRoman" in f[3].replace("-", "") and "Bold" in f[3] for f in fonts), fonts
    assert all(len(doc.extract_font(f[0])[3]) > 0 for f in fonts)
    spans = [s for b in page.get_text("dict")["blocks"] if "lines" in b
             for line in b["lines"] for s in line["spans"]]
    assert all(s["color"] == 0 for s in spans)
    outside = [s["text"] for s in spans if s["bbox"][0] < 0 or s["bbox"][1] < 0 or
               s["bbox"][2] > page.rect.width + .01 or s["bbox"][3] > page.rect.height + .01]
    assert not outside, outside
    page.get_pixmap(matrix=fitz.Matrix(220 / 72, 220 / 72), alpha=False).save(OUT / (name + "_preview.png"))
    svg = ET.parse(OUT / (name + ".svg")).getroot()
    return dict(pdf_pages=1, pdf_raster_images=0, pdf_fonts=[f[3] for f in fonts],
                pdf_vector_paths=len(page.get_drawings()), svg_raster_images=0,
                svg_live_text_elements=len(list(svg.iter(f"{{{SVG_NS}}}text"))),
                minimum_font_size_pt=round(min(s["size"] for s in spans), 2),
                visual_review="Pending actual PDF and SVG render inspection")
