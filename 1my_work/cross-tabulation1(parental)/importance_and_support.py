import pandas as pd

# Loading the dataset
file_path = "data/primary_standardization.csv"
df = pd.read_csv(file_path)

row_var = "importance_of_education"
col_var = "parents_help_you_with_your_studies"

# Clean responses
row_data = (
    df[row_var].astype("string").str.strip()
    .replace("", pd.NA).fillna("Not reported")
)
col_data = (
    df[col_var].astype("string").str.strip()
    .replace("", pd.NA).fillna("Not reported")
)

# Frequency cross-tabulation
frequency_table = pd.crosstab(
    row_data,
    col_data,
    margins=True,
    margins_name="Total"
)

# Row percentages
row_percentages = (
    pd.crosstab(row_data, col_data, normalize="index") * 100
)

print("\n" + "=" * 70)
print("IMPORTANCE OF EDUCATION × PARENTAL SUPPORT WITH STUDIES")
print("=" * 70)

print("\nFREQUENCY TABLE")
frequency_table.to_csv("tables/importance_and_support_frequency.csv")
print(frequency_table.to_string())

print("\nROW PERCENTAGES (%)")
row_percentages.to_csv("tables/importance_and_support_percentages.csv")
print(row_percentages.round(2).to_string())

#Visualization


import matplotlib.pyplot as plt

# Create frequency table without totals for plotting
plot_table = pd.crosstab(row_data, col_data)

ax = plot_table.plot(
    kind="bar",
    figsize=(12, 7),
    width=0.8
)

# Display frequency labels above the bars
for container in ax.containers:
    ax.bar_label(
        container,
        fmt="%d",
        label_type="edge",
        padding=3,
        fontsize=9
    )

ax.set_title(
    "Importance of Education and Parental Support in Studies",
    fontsize=14,
    pad=15
)
ax.set_xlabel("Reported Importance of Education", fontsize=11)
ax.set_ylabel("Frequency (Number of Respondents)", fontsize=11)

ax.legend(
    title="Parents Help in Studies",
    bbox_to_anchor=(1.02, 1),
    loc="upper left"
)

plt.xticks(rotation=35, ha="right")
ax.margins(y=0.12)
plt.tight_layout()
plt.savefig("images/importance_and_support.png", dpi=300, bbox_inches="tight")
plt.show()
plt.close()
