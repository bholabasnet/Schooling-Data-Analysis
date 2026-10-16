import pandas as pd
import matplotlib.pyplot as plt

# Loading the dataset
file_path = "data/primary_standardization.csv"
df = pd.read_csv(file_path)

# # Defining the frequncy table
# def frequency_table(data, column):
#     responses = data[column].fillna("Not reported")
#     counts = responses.value_counts()

#     return pd.DataFrame({
#         "Frequency": counts,
#         "Percentage (%)": (
#             counts / len(data) * 100
#         ).round(2)
#     })


# # Understanding lessons: Yes/No
# print("\nUnderstanding Lessons")
# print(frequency_table(
#     df, "difficulties_in_understanding_lessons_at_school"
# ))

# # Interactions: Comfortable/Uncomfortable
# print("\nInteractions with Other Communities")
# print(frequency_table(
#     df, "interaction_with_teachers_and_students_from_other_communities"
# ))

# # Reasons for learning difficulties
# print("\nReasons for Learning Difficulties")
# print(frequency_table(
#     df, "primary_reasons_for_difficulties_in_understanding_lessons_at_school"
# ))

# # School facilities: Yes/No
# print("\nAdequate School Facilities")
# print(frequency_table(
#     df, "adequate_facilities_in_your_school"
# ))

# # School Distance from Home


# # Step 1: Extract numeric minutes from values such as "10 minutes"
# distance_minutes = pd.to_numeric(
#     df["distance_from_school"]
#     .astype("string")
#     .str.extract(r"(\d+(?:\.\d+)?)", expand=False),
#     errors="coerce"
# )

# # Step 2: Define duration categories
# bins = [0, 15, 30, 45, 60, 75, 90, float("inf")]

# labels = [
#     "Up to 15 minutes",
#     "16-30 minutes",
#     "31-45 minutes",
#     "46-60 minutes",
#     "61-75 minutes",
#     "76-90 minutes",
#     "Above 90 minutes"
# ]

# # Step 3: Group travel durations
# distance_group = pd.cut(
#     distance_minutes,
#     bins=bins,
#     labels=labels,
#     include_lowest=True
# )

# # Step 4: Create frequency and percentage table
# distance_counts = distance_group.value_counts(sort=False)
# distance_counts = distance_counts.reindex(labels, fill_value=0)

# distance_table = pd.DataFrame({
#     "Frequency": distance_counts,
#     "Percentage (%)": (
#         distance_counts / len(df) * 100
#     ).round(2)
# })

# # Add missing or unrecognized values, if any
# missing_count = distance_minutes.isna().sum()

# if missing_count > 0:
#     distance_table.loc["Not reported"] = [
#         missing_count,
#         round(missing_count / len(df) * 100, 2)
#     ]

# print("Distance from School: Frequency and Percentage")
# print(distance_table.to_string())

# print("\nTotal respondents:", len(df))
# print("Successfully converted:", distance_minutes.notna().sum())


# Seasonal Challenges
import re

seasonal_column = (
    "difficulties_while_attending_school_during_rainy_or_cold_seasons"
)

def categorize_seasonal_challenges(response):
    if pd.isna(response) or str(response).strip() == "":
        return ["Not reported"]

    text = str(response).lower().strip()
    text = re.sub(r"\s+", " ", text)

    # Identify responses reporting no difficulties
    no_difficulty = [
        "nothing", "no difficulties", "no difficulty",
        "there's no difficulties", "no seasonal difficulties",
        "kunai kathanai hudain", "kunai kathanai chhain"
    ]

    if text in no_difficulty or text == "no":
        return ["No seasonal difficulties"]

    categories = []

    # 1. Clothing, uniform, and protection from weather
    clothing_terms = [
        "clothing", "clothes", "clothe", "cloth",
        "uniform", "dress", "sweater", "jacket", "shoes",
        "raincoat", "umbrella", "chhata", "luga",
        "nvayeko", "na vayeko", "nava yeko"
    ]
    if any(term in text for term in clothing_terms):
        categories.append("Clothing, uniform, and seasonal protection")

    # 2. Muddy, slippery, or flooded roads
    road_terms = [
        "muddy road", "muddy roads", "slippery road",
        "slippery roads", "waterlogged", "water logged",
        "whater logged", "flooded road", "flooded roads",
        "floody roads", "flooding", "road fill with water",
        "roads fill with water", "roads cover with water",
        "rainy roads", "unmanaged roads", "sadak",
        "bato ghato", "road and"
    ]
    if any(term in text for term in road_terms):
        categories.append("Muddy, slippery, or flooded roads")

    # 3. Fog and cold weather
    weather_terms = [
        "fog", "fogy", "chilly", "freezing", "too cold",
        "cold weather", "cold seasons", "winter"
    ]
    if any(term in text for term in weather_terms):
        categories.append("Foggy weather and extreme cold")

    # 4. Health problems
    health_terms = [
        "health risk", "health issue", "health issues",
        "cold flu", "colds", "flu", "disease",
        "health problem", "water born", "waterborne",
        "water borne"
    ]
    if any(term in text for term in health_terms):
        categories.append("Health problems during seasonal weather")

    # 5. School environment and facilities
    facility_terms = [
        "class room", "classroom", "playground",
        "water dispenser"
    ]
    if any(term in text for term in facility_terms):
        categories.append("School environment and facilities")

    # 6. Transport and access
    if any(term in text for term in [
        "transportation problem", "transport problem",
        "close problem"
    ]):
        categories.append("Transport and access difficulties")

    # 7. Food or financial hardship
    financial_terms = [
        "lack of income", "khana", "food",
        "can't afford", "cannot afford",
        "paisa chhain", "paisa chaina"
    ]
    if any(term in text for term in financial_terms):
        categories.append("Food or financial hardship")

    # 8. Fatigue
    if "fatigue" in text or "tired" in text:
        categories.append("Fatigue")

    # If no category was matched, flag for review
    if not categories:
        categories.append("Other or unclear responses")

    # Avoid duplicate categories within one response
    return list(dict.fromkeys(categories))


df["seasonal_challenge_categories"] = df[seasonal_column].apply(
    categorize_seasonal_challenges
)


print("Categorization completed.")

# Showing categorized responses
for _, row in df[[seasonal_column, "seasonal_challenge_categories"]].iterrows():
    print("Response:", row[seasonal_column])
    print("Categories:", row["seasonal_challenge_categories"])
    print("-" * 60)




# Creating frequency table
    from collections import Counter

category_counts = Counter()

for categories in df["seasonal_challenge_categories"]:
    for category in categories:
        category_counts[category] += 1

seasonal_table = pd.DataFrame(
    category_counts.items(),
    columns=["Seasonal Challenge", "Frequency"]
)

seasonal_table["Percentage (%)"] = (
    seasonal_table["Frequency"] / len(df) * 100
).round(2)

seasonal_table = seasonal_table.sort_values(
    "Frequency", ascending=False
).reset_index(drop=True)

print(seasonal_table.to_string(index=False))

seasonal_table.to_csv(
    "tables/seasonal_challenges_frequency_table.csv",
    index=False
)