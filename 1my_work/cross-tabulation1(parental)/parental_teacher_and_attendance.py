import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Loading the dataset
file_path = "data/primary_standardization.csv"
df = pd.read_csv(file_path)


# --- Ordinal mapping ---
pt_order  = ['Never', 'Sometimes', 'Frequently']
att_order = ['Rarely', 'Occasionally', 'Regularly']

df['pt_ord']  = pd.Categorical(df['parents_teacher_interaction'],
                               categories=pt_order, ordered=True)
df['att_ord'] = pd.Categorical(df['how_often_attend_school'],
                               categories=att_order, ordered=True)

d = df.dropna(subset=['pt_ord', 'att_ord']).copy()

# --- Crosstab: counts + row % ---
ct = pd.crosstab(d['pt_ord'], d['att_ord'])
ct['row_total'] = ct.sum(axis=1)
row_pct = (ct[att_order].div(ct['row_total'], axis=0) * 100).round(1)

print("Counts (with row totals):\n", ct, "\n")
print("Row % (within each parental-interaction level):\n", row_pct, "\n")
print("Row sum check:", row_pct.sum(axis=1).round(1).to_dict())

# --- Stacked horizontal bar ---
colors = {'Rarely': '#ff7f0e', 'Occasionally': '#1f77b4', 'Regularly': '#2ca02c'}
fig, ax = plt.subplots(figsize=(10, 4.5))
left = np.zeros(len(row_pct))

for level in att_order:
    vals = row_pct[level].values
    ax.barh(row_pct.index.astype(str), vals, left=left,
            color=colors[level], label=level, edgecolor='white')
    for i, v in enumerate(vals):
        if v > 0:
            ax.text(left[i] + v/2, i, f"{v:.0f}%", ha='center', va='center',
                    color='white' if v > 10 else 'black',
                    fontsize=9, fontweight='bold')
    left += vals

# n= on y-labels
new_labels = [f"{idx}  (n={ct.loc[idx,'row_total']})" for idx in row_pct.index]
ax.set_yticks(range(len(row_pct)))
ax.set_yticklabels(new_labels)

ax.set_xlim(0, 100)
ax.set_xlabel("% of students within each parental-interaction group")
ax.set_title("Attendance pattern by parental-teacher interaction", fontsize=12)
ax.legend(title='Attendance', loc='upper center',
          bbox_to_anchor=(0.5, -0.18), ncol=3, frameon=False)
ax.invert_yaxis()   # highest engagement on top
plt.tight_layout()
plt.savefig("images/attendance_by_parental_interaction.png",
            dpi=150, bbox_inches='tight')
plt.show()