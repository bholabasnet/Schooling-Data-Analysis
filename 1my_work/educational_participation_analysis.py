import pandas as pd
import matplotlib.pyplot as plt

# Loading the dataset
file_path = "data/primary_standardization.csv"
df = pd.read_csv(file_path)

# print(df.shape)
# print(df.columns)

# # Reasons of absence from school
# # Split multiple reasons and count each reason separately
# dummies = df["reasons_for_missing_school"].str.get_dummies(sep=", ")

# # Count each reason across all respondents
# reason_counts = dummies.sum().sort_values(ascending=False)

# # Create frequency and percentage table
# reason_table = pd.DataFrame({
#     "Frequency": reason_counts,
#     "Percentage (%)": (
#         reason_counts / len(df) * 100
#     ).round(2)
# })

# print("Table: Reasons of Absence from School")
# reason_table.to_csv("tables/reasons_for_missing_school.csv")
# print(reason_table)

# # Bar chart
# reason_counts.sort_values().plot(kind="barh")

# plt.title("Reasons of Absence from School")
# plt.xlabel("Number of Students")
# plt.ylabel("Reasons")
# plt.tight_layout()

# plt.savefig(
#     "images/reasons_for_missing_school.png",
#     dpi=300,
#     bbox_inches="tight"
# )

# plt.show()

# Attendance analysis

# Count students in each attendance category
attendance_counts = df["how_often_attend_school"].value_counts(
    dropna=False
)

# Create frequency and percentage table
attendance_table = pd.DataFrame({
    "Frequency": attendance_counts,
    "Percentage (%)": (
        attendance_counts / len(df) * 100
    ).round(2)
})

# Display the table
print("Table: Distribution of Students by Attendance Frequency")
attendance_table.to_csv("tables/attendance.csv")
print(attendance_table)


# Bar Chart
attendance_counts = df["how_often_attend_school"].value_counts()

attendance_counts.plot(kind="bar", rot=0)

plt.title("Distribution of Students by Attendance Frequency")
plt.xlabel("Attendance Frequency")
plt.ylabel("Number of Students")
plt.tight_layout()

plt.savefig(
    "images/attendance_frequency.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Pie Chart


# Count attendance responses, excluding missing values
attendance_counts = df["how_often_attend_school"].dropna().value_counts()

# Create pie chart
plt.figure(figsize=(8, 8))

plt.pie(
    attendance_counts,
    autopct="%1.1f%%",
    startangle=90
)

# Add legend for attendance categories
plt.legend(
    attendance_counts.index,
    title="Attendance Frequency",
    loc="best",
    bbox_to_anchor=(1, 0.5)
)

plt.title("Distribution of Students by Attendance Frequency")
plt.tight_layout()

plt.savefig(
    "images/attendance_frequency_pie.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

