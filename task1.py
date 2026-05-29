import pandas as pd

# Load dataset
df = pd.read_csv("Mall_Customers.csv")

print("Dataset Shape:", df.shape)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicates
df = df.drop_duplicates()

# Clean column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Save cleaned dataset
df.to_csv("cleaned_dataset.csv", index=False)

print("\nData Cleaning Completed!")