import pandas as pd
import matplotlib.pyplot as plt

# Loading the dataset
file_path = "data/primary_standardization.csv"
df = pd.read_csv(file_path)

# print(df.shape)
# print(df.columns)

# # Analysis 1: Number of Students in the growing age  
# df["age"].value_counts().sort_index().plot(kind="bar")
# plt.title("Number of Students in the growing age")
# plt.xlabel("Age")
# plt.ylabel("Number of Students")
# plt.savefig("images/number_of_students_in_the_growing_age.png")
# plt.show()

# # Analysis 2: Number of student in different genders
# plt.pie(df["gender"].value_counts(), labels=df["gender"].unique(), autopct="%1.1f%%")
# plt.title("Number of student in different genders")
# plt.savefig("images/number_of_student_in_different_genders.png")
# plt.show()


# # Analysis 3: Number of student speaking different languages
# df['mother_tounge'].value_counts()
# df["mother_tounge"] = df["mother_tounge"].str.replace("Magahi ","Magahi")

# print(df['mother_tounge'].value_counts().head(10))

# df["mother_tounge"].value_counts().sort_index().plot(kind="bar")
# plt.title("Number of student speaking different languages")
# plt.xlabel("Languages")
# plt.ylabel("Number of Students")
# plt.savefig("images/number_of_student_speaking_different_languages.png")
# plt.show()

# # Analysis 4: Primary reasons for missing school
# dummies = df["reasons_for_missing_school"].str.get_dummies(sep=", ")
# reason_counts = dummies.sum().sort_values(ascending=False)

# reason_counts.plot(kind="bar")
# plt.figsize=(10,6)
# plt.title("Primary reasons for missing school")
# plt.xlabel("Reasons")
# plt.ylabel("Number of Students")
# plt.savefig("images/primary_reasons_for_missing_school.png")
# plt.show()

# # Analysis 5: Family Work Type in supporting education
# df['family_work_type'].value_counts().head(10).plot(kind='bar')    
# plt.title("Family Work Type in supporting education")
# plt.xlabel("Work Type")
# plt.ylabel("Number of Students")
# plt.savefig("images/family_work_type_in_supporting_education.png")
# plt.show()


# # Cleaning the data of 'distance_from_school' column if necessary
# df["distance_from_school"] = df["distance_from_school"].str.replace("20, minutes ","20 minutes")
# df["distance_from_school"] = df["distance_from_school"].str.replace("29 minutes ","29 minutes")
# df["distance_from_school"] = df["distance_from_school"].str.replace("5 minutes ","5 minutes")
# df["distance_from_school"] = df["distance_from_school"].str.replace("3 Minutes ","3 minutes")
# df["distance_from_school"] = df["distance_from_school"].str.replace("3 minutes ","3 minutes")
# print(df.distance_from_school.unique())

# # Analysis 6: School Attendance due to long distance from home
# attendance_by_type = df.groupby(["distance_from_school","how_often_attend_school"]).size().unstack()

# attendance_by_type.plot(kind="bar", stacked=True)
# plt.title("School Attendance due to long distance from home")
# plt.xlabel("Distance")
# plt.ylabel("Number of Students")
# plt.savefig("images/school_attendance_due_to_long_distance_from_home.png")
# plt.show()
#print(attendance_by_type)

# # Analysis 7: Student having different mother tongues finds difficulty in learning 
# difficulties = df.groupby(["mother_tounge","difficulties_in_understanding_lessons_at_school"]).size().unstack(fill_value=0)

# difficulties.plot(kind="bar")
# plt.title("Students with Different Mother Tongues & Learning Difficulty")
# plt.xlabel("Mother Tongue")
# plt.ylabel("Number of Students")
# plt.xticks(rotation=45)
# plt.legend(title="Difficulty (Yes/No)")
# plt.tight_layout()

# plt.savefig("images/student_having_different_mother_tongues_finds_difficulty_in_learning.png")
# plt.show()
# print(difficulties)

# # Analysis 8: Student from other communities treat differently
# treat_differently = df.groupby(["mother_tounge","students_from_other_communities_treat_you_differently"]).size().unstack(fill_value=0)

# treat_differently.plot(kind="bar")
# plt.title("Student from other communities treat differently")
# plt.xlabel("Mother Tongue")
# plt.ylabel("Number of Students")
# plt.xticks(rotation=45)
# plt.legend(title="Treat differently (Yes/No)")
# plt.tight_layout()

# plt.savefig("images/student_from_other_communities_treat_differently.png")
# plt.show()
# print(treat_differently)


# # Analysis 9: Excluded from group work and activities
# group_work = df.groupby(["mother_tounge","excluded_from_group_work_sports_or_events"]).size().unstack(fill_value=0)

# group_work.plot(kind="bar")
# plt.title("Excluded from group work and activities")
# plt.xlabel("Mother Tongue")
# plt.ylabel("Number of Students")
# plt.xticks(rotation=45)
# plt.legend(title="Excluded (Yes/No)")
# plt.tight_layout()


# plt.savefig("images/excluded_from_group_work_and_activities.png")
# plt.show()
# print(group_work)

# # Saving the dataset
# df["mother_tounge"] = df["mother_tounge"].str.replace("Bhojpuri ","Bhojpuri")
# df["family_work_type"] = df["family_work_type"].str.replace("Labour ","Labour")
# df["family_work_type"] = df["family_work_type"].str.replace("labour","Labour")
# df["family_work_type"] = df["family_work_type"].str.replace("Labour ","Labour")
# print(df.family_work_type.unique())
# print(df.family_work_type.value_counts().head(10))

# save_path = "data/primary_standardization.csv"
# df.to_csv(save_path, index=False)