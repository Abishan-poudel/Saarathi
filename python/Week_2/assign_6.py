sales = [
    {"date": "2081-06-01", "branch": "Baneshwor", "product": "Tea", "amount": 3600},
    {"date": "2081-06-01", "branch": "Lalitpur", "product": "Momo", "amount": 5200},
    {"date": "2081-06-02", "branch": "Baneshwor", "product": "Momo", "amount": 4800},
    {"date": "2081-06-02", "branch": "Lalitpur", "product": "Tea", "amount": 2900},
    {"date": "2081-06-03", "branch": "Baneshwor", "product": "Tea", "amount": 4100},
]

# count_if=sum(1 for r in sales if r["branch"]=="Lalitpur")
# print(count_if)

# highest=[]
# for r in sales:
#     if r["product"]=="Tea":
#         highest.append(r["amount"])

# print(max(highest))

# average = []
# for r in sales:
#     if r["product"] == "Tea":
#         average.append(r["amount"])

# print(f"{(sum(average)/len(average)):.2f}")


# bonus_count = 0
# for r in sales:
#     if r["amount"] > 4200:
#         print(r["date"], r["branch"], r["product"], r["amount"], "Bonus")
#         bonus_count += 1

#     else:
#         print(r["date"], r["branch"], r["product"], r["amount"], "---")

# print(f"Total number of bonuses are {bonus_count}")
