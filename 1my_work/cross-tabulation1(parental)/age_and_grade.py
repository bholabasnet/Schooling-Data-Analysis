import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- 1. Load and Prepare Data ---
file_path = "data/primary_standardization.csv"
df = pd.read_csv(file_path)

# Ensure numeric
df['age'] = pd.to_numeric(df['age'], errors='coerce')
df['grade'] = pd.to_numeric(df['grade'], errors='coerce')
df = df.dropna(subset=['age', 'grade'])


# ==========================================
# CHART 1: Delayed Progression (Box Plot)
# ==========================================
plt.figure(figsize=(12, 6))

# Boxplot
ax = sns.boxplot(data=df, x='grade', y='age', color='#1f77b4', width=0.6, 
                 fliersize=4, flierprops={"marker": "o", "markerfacecolor": "#d62728", "markeredgecolor": "#d62728"})

# Standard Age Line
grades = sorted(df['grade'].dropna().unique())
standard_ages = [g + 5 for g in grades]  # Grade 1 = age 6, Grade 2 = age 7, etc.
plt.plot(range(len(grades)), standard_ages, color='red', marker='o', 
         linestyle='--', linewidth=2, label='Standard Age (Grade + 5)')

# Formatting
plt.title("Delayed Progression: Age Distribution Across Grades", fontsize=14, fontweight='bold', pad=15)
plt.xlabel("Grade Level", fontsize=12)
plt.ylabel("Age (Years)", fontsize=12)
plt.xticks(range(len(grades)), [f"Grade {int(g)}" for g in grades], rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.legend(loc='upper left')

plt.tight_layout()
plt.savefig("images/delayed_progression_boxplot.png", dpi=150, bbox_inches='tight')
plt.show()
plt.close()  # Close the first figure before starting the next


# ==========================================
# CHART 2: Non-Enrollment (Funnel Bar Chart)
# ==========================================
plt.figure(figsize=(12, 6))

# Count students per grade
grade_counts = df['grade'].value_counts().sort_index()

# Bar chart
plt.bar(grade_counts.index, grade_counts.values, color='#2ca02c', edgecolor='white', width=0.7)

# Add text labels on top of bars
for grade, count in zip(grade_counts.index, grade_counts.values):
    plt.text(grade, count + 1, str(count), ha='center', va='bottom', fontsize=10, fontweight='bold')

# Formatting
plt.title("Non-Enrollment: Student Count by Grade Level", fontsize=14, fontweight='bold', pad=15)
plt.xlabel("Grade Level", fontsize=12)
plt.ylabel("Number of Students", fontsize=12)
plt.xticks(grade_counts.index) 
plt.grid(axis='y', linestyle='--', alpha=0.7)

plt.tight_layout()
plt.savefig("images/non_enrollment_barchart.png", dpi=150, bbox_inches='tight')
plt.show()
plt.close()