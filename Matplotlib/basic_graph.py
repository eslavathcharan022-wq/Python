import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 100)
print(x)

m = 2  #slope of the equation
c = 3  #y-intercept of the equation
y = m * x + c

plt.plot(x, y, label='y = 2x + 3', color='blue')
plt.title('Linear Equation Graph')
plt.xlabel('x-axis')
plt.ylabel('y-axis')
plt.xlim(0, 10)
plt.ylim(0, 20)
plt.legend()
plt.grid(True)
plt.savefig('linear_equation_graph.png')
plt.show()