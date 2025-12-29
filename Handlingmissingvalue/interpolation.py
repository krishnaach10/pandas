# .interpolation() is used to generate the estimated value and update in place of null values according to the other surrounding datas

# Its features:
# 1. preserve intergrity
# 2. smooth trends
# 3. Avoid data loss
import pandas as pd
data = {
    'Name' : ["Utsav", "parbat", "Ashiyan", "sahas", "Adarsh", "Ayush", "Sudeep", "Baivabh"],
    'Age' : [20, None, 24, 21, 22, 23, 25, 23],
    'salary' : [50000, None, 30000, 20000, 25000, 35000, 45000, 55000],
    'performance_score' : [90, None, 88, 80, 81, 89, 92, 95]
}  


# linear, polynomial , time
df = pd.DataFrame(data)
print("Before interpolation")
print(df)
print("After Interpolation")
df["Age"] = df["Age"].interpolate(method= "linear")
df["salary"] = df["salary"].interpolate(method= "linear")
df["performance_score"] = df["performance_score"].interpolate(method= "linear")
print(df)