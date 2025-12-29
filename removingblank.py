"""
eg:
df["Score"] = df["Score"].replace(r'^\s$,np.nan)
df["Score"] = df["Score"].fillna(0)
df["Score"] = pd.to_numeric(df["Score"])

"""