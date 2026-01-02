import pandas as pd
data = {"Name": ["Ram",None,"Ghanshyam","Jagdish","Aditi","Raj","Simran","Ashish"],
        "Age": [30,None,22,38,28,25,33,34],
        "Salary": [37482,None,59373,28479,25000,47385,48722,49582],
        "Performance Score": [87,None,78,87,98,78,67,54]
        }
df = pd.DataFrame(data)
print(df)


df.dropna(axis=0, inplace=True) #removing empty rows
print(df)

df.dropna(axis=1, inplace=True) #removing empty columns
print(df)

df.dropna(inplace=True)

