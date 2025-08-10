import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import re

# Path to Task 1 CSV
task1_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../task_1_web_scraping")
csv_path = os.path.join(task1_dir, "books.csv")

# Read CSV
df = pd.read_csv(csv_path, encoding='utf-8-sig')

# Remove all non-numeric and non-dot characters from Price
df['Price'] = df['Price'].apply(lambda x: re.sub(r'[^0-9.]', '', x)).astype(float)

# Show dataset info
print("Shape of dataset:", df.shape)
print(df.head())
print(df.describe())
print(df['Availability'].value_counts())

# Visualizations
fig, axes = plt.subplots(1, 2, figsize=(12,5))

sns.histplot(df['Price'], bins=10, kde=True, ax=axes[0], color='skyblue')
axes[0].set_title("Book Price Distribution")
axes[0].set_xlabel("Price (£)")
axes[0].set_ylabel("Frequency")

sns.boxplot(x=df['Price'], ax=axes[1], color='lightgreen')
axes[1].set_title("Boxplot of Book Prices")

plt.tight_layout()
plt.show()
