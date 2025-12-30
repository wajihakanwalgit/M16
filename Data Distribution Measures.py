import pandas as pd
import numpy as np
import statistics as stats
import matplotlib.pyplot as plt

data= pd.read_csv('data.csv')
data.head()
data.info()
data.isnull().sum()
data.isnull().any()
rating_std=np.std(data['User Rating'])
rating_variance=np.var(data['User Rating'])
reviews_std=np.std(data['Reviews'])
reviews_variance=np.var(data['Reviews'])
price_std=np.std(data['Price'])
price_variance=np.var(data['Price'])
rating_std, rating_variance, reviews_std, reviews_variance, price_std, price_variance
plt.figure(figsize=(12, 6))
plt.subplot(1, 3, 1)

plt.hist(data['User Rating'], bins=20, color='skyblue', edgecolor='black')
plt.title('User Rating Distribution')
plt.xlabel('User Rating')
plt.ylabel('Frequency')

plt.subplot(1, 3, 2)
plt.hist(data['Reviews'], bins=20, color='lightgreen', edgecolor='black')
plt.title('Reviews Distribution')
plt.xlabel('Reviews')
plt.ylabel('Frequency')

plt.subplot(1, 3, 3)
plt.hist(data['Price'], bins=20, color='orange', edgecolor='black')
plt.title('Price Distribution')
plt.xlabel('Price')
plt.ylabel('Frequency')
plt.tight_layout()
plt.show()