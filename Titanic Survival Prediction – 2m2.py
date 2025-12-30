import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
data = pd.read_csv('Titanic Dataset.csv')

sns.boxplot(data=data ,x="Embarked" , y="Age")
plt.scatter(x=data['Fare'], y=data['Survived'])
plt.ylabel("Survived")
plt.xlabel("Fare")
plt.show()
plt.scatter(x=data['Parch'], y=data['Survived'])
plt.ylabel("Survived")
plt.xlabel("Parch")
plt.show()
plt.scatter(x=data['SibSp'], y=data['Survived'])
plt.ylabel("Survived")
plt.xlabel("SibSp")
plt.show()

association_categoriacal=pd.crosstab(data["Gender"],data["Embarked"])
print(association_categoriacal)
