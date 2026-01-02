import pandas as pd

data = {"Name": ["Ram","Shyam","Ghanshyam","Jagdish","Aditi","Raj","Simran","Ashish"],
        "Age": [30,24,22,38,28,25,33,34],
        "Salary": [37482,48732,59373,28479,25000,47385,48722,49582],
        "Performance Score": [87,67,78,87,98,78,67,54]
        }

df = pd.DataFrame(data)
print(df)
#filtering based on single condition
high_salary = df[df['Salary']>40000]
print("salary greater than 50k")
print(high_salary)
#filtering based on multiple conditions
filtered = df[(df['Age']>30) & (df['Salary']>45000)]
print("age greater than 30 and salary greater than 45k")
print(filtered)
#using or condition
filtered_or = df[(df['Age']>30) | (df['Performance Score']>50)]
print("older than 30 or performance score greater than 50")
print(filtered_or)