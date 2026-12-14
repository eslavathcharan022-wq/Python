import matplotlib.pyplot as plt

categories = ['Category A','Category B','Category C']
values = [10, 15, 7]

plt.barh(categories, values)

plt.title('Basic Bar Graph')
plt.xlabel('Values')
plt.ylabel('Categories')

plt.show()