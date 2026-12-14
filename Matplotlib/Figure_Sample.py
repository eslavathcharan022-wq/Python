import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 100)

y = np.sin(x)

fig = plt.figure(figsize=(8, 6))  # Set the figure size (width, height) in inches

ax = fig.add_axes([0.1, 0.1, 0.8, 0.8])  # [left, bottom, width, height]
ax.plot(x, y, label='y = sin(x)', color='green')
ax.set_title('Sine Wave Graph')
ax.set_xlabel('x-axis')
ax.set_ylabel('Amplitude')
ax.legend('sin(x)')

plt.show()
