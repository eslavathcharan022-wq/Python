import numpy as np

a = np.array([1,2,3])
print(a)

append = np.append(a,[4,5])
print(append)

inserted = np.insert(a,1,[6,7])
print(inserted)

deleted = np.delete(a,2)
print(deleted)