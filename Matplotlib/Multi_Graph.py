import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-10, 10, 100)

fig = plt.figure(figsize=(15, 10))

axis_center = fig.add_axes([0.3, 0.3, 0.4, 0.4])  # Centered axes
axis_center.plot(x,x+1, label='y = x + 1', color='blue')
# axis_center.set_title('Centered Graph')

axis_top = fig.add_axes([0.3, 0.75, 0.4, 0.2])  # Top axes
axis_top.plot(x,x**2, label='y = x^2', color='red')
# axis_top.set_title('Top Graph')

axis_bottom = fig.add_axes([0.3, 0.05, 0.4, 0.2])  # Bottom axes
axis_bottom.plot(x,-x+1, label='y = -x + 1', color='green')
# axis_bottom.set_title('Bottom Graph')

axis_left = fig.add_axes([0.05, 0.3, 0.2, 0.4])  # Left axes
axis_left.plot(x,x**3, label='y = x^3', color='orange') 
# axis_left.set_title('Left Graph')

axis_right = fig.add_axes([0.75, 0.3, 0.2, 0.4]) # Right axes
axis_right.plot(x,0.5*x+1, label='y = 0.5x + 1', color='purple')
# axis_right.set_title('Right Graph')

plt.show()