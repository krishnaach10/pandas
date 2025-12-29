# Accessing rows of the file using pandas 
# There are two function for accessing rows :
# head(n) : used to access n number of row starting from top
# tail(n) : used to access n number of rows from bottom
# Note : n argument is not passed it set 5 as default
import pandas as pd
df = pd.read_excel("dirty_customer_data (2).xlsx")
print("Display 5 rows from first")
print(df.head(5))
print("Display 5 rows from last")
print(df.tail(5))

