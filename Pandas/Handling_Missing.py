import pandas as pd

s = pd.Series((1,None,3,None,5,6))
s1 = pd.Series((4,None,None,5,7))
print(s)

print(s.isnull())
print(s.notnull())

print(s1)
print(s1.fillna(2))  # fillna fills the null value with a particular number.


print(s.dropna())  #dropna actually doesn't change the original series but it removes the null values while displaying. 
print(s)
