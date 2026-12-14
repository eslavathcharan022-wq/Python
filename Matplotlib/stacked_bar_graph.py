import matplotlib.pyplot as plt

categories = ['Category A','Category B','Category C']
values1 = [10, 15, 7]
values2 = [5, 7, 3]

plt.bar(categories, values1,label='Part 1')
plt.bar(categories, values2, bottom=values1, label='Part 2')

plt.title('Basic Bar Graph')
plt.xlabel('Categories')
plt.ylabel('Values')
plt.legend()

plt.show()