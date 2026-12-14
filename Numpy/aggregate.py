import numpy as np

arr = np.array([1,-2,3,-4,5,6])

print("Sum:",np.sum(arr))
print("Mean:",np.mean(arr))
print("Maximum:",np.max(arr))
print("Minimum:",np.min(arr))
print("Abs:",np.abs(arr))
print("Array Splitting:",np.split(arr,2))

#Reshaping the Array
new_arr = arr.reshape(3,2)
print(new_arr,"\n\n")


#Full Array which the fill the array with the provided number.
full_arr = np.full((2,3),5)
print(full_arr)