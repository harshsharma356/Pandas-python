import pandas as pd
import pandas as pd
data = {"Name": ["Ram","Shyam","Ghanshyam","Jagdish","Aditi","Raj","Simran","Ashish"],
        "Age": [30,24,22,38,28,25,33,34],
        "Salary": [37482,48732,59373,28479,25000,47385,48722,49582],
        "Performance Score": [87,67,78,87,98,78,67,54]
        }
df = pd.DataFrame(data)
print(df)
#single column
# df.sort_values(by="Age", ascending=True, inplace=True)
# print("Sorted age")
# print(df)

#multiple columns
df.sort_values(by=['Age','Salary'], ascending=[True,True], inplace=True)
print("Multiple columns sorted")
print(df)
