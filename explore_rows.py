import pandas as pd
df = pd.read_csv('spotify_data clean.csv')

print("Display top 10 rows of the dataset")
print(df.head(10))

print("Display bottom 10 rows of the dataset")
print(df.tail(10))