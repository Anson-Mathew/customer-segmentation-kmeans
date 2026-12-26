""" import numpy as np """
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import pickle


dataset = pd.read_csv("data.csv")
column_name = ['CustomerID','Gender','Age','Income','Spend'] 
dataset.columns=column_name
df=dataset.copy()

#eda
df.head(6)
df.isnull().sum()
df.describe()
df.info()

X = df.iloc[:, [3, 4]].values
df = pd.get_dummies(df, columns = ['Gender'], prefix = ['Gender'])

df

from sklearn.cluster import KMeans
wcss = []
for i in range(1, 11):
    kmeans = KMeans(n_clusters = i, init = 'k-means++', max_iter = 500, n_init = 10)
    kmeans.fit(X)
    wcss.append(kmeans.inertia_)
font_title = {'family' : 'DejaVu Sans',
        'weight' : 'bold',
        'size'   : 35}
font_axes = {'family' : 'DejaVu Sans',
        'weight' : 'normal',
        'size'   : 28}
wcss



plt.plot(range(1, 11), wcss)
plt.title('The Elbow Method', **font_title)
plt.xlabel('Number of clusters', **font_axes)
plt.ylabel('wcss', **font_axes)
plt.show()

kmeans = KMeans(n_clusters = 5, init = 'k-means++', max_iter = 300, n_init = 10)
y_kmeans = kmeans.fit_predict(X)
y_kmeans
plt.scatter(X[y_kmeans == 0, 0], X[y_kmeans == 0, 1], s = 100, c = 'blue', label = 'C1')
plt.scatter(X[y_kmeans == 1, 0], X[y_kmeans == 1, 1], s = 100, c = 'red', label = 'C2')
plt.scatter(X[y_kmeans == 2, 0], X[y_kmeans == 2, 1], s = 100, c = 'pink', label = 'C3')
plt.scatter(X[y_kmeans == 3, 0], X[y_kmeans == 3, 1], s = 100, c = 'yellow', label = 'C4')
plt.scatter(X[y_kmeans == 4, 0], X[y_kmeans == 4, 1], s = 100, c = 'green', label = 'C5')

plt.title('Clusters of Customers', **font_title)
plt.xlabel('Annual income(k$)', **font_axes)
plt.ylabel('spending score', **font_axes)
plt.legend()
plt.show()

sns.countplot(x='Gender', data=dataset)
plt.title('Customer Gender')

df['Target']=y_kmeans 

print(df)
df.to_csv('data2.csv')
df['Target'].value_counts()
round(df['Target'].value_counts(normalize='True')*100,2)

sns.countplot(x='Target',data=df)


sns.barplot(x='Target',y='Spend',data=df)
plt.show()

sns.barplot(x='Target',y='Income',data=df)



pickle.dump(kmeans,open('mod.pkl','wb'))

