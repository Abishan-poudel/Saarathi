"""Error handling"""


def price_each(total, qty_text):
    """Show the price of one item"""
    try:
        qty = int(qty_text)
        each = total / qty
    except ValueError:
        print("Please type a number.")
    except ZeroDivisionError:
        print("Quantity cant be 0.")
    else:
        print(f"Rs {each:.2f} each")
    finally:
        print("Thank you!", end="\n\n")


for q in ["3", "abc", "0"]:
    price_each(1500, q)

try:
    amount = float("12OO")
except ValueError:
    print("A")
else:
    print("B")
finally:
    print("C")

VAT = 0.13  # global constant: fine to read


def with_vat(price):
    global total
    total = price * (1 + VAT)
    return total


print(round(with_vat(100), 2))
print(round(total))
print(VAT)
