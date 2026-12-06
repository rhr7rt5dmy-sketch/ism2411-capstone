import pandas as pd
import matplotlib.pyplot as plt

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

# ==========================================
# MODULE 16: BUSINESS QUESTION ANALYSIS
# ==========================================

# Load the cleaned dataset
analysis_df = pd.read_csv("data/cleaned_finance.csv")

print("\n--- BUSINESS QUESTION ANALYSIS ---")
print("Analysis dataset shape:", analysis_df.shape)

print("\nAnalysis dataset columns:")
print(analysis_df.columns.tolist())

print("\nAnalysis dataset preview:")
print(analysis_df.head())
# ==========================================
# BUSINESS QUESTION 1
# Credit Scores, Interest Rates, and Loan Performance
# ==========================================

# Compare average credit scores by loan status
print("\n--- CREDIT SCORE BY LOAN STATUS ---")

credit_by_status = analysis_df.groupby("Loan Status")[
    "Credit Score"
].agg(["count", "mean", "median"])

print(credit_by_status)

# Compare average interest rates by loan status
print("\n--- INTEREST RATE BY LOAN STATUS ---")

interest_by_status = analysis_df.groupby("Loan Status")[
    "Interest Rate"
].agg(["count", "mean", "median"])

print(interest_by_status)

# Examine the relationship between credit score and interest rate
print("\n--- CREDIT SCORE AND INTEREST RATE CORRELATION ---")

correlation = analysis_df[
    ["Credit Score", "Interest Rate"]
].corr()

print(correlation)
# Compare average credit scores by loan status
credit_by_status["mean"].plot(
    kind="bar",
    title="Average Credit Score by Loan Status",
    xlabel="Loan Status",
    ylabel="Average Credit Score",
    rot=0
)

plt.tight_layout()
plt.savefig("charts/credit_score_by_status.png")
plt.close()
# Chart: Average interest rate by loan status
interest_by_status["mean"].plot(
    kind="bar",
    title="Average Interest Rate by Loan Status",
    xlabel="Loan Status",
    ylabel="Average Interest Rate (%)",
    rot=0
)

plt.tight_layout()
plt.savefig("charts/interest_rate_by_status.png")
plt.close()
# ==========================================
# BUSINESS QUESTION 2
# Profitability and Loan Outcomes by Industry
# ==========================================

# Compare profitability across industries
print("\n--- PROFITABILITY BY INDUSTRY ---")

profit_by_industry = analysis_df.groupby("Industry")["Profit"].agg(
    ["count", "mean", "median", "sum"]
)

print(profit_by_industry.sort_values("mean", ascending=False))

# Compare loan outcomes across industries
print("\n--- LOAN STATUS BY INDUSTRY ---")

status_by_industry = pd.crosstab(
    analysis_df["Industry"],
    analysis_df["Loan Status"]
)

print(status_by_industry)
# ==========================================
# BUSINESS QUESTION 2
# Profitability and Loan Outcomes by Industry
# ==========================================

# Compare profitability across industries
print("\n--- PROFITABILITY BY INDUSTRY ---")

profit_by_industry = analysis_df.groupby("Industry")["Profit"].agg(
    ["count", "mean", "median", "sum"]
)

print(profit_by_industry.sort_values(
    "mean", ascending=False
).to_string())

# Compare loan status counts across industries
print("\n--- LOAN STATUS COUNTS BY INDUSTRY ---")

status_by_industry = pd.crosstab(
    analysis_df["Industry"],
    analysis_df["Loan Status"]
)

print(status_by_industry.to_string())

# Compare loan status percentages across industries
print("\n--- LOAN STATUS PERCENTAGES BY INDUSTRY ---")

status_percentages = pd.crosstab(
    analysis_df["Industry"],
    analysis_df["Loan Status"],
    normalize="index"
) * 100

print(status_percentages.round(2).to_string())
# Chart: Average profit by industry
profit_by_industry["mean"].sort_values().plot(
    kind="bar",
    title="Average Loan Profit by Industry",
    xlabel="Industry",
    ylabel="Average Profit ($)",
    rot=45
)

plt.tight_layout()
plt.savefig("charts/profit_by_industry.png")
plt.close()
# Chart: Loan status percentages by industry
status_percentages.plot(
    kind="bar",
    stacked=True,
    title="Loan Status Distribution by Industry",
    xlabel="Industry",
    ylabel="Percentage of Loans",
    rot=45
)

plt.legend(title="Loan Status", bbox_to_anchor=(1.05, 1))
plt.tight_layout()
plt.savefig("charts/loan_status_by_industry.png")
plt.close()
# ==========================================
# BUSINESS QUESTION 3
# Employee Count and Loan Performance
# ==========================================

print("\n--- EMPLOYEE COUNT SUMMARY ---")
print(analysis_df["Employees"].describe())

print("\n--- EMPLOYEE COUNT QUARTILES ---")
print(analysis_df["Employees"].quantile([0, 0.25, 0.50, 0.75, 1]))

print("\n--- MOST COMMON EMPLOYEE COUNTS ---")
print(analysis_df["Employees"].value_counts().head(15))
# Group businesses by employee count
analysis_df["Employee Group"] = pd.cut(
    analysis_df["Employees"],
    bins=[-1, 5, 11, 23, float("inf")],
    labels=["0-5", "6-11", "12-23", "24+"]
)

# Compare loan status percentages across employee groups
print("\n--- LOAN STATUS BY EMPLOYEE GROUP ---")
employee_status = pd.crosstab(
    analysis_df["Employee Group"],
    analysis_df["Loan Status"],
    normalize="index"
) * 100

print(employee_status.round(2).to_string())

# Compare default rates across employee groups
print("\n--- DEFAULT RATE BY EMPLOYEE GROUP ---")
default_rates = (
    analysis_df.assign(
        Defaulted=analysis_df["Loan Status"].eq("Default")
    )
    .groupby("Employee Group", observed=True)["Defaulted"]
    .mean() * 100
)

print(default_rates.round(2).to_string())

# Chart: Default rate by employee group
default_rates.plot(
    kind="bar",
    title="Loan Default Rate by Business Size",
    xlabel="Number of Employees",
    ylabel="Default Rate (%)",
    rot=0
)

plt.tight_layout()
plt.savefig("charts/default_rate_by_employee_group.png")
plt.close()
# Divide credit scores into three groups
analysis_df["Credit Score Group"] = pd.qcut(
    analysis_df["Credit Score"],
    q=3,
    labels=["Lower", "Middle", "Upper"]
)

# Identify whether each loan defaulted
analysis_df["Defaulted"] = (
    analysis_df["Loan Status"] == "Default"
)

# Compare default rates by credit score and employee group
print("\n--- DEFAULT RATES BY CREDIT SCORE AND EMPLOYEE GROUP ---")

combined_analysis = (
    analysis_df
    .groupby(
        ["Credit Score Group", "Employee Group"],
        observed=True
    )["Defaulted"]
    .agg(["count", "mean"])
)

combined_analysis["mean"] = combined_analysis["mean"] * 100

print(combined_analysis.round(2).to_string())
# Chart: Default rates by credit score and employee group
combined_chart = combined_analysis["mean"].unstack()

combined_chart.plot(
    kind="bar",
    title="Default Rates by Credit Score and Employee Group",
    xlabel="Credit Score Group",
    ylabel="Default Rate (%)",
    rot=0
)

plt.legend(title="Employee Group")
plt.tight_layout()
plt.savefig("charts/default_rate_by_credit_and_employee.png")
plt.close()