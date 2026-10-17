import pandas as pd
import matplotlib.pyplot as plt

# Loading the dataset
file_path = "data/primary_standardization.csv"
df = pd.read_csv(file_path)

print(df.shape)
print(df.columns)


# --------------------------------------------------
# 1. Function to generate frequency tables
# --------------------------------------------------

def frequency_table(df, column):
    responses = (
        df[column]
        .astype("string")
        .str.strip()
        .replace("", pd.NA)
        .fillna("Not reported")
    )

    counts = responses.value_counts()

    table = pd.DataFrame({
        "Frequency": counts,
        "Percentage (%)": (counts / len(df) * 100).round(2)
    })

    return table


# --------------------------------------------------
# 2. Variables for Parental Engagement
# --------------------------------------------------

parental_variables = [
    (
        "importance_of_education",
        "Perceived Education as an Important Aspect in Life"
    ),
    (
        "parents_teacher_interaction",
        "Parent-Teacher Interaction and School Meetings"
    ),
    (
        "parents_help_you_with_your_studies",
        "Parental Support with Studies"
    ),
    (
        "parents_encourage_to_attend_school",
        "Parental Encouragement to Attend School"
    ),
    
]


# --------------------------------------------------
# 3. Display frequency tables in the terminal
# --------------------------------------------------

parental_results = {}

for column, title in parental_variables:
    print("\n" + "=" * 65)
    print(title)
    print("=" * 65)

    table = frequency_table(df, column)
    parental_results[column] = table

    print(table.to_string())

    print(f"\nTotal respondents: {len(df)}")
    print(
        "Missing responses:",
        df[column].isna().sum()
    )

print("\nAll parental engagement frequency tables completed.")

# Classifying the parents thought about the schooling


import re

column = "parents_about_your_schooling"


def classify_parental_views(response):
    if pd.isna(response) or str(response).strip() == "":
        return ["Not reported"]

    text = str(response).lower().strip()
    text = re.sub(r"\s+", " ", text)

    # Responses with no substantive view
    no_view = [
        "nothing", "no idea", "???? ?? ??????",
        "???? ?????? ??"
    ]

    if text in no_view:
        return ["No specific view / unclear response"]

    categories = []

    # 1. Gender-related barriers
    gender_terms = [
        "not important for girls",
        "education is not for girls",
        "education is not important for girl",
        "not important to girl",
        "not for you", "girl education is not"
    ]

    if any(term in text for term in gender_terms):
        categories.append("Gender-related barriers and negative attitudes")

    # 2. Financial barriers
    financial_terms = [
        "lack of income", "can't afford", "cannot afford",
        "can't afford income", "lack of resources",
        "can't afford the income", "financial problem",
        "financial difficulties"
    ]

    if any(term in text for term in financial_terms):
        categories.append("Financial and resource-related barriers")

    # 3. Lack of parental interest or support
    low_interest_terms = [
        "don't care", "doesn't care", "doesnt care",
        "not interested", "don't give interest",
        "don't so interested", "doesn't take care",
        "doesn't care much", "don't care at all"
    ]

    if any(term in text for term in low_interest_terms):
        categories.append("Lack of parental interest or support")

    # 4. Importance of education and future benefits
    importance_terms = [
        "education is important", "education is very important",
        "educational is important", "schooling is important",
        "education can change", "education is the key",
        "better future", "good future", "good job",
        "better life", "make your life better",
        "improve your life", "good life",
        "important for us", "important for a person",
        "better knowledge", "better position"
    ]

    if any(term in text for term in importance_terms):
        categories.append("Education is important and future benefits")

    # 5. Encouragement and motivation to study
    study_terms = [
        "study well", "study hard", "study harde",
        "study and", "focus on study", "focus on my education",
        "focus on studies", "encourage me to study",
        "encourage to study", "encouraged me to study",
        "encourage me to study", "keep studying",
        "keep working hard", "work hard in school",
        "do better", "better in school", "good student",
        "study nicely", "study regularly", "positive reinforcement",
        "motivate", "motivates me", "motivation",
        "take it more seriously", "keep going"
    ]

    if any(term in text for term in study_terms):
        categories.append("Encouragement and motivation to study")

    # 6. Regular school attendance
    attendance_terms = [
        "go to school regularly", "go to school regular",
        "go to school daily", "go to school",
        "attend school regularly", "attend your school daily",
        "keep going regularly", "keep going regular",
        "regularly school", "regular school",
        "miss classes", "sabai din school janu",
        "sadhai school janu", "school janu",
        "go to regular school"
    ]

    if any(term in text for term in attendance_terms):
        categories.append("Encouragement for regular school attendance")

    # 7. Satisfaction, happiness, and pride
    satisfaction_terms = [
        "happy", "proud", "satisfied", "satisfaction",
        "satisfactory", "well satisfied",
        "satisfied with my progress", "feel proud",
        "they are positive", "they're satisfied"
    ]

    if any(term in text for term in satisfaction_terms):
        categories.append("Parental satisfaction, happiness, and pride")

    # 8. Discipline and schoolwork
    discipline_terms = [
        "listen to your teacher", "listen to teacher",
        "homework", "discipline", "avoid fighting",
        "instead of fighting", "be active",
        "behaviour", "behavior", "hard work in school"
    ]

    if any(term in text for term in discipline_terms):
        categories.append("Guidance on discipline and schoolwork")

    # 9. Positive views about school and teachers
    school_terms = [
        "school teachers guide", "teachers guide",
        "school has helped", "confident",
        "good friends in school", "school is good",
        "school ramro xa", "school focus more on practical",
        "school environment", "improving in discipline"
    ]

    if any(term in text for term in school_terms):
        categories.append("Positive views about school and teachers")

    # Remove duplicate categories
    categories = list(dict.fromkeys(categories))

    # Responses not captured by any rule need review
    if not categories:
        categories.append("Mixed or other views")

    return categories


# Create a new column with assigned categories
df["parental_view_categories"] = df[column].apply(
    classify_parental_views
)

# Review each original response and its assigned categories
for _, row in df[[column, "parental_view_categories"]].iterrows():
    print("Response:", row[column])
    print("Categories:", ", ".join(row["parental_view_categories"]))
    print("-" * 60)



from collections import Counter

category_counts = Counter()

for categories in df["parental_view_categories"]:
    for category in set(categories):
        category_counts[category] += 1

parental_views_table = pd.DataFrame(
    category_counts.items(),
    columns=["Parental View Category", "Frequency"]
)

parental_views_table["Percentage (%)"] = (
    parental_views_table["Frequency"] / len(df) * 100
).round(2)

parental_views_table = parental_views_table.sort_values(
    "Frequency",
    ascending=False
).reset_index(drop=True)

print("\n" + "=" * 65)
print("CLASSIFIED PARENTAL VIEWS ABOUT SCHOOLING")
print("=" * 65)
parental_views_table.to_csv("tables/parental_views.csv", index=False)
print(parental_views_table.to_string(index=False))
