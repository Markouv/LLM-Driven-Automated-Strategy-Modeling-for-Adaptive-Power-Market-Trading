from __future__ import annotations

import csv
from datetime import datetime, timedelta
from pathlib import Path


BASE_DIR = Path("/Users/markov/Desktop/AI/AI for EL Market/code")
BID_DIR = BASE_DIR / "data" / "AEMO" / "BID"
OUTPUT_DIR = BASE_DIR / "model_result" / "code_result" / "code" / "rule_ner" / "results_forcast_real"
TARGET_DUIDS = {"BW01", "BW02", "BW03", "BW04"}

PRICE_BAND_COLUMNS = [f"PRICEBAND{i}" for i in range(1, 11)]
QUANTITY_BAND_COLUMNS = [f"BANDAVAIL{i}" for i in range(1, 11)]

OUTPUT_COLUMNS = [
    "bid_date",
    "interval_datetime",
    "DUID",
    "BIDTYPE",
    "DIRECTION",
    "PERIODID",
    "quantity_offer_datetime",
    "price_lastchanged",
    "price_offerdate",
    "price_versionno",
    "price_participantid",
    *[f"price_priceband{i}" for i in range(1, 11)],
    "price_minimumload",
    "price_t1",
    "price_t2",
    "price_t3",
    "price_t4",
    "price_normalstatus",
    "price_mr_factor",
    "price_entrytype",
    "price_rebid_event_time",
    "price_rebid_aware_time",
    "price_rebid_decision_time",
    "price_rebid_category",
    "price_reference_id",
    "maxavail",
    "fixedload",
    "rampuprate",
    "rampdownrate",
    "enablementmin",
    "enablementmax",
    "lowbreakpoint",
    "highbreakpoint",
    *[f"bandavail{i}" for i in range(1, 11)],
    "pasaavailability",
    "energylimit",
    "periodidto",
    "recall_period",
]


def clean_fieldnames(fieldnames: list[str]) -> list[str]:
    return [name.lstrip("\ufeff") if name is not None else "" for name in fieldnames]


def parse_datetime(value: str) -> datetime | None:
    if not value:
        return None
    for fmt in ("%Y/%m/%d %H:%M:%S.%f", "%Y/%m/%d %H:%M:%S", "%Y/%m/%d %H:%M"):
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    return None


def parse_trading_date(value: str) -> datetime:
    return datetime.strptime(value, "%Y/%m/%d %H:%M:%S")


def parse_period_id(value: str) -> int:
    return int(float(value))


def first_price_offers(price_path: Path) -> dict[tuple[str, str, str, str], dict[str, str]]:
    selected: dict[tuple[str, str, str, str], tuple[datetime | None, dict[str, str]]] = {}

    with price_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        reader.fieldnames = clean_fieldnames(reader.fieldnames or [])
        for row in reader:
            if row.get("I") != "D":
                continue
            duid = row.get("DUID", "")
            if duid not in TARGET_DUIDS:
                continue

            settlement_dt = parse_datetime(row.get("SETTLEMENTDATE", ""))
            if settlement_dt is None:
                continue

            key = (
                settlement_dt.strftime("%Y%m%d"),
                duid,
                row.get("BIDTYPE", ""),
                row.get("DIRECTION", ""),
            )
            changed_at = parse_datetime(row.get("LASTCHANGED", ""))

            current = selected.get(key)
            if current is None or (changed_at is not None and (current[0] is None or changed_at < current[0])):
                selected[key] = (
                    changed_at,
                    {
                        "price_lastchanged": row.get("LASTCHANGED", ""),
                        "price_offerdate": row.get("OFFERDATE", ""),
                        "price_versionno": row.get("VERSIONNO", ""),
                        "price_participantid": row.get("PARTICIPANTID", ""),
                        "price_minimumload": row.get("MINIMUMLOAD", ""),
                        "price_t1": row.get("T1", ""),
                        "price_t2": row.get("T2", ""),
                        "price_t3": row.get("T3", ""),
                        "price_t4": row.get("T4", ""),
                        "price_normalstatus": row.get("NORMALSTATUS", ""),
                        "price_mr_factor": row.get("MR_FACTOR", ""),
                        "price_entrytype": row.get("ENTRYTYPE", ""),
                        "price_rebid_event_time": row.get("REBID_EVENT_TIME", ""),
                        "price_rebid_aware_time": row.get("REBID_AWARE_TIME", ""),
                        "price_rebid_decision_time": row.get("REBID_DECISION_TIME", ""),
                        "price_rebid_category": row.get("REBID_CATEGORY", ""),
                        "price_reference_id": row.get("REFERENCE_ID", ""),
                        **{
                            f"price_priceband{i}": row.get(f"PRICEBAND{i}", "")
                            for i in range(1, 11)
                        },
                    },
                )

    return {key: record for key, (_, record) in selected.items()}


