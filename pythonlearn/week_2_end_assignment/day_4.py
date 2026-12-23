import numpy as np

"""task 7"""
# temps = np.array([22, 24, 25, 27, 29, 28, 26, 23, 21, 24, 26, 30, 31, 27])

# print(temps.shape, temps.ndim, temps.size, temps.dtype)
# print(
#     round(np.mean(temps), 2), temps.max(), temps.min(), round(np.std(temps, ddof=1), 2)
# )
# hot = temps > 27
# print(f"The number of days where temperature is greater than 27 is {hot.sum()}")

# between = temps[(temps > 24) & (temps < 28)]
# print(between)
# print(temps * (9 / 5) + 35)
# n_h = np.where(temps > 27, "hot", "normal")
# print(n_h)
# print(f"The hottest day number is {np.argmax(temps)}")

"""task 8"""
marks = np.array(
    [
        [78, 85, 90],  # Asha
        [60, 72, 58],  # Binod
        [92, 88, 95],  # Chandra
        [45, 50, 65],  # Dipesh
    ]
)
# Columns: Maths, Science, English
students = np.array(["Asha", "Binod", "Chandra", "Dipesh"])
subject = np.array(["Maths", "Science", "English"])
print(f"The shape is {marks.shape}", end="\n")
print("Student  wise", end="\n")
# for i in range(len(students)):
#     print(f"The average marks of {students[i]} is {round(np.mean(marks[i,:]),2)}")

# print("Subject wise", end="\n")
# for i in range(len(subject)):
#     print(f"The average marks of {subject[i]} is {round(np.mean(marks[:,i]),2)}")

avg_student = np.array(marks.mean(axis=1))
for i in range(len(students)):
    print(f"The average marks of {students[i]} is {round(avg_student[i],2)}")
print("Subject wise", end="\n")
avg_subject = np.array(marks.mean(axis=0))
for i in range(len(subject)):
    print(f"The average marks of {subject[i]} is {round(avg_subject[i],2)}")


avg = []
for i in range(len(students)):
    avg.append(round(np.mean(marks[i, :]), 2))
mean = np.array(avg)
# print(f"The highest marks is{students[np.argmax(marks.mean())]}")
print(f"The students with highest marks {students[np.argmax(mean)]}")

for i in range(len(students)):
    print(f"{students[i]}:{np.where(marks[i]<95,marks[i]+5,100)}")
