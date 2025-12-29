# We can read the summary of the data using .mean(), .max(), .min(), .std()

import pandas as pd

data = {
    "Name" : ["Utsav", "Charchit", "Ayush"],
    "Age" : [21, 22, 20],
    "salary" : [50000, 40000, 30000]
}

df = pd.DataFrame(data)
print(df)

avg_salary = df["salary"].mean()
print(avg_salary)