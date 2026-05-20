# kmeans_2d.py
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans

def cluster_2d(file_path):
    data = pd.read_csv(file_path)
    df1 = data[["CustomerID", "Gender", "Age", "Annual Income (k$)", "Spending Score (1-100)"]].copy()
    X = df1[["Annual Income (k$)", "Spending Score (1-100)"]]

    # Scatterplot of the input data
    plt.figure(figsize=(10,6))
    sns.scatterplot(x='Annual Income (k$)', y='Spending Score (1-100)', data=X, s=60)
    plt.title('Spending Score (1-100) vs Annual Income (k$) [Raw Data]')
    plt.show()

    # Calculate WCSS for Elbow Curve
    wcss = []
    for i in range(1, 11):
        km = KMeans(n_clusters=i, init='k-means++', n_init=10, random_state=42)
        km.fit(X)
        wcss.append(km.inertia_)

    # The elbow curve
    plt.figure(figsize=(12,6))
    plt.plot(range(1, 11), wcss, linewidth=2, color="red", marker="8")
    plt.xlabel("K Value")
    plt.xticks(np.arange(1, 11, 1))
    plt.ylabel("WCSS")
    plt.title("Elbow Curve for 2D Clustering")
    plt.show()

    # Taking 5 clusters based on elbow curve
    km1 = KMeans(n_clusters=5, init='k-means++', n_init=10, random_state=42)
    y = km1.fit_predict(X)
    df1["label"] = y

    # Scatterplot of the clusters
    plt.figure(figsize=(10,6))
    sns.scatterplot(x='Annual Income (k$)', y='Spending Score (1-100)', hue="label",
                    palette=['green', 'orange', 'brown', 'dodgerblue', 'red'], 
                    legend='full', data=df1, s=60)
    plt.title('Clusters: Spending Score vs Annual Income')
    plt.show()

if __name__ == "__main__":
    cluster_2d("Mall_Customers.csv")