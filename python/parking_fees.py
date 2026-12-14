"""Parking fees calculation"""

hours = int(input("Total parked hours: "))


def parking_fee(hours):
    fixed_rate = 30
    incremental_rate = 20
    celing_rate = 150
    if hours <= 1:
        return fixed_rate
    else:
        if ((hours - 1) * incremental_rate + fixed_rate) <= 150:
            return (hours - 1) * incremental_rate + fixed_rate
        else:
            return celing_rate


assert parking_fee(1) == 30
assert parking_fee(5) == 120
assert parking_fee(7) == 150
if hours <= 0:
    print("You have not parked yet!")
else:
    print(f"Your parking rate is Rs{parking_fee(hours)}")
