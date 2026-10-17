import pandas as pd

# Loading the dataset
file_path = "data/primary_standardization.csv"
df = pd.read_csv(file_path)

print(df.shape)
print(df.columns)

# Variables for the cross-tabulation
row_var = "importance_of_education"
col_var = "parents_encourage_to_attend_school"

# Handle missing and blank responses
row_data = (
    df[row_var]
    .astype("string")
    .str.strip()
    .replace("", pd.NA)
    .fillna("Not reported")
)

col_data = (
    df[col_var]
    .astype("string")
    .str.strip()
    .replace("", pd.NA)
    .fillna("Not reported")
)

# Frequency cross-tabulation
frequency_table = pd.crosstab(
    row_data,
    col_data,
    margins=True,
    margins_name="Total"
)

# Row percentages (excluding the Total row and column)
row_percentages = pd.crosstab(
    row_data,
    col_data,
    normalize="index"
) * 100

# Display results
print("\n" + "=" * 70)
print("CROSS-TABULATION: IMPORTANCE OF EDUCATION × PARENTAL ENCOURAGEMENT")
print("=" * 70)

print("\nFREQUENCY TABLE")
frequency_table.to_csv("tables/frequency_table.csv")
print(frequency_table.to_string())

print("\nROW PERCENTAGES (%)")
row_percentages.to_csv("tables/row_percentages.csv")
print(row_percentages.round(2).to_string())

print("\nTotal number of respondents:", len(df))
print("Missing or blank responses in importance_of_education:",
      df[row_var].isna().sum() +
      (df[row_var].astype("string").str.strip() == "").sum())
print("Missing or blank responses in parents_encourage_to_attend_school:",
      df[col_var].isna().sum() +
      (df[col_var].astype("string").str.strip() == "").sum())

#Visualization
import matplotlib.pyplot as plt


row_var = "importance_of_education"
col_var = "parents_encourage_to_attend_school"

# Clean responses
row_data = (
    df[row_var].astype("string").str.strip()
    .replace("", pd.NA).fillna("Not reported")
)
col_data = (
    df[col_var].astype("string").str.strip()
    .replace("", pd.NA).fillna("Not reported")
)

# Create frequency table
frequency_table = pd.crosstab(row_data, col_data)

# Draw grouped bar chart
ax = frequency_table.plot(
    kind="bar",
    figsize=(12, 7),
    width=0.8
)

# Add frequency labels beside/above each bar
for container in ax.containers:
    ax.bar_label(
        container,
        fmt="%d",
        label_type="edge",
        padding=3,
        fontsize=9
    )

ax.set_title(
    "Importance of Education and Parental Encouragement",
    fontsize=14,
    pad=15
)
ax.set_xlabel("Reported Importance of Education", fontsize=11)
ax.set_ylabel("Frequency (Number of Respondents)", fontsize=11)

ax.legend(
    title="Parents Encourage School Attendance",
    bbox_to_anchor=(1.02, 1),
    loc="upper left"
)

plt.xticks(rotation=35, ha="right")
ax.margins(y=0.12)
plt.tight_layout()
plt.savefig("images/importance_and_encouragement.png", dpi=300)
plt.show()
plt.close()
