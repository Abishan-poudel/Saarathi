"""week 2 day 1 page 27 assignment"""
# square = [n**2 for n in range(1, 11)]
# print(square)

# names=["ram","","sita"]
# upper=[r.upper() for r in names if r]
# print(upper)

# prices = [300, 650, 900, 120]
# updated_price = [r * 0.9 if r > 500 else r for r in prices]
# print(updated_price)

# items = ["tea", "momo", "lassi"]
# items_len = {k.strip(): len(k.strip()) for k in items if k}
# print(items_len)

"""week 2 day 1 page 41 assignment"""
# import os
# days = ["sun", "mon", "tue", "wed", "thu", "fri", "sat"]
# sales = [2500, 3600, 9588, 2477, 6581, 3025, 2587]
# with open("week.txt", "w", encoding="utf-8") as f:
#     f.write("Day amount \n")

# with open("week.txt", "a", encoding="utf-8") as f:
#     for i in range(len(days)) :
#         f.write(f"{days[i].title()} {sales[i]}\n")

# with open("week.txt", "r", encoding="utf-8") as f:
#     header=f.readline().strip()
#     print(header,end="\n\n")
#     for line in f:
#         days,amount=line.split()
#         print(days,amount)

# with open("week.txt", "r", encoding="utf-8") as f:
#     header = f.readline().strip()
#     week = {}
#     for line in f:
#         day, sale = line.split()
#         week[day] = int(sale)
# print(f"The total sales is {sum(week.values())}")
# print(
#     f"The highest sale is {max(week.values())} in day {max(week, key=lambda day: week[day])}"
# )
