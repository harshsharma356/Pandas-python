import pandas as pd
df_customer = pd.DataFrame({
    'Customer_ID': [1,2,3],
    'Name': ['Ramesh','Suresh','Kalpesh']
})


df_order = pd.DataFrame({
    'Customer_ID': [1,2,4],
    'Order_Amount': [250,450,350]
})



#merge inner join
df_merged_inner = pd.merge(df_customer,df_order, on='Customer_ID', how='inner')
print("Inner merged")
print(df_merged_inner)

#merge outer join
df_merged_outer = pd.merge(df_customer,df_order, on='Customer_ID', how='outer')
print("outer merged")
print(df_merged_outer)

#merge inner join
df_merged_left = pd.merge(df_customer,df_order, on='Customer_ID', how='left')
print("left merged")
print(df_merged_left)

#merge inner join
df_merged_right = pd.merge(df_customer,df_order, on='Customer_ID', how='right')
print("right merged")
print(df_merged_right)

#merge inner join
df_merged_cross = pd.merge(df_customer,df_order, how='cross')
print("cross merged")
print(df_merged_cross)
