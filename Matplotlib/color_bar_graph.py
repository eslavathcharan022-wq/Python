import matplotlib.pyplot as plt

categories = ['Category A','Category B','Category C']
values = [10, 15, 7]

plt.bar(categories, values,color=['red','green','blue'],edgecolor='black')

plt.title('Basic Bar Graph')
plt.xlabel('Categories')
plt.ylabel('Values')

plt.show()