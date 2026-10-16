import pandas as pd
import matplotlib.pyplot as plt

# Loading the dataset
file_path = "data/primary_standardization.csv"
df = pd.read_csv(file_path)

# print(df.shape)
# print(df.columns)

# Create age groups
bins = [0, 5, 10, 15, 20, float("inf")]
labels = ["Up to 5", "6-10", "11-15", "16-20", "Above 20"]

df["age_group"] = pd.cut(
    df["age"],
    bins=bins,
    labels=labels,
    include_lowest=True
)

# Function to generate frequency and percentage tables
def frequency_table(data, column, order=None):
    counts = data[column].value_counts(
        sort=False if order is not None else True,
        dropna=False
    )

    if order is not None:
        counts = counts.reindex(order, fill_value=0)

    table = pd.DataFrame({
        "Frequency": counts,
        "Percentage (%)": (
            counts / counts.sum() * 100
        ).round(2)
    })

    return table

# Table 1.1: Age group
age_table = frequency_table(df, "age_group", labels)
print("\nTable 1.1: Distribution by Age Group")
age_table.to_csv("tables/age_group.csv")
print(age_table)

# Table 1.2: Gender
gender_table = frequency_table(df, "gender")
print("\nTable 1.2: Distribution by Gender")
gender_table.to_csv("tables/gender.csv")
print(gender_table)

# Table 1.3: Current grade
grade_table = df["grade"].fillna("Not reported").value_counts()

grade_table = pd.DataFrame({
    "Frequency": grade_table,
    "Percentage (%)": (
        grade_table / len(df) * 100
    ).round(2)
})
grade_table.to_csv("tables/grade.csv")
print(grade_table)

# Table 1.4: Mother tongue
mother_tongue_table = frequency_table(df, "mother_tounge")
print("\nTable 1.4: Distribution by Mother Tongue")
mother_tongue_table.to_csv("tables/mother_tongue.csv")
print(mother_tongue_table)