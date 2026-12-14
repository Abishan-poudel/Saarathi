import csv
file_name="marks.csv"
def students():
    try:
        with open (file_name,"r") as file:
            reader = list(csv.reader(file))
        total=0
        invalid=[]
        row=1
        length=0
        for student_info in reader[1:]:
            try:
                total+=int(student_info[1])
                length+=1
            except:
                invalid.append(row)
            row+=1
        avg=round(total/length,2)
        print(f"The average marks of students is  {avg}")
        print(f"There are invalid data in the following rows {invalid}")
    except FileNotFoundError:
            print(f"The file {file_name} is missing") 


# # print(students())
# print(f"The average marks of students is  {students()[0]}")
# print(f"There are invalid data in the following rows {students()[1]}")
students()
