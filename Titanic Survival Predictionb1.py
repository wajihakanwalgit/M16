import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
data = pd.read_csv('Titanic Dataset.csv')
sns.countplot(data['Gender'],hue=data['Survived'])

sns.countplot(data['Pclass'],hue=data['Survived'])

sns.displot(data['Age'],kde= False,bins=40)

sns.countplot(data['Gender'])

sns.countplot(x="Survived",hue="SibSp",data=data,palette="mako")
sns.countplot(x="Survived",hue="Parch",data=data,palette="mako")
sns.displot(data['Fare'])
plt.show()
sns.boxplot(x="pclass",y="Age",data=data,palette="winter")
sns.heatmap(data.corr())
