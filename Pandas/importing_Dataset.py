import pandas as pd

df = pd.read_csv('movies.csv')

print("starting values:\n",df.head(10))
print("ending values:\n",df.tail(10))
print("\n\nshape of csv:",df.shape,"\n\n")
print(df.columns,"\n\n")
print(df.dtypes,"\n\n")
print(df.describe(),"\n\n")
