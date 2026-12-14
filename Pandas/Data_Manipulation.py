import pandas as pd

s = pd.Series((1,2,5,3,6,4))
print(s)

doubled = s.map(lambda x: x*2)
print(doubled)

sqrt = s.apply(lambda x: x ** 0.5)
print(sqrt)

sorted = s.sort_values()
print(sorted)

dropped = s.drop(0)
print(dropped)
print(s)

print(s.drop(0,inplace=True))
print(s)
