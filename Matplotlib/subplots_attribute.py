import matplotlib.pyplot as plt
import numpy as np  

fig, axs = plt.subplots(2,2,figsize=(10, 8), dpi= 100, sharey=True,subplot_kw={'facecolor': 'lightgray'})

axs[0, 0].plot([1, 2, 3, 4, 5],[1, 4, 9, 16, 25] ,label='y = x^2', color='blue')
axs[0, 1].plot([1, 2, 3, 4, 5],[1, 2, 3, 4, 5] ,label='y = x', color='red')
axs[1, 0].plot([1, 2, 3, 4, 5],[5, 4, 3, 2, 1] ,label='y = -x + 6', color='green')
axs[1, 1].plot([1, 2, 3, 4, 5],[25, 16, 9, 4, 1] ,label='y = 6 - x^2', color='purple')

plt.tight_layout()

plt.show()