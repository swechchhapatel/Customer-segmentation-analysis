# kmeans_3d.py
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from sklearn.cluster import KMeans

def cluster_3d(file_path):
    data = pd.read_csv(file_path)
    df1 = data.copy()
    X2 = df1[["Age", "Annual Income (k$)", "Spending Score (1-100)"]]

    # Calculate WCSS for Elbow Curve
    wcss = []
    for k in range(1, 11):
        kmeans = KMeans(n_clusters=k, init="k-means++", n_init=10, random_state=42)
        kmeans.fit(X2)
        wcss.append(kmeans.inertia_)
        
    plt.figure(figsize=(12,6))
    plt.plot(range(1, 11), wcss, linewidth=2, color="red", marker="8")
    plt.xlabel("K Value")
    plt.xticks(np.arange(1, 11, 1))
    plt.ylabel("WCSS")
    plt.title("Elbow Curve for 3D Clustering")
    plt.show()

    # We choose 5 clusters
    km2 = KMeans(n_clusters=5, init="k-means++", n_init=10, random_state=42)
    y2 = km2.fit_predict(X2)
    df1["label"] = y2

    # 3D Plot
    fig = plt.figure(figsize=(20,10))
    ax = fig.add_subplot(111, projection='3d')
    colors = ['purple', 'red', 'blue', 'green', 'yellow']
    
    for i in range(5):
        ax.scatter(df1.Age[df1.label == i], 
                   df1["Annual Income (k$)"][df1.label == i], 
                   df1["Spending Score (1-100)"][df1.label == i], 
                   c=colors[i], s=60, label=f'Cluster {i}')
                   
    ax.view_init(35, 185)
    plt.xlabel("Age")
    plt.ylabel("Annual Income (k$)")
    ax.set_zlabel('Spending Score (1-100)')
    plt.legend()
    plt.title("3D View of Customer Segments")
    plt.show()

    # Print Customer Segmentations
    print("\n--- Customer Segments ---")
    for i in range(5):
        cust = df1[df1["label"] == i]
        print(f'Number of customers in group {i} = {len(cust)}')
        print(f'They are: {cust["CustomerID"].values}')
        print("--------------------------------------------")

if __name__ == "__main__":
    cluster_3d("Mall_Customers.csv")