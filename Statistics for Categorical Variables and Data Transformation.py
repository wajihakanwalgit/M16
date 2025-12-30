import pandas as pd
import numpy as np
import statistics as stats
import matplotlib.pyplot as plt

data= pd.read_csv('data.csv')
data.head()
data.info()
data.isnull().sum()
data.isnull().any()
print("Frequency Distribution for 'Category':")
data['Genre'].value_counts().plot(kind='bar', color='lightblue', edgecolor='black')
plt.title('Frequency Distribution of Genre')
plt.xlabel('Genre')
plt.ylabel('Frequency')
plt.show()
categories=['Fiction', 'Non-Fiction']
data['genre_num']=pd.Categorical(data['Genre'], categories=categories).codes
data[['Genre', 'genre_num']].head()
median_genre_num = np.median(data['genre_num'])
print(f"Median of Genre (Numerical Representation): {median_genre_num}")
medain_category = categories[int(median_genre_num)]
print(f"Median Category: {medain_category}")

sns.countplot(x='Genre', data=data, palette='pastel', edgecolor='black')
plt.title('Count Plot of Genre')

plt.xlabel('Genre')
plt.ylabel('Count')
plt.show()