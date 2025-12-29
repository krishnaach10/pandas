#  Describe method in pandas used to describe the data in dataframe and calculates some specific term required
import pandas as pd

data = {
    'Name' : ["utsav", "parbat", "Ayush", "Adarsh", "Ashiyan", "Sahas"],
    'Age' : [20, 25, 21, 21, 24, 21],
    'salary' : [50000 , 20000, 30000, 40000, 35000, 45000],
    'performance_score' : [9, 8, 7, 9, 7, 8]
}

df = pd.DataFrame(data)
print(df)

print(df.describe())

