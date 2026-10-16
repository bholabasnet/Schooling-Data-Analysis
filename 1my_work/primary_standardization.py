import pandas as pd

# Loading the dataset
file_path = "data/social_study.csv"
df = pd.read_csv(file_path, encoding='latin-1', low_memory=False)

print(df.shape)

# Renaming the columns name
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ","_")
    .str.replace(r"[^\w]","",regex=True)
)

df.rename(columns={
    
    '1_age' : 'age',
    '2_gender' : 'gender',
    '3_grade' : 'grade',
    '4_how_far_is_your_school_from_your_home' : 'distance_from_school',
    '5_mother_tounge': 'mother_tounge',
    '6_how_often_do_you_attend_school'  : 'how_often_attend_school',
    '7______what_are_the_main_reasons_for_missing_school_choose_all_that_apply' : 'reasons_for_missing_school',
    '8_____what_type_of_work_do_you_or_your_family_members_engage_in' : 'family_work_type',
    '9_do_your_parents_encourage_you_to_attend_school_regularly' : 'parents_encourage_to_attend_school',
    '10_how_does_your_family_manage_educational_expenses' : 'educational_expenses',
    '11_do_you_face_any_difficulties_in_understanding_lessons_at_school' : 'difficulties_in_understanding_lessons_at_school',
    '12__if_yes_what_are_the_primary_reasons' : 'primary_reasons_for_difficulties_in_understanding_lessons_at_school',
    '13__how_do_teachers_treat_students_from_the_musahar_community' : 'how_teachers_treat_students_from_the_musahar_community',
    '14_have_you_ever_felt_discriminated_at_school' : 'felt_discriminated_at_school',
    '15__do_you_have_friends_from_other_communities_in_your_school' : 'have_friends_from_other_communities_in_your_school',
    '16__are_there_adequate_facilities_like_toilets_drinking_water_and_classrooms_in_your_school' : 'adequate_facilities_in_your_school',
    '17__what_difficulties_do_you_face_while_attending_school_during_rainy_or_cold_seasons' : 'difficulties_while_attending_school_during_rainy_or_cold_seasons',
    '18_do_students_from_other_communities_treat_you_differently' : 'students_from_other_communities_treat_you_differently',
    '19__have_you_ever_been_excluded_from_activities_like_group_work_sports_or_events' : 'excluded_from_group_work_sports_or_events',
    '20__how_do_you_feel_about_interacting_with_teachers_and_students_from_other_communities' : 'interaction_with_teachers_and_students_from_other_communities',
    '21__are_you_aware_of_any_specific_programs_at_school_to_address_discrimination' : 'aware_of_any_specific_programs_at_school_to_address_discrimination',
    '22__have_you_ever_reported_incidents_of_discrimination_to_teachers_or_school_authorities' : 'reported_incidents_of_discrimination_to_school_authorities',
    '23_how_important_do_your_parents_think_education_is' : 'importance_of_education',
    '24__how_often_do_your_parents_attend_school_meetings_or_interact_with_teachers' : 'parents_teacher_interaction',
    '25__what_do_your_parents_say_about_your_schooling' : 'parents_about_your_schooling',
    '26__do_your_parents_help_you_with_your_studies' : 'parents_help_you_with_your_studies',
    '27__what_challenges_do_your_parents_face_in_supporting_your_education' : 'parents_face_in_supporting_your_education',
}, inplace=True)

# Splitting the column 'distance_from_school'

df["distance_type"] = df["distance_from_school"].str.extract(r"(km|minute)", expand=False)
df = pd.get_dummies(df, columns=["distance_type"])


print(df.distance_type_km.value_counts())
print(df.distance_type_minute.value_counts())

# Checking if empty values exist
print(df[["distance_type_km", "distance_type_minute"]].isnull().sum())


# Cleaning the data of 'mother_tongue' column if necessary

df["mother_tounge"] = df["mother_tounge"].str.replace("Madhesi","Madheshi")
df["mother_tounge"] = df["mother_tounge"].str.replace("Madheshi ","Madheshi")

# Checking the 'mother_tongue' column for empty values if necessary
print(df.mother_tounge.isnull().sum())
print(df.mother_tounge.unique())
print(df.mother_tounge.value_counts())


# Cleaning the 'how_often_attend_school' column if necessary

print(df.how_often_attend_school.unique())
print(df.how_often_attend_school.isnull().sum())
print(df.how_often_attend_school.value_counts())



# Cleaning the column "reasons_for_missing_school" if necessary
df["reasons_for_missing_school"] = df["reasons_for_missing_school"].str.replace(
    "Lack of resources (books, uniform, etc.)",
    "Lack of resources",
    regex=False
)
dummies = df["reasons_for_missing_school"].str.get_dummies(sep=", ")
reason_counts = dummies.sum().sort_values(ascending=False)

print(reason_counts)
print(df.reasons_for_missing_school.unique())
print(df.reasons_for_missing_school.isnull().sum())
print(df.reasons_for_missing_school.value_counts())

# Cleaning the column 'family_work_type' if necessary
print(df.family_work_type.unique())
print(df.family_work_type.isnull().sum())
print(df.family_work_type.value_counts())

# Clenaning the column 'parents_encourage_to_attend_school' if necessary
print(df.parents_encourage_to_attend_school.unique())
print(df.parents_encourage_to_attend_school.isnull().sum())
print(df.parents_encourage_to_attend_school.value_counts())

