sales = [
    {"date": "2081-06-01", "branch": "Baneshwor", "product": "Tea", "amount": 3600},
    {"date": "2081-06-01", "branch": "Lalitpur", "product": "Momo", "amount": 5200},
    {"date": "2081-06-02", "branch": "Baneshwor", "product": "Momo", "amount": 4800},
    {"date": "2081-06-02", "branch": "Lalitpur", "product": "Tea", "amount": 2900},
    {"date": "2081-06-03", "branch": "Baneshwor", "product": "Tea", "amount": 4100},
]

print("-------------Qns 1------------",end="\n\n")
count_if=sum(1 for r in sales if r["branch"]=="Lalitpur")
print(count_if, end="\n\n")
print("-------------end------------", end="\n\n")
print("-------------Qns 2------------", end="\n\n")

highest=[]
for r in sales:
    if r["product"]=="Tea":
        highest.append(r["amount"])

print(max(highest), end="\n\n")
print("-------------end------------", end="\n\n")

print("-------------Qns 3------------", end="\n\n")

average = []
for r in sales:
    if r["product"] == "Momo":
        average.append(r["amount"])

print(f"{(sum(average)/len(average)):.2f}",end="\n\n")
print("-------------end------------", end="\n\n")

print("-------------Qns 4------------", end="\n\n")

bonus_count = 0
for r in sales:
    if r["amount"] > 4200:
        print(r["date"], r["branch"], r["product"], r["amount"], "Bonus")
        bonus_count += 1

    else:
        print(r["date"], r["branch"], r["product"], r["amount"], "---")
print("")
print(f"Total number of bonuses are {bonus_count}", end = "\n\n")
print("-------------end------------", end="\n\n")
