import matplotlib.pyplot as plt

plt.plot([10, 20, 30, 40, 50],[50, 40, 30, 20, 10],color='red',zorder=1)
plt.plot([10, 20, 30, 40, 50],[15, 14, 13, 12, 11],color='blue',zorder=2)
plt.plot([10, 20, 30, 40, 50],[19, 25, 35, 45, 55],color='yellow',zorder=3)


plt.show()