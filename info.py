import pandas as pd
df = pd.read_excel("dirty_customer_data (2).xlsx")
print("Displaying info of the file")
print(df.info())

# It shows:
# Number of rows and columns in file
# columns name
# non null count
# describe data type of data (int64, float64, object)
# Memory usage by the file