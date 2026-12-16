# sales = [
#     {"date": "2081-06-01", "branch": "Baneshwor", "product": "Tea", "amount": 3600},
#     {"date": "2081-06-01", "branch": "Lalitpur", "product": "Momo", "amount": 5200},
#     {"date": "2081-06-02", "branch": "Baneshwor", "product": "Momo", "amount": 4800},
#     {"date": "2081-06-02", "branch": "Lalitpur", "product": "Tea", "amount": 2900},
#     {"date": "2081-06-03", "branch": "Baneshwor", "product": "Tea", "amount": 4100},
# ]

# test=[r["amount"] for r in sales]
# print(test)\

# sales=[3600,4200,2800,5100]
# big=[]
# for s in sales:
#     if s>3500:
#         big.append(s*1.13)
# print(len(big), round(big[0]))

# prices = [80, 150, 220, 95, 400]
# with_vat = [round(r * 1.13, 2) if r > 100 else r for r in prices]
# print(with_vat)

# marks = [45, 82, 67, 91, 38]
# result = ["Pass" if m >= 40 else "Fail" for m in marks]
# print(result)

# capped = [m if m <= 90 else 90 for m in marks]
# print(capped)

# days = ["Sun", "Mon", "Tue", "Wed"]
# sales = [3600, 4200, 3900, 5100]
# pairs = list(zip(days, sales))
# print(pairs[0], len(pairs))

menu = {"tea": 30, "momo": 180, "lassi": 90}
menu_vat = {item: round(p * 1.13, 2) if p > 100 else p for item, p in menu.items()}
print(menu_vat)

days = ["Sun", "Mon", "Tue"]
sales = [3600, 4200, 3900]
by_day = {d: s for d, s in zip(days, sales)}
print(by_day["Mon"])
