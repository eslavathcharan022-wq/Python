import pandas as pd

df = pd.read_csv('movies.csv')

print("starting values:\n",df.head(5),"\n\n")

print(df.drop(labels='director',axis=1),"\n\n")

print("starting values:\n",df.head(5),"\n\n")
df.at[0,'director'] = 'Rajamouli'
print(df,"\n\n")

#creating the new column

df['new_column'] = 'Null'
print(df.head(5),"\n\n")


data = {
    'A' : [1, 2, 3],
    'B' : [4, 5, 6],
    'C' : [7, 8, 9]
}
num_data = pd.DataFrame(data)
print(num_data,"\n\n")

def sum_series(x,y):
    return x+y   

result = num_data.apply(lambda row: sum_series(row['A'],row['B']),axis=1)
print(result,"\n\n")