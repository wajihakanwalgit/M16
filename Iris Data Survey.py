import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
data = pd.read_csv('Iris.csv')
data.head(5)
data.dtypes
data.isnull.sum()
data.describe()
labels=['Id','SepalLengthCm','SepalWidthCm','PetalLengthCm','PetalWidthCm']
for label in labels:
    print("Distribution of label",label)
    sns.boxplot(data[label])
    plt.show()

sns.heatmap(data.corr())
labels=['Id','SepalLengthCm','SepalWidthCm','PetalLengthCm','PetalWidthCm']
for label in labels:
    print("Distribution of label",label)
    sns.boxplot(data[label])
    plt.show()
labels=['Id','SepalLengthCm','SepalWidthCm','PetalLengthCm','PetalWidthCm']
for label in labels:
    print("skewness of",label)
    print(data[label].skew())
   