import pandas as pd

# Loading the dataset
file_path = "data/primary_standardization.csv"
df = pd.read_csv(file_path)

print(df.shape)
print(df.columns)

# Variables for the cross-tabulation
row_var = "parents_about_your_schooling"
col_var = "parents_teacher_interaction"

# Clean responses
row_data = (
    df[row_var].astype("string").str.strip()
    .replace("", pd.NA).fillna("Not reported")
)

col_data = (
    df[col_var].astype("string").str.strip()
    .replace("", pd.NA).fillna("Not reported")
)

# Cross-tabulation of frequencies
frequency_table = pd.crosstab(
    row_data,
    col_data,
    margins=True,
    margins_name="Total"
)

# Row percentages
row_percentages = pd.crosstab(
    row_data,
    col_data,
    normalize="index"
) * 100

print("\n" + "=" * 70)
print("PARENTS' VIEWS ABOUT SCHOOLING × PARENT–TEACHER INTERACTION")
print("=" * 70)

print("\nFREQUENCY TABLE")
print(frequency_table.to_string())

print("\nROW PERCENTAGES (%)")
print(row_percentages.round(2).to_string())


import matplotlib.pyplot as plt

# Use the frequency table without totals for plotting
plot_table = pd.crosstab(row_data, col_data)

ax = plot_table.plot(
    kind="bar",
    figsize=(14, 7),
    width=0.8
)

# Add frequency above each bar
for container in ax.containers:
    ax.bar_label(
        container,
        fmt="%d",
        label_type="edge",
        padding=3,
        fontsize=8
    )

ax.set_title(
    "Parents' Views About Schooling and Parent–Teacher Interaction",
    fontsize=13,
    pad=15
)
ax.set_xlabel("Parents' Views About Schooling", fontsize=11)
ax.set_ylabel("Frequency (Number of Respondents)", fontsize=11)

ax.legend(
    title="Parent–Teacher Interaction",
    bbox_to_anchor=(1.02, 1),
    loc="upper left"
)

plt.xticks(rotation=45, ha="right")
ax.margins(y=0.12)
plt.tight_layout()
plt.show()
plt.close()
