import pandas as pd
import numpy as np
import statistics as stats
import matplotlib.pyplot as plt

data= pd.read_csv('data.csv')
data.head()
data.info()
data.isnull().sum()
data.isnull().any()
data['Genre'].value_counts().plot(kind='bar', color='lightblue', edgecolor='black')
plt.title('Frequency Distribution of Genre')
min_price = data['Price'].min()
max_price = data['Price'].max()
min_user_rating = data['User Rating'].min()
max_user_rating = data['User Rating'].max()
min_reviews = data['Reviews'].min()
bins=[3,4,5]
data['binned_user_rating'] = pd.cut(data['User Rating'], bins=bins, include_lowest=True)
data[['User Rating', 'binned_user_rating']].head()
rating_labels = ['good', 'excellent']
data['rating_category'] = pd.cut(data['User Rating'], bins=bins, labels=rating_labels)  
data[['User Rating', 'rating_category']].head()
data['rating_category'].value_counts().plot(kind='bar', color='lightgreen', edgecolor='black')
plt.title('Binned User Rating Categories')
lebels = ['User Rating','Reviews','Price','Year']
data[['User Rating', 'Reviews', 'Price', 'Year']].head()  
for label in lebels:
    sns.displot(data[label], kde=True)
    plt.title(f'Distribution of {label}')
    plt.show()
    print("skewness of {label}: {data[label].skew()}",data[label].skew())  
