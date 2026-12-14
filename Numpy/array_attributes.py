import numpy as np

arr = np.arange(1,10)

arr1 = np.arange(10,100,10)

arr2 = np.array([1.3,3.4,5.6,3.2,6.3])

print(arr)
print("shape of arr:",arr.shape)
print("size of arr:",arr.size)
print("dimention of arr:",arr.ndim)
print("datatype of arr:",arr.dtype,"\n")

print(arr1)
print("shape of arr1:",arr1.shape)
print("size of arr1:",arr1.size)
print("dimention of arr1:",arr1.ndim)
print("datatype of arr1:",arr1.dtype,"\n")

print(arr2)
print("shape of arr2:",arr2.shape)
print("size of arr2:",arr2.size)
print("dimention of arr2:",arr2.ndim)
print("datatype of arr2:",arr2.dtype,"\n")

arr3 = np.array([[1,2,3],
                 [4,5,6]])

arr4 = np.array([
    [[1,2],[3,4]],
    [[5,6],[7,8]]
])

print(arr3)
print("shape of arr3:",arr3.shape)
print("size of arr3:",arr3.size)
print("dimention of arr3:",arr3.ndim)
print("datatype of arr3:",arr3.dtype,"\n")
print("Array Transpose of arr3:\n",arr3.T,"\n")

print(arr4)
print("shape of arr4:",arr4.shape)
print("size of arr4:",arr4.size)
print("dimention of arr4:",arr4.ndim)
print("datatype of arr4:",arr4.dtype)