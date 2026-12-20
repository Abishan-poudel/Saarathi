import csv
from pathlib import Path

root = Path(__file__).resolve().parent
data = root / "data"
file = data / "apr.csv"


def load_sales(file_path):

    if not file_path.exists():
        raise FileNotFoundError(f"Sales file not found: {file_path}")
    if file_path.stat().st_size == 0:
        raise ValueError(f"The file is empty")

    with open(file_path, "r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
        good_rows = []
        bad_rows = []
        for row in rows:
            r = 1
            if not row["item"]:
                raise ValueError("Missing value in item column")
            if not row["qty"]:
                raise ValueError("Missing value in item column")
            if not row["price"]:
                raise ValueError("Missing value in item column")
            try:
                float(row["price"])
                float(row["qty"])
                good_rows.append(row)
            except ValueError:
                try:
                    float(row["qty"])
                except ValueError:
                    bad_rows.append(f"Row{r}: qty {row["qty"]} is not a number")
                finally:
                    try:
                        float(row["price"])
                    except ValueError:
                        bad_rows.append(f"Row{r}: price {row["price"]} is not a number")
            r += 1
    return good_rows, bad_rows


good, bad = load_sales(file)

if len(good) > 0:
    print("item", "quantity", "price")
    for g in good:
        print(g["item"], g["qty"], g["price"])

if len(bad) > 0:
    for b in bad:
        print(bad)
