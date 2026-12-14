orders=["tea","momo","tea","coffee","momo","tea"]
prices={"tea":30,"momo":180,"coffee":90}
def bill_amount(orders):
    total=0
    for order in orders:
        if order in prices:
            total+=prices.get(order,0)
    return total

print(f"Your bill amount is Rs{bill_amount(orders)}")