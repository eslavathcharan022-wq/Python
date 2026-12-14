import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

iris = sns.load_dataset('iris')

sns.scatterplot(x='sepal_length',y='sepal_width',data = iris)

plt.show()
