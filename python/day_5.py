# daily_sales = [3600, 4200, 3900, 5100, 6400, 7200, 2800]
# target = 5000

# good_days = 0
# for sale in daily_sales:
#     if sale > target:
#         good_days += 1
# print(good_days, "days beat the target")

# balance = 5000
# month = 0
# while balance > 0:
#     balance -= 1200  # monthly instalment
#     month += 1
# print("Paid off in", month, "months")

# daily_sales=[8500,8955,2500,5200,3988]
# for sale in daily_sales:
#     if sale < 3000:
#         continue  # skip slow days
#     if sale > 7000:
#         print("Record day:", sale)
#         break  # stop completely
#     print("Normal day:", sale)

# count = 0
# for n in range(1, 11):
#     if n % 2 == 0:
#         continue
#     count += n
# print(count)

# items = ["tea", "momo", "tea", "chowmein"]
# label = ""
# for item in items:
#     if item == "tea":
#         label += "T"
#     else:
#         label += "-"
# print(label, len(label))


# def vat_inclusive(price, vat_rate=0.13):
#     """Return the price including VAT."""
#     return round(price * (1 + vat_rate), 2)


# print(vat_inclusive(1000))
# print(vat_inclusive(180))
# print(vat_inclusive(1000, 0.0))  # VAT-exempt item


# def delivery_charge(distance_km):
#     """Rs 60 up to 3 km, 100 up to 7 km, else 150."""
#     if distance_km <= 3:
#         return 60
#     elif distance_km <= 7:
#         return 100
#     return 150


# for d in [2, 3, 5, 7, 12]:
#     print(d, "km →", delivery_charge(d))

# assert delivery_charge(3) == 60
# assert delivery_charge(7) == 100
# assert delivery_charge(7.1) == 150
# assert vat_inclusive(1000) == 1130.0
# print("All checks passed")

def a(price):
    print("discount")
x= a(2)
print(x)