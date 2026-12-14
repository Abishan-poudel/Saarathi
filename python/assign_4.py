# cafe bill calculator
name=input("Enter customer name: ")
plates = float(input("Enter number of plates eaten: "))
price = 180
total = plates * price
service_charge = 0.1 * total
vat = 0.13 * total
grand_total = total + service_charge + vat
print("---------Tax-invoice----------")
print(f"Customer name: {name} ")
print(f"Total quantiy: {plates} ")
print(f"Rate: Rs{price} ")
print(f"Total: Rs{total} ")
print(f"Service charge @ 10%: Rs{service_charge}")
print(f"Vat @ 13% : Rs{vat} ")
print("-------------------------------")
print(f"Total amount : Rs{grand_total:.2f} ")
