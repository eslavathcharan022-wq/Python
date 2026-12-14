import matplotlib.pyplot as plt
import numpy as np

categories = ['Category A','Category B','Category C']
values1 = [10, 15, 7]
values2 = [5, 7, 3]
x = np.arange(len(categories))
width = 0.35

plt.bar(x - width/2, values1, width, label='Part 1')
plt.bar(x + width/2, values2, width, label='Part 2')

plt.title('Basic Bar Graph')
plt.xlabel('Categories')
plt.ylabel('Values')
plt.legend()

plt.show()