import pandas as pd
data = {"Name": ["Ram","Shyam","Ghanshyam","Jagdish","Aditi","Raj","Simran","Ashish"],
        "Age": [30,24,22,38,28,25,33,34],
        "Salary": [37482,48732,59373,28479,25000,47385,48722,49582],
        "Performance Score": [87,67,78,87,98,78,67,54]
        }
df = pd.DataFrame(data)
print(df)

#.loc method for updating single value
df.loc[0,"Salary"] = 40000
print(df)

#.loc method for updating multiple values
df['Salary'] = df['Salary']*1.05
print(df)
