import pandas as pd

data = {
    "Time" : [1,2,3,4,5],
    "Values" : [10, 20, 30, None, 50]
}
df = pd.DataFrame(data)
print("Before interpolation !!!")
print(df)
df["Values"] = df["Values"].interpolate(method= "linear")
print("After Interpolation !!!")
print(df)

"""
when to use interpolation :
1 - timer series data
2 - numeric data with trends 
3 - avoid dropping rows`
"""