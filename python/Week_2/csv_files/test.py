import csv
from pathlib import Path

data = Path()
files = sorted(data.glob("*.csv"))
for f in files:
    print(f.name, f.stat().st_size, "bytes")

all_csv = list(data.rglob("*.csv"))

print("")
rows=[]
for f in files:
    with open(f.name,newline="",encoding="utf-8") as fi:
        rows.extend(csv.DictReader(fi))
print(rows)
print("")
report=[]
for f in files:
    with open(f.name,newline="",encoding="utf-8") as fi:
        rows=list(csv.DictReader(fi))
    total = [float(r.get("amount") or 0) for r in rows]
    report.append({"file_name": f.name, "rows_count":len(rows), "total_amount": sum(total)})
print(report)


out = Path("reports") / "csv_report.csv"
out.parent.mkdir(parents=True, exist_ok=True)
with open(out, "w", newline="", encoding="utf-8") as fi:
    w = csv.DictWriter(fi, fieldnames=["file_name", "rows_count", "total_amount"])
    w.writeheader()
    w.writerows(report)