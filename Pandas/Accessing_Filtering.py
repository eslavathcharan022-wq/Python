import pandas as pd

df = pd.read_csv('movies.csv')

print("starting values:\n",df.head(10))

titles = df.loc[:,'title']  #Accessing the data through the title column.
print(titles,"\n\n")

subset = df.loc[10:20, ['title','genres','revenue']]
print(subset,"\n\n")

condition = df.loc[df['genres'] == 'Drama']
print(condition,"\n\n")

multi_condition = df.loc[(df['genres']=='Drama') & (df['budget'] > 10000000)]
print(multi_condition,"\n\n")

single = df.iloc[0]
print(single,"\n\n")

specific_data = df.iloc[10,[1,2,18]]
print(specific_data,"\n\n")

multi_slice = df.iloc[10:15, 0:5]
print(multi_slice,"\n\n")

particular_Data = df.at[0,'title']
print(particular_Data,"\n\n")

