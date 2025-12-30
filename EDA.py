import pandas as pd
import numpy as np
import statistics as stats
import matplotlib.pyplot as plt
import seaborn as sns

data= pd.read_csv('StudentsPerformance.csv')
data.head()
data.info()
data.isnull().sum()
data.isnull().any()
sns.countplot(data['gender'], palette="winter")
sns.countplot(data['race/ethnicity'], palette="winter")
sns.countplot(data['lunch'], palette="winter")
sns.countplot(data['parental level of education'], palette="winter")
plt.xticks(rotation=45)
data.groupby('race/ethnicity')['math score'].mean().plot(kind='bar', color='lightblue', edgecolor='black')  
data.groupby('parental level of education')['reading score'].mean().plot(kind='bar', color='lightgreen', edgecolor='black')
data.groupby('lunch')['writing score'].mean().plot(kind='bar', color='orange', edgecolor='black')
plt.show()
sns.countplot(x='gender', data=data, hue="race/ethnicity", palette='pastel', edgecolor='black')
sns.countplot(x='lunch', data=data, hue="parental level of education", palette='pastel', edgecolor='black') 
sns.distplot(data['math score'], kde=True, color='skyblue')
print("Skewness of Math Score:", data['math score'].skew()
      )
sns.displot(data['reading score'], kde=True, color='lightgreen')
print("Skewness of Reading Score:", data['reading score'].skew()
      )
sns.displot(data['writing score'], kde=True, color='orange')
print("Skewness of Writing Score:", data['writing score'].skew()
        )
sns.heatmap(data.corr(), annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')

plt.show()