import pandas as pd
import numpy as np
import statistics as stats

data= pd.read_csv('data.csv')  
data.head()
data.info()
data.isnull().sum()
data.isnull.any()

mean_value = np.mean(data['User Rating'])
mean_value
median_value = np.median(data['User Rating'])
median_value
mode_value = stats.mode(data['User Rating'])
mode_value
mean_review = np.mean(data['Reviews'])
mean_review
median_review = np.median(data['Reviews'])
median_review
mode_review = stats.mode(data['Reviews'])
mode_review
mean_price = np.mean(data['Price'])
mean_price
median_price = np.median(data['Price'])
median_price
mode_price = stats.mode(data['Price'])
mode_price  