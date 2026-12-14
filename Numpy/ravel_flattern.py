import numpy as np

a = np.array([[1,2],[3,4]])

print(a,"\n")

#ravel
b = a.ravel()
b[0] = 100
print(a,"\n\n")

#flattern
c = a.flatten()
c[1] = 200
print(a)