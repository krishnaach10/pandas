import pandas as pd

data = {
    'Name' : ["Utsav", "parbat", "Ashiyan", "sahas", "Adarsh", "Ayush", "Sudeep", "Baivabh"],
    'Age' : [20, 25, 24, 21, 22, 23, 25, 23],
    'salary' : [50000, 40000, 30000, 20000, 25000, 35000, 45000, 55000],
    'performance_Score' : [90, 88, 82, 80, 81, 89, 92, 95]
}  

df = pd.DataFrame(data)
print(df)

filtered_row = df[df["salary"]>25000]
print("Accessing the info of employee whose salary is more than 25000 ::")
print(filtered_row)
filtered_row2 = df[(df["Age"]>21) & (df["salary"]>35000)]
print("Accessing the info of employee whose Age is greater than 21 and salary is more than 35000 ::")
print(filtered_row2)
filtered_row3 = df[(df["Age"]<22) | (df["salary"]>35000)]
print("Accessing the info of employee whose Age is smaller or eqaual to 21 or salary is more than 35000 ::")
print(filtered_row3)
