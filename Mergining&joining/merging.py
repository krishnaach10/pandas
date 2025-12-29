"""
Syntax of Merging:
pd.merge(dataser_1, dataset_2, on="column_name", how ="type of join")
"""

import pandas as pd

df_customer = pd.DataFrame({
    "Customer_Id" : [1,2,3],
    "Customer_Name" : ["Ramesh", "suresh", "Hardhik"]
})

df_order = pd.DataFrame({
    "Customer_Id" : [1,2,4],
    "Order_amount" : [250, 400, 600]
})

merge_inner= pd.merge(df_customer, df_order, on="Customer_Id", how="inner")
print("inner_join")
print(merge_inner)

merge_outer= pd.merge(df_customer, df_order, on="Customer_Id", how="outer")
print("outer_join")
print(merge_outer)

merge_left= pd.merge(df_customer, df_order, on="Customer_Id", how="left")
print("left_join")
print(merge_left)

merge_right= pd.merge(df_customer, df_order, on="Customer_Id", how="right")
print("Right_join")
print(merge_right)