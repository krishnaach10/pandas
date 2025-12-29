# Here we are using two arguments shape and colums to know the shape of our data and to know the names of all columns in our dataset to have a idea about how big is our data set
import pandas as pd

data = {
    'Name' : ["utsav", "parbat", "Ayush", "Adarsh", "Ashiyan", "Sahas"],
    'Age' : [20, 25, 21, 21, 24, 21],
    'salary' : [50000 , 20000, 30000, 40000, 35000, 45000],
    'performance_score' : [9, 8, 7, 9, 7, 8]
}

df = pd.DataFrame(data)
print(df)

print(df.shape)
print(df.columns)

