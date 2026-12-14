import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

iris = sns.load_dataset("iris")

print("Iris Dataset Head:\n\n",iris.head())
print("Iris Dataset Tail:\n\n",iris.tail())
print("Iris Dataset Info:\n\n",iris.info())

print(iris.groupby('species').size())