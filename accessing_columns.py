import pandas as pd
data = {"Name": ["Ram","Shyam","Ghanshyam","Jagdish","Aditi","Raj","Simran","Ashish"],
        "Age": [30,24,22,38,28,25,33,34],
        "Salary": ["37482","48732","59373","28473","25000","47385","48722","49582"],
        "Performance Score": [87,67,78,87,98,78,67,54]
        }

df = pd.DataFrame(data)
print(df)
#accessing single column
print("accessign single columns")
print(df['Name'])
#accessing multiple columns
print("accessing multiple columns")
subset = df[['Name','Salary']]
print("Subset with names and salary")
print(subset)
