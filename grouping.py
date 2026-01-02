import pandas as pd
data = {"Name": ["Ram","Shyam","Ghanshyam","Jagdish","Aditi","Raj","Simran","Ashish"],
        "Age": [30,24,22,38,28,25,33,34],
        "Salary": [37482,48732,59373,28479,25000,47385,48722,49582],
        "Performance Score": [87,67,78,87,98,78,67,54]
        }
df = pd.DataFrame(data)
print(df)
#single columns
grouped = df.groupby('Age')['Salary'].sum()
print(grouped)

#multiple columns
grouped = df.groupby(['Age','Name'])['Salary'].sum()
print(grouped)