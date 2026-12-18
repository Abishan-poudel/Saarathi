# import os
# from pathlib import Path
# print(os.getcwd())
# OUTPUT = Path(__file__).parent

# import csv

# with open("customers.csv", newline="", encoding="utf-8") as f:
#     reader = csv.reader(f)
#     header = next(reader)
#     rows = list(reader)
# print(header)
# print(rows[0])

# import csv

# with open("customers.csv", newline="", encoding="utf-8") as f:
#     rows = list(csv.DictReader(f))
# print(rows)

import csv
from pathlib import Path

summary = [
    {"branch": "baneswor", "total": 12500, "rows": 3},
    {"branch": "lalitpur", "total": 8100, "rows": 2},
]

out = Path("reports") / "branch_summary.csv"
out.parent.mkdir(parents=True, exist_ok=True)

with open(out,"w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=["branch","total","rows"])
    w.writeheader()
    w.writerows(summary)