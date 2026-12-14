import pandas as pd

df = pd.read_csv('movies.csv')

print("starting values:\n",df.head(5),"\n\n")

genre_group = df.groupby('genres')

for genre, group_data in genre_group:
    print(f"Genre: {genre}")
    print(group_data)
    print()