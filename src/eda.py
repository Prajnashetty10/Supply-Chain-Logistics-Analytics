import matplotlib.pyplot as plt
import seaborn as sns

def perform_eda(df):
    print("\n--- BASIC INFO ---")
    print(df.describe())

    print("\n--- VENDOR DELAY ---")
    print(df.groupby('Vendor')['Delivery_Delay'].mean())

    # Plot delay distribution
    plt.figure()
    sns.histplot(df['Delivery_Delay'], kde=True)
    plt.title("Delivery Delay Distribution")
    plt.show()

    # Vendor performance
    plt.figure()
    sns.barplot(x='Vendor', y='Delivery_Delay', data=df)
    plt.title("Vendor Delay Comparison")
    plt.show()