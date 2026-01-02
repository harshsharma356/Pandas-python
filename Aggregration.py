import pandas as pd
data = {"Name": ["Ram","Shyam","Ghanshyam","Jagdish","Aditi","Raj","Simran","Ashish"],
        "Age": [30,24,22,38,28,25,33,34],
        "Salary": [37482,48732,59373,28479,25000,47385,48722,49582],
        "Performance Score": [87,67,78,87,98,78,67,54]
        }
df = pd.DataFrame(data)
print(df)

avg_salary = df['Salary'].mean()
print(avg_salary)
sum_salary = df['Salary'].sum()
print(sum_salary)
min_salary = df['Salary'].min()
print(min_salary)
max_salary = df['Salary'].max()
print(max_salary)
count_salary = df['Salary'].count()
print(count_salary)
std_salary = df['Salary'].std()
print(std_salary)