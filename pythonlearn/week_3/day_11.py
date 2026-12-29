import csv
import sys
from pathlib import Path

REQUIRED = {"date", "branch", "product", "amount"}


def load_rows(path):
    """Read a sales CSV into a list of dicts. Raise on a missing file or column."""
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"No CSV at {path.resolve()}")
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise ValueError(f"{path.name}: no data rows")
    missing = REQUIRED - set(rows[0])
    if missing:
        raise KeyError(f"{path.name}: missing column(s) {sorted(missing)}")
    return rows


def to_float(text):
    try:
        return float(str(text).replace(",", "").strip())
    except ValueError:
        return None


def clean_rows(rows):
    """Return (good, bad): cleaned rows and the line numbers skipped."""
    good, bad = [], []
    for line_no, r in enumerate(rows, start=2):
        amount = to_float(r["amount"])
        if amount is None or amount < 0:
            bad.append(line_no)
            continue
        good.append(
            {
                "date": r["date"].strip(),
                "branch": r["branch"].strip().title(),
                "product": r["product"].strip().title(),
                "amount": amount,
            }
        )
    return good, bad


def total_by(rows, key):
    totals = {}
    for r in rows:
        totals[r[key]] = totals.get(r[key], 0) + r["amount"]
    return totals


def top_n(rows, key, n=3):
    return sorted(total_by(rows, key).items(), key=lambda kv: kv[1], reverse=True)[:n]


def summarise(rows):
    amounts = [r["amount"] for r in rows]
    return {
        "rows": len(amounts),
        "total": sum(amounts),
        "average": round(sum(amounts) / len(amounts), 2),
        "max": max(amounts),
        "min": min(amounts),
    }


def write_summary(summary, path):
    """Write summary metrics to a CSV file, creating its parent directory."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["metric", "value"])
        writer.writerows(summary.items())


print("")
