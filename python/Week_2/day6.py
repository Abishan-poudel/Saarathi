# week1=[22,33,44]
# week2=week1
# print(week2)
# sales = [
#     {"date": "2081-06-01", "branch": "Baneshwor", "product": "Tea", "amount": 3600},
#     {"date": "2081-06-01", "branch": "Lalitpur", "product": "Momo", "amount": 5200},
#     {"date": "2081-06-02", "branch": "Baneshwor", "product": "Momo", "amount": 4800},
#     {"date": "2081-06-02", "branch": "Lalitpur", "product": "Tea", "amount": 2900},
#     {"date": "2081-06-03", "branch": "Baneshwor", "product": "Tea", "amount": 4100},
# ]

# """Find the total sales of baneswor branch"""
# sumif=sum(r["amount"] for r in sales
#           if r["branch"]=="Baneshwor" )
# print(sumif)

# countif=sum(1 for r in sales if r["branch"]=="Lalitpur")
# print(countif)

sales = [
    {"date": "2081-06-01", "branch": "Baneshwor", "product": "Tea", "amount": 3600},
    {"date": "2081-06-01", "branch": "Lalitpur", "product": "Momo", "amount": 5200},
    {"date": "2081-06-02", "branch": "Baneshwor", "product": "Momo", "amount": 4800},
    {"date": "2081-06-02", "branch": "Lalitpur", "product": "Tea", "amount": 2900},
    {"date": "2081-06-03", "branch": "Baneshwor", "product": "Tea", "amount": 4100},
]

# def sales_band(amount):
#     if amount>=5000:
#         return "High"
#     elif amount>=3500:
#         return"Medium"
#     else:
#         return "low"

# for r in sales:
#     r["band"]=sales_band(r["amount"])
#     print(r["band"], r["amount"])

# pivot = {}
# for r in sales:
#     key = (r["branch"], r["product"])
#     pivot[key] = pivot.get(key, 0) + r["amount"]
#     print(pivot)
# for (branch, product), amt in pivot.items():
#     print(f"{branch:10} {product:5} {amt:>6,}")

d = "2081-06-01"
year, month, day = d.split("-")
print(year, int(month))

monthly = {}
for r in sales:
    m = r["date"][:7] 
    monthly[m] = monthly.get(m, 0) + r["amount"]
    print(monthly)
print(monthly)

name="ram"
print(name.upper())
print(name.title())
print(name.lower())
