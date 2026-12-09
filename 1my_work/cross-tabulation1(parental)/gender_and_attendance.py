import pandas as pd
import matplotlib.pyplot as plt

# Loading the dataset
file_path = "data/primary_standardization.csv"
df = pd.read_csv(file_path)

# print(df.shape)
# print(df.columns)

row_var = "gender"
col_var = "how_often_attend_school"

# Clean responses
gender_data = (
    df[row_var].astype("string").str.strip()
    .replace("", pd.NA).fillna("Not reported")
)

attendance_data = (
    df[col_var].astype("string").str.strip()
    .replace("", pd.NA).fillna("Not reported")
)

# Frequency cross-tabulation
frequency_table = pd.crosstab(
    gender_data,
    attendance_data,
    margins=True,
    margins_name="Total"
)

# Row percentages
row_percentages = pd.crosstab(
    gender_data,
    attendance_data,
    normalize="index"
) * 100

# Display results
print("\n" + "=" * 70)
print("GENDER × SCHOOL ATTENDANCE FREQUENCY")
print("=" * 70)

print("\nFREQUENCY TABLE")
frequency_table.to_csv("tables/gender_and_attendance_frequency.csv")
print(frequency_table.to_string())

print("\nROW PERCENTAGES (%)")
row_percentages.to_csv("tables/gender_and_attendance_percentages.csv")
print(row_percentages.round(2).to_string())

#Visualization

# Frequency cross-tabulation
plot_table = pd.crosstab(
    gender_data,
    attendance_data
)

# Convert frequencies into percentages within each gender
percentage_table = (
    plot_table.div(plot_table.sum(axis=1), axis=0) * 100
)

# Create 100% stacked bar chart
ax = percentage_table.plot(
    kind="bar",
    stacked=True,
    figsize=(10, 6),
    width=0.65
)

# Add percentage labels inside the segments
for container in ax.containers:
    labels = [
        f"{bar.get_height():.1f}%"
        if bar.get_height() >= 5 else ""
        for bar in container
    ]

    ax.bar_label(
        container,
        labels=labels,
        label_type="center",
        fontsize=9
    )

ax.set_title(
    "Distribution of School Attendance Patterns by Gender",
    fontsize=14,
    pad=15
)

ax.set_xlabel("Gender", fontsize=11)
ax.set_ylabel("Percentage of Respondents (%)", fontsize=11)
ax.set_ylim(0, 100)

ax.legend(
    title="School Attendance Frequency",
    bbox_to_anchor=(1.02, 1),
    loc="upper left"
)

plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("images/gender_and_attendance.png", dpi=300, bbox_inches="tight")
plt.show()
plt.close()