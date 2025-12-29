"""
Replace is used to replace the data from a cell 
syntax:
df["column"] = df["column"].replace([Thousand],[99])
"""

import pandas as pd

data = {
    'name' : ["Utsav", "Kishor", "Ayush", "Shirish", "Adarsh"],
    'Age' : [20,21,23,14,30],
    'performance_score' : ["99","98","97","98","Thousand"]
}

df = pd.DataFrame(data)
df["performance_score"] = df["performance_score"].replace(["Thousand"], ["99"])
df["performance_score"] = df["performance_score"].astype(int)
print(df)