# Cleaning the column 'educational_expenses' if necessary
print(df.educational_expenses.unique())
print(df.educational_expenses.isnull().sum())
print(df.educational_expenses.value_counts())

# Cleaning the column 'difficulties_in_understanding_lessons_at_school' if necessary
print(df.difficulties_in_understanding_lessons_at_school.unique())
print(df.difficulties_in_understanding_lessons_at_school.isnull().sum())
print(df.difficulties_in_understanding_lessons_at_school.value_counts())

# Cleaning the column 'primary_reasons_for_difficulties_in_understanding_lessons_at_school' if necessary
print(df.primary_reasons_for_difficulties_in_understanding_lessons_at_school.unique())
print(df.primary_reasons_for_difficulties_in_understanding_lessons_at_school.isnull().sum())
print(df.primary_reasons_for_difficulties_in_understanding_lessons_at_school.value_counts())

# Cleanig the column 'how_teachers_treat_students_from_the_musahar_community' if necessary
print(df.how_teachers_treat_students_from_the_musahar_community.unique())
print(df.how_teachers_treat_students_from_the_musahar_community.isnull().sum())
print(df.how_teachers_treat_students_from_the_musahar_community.value_counts())

# Cleanig the column 'felt_discriminated_at_school' if necessary
print(df.felt_discriminated_at_school.unique())
print(df.felt_discriminated_at_school.isnull().sum())
print(df.felt_discriminated_at_school.value_counts())

# Cleaning the column 'have_friends_from_other_communities_in_your_school' if necessary
print(df.have_friends_from_other_communities_in_your_school.unique())
print(df.have_friends_from_other_communities_in_your_school.isnull().sum())
print(df.have_friends_from_other_communities_in_your_school.value_counts())

# Cleaning the column 'adequate_facilities_in_your_school' if necessary
print(df.adequate_facilities_in_your_school.unique())
print(df.adequate_facilities_in_your_school.isnull().sum())
print(df.adequate_facilities_in_your_school.value_counts())

# Cleaning the column 'difficulties_while_attending_school_during_rainy_or_cold_seasons' if necessary
print(df.difficulties_while_attending_school_during_rainy_or_cold_seasons.unique())
print(df.difficulties_while_attending_school_during_rainy_or_cold_seasons.isnull().sum())
print(df.difficulties_while_attending_school_during_rainy_or_cold_seasons.value_counts())

# Cleaning the column 'students_from_other_communities_treat_you_differently' if necessary
print(df.students_from_other_communities_treat_you_differently.unique())
print(df.students_from_other_communities_treat_you_differently.isnull().sum())
print(df.students_from_other_communities_treat_you_differently.value_counts())

# Cleaning the column 'excluded_from_group_work_sports_or_events' if necessary
print(df.excluded_from_group_work_sports_or_events.unique())
print(df.excluded_from_group_work_sports_or_events.isnull().sum())
print(df.excluded_from_group_work_sports_or_events.value_counts())

# Cleaning the column 'interaction_with_teachers_and_students_from_other_communities' if necessary
print(df.interaction_with_teachers_and_students_from_other_communities.unique())
print(df.interaction_with_teachers_and_students_from_other_communities.isnull().sum())
print(df.interaction_with_teachers_and_students_from_other_communities.value_counts())

# Cleaning the column 'aware_of_any_specific_programs_at_school_to_address_discrimination' if necessary
print(df.aware_of_any_specific_programs_at_school_to_address_discrimination.unique())
print(df.aware_of_any_specific_programs_at_school_to_address_discrimination.isnull().sum()) 
print(df.aware_of_any_specific_programs_at_school_to_address_discrimination.value_counts())

# Cleaning the column 'reported_incidents_of_discrimination_to_school_authorities' if necessary
print(df.reported_incidents_of_discrimination_to_school_authorities.unique())
print(df.reported_incidents_of_discrimination_to_school_authorities.isnull().sum())
print(df.reported_incidents_of_discrimination_to_school_authorities.value_counts())   

# Cleaning the column 'importance_of_education' if necessary
print(df.importance_of_education.unique())
print(df.importance_of_education.isnull().sum())
print(df.importance_of_education.value_counts())

# Cleaning the column 'parents_teacher_interaction' if necessary
print(df.parents_teacher_interaction.unique())
print(df.parents_teacher_interaction.isnull().sum())
print(df.parents_teacher_interaction.value_counts())

# Cleaning the column 'parents_about_your_schooling' if necessary
print(df.parents_about_your_schooling.unique())
print(df.parents_about_your_schooling.isnull().sum())
print(df.parents_about_your_schooling.value_counts())

# Cleaning the column 'parents_help_you_with_your_studies' if necessary
print(df.parents_help_you_with_your_studies.unique())
print(df.parents_help_you_with_your_studies.isnull().sum())
print(df.parents_help_you_with_your_studies.value_counts())

# Cleaning the column 'parents_face_in_supporting_your_education' if necessary
print(df.parents_face_in_supporting_your_education.unique())
print(df.parents_face_in_supporting_your_education.isnull().sum())
print(df.parents_face_in_supporting_your_education.value_counts())

save_path = "data/primary_standardization.csv"
df.to_csv(save_path, index=False)
