import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
data = pd.read_csv('Weather Dataset.csv')
data.head(5)
data.dtypes
data.isnull.sum()   
mean_temp= np.mean(data['Temperature (C)'])
print("Mrean age of Temperature (C) is",mean_temp)

var_temp= np.var(data['Temperature (C)'])
print("variation of Temperature",var_temp)


standard_deviation= np.std(data['Temperature (C)'])
print("standard_deviation of Temperature",standard_deviation)

for i in range(1, 13):
  month = data.loc[data["month"] == i]["Temperature (C)"]
  print("For month "+str(i))
  print("Mean temperature is "+ str(np.mean(month)))
  print("Standard deviation is "+ str(np.std(month)))
