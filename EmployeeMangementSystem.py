import pandas as pd
import mysql.connector
#mysql Connector
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="companydb"
)
#Read data from MYSQL
query= "SELECT*FROM Employee1"
df = pd.read_sql(query, conn)
print("Employee Data")
print(df)
#Total Employee
print("\nTotal Employees:")
print(len(df))
#Highest Salary
print("\n Highest Salary:")
print(df["salary"].max())
#Average Salary
print("\n Average Salary:")
print(df["salary"].mean())
# IT Employees
print("\nIT Employees:")
print(df[df["department"]=="IT"])
# Salary Greater Than 30000
print("\nSalary > 30000")
print(df[df["salary"] > 30000])
# Add Bonus Column
df["bonus"] = df["salary"] * 0.10
print("\nEmployee Bonus Report")
print(df)

# Department Wise Average Salary
print("\nDepartment Wise Salary")
report=df.groupby("department")["salary"].mean()
print(report)
# Save Report
df.to_csv("employee_report.csv", index=False)

print("\nReport Generated Successfully")

conn.close()
 
