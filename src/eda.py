# eda.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def perform_eda(file_path):
    print("Loading data...")
    data = pd.read_csv(file_path)
    
    print("\nFirst 5 rows:")
    print(data.head())
    
    print("\nCorrelation Matrix:")
    # Select only numeric columns for correlation to avoid errors in newer pandas versions
    numeric_data = data.select_dtypes(include=['number'])
    print(numeric_data.corr())

    # Distribution of Annual Income
    plt.figure(figsize=(10, 6))
    sns.set_style('whitegrid')
    sns.histplot(data['Annual Income (k$)'], kde=True)
    plt.title('Distribution of Annual Income (k$)', fontsize=20)
    plt.xlabel('Range of Annual Income (k$)')
    plt.ylabel('Count')
    plt.show()

    # Distribution of Age
    plt.figure(figsize=(10, 6))
    sns.histplot(data['Age'], kde=True)
    plt.title('Distribution of Age', fontsize=20)
    plt.xlabel('Range of Age')
    plt.ylabel('Count')
    plt.show()

    # Distribution of Spending Score
    plt.figure(figsize=(10, 6))
    sns.histplot(data['Spending Score (1-100)'], kde=True)
    plt.title('Distribution of Spending Score (1-100)', fontsize=20)
    plt.xlabel('Range of Spending Score (1-100)')
    plt.ylabel('Count')
    plt.show()

    # Gender distribution
    genders = data.Gender.value_counts()
    plt.figure(figsize=(10, 4))
    sns.barplot(x=genders.index, y=genders.values)
    plt.title('Gender Distribution')
    plt.show()

if __name__ == "__main__":
    perform_eda("Mall_Customers.csv")