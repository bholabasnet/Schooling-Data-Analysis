
import pandas as pd
import matplotlib.pyplot as plt

# Loading the dataset
file_path = "data/primary_standardization.csv"
df = pd.read_csv(file_path)

# # =====================================================
# # 1. CATEGORIZE FAMILY OCCUPATION RESPONSES
# # =====================================================

# def categorize_occupation(value):

#     if pd.isna(value) or str(value).strip() == "":
#         return "Not reported"

#     s = str(value).strip().lower()

#     # Responses describing multiple occupations
#     multiple_occupation_phrases = [
#         "father works in a factory",
#         "welding, housewife",
#         "house building , labour",
#         "construction and labour",
#         "constructional and factory work",
#         "factory/ engage in farming",
#         "driving and construction",
#     ]

#     if any(phrase in s for phrase in multiple_occupation_phrases):
#         return "Multiple occupations reported"

#     # Agriculture and farming
#     if any(term in s for term in [
#         "farmer", "farming", "fields", "field", "filed"
#     ]):
#         return "Agriculture/Farming"

#     # Cleaning work
#     if any(term in s for term in [
#         "cleaner", "clener", "clean"
#     ]):
#         return "Cleaning work"

#     # Driving and transportation
#     if any(term in s for term in [
#         "driver", "driving", "rickshaw"
#     ]):
#         return "Driving/Transportation"

#     # Construction work
#     if any(term in s for term in [
#         "construction", "house building"
#     ]):
#         return "Construction work"

#     # Factory and industrial work
#     if any(term in s for term in [
#         "factory", "factor work", "factor worker",
#         "industrial work"
#     ]):
#         return "Factory/Industrial work"

#     # General labour
#     if any(term in s for term in [
#         "labour", "labor"
#     ]):
#         return "General labour"

#     # Healthcare and hospital work
#     if "nursing" in s:
#         return "Nursing/Healthcare"

#     if "hospital worker" in s or "worker at hospital" in s:
#         return "Hospital-related work"

#     # Other identifiable occupations
#     if "security guard" in s:
#         return "Security work"

#     if any(term in s for term in [
#         "sales man", "shopkeeper", "tea stall", "street food"
#     ]):
#         return "Sales/Small business"

#     if "painting" in s or "welding" in s:
#         return "Skilled/manual trade"

#     if "servant" in s or "housewife" in s:
#         return "Domestic/Household work"

#     if "no parents" in s:
#         return "No parents reported"

#     # Generic worker responses
#     if "worker" in s or "woker" in s:
#         return "Worker (occupation unspecified)"

#     # Responses not covered by the rules
#     return "Other occupation"


# # Apply categorization
# df["family_occupation_category"] = (
#     df["family_work_type"].apply(categorize_occupation)
# )


# # =====================================================
# # 2. CREATE FREQUENCY AND PERCENTAGE TABLE
# # =====================================================

# occupation_counts = (
#     df["family_occupation_category"]
#     .value_counts()
# )

# occupation_table = pd.DataFrame({
#     "Frequency": occupation_counts,
#     "Percentage (%)": (
#         occupation_counts / len(df) * 100
#     ).round(2)
# })

# print("\nTABLE: DISTRIBUTION OF RESPONDENTS BY FAMILY OCCUPATION")
# print(occupation_table.to_string())

# print("\nTotal respondents:", len(df))
# print("Total categorized responses:", occupation_counts.sum())


# # =====================================================
# # 3. CREATE BAR CHART
# # =====================================================

# plot_counts = occupation_counts.sort_values()

# plt.figure(figsize=(10, 7))

# plot_counts.plot(kind="barh")

# plt.title(
#     "Distribution of Respondents by Family Occupation"
# )
# plt.xlabel("Number of Respondents")
# plt.ylabel("Family Occupation")

# plt.tight_layout()

# # Save high-resolution chart
# plt.savefig(
#     "images/family_occupation_chart.png",
#     dpi=300,
#     bbox_inches="tight"
# )

# plt.show()


# # =====================================================
# # 4. EXPORT TABLE TO CSV
# # =====================================================

# occupation_table.to_csv(
#     "tables/family_occupation_table.csv",
#     index=True,
#     index_label="Family Occupation"
# )


# # =====================================================
# # 5. REVIEW ORIGINAL RESPONSES AND CATEGORIES
# # =====================================================

# occupation_review = (
#     df[["family_work_type", "family_occupation_category"]]
#     .drop_duplicates()
#     .sort_values(
#         by=["family_occupation_category", "family_work_type"],
#         na_position="last"
#     )
# )

# print("\nREVIEW: ORIGINAL RESPONSES AND CATEGORIZED OCCUPATIONS")
# print(occupation_review.to_string(index=False))


# # Educational Expenses


# expenses_counts = df["educational_expenses"].fillna(
#     "Not reported"
# ).value_counts()

# expenses_table = pd.DataFrame({
#     "Frequency": expenses_counts,
#     "Percentage (%)": (
#         expenses_counts / len(df) * 100
#     ).round(2)
# })

# print("Educational Expenses")
# expenses_table.to_csv("tables/educational_expenses.csv")
# print(expenses_table)

# expenses_counts.sort_values().plot(
#     kind="barh",
#     figsize=(8, 5)
# )

# plt.title("Distribution of Educational Expenses")
# plt.xlabel("Number of Respondents")
# plt.ylabel("Educational Expenses")
# plt.tight_layout()

# plt.savefig(
#     "images/educational_expenses.png",
#     dpi=300,
#     bbox_inches="tight"
# )
# plt.show()


#Parental Encouragement



# Count responses, excluding missing values
encouragement_counts = (
    df["parents_encourage_to_attend_school"]
    .dropna()
    .astype(str)
    .str.strip()
    .str.capitalize()
    .value_counts()
)

# Create pie chart
plt.figure(figsize=(7, 7))

plt.pie(
    encouragement_counts,
    autopct="%1.1f%%",
    startangle=90
)

# Add legend
plt.legend(
    encouragement_counts.index,
    title="Parental Encouragement",
    loc="best",
    bbox_to_anchor=(1, 0.5)
)

plt.title("Parental Encouragement to Attend School")
plt.tight_layout()

# Save high-resolution chart
plt.savefig(
    "images/parental_encouragement_pie.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

