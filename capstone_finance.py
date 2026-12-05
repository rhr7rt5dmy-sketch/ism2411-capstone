import pandas as pd

# ==========================================
# MODULE 13: LOAD AND INSPECT RAW DATA
# ==========================================

# Load the original dataset
df = pd.read_csv("data/capstone_finance.csv")

# Display dataset dimensions
print("Dataset Shape:")
print(df.shape)

# Display first five rows
print("\nFirst Five Rows:")
print(df.head())

# Display column information
print("\nDataset Information:")
df.info()

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Display descriptive statistics
print("\nDescriptive Statistics:")
print(df.describe(include="all"))

# Check duplicate records
print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nDuplicate Loan IDs:")
print(df["Loan ID"].duplicated().sum())


# ==========================================
# DATA QUALITY ISSUES IDENTIFIED
# ==========================================

# 1. Missing values exist in Application Date, Region, and Credit Score.

# 2. Loan Amount and Profit are stored as strings instead of numeric values.

# 3. Application Date contains invalid or unrecognized date entries.

# 4. Industry names contain inconsistent capitalization, spacing, and spelling.

# 5. There are 40 duplicate rows and 40 duplicate Loan IDs.

# 6. Some employee counts appear suspicious, including values of 9999.

# 7. Some employee counts are zero and require further review.

# ==========================================
# MODULE 14: DATA CLEANING
# ==========================================

# Reload the original dataset
df = pd.read_csv("data/capstone_finance.csv")

# Create a copy for cleaning
clean_df = df.copy()

print("\nOriginal dataset shape:", clean_df.shape)

# Clean missing values

# Replace blank spaces with missing values
clean_df = clean_df.replace(r"^\s*$", pd.NA, regex=True)

# Fill missing regions with Unknown
clean_df["Region"] = clean_df["Region"].fillna("Unknown")

# Convert application dates to datetime
clean_df["Application Date"] = pd.to_datetime(
    clean_df["Application Date"],
    errors="coerce",
    format="mixed"
)

# Check remaining missing values
print("\nMissing Values After Initial Cleaning:")
print(clean_df.isnull().sum())

# Convert currency columns to numeric values

for column in ["Loan Amount", "Profit"]:
    clean_df[column] = (
        clean_df[column]
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip()
    )

    clean_df[column] = pd.to_numeric(
        clean_df[column],
        errors="coerce"
    )

# Verify currency conversion
print("\nCurrency Column Data Types:")
print(clean_df[["Loan Amount", "Profit"]].dtypes)

print("\nCurrency Column Examples:")
print(clean_df[["Loan Amount", "Profit"]].head())

# Standardize industry names

clean_df["Industry"] = (
    clean_df["Industry"]
    .str.strip()
    .str.title()
    .replace({
        "Resturants": "Restaurants",
        "Constrction": "Construction"
    })
)

# Verify standardized industry names
print("\nStandardized Industry Counts:")
print(clean_df["Industry"].value_counts())

# Remove duplicate records

before_duplicates = len(clean_df)

clean_df = clean_df.drop_duplicates()

after_duplicates = len(clean_df)

print("\nDuplicate Records Removed:")
print(before_duplicates - after_duplicates)

print("Dataset Shape After Removing Duplicates:")
print(clean_df.shape)

print("Remaining Duplicate Loan IDs:")
print(clean_df["Loan ID"].duplicated().sum())

# Flag suspicious employee counts

print("\nSuspicious Employee Counts Before Cleaning:")
print("Employees equal to 9999:", (clean_df["Employees"] == 9999).sum())
print("Employees equal to 0:", (clean_df["Employees"] == 0).sum())

# Replace 9999 placeholder values with missing values
clean_df["Employees"] = clean_df["Employees"].replace(9999, pd.NA)
clean_df["Employees"] = clean_df["Employees"].astype("Int64")

print("\nSuspicious Employee Counts After Cleaning:")
print("Employees equal to 9999:", (clean_df["Employees"] == 9999).sum())
print("Missing employee counts:", clean_df["Employees"].isna().sum())
# ==========================================
# FINAL VALIDATION AND EXPORT
# ==========================================

# Display final dataset information
print("\n--- FINAL CLEANED DATASET ---")
print("Final shape:", clean_df.shape)

print("\nFinal data types:")
print(clean_df.dtypes)

print("\nFinal missing values:")
print(clean_df.isnull().sum())

print("\nRemaining duplicate rows:")
print(clean_df.duplicated().sum())

print("\nFinal descriptive statistics:")
print(clean_df.describe())

# Save cleaned dataset
clean_df.to_csv("data/cleaned_finance.csv", index=False)

print("\nCleaned dataset saved successfully!")

# Check for suspicious numerical values

print("\n--- NUMERICAL DATA VALIDATION ---")

print("Negative loan amounts:")
print((clean_df["Loan Amount"] < 0).sum())

print("\nZero loan amounts:")
print((clean_df["Loan Amount"] == 0).sum())

print("\nInterest rate range:")
print(clean_df["Interest Rate"].min(), clean_df["Interest Rate"].max())

print("\nLoan term range:")
print(clean_df["Term Months"].min(), clean_df["Term Months"].max())

print("\nCredit score range:")
print(clean_df["Credit Score"].min(), clean_df["Credit Score"].max())