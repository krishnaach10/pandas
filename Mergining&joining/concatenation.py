# concetenation is the method of combing dataframe either vertically or horizontally
"""
syntax: pd.concat([df1, df2], axis = 0/1 , ignore_index = True/Fales)
"""
import pandas as pd

df_region1 = pd.DataFrame({
    "customer_Id" : [1,2],
    "customer_name" : ["Rolex", "leo"]
})
df_region2 = pd.DataFrame({
    "customer_Id" : [3,4],
    "customer_name" : ["vikram", "dilli"]
})

# vertically
concate_df = pd.concat([df_region1, df_region2], axis=0, ignore_index=True)
print(concate_df)
# Horizontally
print(".............")
concate_df1 = pd.concat([df_region1, df_region2], axis=1, ignore_index=True)
print(concate_df1)
