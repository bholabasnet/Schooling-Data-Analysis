import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Loading the dataset
file_path = "data/primary_standardization.csv"
df = pd.read_csv(file_path)

# print(df.shape)
# print(df.columns)

# att_order = ['Rarely', 'Occasionally', 'Regularly']
# df['attendance_ord'] = pd.Categorical(df['how_often_attend_school'],
#                                       categories=att_order, ordered=True)

# # Counts
# ct = pd.crosstab(df['educational_expenses'], df['attendance_ord'])
# print("Counts:\n", ct)

# # Row % (within each expense category)
# row_pct = pd.crosstab(df['educational_expenses'], df['attendance_ord'],
#                       normalize='index').round(3) * 100
# print("\nRow %:\n", row_pct.round(1))

# # Column % (within each attendance level)
# col_pct = pd.crosstab(df['educational_expenses'], df['attendance_ord'],
#                       normalize='columns').round(3) * 100
# print("\nColumn %:\n", col_pct.round(1))




###FINAL CODE

# --- Ordinal order for attendance ---
att_order = ['Rarely', 'Occasionally', 'Regularly']
df['attendance_ord'] = pd.Categorical(df['how_often_attend_school'],
                                      categories=att_order, ordered=True)

# --- Crosstab: counts, row %, column % ---
ct      = pd.crosstab(df['educational_expenses'], df['attendance_ord'])
row_pct = pd.crosstab(df['educational_expenses'], df['attendance_ord'],
                      normalize='index').round(1) * 100
col_pct = pd.crosstab(df['educational_expenses'], df['attendance_ord'],
                      normalize='columns').round(1) * 100

print("Counts:\n", ct, "\n")
print("Row %:\n", row_pct, "\n")
print("Column %:\n", col_pct, "\n")

# --- Visualization: 100% stacked horizontal bar, ordered by 'Regularly' share ---
row_pct_plot = pd.crosstab(df['educational_expenses'], df['attendance_ord'],
                           normalize='index') * 100
row_pct_plot = row_pct_plot.loc[row_pct_plot['Regularly'].sort_values().index]
labels = list(row_pct_plot.index)  # no n= in labels

colors = {'Rarely': '#ff7f0e', 'Occasionally': '#1f77b4', 'Regularly': '#2ca02c'}
fig, ax = plt.subplots(figsize=(11, 5))
left = np.zeros(len(row_pct_plot))

for level in att_order:
    vals = row_pct_plot[level].values
    ax.barh(labels, vals, left=left, color=colors[level], label=level, edgecolor='white')
    for i, v in enumerate(vals):
        if v >= 1:
            ax.text(left[i] + v/2, i, f"{v:.0f}%", ha='center', va='center',
                    color='white', fontsize=9, fontweight='bold')
    left += vals

ax.set_xlim(0, 100)
ax.set_xlabel("Students within each expense category")
ax.set_title("Attendance pattern by educational-expense situation"
            , fontsize=12)
ax.legend(title='Attendance', loc='upper center',
          bbox_to_anchor=(0.5, -0.18), ncol=3, frameon=False)
ax.invert_yaxis()
plt.tight_layout()
plt.savefig("images/attendance_by_educational_expenses.png", dpi=150, bbox_inches='tight')
plt.show()