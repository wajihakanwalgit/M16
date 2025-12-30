import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
data = pd.read_csv('Titanic Dataset.csv')

median_age= np.median(data['Age'])
print("Mrean age of paaengers is", median_age)

median_fare= np.mean(data['Fare'])
print('Mean Fare is ',median_fare)


mode_age= np.median(data['Age'])
print("Mrean age of paaengers is", mode_age)

mode_class= np.mean(data['Fare'])
print('Mean Fare is ',mode_class)

mode_gender=data['Gender'].value_counts().index[0]
print("Mode of Feature Gender -", mode_gender)