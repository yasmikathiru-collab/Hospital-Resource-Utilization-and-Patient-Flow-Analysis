import pandas as pd

# Load dataset
df = pd.read_csv("data/hospital.csv")

# Show basic info
print("Columns in dataset:")
print(df.columns)

print("\nFirst 5 rows:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

# Drop missing values
df = df.dropna()

# Rename columns (for easier use in Power BI)
df.columns = df.columns.str.strip().str.replace(" ", "_")

# Convert important columns (safe conversion)
for col in df.columns:
    if "Stay" in col or "Charges" in col or "Cost" in col:
        df[col] = pd.to_numeric(df[col], errors='coerce')

# Remove duplicates
df = df.drop_duplicates()

# Save cleaned file
df.to_csv("data/cleaned_hospital.csv", index=False)

print("\n✅ CLEANING DONE")
print("Saved as: data/cleaned_hospital.csv")