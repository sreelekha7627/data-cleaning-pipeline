import os
import pandas as pd

# Get the folder where this script is saved (C:\Users\Dell\Downloads)
current_folder = os.path.dirname(os.path.abspath(__file__))

# Updated to look for 'taskb.csv'
input_file = os.path.join(current_folder, 'task2b.csv')
output_file = os.path.join(current_folder, 'Cleaned_task2b.csv')

print("--- Step 1: Loading Dataset ---")
try:
    df = pd.read_csv(input_file)
    print(f"Successfully loaded {input_file}!")
    print("\nFirst 3 rows of your data:")
    print(df.head(3))
except FileNotFoundError:
    print(f"Error: Could not find 'task2b.csv' in: {current_folder}")
    print("Please make sure your CSV file and this script are in the exact same folder.")
    exit()

print("\n--- Step 2: Handling Missing Values ---")
print("Missing values per column before cleaning:")
print(df.isnull().sum())

# Fill missing values in a Postal Code column if it exists, or handle generally
for col in df.columns:
    if df[col].isnull().sum() > 0:
        if df[col].dtype in ['int64', 'float64']:
            df[col] = df[col].fillna(0) # Fill missing numbers with 0
        else:
            df[col] = df[col].fillna("Unknown") # Fill missing text with "Unknown"

print("\n--- Step 3: Dropping Duplicates ---")
initial_rows = len(df)
df.drop_duplicates(inplace=True)
print(f"Dropped {initial_rows - len(df)} duplicate rows.")

print("\n--- Step 4: Converting Data Types ---")
# Dynamically look for common Date columns and convert them
for col in df.columns:
    if 'date' in col.lower():
        df[col] = pd.to_datetime(df[col], errors='coerce')
        print(f"Converted column '{col}' to datetime format.")

print("\n--- Step 5: Exporting Cleaned Data ---")
df.to_csv(output_file, index=False)
print(f"Success! Your cleaned file is saved as: {output_file}")
