import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('Titanic Dataset.csv')
data.head(5)
data.dtypes
data.isnull.sum()

ag1_q1= np.quantile(data['Age'],0.25)

ag1_q2= np.quantile(data['Age'],0.50)

ag1_q3= np.quantile(data['Age'],0.75)

print("Age Quantiles")
print("Q1",ag1_q1)
print("Q2",ag1_q2)
print("Q3",ag1_q3)

IQR_age= ag1_q3-ag1_q1
print("Interquartile Range",IQR_age)

plt.hist(data['Age'])
plt.ylabel("Count of Passengers")
plt.xlabel("Age")

fare_q1= np.quantile(data['Fare'],0.25)

fare_q2= np.quantile(data['Fare'],0.50)

fare_q3= np.quantile(data['Fare'],0.75)


print("Fare Quantiles")
print("Q1",fare_q1)
print("Q2",fare_q2)
print("Q3",fare_q3)

IQR_Fare= fare_q3-fare_q1
print("Interquartile Range",IQR_Fare)

bins=np.arrange(0,250,20)
plt.hist(data['Fare'],bins=np.arrange(1,250,20))
plt.xlabel("Count of passengers")
plt.ylabel("Fare")
plt.xticks(bins)


