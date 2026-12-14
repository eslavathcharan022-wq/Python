import pandas as pd
import numpy as np

df = pd.read_csv('movies.csv')

print("starting values:\n",df.head(5),"\n\n")

avg_aggregation_by_genre = df.groupby('genres')['runtime'].mean()
print(avg_aggregation_by_genre,"\n\n")

stats_by_genre = df.groupby('genres')['vote_average'].agg([np.mean,np.std,np.min,np.max])
print(stats_by_genre,"\n\n")

#different aggregate functions of different columns
complex_aggregation = df.groupby('genres').agg({
    'runtime' : np.mean,
    'vote_average' : [np.max,np.min],
    'vote_count' : sum
})
print(complex_aggregation,"\n\n")

data = {
    'A' : [1,2,None],
    'B' : [4,None,None],
    'C' : [7,8,9]
}
data_df = pd.DataFrame(data)

counts = data_df.count()
print(counts)