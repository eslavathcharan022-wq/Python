import pandas as pd

s = pd.Series((1,2,3,4,5,6))

print(s)
print(s.sum())

print(s)
print(s.cumsum())

aggregate = s.aggregate(['sum','mean','std','max','min'])
print(aggregate)