def first_quantity_offers(quantity_path: Path) -> list[dict[str, str]]:
    selected: dict[tuple[str, str, str, str, int], tuple[datetime | None, dict[str, str]]] = {}

    with quantity_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        reader.fieldnames = clean_fieldnames(reader.fieldnames or [])
        for row in reader:
            if row.get("I") != "D":
                continue
            duid = row.get("DUID", "")
            if duid not in TARGET_DUIDS:
                continue

            trading_dt = parse_trading_date(row.get("TRADINGDATE", ""))
            period_id = parse_period_id(row.get("PERIODID", "0"))
            offer_dt = parse_datetime(row.get("OFFERDATETIME", ""))

            key = (
                trading_dt.strftime("%Y%m%d"),
                duid,
                row.get("BIDTYPE", ""),
                row.get("DIRECTION", ""),
                period_id,
            )
            current = selected.get(key)
            if current is None or (offer_dt is not None and (current[0] is None or offer_dt < current[0])):
                interval_dt = trading_dt + timedelta(minutes=5 * (period_id - 1))
                selected[key] = (
                    offer_dt,
                    {
                        "bid_date": trading_dt.strftime("%Y%m%d"),
                        "interval_datetime": interval_dt.strftime("%Y-%m-%d %H:%M:%S"),
                        "DUID": duid,
                        "BIDTYPE": row.get("BIDTYPE", ""),
                        "DIRECTION": row.get("DIRECTION", ""),
                        "PERIODID": str(period_id),
                        "quantity_offer_datetime": row.get("OFFERDATETIME", ""),
                        "maxavail": row.get("MAXAVAIL", ""),
                        "fixedload": row.get("FIXEDLOAD", ""),
                        "rampuprate": row.get("RAMPUPRATE", ""),
                        "rampdownrate": row.get("RAMPDOWNRATE", ""),
                        "enablementmin": row.get("ENABLEMENTMIN", ""),
                        "enablementmax": row.get("ENABLEMENTMAX", ""),
                        "lowbreakpoint": row.get("LOWBREAKPOINT", ""),
                        "highbreakpoint": row.get("HIGHBREAKPOINT", ""),
                        "pasaavailability": row.get("PASAAVAILABILITY", ""),
                        "energylimit": row.get("ENERGYLIMIT", ""),
                        "periodidto": row.get("PERIODIDTO", ""),
                        "recall_period": row.get("RECALL_PERIOD", ""),
                        **{
                            f"bandavail{i}": row.get(f"BANDAVAIL{i}", "")
                            for i in range(1, 11)
                        },
                    },
                )

    records = [record for _, record in selected.values()]
    records.sort(key=lambda row: (row["DUID"], row["BIDTYPE"], row["DIRECTION"], int(row["PERIODID"])))
    return records


def build_daily_bid_rows(
    date_str: str,
    quantity_path: Path,
    price_lookup: dict[tuple[str, str, str, str], dict[str, str]],
) -> list[dict[str, str]]:
    rows = []
    for quantity_row in first_quantity_offers(quantity_path):
        price_key = (
            date_str,
            quantity_row["DUID"],
            quantity_row["BIDTYPE"],
            quantity_row["DIRECTION"],
        )
        merged = {column: "" for column in OUTPUT_COLUMNS}
        merged.update(quantity_row)
        merged.update(price_lookup.get(price_key, {}))
        rows.append(merged)
    return rows


def write_daily_csv(output_path: Path, rows: list[dict[str, str]]) -> None:
    with output_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=OUTPUT_COLUMNS)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    price_lookup = first_price_offers(BID_DIR / "202601_price.csv")

    quantity_files = sorted(BID_DIR.glob("202601[3-3][0-9].csv"))
    quantity_files = [path for path in quantity_files]

    for quantity_path in quantity_files:
        date_str = quantity_path.stem
        rows = build_daily_bid_rows(date_str, quantity_path, price_lookup)
        output_path = OUTPUT_DIR / f"{date_str}.csv"
        write_daily_csv(output_path, rows)
        print(f"Saved {date_str}: {len(rows)} rows -> {output_path}")


if __name__ == "__main__":
    main()
