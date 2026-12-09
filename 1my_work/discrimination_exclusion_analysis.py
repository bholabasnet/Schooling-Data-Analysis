
import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
file_path = "data/primary_standardization.csv"
df = pd.read_csv(file_path)


def analyze_categorical_variable(df, column, title):
    # Clean response labels and identify missing values
    responses = (
        df[column]
        .astype("string")
        .str.strip()
        .str.lower()
        .replace("", pd.NA)
        .fillna("Not reported")
    )

    # Standardize capitalization
    responses = responses.map(
        lambda x: "Not reported" if x == "Not reported"
        else x.capitalize()
    )

    # Generate frequency table
    counts = responses.value_counts()

    table = pd.DataFrame({
        "Frequency": counts,
        "Percentage (%)": (counts / len(df) * 100).round(2)
    })

    # Display output in the terminal
    print("\n" + "=" * 65)
    print(f"ANALYSIS: {title}")
    print("=" * 65)
    print(table.to_string())
    print(f"\nTotal respondents: {len(df)}")
    print(f"Responses recorded: {(responses != 'Not reported').sum()}")
    print(f"Missing responses: {(responses == 'Not reported').sum()}")
    

    # -------------------------------
    # 1. Bar chart
    # -------------------------------
    plt.figure(figsize=(8, 5))

    bars = plt.bar(
        table.index,
        table["Frequency"]
    )

    plt.title(title)
    plt.xlabel("Response")
    plt.ylabel("Frequency")
    plt.xticks(rotation=0)

    # Add frequency labels above bars
    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height,
            f"{int(height)}",
            ha="center",
            va="bottom"
        )

    plt.tight_layout()

    plt.savefig(f"images/{column}_bar.png", dpi=300, bbox_inches="tight")
    plt.show()
    plt.close()

    # -------------------------------
    # 2. Pie chart
    # -------------------------------

    plt.figure(figsize=(7, 7))

    # Consistent colors for responses
    response_colors = {
        "Yes": "orange",
        "No": "blue"
    }

    pie_colors = [
        response_colors.get(response, "gray")
        for response in table.index
    ]

    plt.pie(
        table["Frequency"],
        labels=None,
        colors=pie_colors,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.legend(
        table.index,
        title="Response",
        loc="center left",
        bbox_to_anchor=(1, 0.5)
    )

    plt.title(title)
    plt.tight_layout()

    plt.savefig(
        f"images/{column}.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close()
    return table


# Variables for Discrimination and Exclusion
discrimination_variables = [
    (
        "how_teachers_treat_students_from_the_musahar_community",
        "Teacher's Treatment Perceived by Students from the Musahar Community"
    ),
    (
        "felt_discriminated_at_school",
        "Students Felt of Discrimination at School"
    ),
    (
        "have_friends_from_other_communities_in_your_school",
        "Friendships with Students from Other Communities"
    ),
    (
        "students_from_other_communities_treat_you_differently",
        "Treated Differently by Students from Other Communities"
    ),
    (
        "excluded_from_group_work_sports_or_events",
        "Excluded from Group Work, Sports, or School Events"
    ),
    (
        "reported_incidents_of_discrimination_to_school_authorities",
        "Reporting about Discrimination to School Authorities"
    ),
    (
        "aware_of_any_specific_programs_at_school_to_address_discrimination",
        "Awareness of School Programs Addressing Discrimination"
    )
]


# -------------------------------
# Run all analyses and display outputs
# -------------------------------
results = {}

for column, title in discrimination_variables:
    results[column] = analyze_categorical_variable(
        df, column, title
    )

print("\n" + "=" * 65)
print("ALL DISCRIMINATION AND EXCLUSION ANALYSES COMPLETED")
print("Frequency tables displayed in the terminal.")
print("Bar charts and pie charts displayed without saving.")
print("=" * 65)
