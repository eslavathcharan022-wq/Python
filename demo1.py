def sum_elements(*elements):
    result = 0
    for element in elements:
        result += element
    return result


# Examples of calling the function with different numbers of arguments
print(sum_elements(10, 20))    
print(sum_elements(10, 20, 30))  
print(sum_elements(10,10,10,10))       
print(sum_elements())