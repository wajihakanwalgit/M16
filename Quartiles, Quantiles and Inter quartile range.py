import pandas as pd
import numpy as np
import statistics as stats
import matplotlib.pyplot as plt

data= pd.read_csv('data.csv')
data.head()
data.info()
data.isnull().sum()
data.isnull().any()
ten_percentile_rating = np.percentile(data['User Rating'], 10)
twenty_five_percentile_rating = np.percentile(data['User Rating'], 25)      
Q1_rating = np.percentile(data['User Rating'], 25)
median_rating = np.percentile(data['User Rating'], 50)
Q3_rating = np.percentile(data['User Rating'], 75)
seventy_five_percentile_rating = np.percentile(data['User Rating'], 75)
ninety_percentile_rating = np.percentile(data['User Rating'], 90)
print("User Rating Percentiles:")
print(f"10th Percentile: {ten_percentile_rating}")
print(f"25th Percentile (Q1): {Q1_rating}")
print(f"50th Percentile (Median): {median_rating}")

print(f"75th Percentile (Q3): {Q3_rating}")
print(f"90th Percentile: {ninety_percentile_rating}")
IQR_rating = Q3_rating - Q1_rating
print(f"Interquartile Range (IQR) for User Rating: {IQR_rating}")
plt.boxplot(data['Price'], vert=False)
plt.title('Boxplot of Price')
plt.show()
ten_percentile_reviews = np.percentile(data['Reviews'], 10)
