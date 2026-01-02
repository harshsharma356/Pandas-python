import pandas as pd
df_customer1 = pd.DataFrame({
    'Customer_ID': [1,2],
    'Name': ['Ramesh','Suresh']
})


df_customer2 = pd.DataFrame({
    'Customer_ID': [3,4],
    'Name': ['Ram','Shyam']
})


#Concatenate vertically
df_concat_vertically = pd.concat([df_customer1, df_customer2], axis= 0, ignore_index=True)
print("COncatenate vertically")
print(df_concat_vertically)

#COncatenate Horizontally
df_concat_horizontally = pd.concat([df_customer1, df_customer2], axis= 1, ignore_index=True)
print("COncatenate horizontally")
print(df_concat_horizontally)