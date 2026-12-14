import pandas as pd

s = pd.Series((1,2,3,4,5,6))
print(s)

print(s[0])

print(s.iloc[0])
print(s.iloc[-1],"\n\n")

print(s.loc[0])
print(s.loc[4])

s1 = pd.Series([7,8,9,6],index=['a','b','c','d'])
print(s1)

print(s1.iloc[0])    # while series have the particular index values we cannot access with that index names.
print(s1.iloc[1:3])  # we should access through the default index values only. end index is not included.
# print(s1.iloc['a'])

print(s1.loc['a'])      # while series have the particular index values we cannot access with the default index values.
print(s1.loc['a':'c'])  # we should access through the mentioned index values only. end index is included.
# print(s1.loc[0])

filtered = s[s > 3]
print(filtered)
