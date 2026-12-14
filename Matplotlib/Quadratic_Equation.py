import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-10, 10, 100)

#Quadratic Equation: y = ax^2 + bx + c

a = 1
b = -4
c = 4

y = a * x**2 + b * x + c

plt.plot(x, y, label='y = x^2 - 4x + 4', color='red')
plt.title('Quadratic Equation Graph')
plt.xlabel('x-axis')
plt.ylabel('y-axis')
plt.xlim(-5, 10)
plt.ylim(0, 30)
plt.legend()
plt.grid(True)
plt.show()