import numpy as np

arr = np.array([1,2,3,4,5,6,7,8])

#indexing
print(arr[1])
print(arr[2])
print(arr[-1])

#slicing
print(arr[1:5])
print(arr[0:])
print(arr[:])
print(arr[:7])
print(arr[0:8:2])
print(arr[:-1])
print(arr[-5:-1])
print(arr[-8:-1:2])

#2D array.

arr1 = np.array([[1,2,3],
                 [4,5,6],
                 [7,8,9]])

#indexing
print(arr1[0,0])
print(arr1[1,2])

#slicing
print(arr1[0:2,1:3])

#Modifing the array.
arr1[0:2,1:3] = [[10,20],[30,40]]
print(arr1)

