import pandas as pd

data = {"Name" : ["Ram","Shyam","Ghansyam"],
        "age": ["10","20","30"],
        "City": ["Mumbai","Delhi","Gurgaon"]
        }

df = pd.DataFrame(data)
print(df)

#csv
# df.to_csv("sample.csv", index=False)

#excel
# df.to_excel("sample.xlsx", index=False)

#json
df.to_json("sample.json", index=False)
