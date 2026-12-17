# square = [n**2 for n in range(1, 11)]
# print(square)

# names=["ram","","sita"]
# upper=[r.upper() for r in names if r]
# print(upper)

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
