
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import zscore

# Generate a sample customer churn dataset
np.random.seed(42)

df = pd.DataFrame({
    'Age': np.random.randint(18, 65, 100),
    'Tenure': np.random.randint(1, 72, 100),
    'MonthlyCharges': np.random.randint(200, 2000, 100),
    'TotalCharges': np.random.randint(500, 50000, 100),
    'Churn': np.random.randint(0, 2, 100)
})

# Save the dataset
df.to_csv("customer_churn.csv", index=False)

# Load the dataset
df = pd.read_csv("customer_churn.csv")

# Display first few records
print(df.head())
print(df.info())
print(df.columns)

# Descriptive statistics
print("Mean:\n", df.mean(numeric_only=True))
print("Median:\n", df.median(numeric_only=True))
print("Mode:\n", df.mode().iloc[0])
print("Standard Deviation:\n", df.std(numeric_only=True))
print("Variance:\n", df.var(numeric_only=True))
print("Minimum:\n", df.min(numeric_only=True))
print("Maximum:\n", df.max(numeric_only=True))
print("Percentiles:\n", df.quantile([0.25, 0.50, 0.75], numeric_only=True))

# Data visualization
num = df.select_dtypes(include=np.number)

num.hist(figsize=(10, 8))
plt.show()

sns.boxplot(data=num)
plt.show()

if len(num.columns) >= 2:
    sns.scatterplot(x=num.columns[0], y=num.columns[1], data=df)
    plt.show()

corr = num.corr()
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.show()

# Handle missing data
print("Missing values:\n", df.isnull().sum())

df = df.dropna()

print("Cleaned dataset:\n", df)

# Detect outliers using Z-score
num = df.select_dtypes(include=np.number)
z = np.abs(num.apply(zscore))

outliers = (z > 3)
print("Outliers:\n", num[outliers.any(axis=1)])

# Remove records containing outliers
df = df.loc[~outliers.any(axis=1)]

# Verify cleaned dataset
print("Remaining missing values:\n", df.isnull().sum())

# Verify remaining outliers
num = df.select_dtypes(include=np.number)
z = np.abs(num.apply(zscore))
print("Remaining outliers:\n", z > 3)

# Display final dataset
print("Final dataset:\n", df)

# Save cleaned dataset
df.to_csv("cleaned_customer_churn.csv", index=False)
