import numpy as np

rand_arr = np.random.randint(1,10,5)
print(rand_arr)

rand_normal = np.random.normal(size=5)
print(rand_normal)

rand_2d = np.random.randint(1,10,(2,3))
print(rand_2d)

rand_2d_normal = np.random.normal(size=(2,3))
print(rand_2d_normal)