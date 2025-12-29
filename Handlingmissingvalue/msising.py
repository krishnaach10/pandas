import pandas as pd

data = {
    'Name' : ["Utsav", None, "Ashiyan", "sahas", "Adarsh", "Ayush", "Sudeep", "Baivabh"],
    'Age' : [20, None, 24, 21, 22, 23, 25, 23],
    'salary' : [50000, None, 30000, 20000, 25000, 35000, 45000, 55000],
    'performance_Score' : [90, 88, None, 80, 81, 89, 92, 95]
}  

df = pd.DataFrame(data)
print(df)
print(df.isnull().sum())