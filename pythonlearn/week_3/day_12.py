import numpy as np

# marks = np.array([[78, 85, 92], [64, 70, 58], [88, 91, 79], [45, 52, 61]])
# print(marks[2, 1])
# print(marks[:, 0])
# print(marks[1])
# print(marks[1:3, :])

# temps = np.array([22.1, 24.3, 19.8, 250.0])
# first_two = temps[:2]
# temps[0] = 99.8
# print(temps)
# print(first_two)

# temps = np.array([22.1, 24.3, 19.8, 250.0])
# safe = temps[:2].copy()
# temps[0] = 99.8
# print(temps)
# print(safe)

# names = np.array(["Sita", "Ram", "Gita", "Hari"])
# maths = np.array([78, 64, 88, 45])

# print(names[maths >= 70])
# print((maths >= 40).all(), (maths >= 90).any())
# print(np.count_nonzero(maths < 50), (maths < 50).sum())

maths = np.array([78, 64, 88, 45, 32])
result = np.where(maths >= 40, "Pass", "Fail")
print(result)

capped = np.where(maths > 85, 85, maths)
print(capped)

print(np.where(maths < 50))
