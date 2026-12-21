import os
import sys

items = ["tea", "coffee", "मोमो", "चिया", "pizza"]
prices = [80, 150, 220, 95, 400]
dates = ["2025-01-01", "2025-01-02", "2025-01-03", "2025-01-04", "2025-01-05"]

with open("sales_log.txt", "w", encoding="utf-8") as f:
    f.write("date,item,amount\n")

with open("sales_log.txt", "a", encoding="utf-8") as f:
    for n in range(len(items)):
        f.write(f"{dates[n]},{items[n]},{prices[n]}\n")

with open("sales_log.txt", "r", encoding="utf-8") as f:
    sales = {}
    f.readline()
    for row in f:
        d, i, p = row.strip().split(",")
        sales[i.strip().title()] = int(p.strip())
top = sorted(sales, key=lambda item: sales[item], reverse=True)
total = sum(sales.values())
print(f"Total number of sales is {len(sales)}")
print(f"Total amount is {total}", end="\n\n")
print("Top 3 are")
r = 0
for t in top:
    if r < 3:
        print(t, sales[t])
        r += 1
    else:
        break
