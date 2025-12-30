import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('IMBD.csv')
data.head(5)
data.dtypes
data.isnull.sum() 

plt.hist(data['Runtime'])
plt.ylabel("Count of movies")
plt.xlabel("Runtime")

plt.hist(data['IMDB_Rating'])
plt.ylabel("Count of movies")
plt.xlabel("IMDB_Rating")

data["Runtime"].unique()

bins_time=np.arrange(80,230,10)
plt.hist(data['RunTime'],edgecolor="black",bins=bins_time,color='g')
plt.xlabel("Count of movies")
plt.ylabel("Runtime")

data["IMDB_Rating"].unique()
bins_rating=np.arrange(8,10,0.20)
plt.hist(data['IMDB_Rating'],edgecolor="black",bins=bins_rating,color='g')
plt.xlabel("Count of movies")
plt.ylabel("IMDB_Rating")

