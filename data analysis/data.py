mport pandas as pd
import numpy as np

# 1️⃣ Create a sample raw dataset (like a messy Kaggle sales file)
raw_data = {
    'Order ID': [1001, 1002, 1003, 1003, 1004, 1005, 1006, 1007, None, 1008],
    'Date': ['2024-01-15', '15/02/2024', '2024/03/05', '2024/03/05', '2024-04-20', None, '2024-05-10', '2024-06-18', '2024-07-22', '2024-08-01'],
    'Customer Name': ['John Doe', 'jane smith ', 'MIKE LEE', 'MIKE LEE', 'Alice', 'Bob', 'NaN', 'Sara', 'John Doe', 'Emma'],
    'Gender': ['Male', 'female ', 'MALE', 'MALE', None, 'male', 'Female', 'FEMALE', 'male', 'female'],
    'Country': ['usa', 'India', 'india', 'India', 'USA', 'Usa', None, 'INDIA', 'India', 'USA'],
    'Product': ['Laptop', 'Mobile', 'Mobile', 'Mobile', 'Tablet', 'Laptop', 'Mobile', 'Tablet', 'Laptop', 'Mobile'],
    'Quantity': [1, 2, 1, 1, 3, np.nan, 2, 1, 2, 1],
    'Unit Price': [800, 300, 300, 300, 250, 800, 300, 250, 800, None],
    'Total': [800, 600, 300, 300, 750, 800, 600, 250, 1600, 0]
}

# Convert to DataFrame
df = pd.DataFrame(raw_data)

# Save raw/original dataset
df.to_excel("original_sales_data.xlsx", index=False)
print("✅ Saved original dataset as 'original_sales_data.xlsx'")

# -------------------------------------------------------------
# 2️⃣ Data Cleaning Process
# -------------------------------------------------------------

clean_df = df.copy()

# Drop rows with missing Order IDs
clean_df = clean_df.dropna(subset=['Order ID'])

# Convert Order ID to integer
clean_df['Order ID'] = clean_df['Order ID'].astype(int)

# Standardize date format
clean_df['Date'] = pd.to_datetime(clean_df['Date'], errors='coerce').dt.strftime('%d-%m-%Y')

# Clean text fields
clean_df['Customer Name'] = clean_df['Customer Name'].astype(str).str.strip().str.title().replace('Nan', np.nan)
clean_df['Gender'] = clean_df['Gender'].astype(str).str.strip().str.lower()
clean_df['Country'] = clean_df['Country'].astype(str).str.strip().str.title()

# Handle missing numerical values
clean_df['Quantity'] = clean_df['Quantity'].fillna(clean_df['Quantity'].median())
clean_df['Unit Price'] = clean_df['Unit Price'].fillna(clean_df['Unit Price'].median())

# Remove duplicate rows
clean_df = clean_df.drop_duplicates()

# Recalculate 'Total' column
clean_df['Total'] = clean_df['Quantity'] * clean_df['Unit Price']

# Save cleaned dataset
clean_df.to_excel("cleaned_sales_data.xlsx", index=False)
print("✅ Saved cleaned dataset as 'cleaned_sales_data.xlsx'")

# -------------------------------------------------------------
# 3️⃣ Summary of Changes
# -------------------------------------------------------------
summary = """
Data Cleaning Summary (Sales Data)
---------------------------------
1. Removed rows with missing Order IDs.
2. Standardized date formats to DD-MM-YYYY.
3. Trimmed and standardized text fields (customer name, gender, country).
4. Filled missing Quantity and Unit Price using median values.
5. Removed duplicate rows.
6. Recalculated the 'Total' column.
7. Saved final clean dataset as 'cleaned_sales_data.xlsx'.
"""

with open("summary.txt", "w") as f:
    f.write(summary)

print("✅ Created 'summary.txt' with cleaning report.")