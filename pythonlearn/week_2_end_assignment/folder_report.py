import csv
from pathlib import Path

jan_sales = [
    {"item": "momo", "qty": 60, "price": 250},
    {"item": "coffee", "qty": 58, "price": 150},
]
feb_sales = [
    {"item": "momo,jhol", "qty": 65, "price": 300},
    {"item": "tea", "qty": 25, "price": 50},
]
mar_sales = [
    {"item": "momo", "qty": 90, "price": 250},
    {"item": "tea", "qty": 120, "price": 50},
    {"item": "coffee", "qty": 41, "price": 150},
]


root = Path(__file__).resolve().parent
data = root / "data"

jan = data / "jan.csv"
feb = data / "feb.csv"
mar = data / "mar.csv"


def write_csv(path, sales_data):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["item", "qty", "price"])
        w.writeheader()
        w.writerows(sales_data)


write_csv(jan, jan_sales)
write_csv(feb, feb_sales)
write_csv(mar, mar_sales)


files = data.glob("*.csv")
summary = []
for f in files:
    total = []
    print(f.name)
    print("")
    with open(f, newline="", encoding="utf-8") as fi:
        rows = list(csv.DictReader(fi))
        print("Item", "Qty", "Price")
        for row in rows:
            print(row["item"], row["qty"], row["price"])
            total.append(float(row["qty"]) * float(row["price"]))
        rep = {"File": f.name, "Rows": len(rows), "Total Revenue": sum(total)}
    print("")
    summary.append(rep)


report = Path("reports")
report.mkdir(parents=True, exist_ok=True)
Reports = root / "reports"
Summary = Reports / "summary.csv"
with open(Summary, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["File", "Rows", "Total Revenue"])
    w.writeheader()
    w.writerows(summary)
