import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Loading the dataset
file_path = "data/primary_standardization.csv"
df = pd.read_csv(file_path)


# --- Clean recodes ---
df['excluded'] = df['excluded_from_group_work_sports_or_events'] \
    .astype(str).str.strip()
df['comfort'] = df['interaction_with_teachers_and_students_from_other_communities'] \
    .astype(str).str.strip()

# --- Drop missing ---
d = df.dropna(subset=['excluded', 'comfort']).copy()

# --- Crosstab: counts + row % ---
ct = pd.crosstab(d['excluded'], d['comfort'])
ct['row_total'] = ct.sum(axis=1)

# Order columns: Uncomfortable first (the "negative" outcome), Comfortable second
cols = ['Uncomfortable', 'Comfortable']
row_pct = (ct[cols].div(ct['row_total'], axis=0) * 100).round(1)

print("Counts (with row totals):\n", ct, "\n")
print("Row % (within each exclusion group):\n", row_pct, "\n")
print("Row sum check:", row_pct.sum(axis=1).round(1).to_dict())

# --- Grouped bar chart ---
labels = [f"{idx}  (n={ct.loc[idx,'row_total']})" for idx in row_pct.index]

fig, ax = plt.subplots(figsize=(8, 5))
x = np.arange(len(row_pct))
width = 0.38

ax.bar(x - width/2, row_pct['Uncomfortable'], width, color='#1f77b4',
       label='Uncomfortable', edgecolor='white')
ax.bar(x + width/2, row_pct['Comfortable'],  width, color='#ff7f0e',
       label='Comfortable',  edgecolor='white')

for i, v in enumerate(row_pct['Uncomfortable']):
    ax.text(i - width/2, v + 1.5, f"{v:.1f}%", ha='center', va='bottom',
            fontsize=9, fontweight='bold')
for i, v in enumerate(row_pct['Comfortable']):
    ax.text(i + width/2, v + 1.5, f"{v:.1f}%", ha='center', va='bottom',
            fontsize=9, fontweight='bold')

ax.set_xticks(x)
ax.set_xticklabels(labels)
ax.set_ylabel("% of students within each exclusion group")
ax.set_xlabel("Reported exclusion from group work / sports / events")
ax.set_title("Comfort in school interactions by reported exclusion", fontsize=12)
ax.set_ylim(0, 100)

ax.legend(title='Comfort in interactions', bbox_to_anchor=(1.02, 1),
          loc='upper left', frameon=False)

plt.tight_layout()
plt.savefig("images/comfort_by_exclusion.png", dpi=150, bbox_inches='tight')
plt.show()