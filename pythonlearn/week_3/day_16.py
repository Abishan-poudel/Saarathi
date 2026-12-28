import pandas as pd

employees = pd.read_csv("employees.csv")
departments = pd.read_csv("departments.csv")

employees["department_name"] = employees["department_id"].map(
    departments.set_index("department_id")["department_name"]
)
print(employees)
