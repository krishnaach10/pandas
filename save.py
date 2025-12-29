# 

import pandas as pd

data = {
    'Name' : ["Utsav" , "Parbat" , "Ayush"],
    'Age' : [20 , 25 , 21],
    'city' : ["Kathmandu" , "Nepalgunj" , "Pokhara"]
}

df = pd.DataFrame(data)
print(df)

# Below function is used to change the dataset into a csv file 
"""
syntax:
.to_csv("filename")
"""
# Here index = False is used to remove indexing in data
df.to_csv("output.csv", index = False)
# same method is used for excel also
df.to_excel("output.xlsx", index=False)
