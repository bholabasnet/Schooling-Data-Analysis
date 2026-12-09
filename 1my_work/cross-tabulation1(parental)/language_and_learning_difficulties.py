import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch

# Loading the dataset
file_path = "data/primary_standardization.csv"
df = pd.read_csv(file_path)

# --- Binary recode for difficulty ---
difficulty_map = {'yes': 'Yes', 'no': 'No'}
df['difficulty_bin'] = df['difficulties_in_understanding_lessons_at_school'] \
    .astype(str).str.strip().str.lower().map(difficulty_map)

# --- Drop rows missing either variable ---
d = df.dropna(subset=['mother_tounge', 'difficulty_bin']).copy()

# --- Merge rare languages into "Other" (n < min_n) ---
min_n = 10
lang_counts = d['mother_tounge'].value_counts()
rare = lang_counts[lang_counts < min_n].index
d['mother_tounge_grp'] = d['mother_tounge'].where(
    ~d['mother_tounge'].isin(rare), 'Other'
)

# --- Crosstab: counts + row % ---
ct = pd.crosstab(d['mother_tounge_grp'], d['difficulty_bin'])
ct['row_total'] = ct.sum(axis=1)
row_pct = (ct[['Yes', 'No']].div(ct['row_total'], axis=0) * 100).round(1)

# Order rows by "Yes" % descending
row_pct = row_pct.sort_values('Yes', ascending=False)
ct = ct.loc[row_pct.index]

# --- Grouped bar chart ---
labels_with_n = [f"{idx}  (n={ct.loc[idx,'row_total']})" for idx in row_pct.index]

fig, ax = plt.subplots(figsize=(10, 5))
x = np.arange(len(row_pct))
width = 0.38

# Colors: Blue for Yes, Orange for No
ax.bar(x - width/2, row_pct['Yes'], width, color='#1f77b4',
       label='Yes — has difficulty', edgecolor='white')
ax.bar(x + width/2, row_pct['No'],  width, color='#ff7f0e',
       label='No — no difficulty',  edgecolor='white')

# Labels on bars
for i, v in enumerate(row_pct['Yes']):
    ax.text(i - width/2, v + 1.5, f"{v:.0f}%", ha='center', va='bottom',
            fontsize=9, fontweight='bold')
for i, v in enumerate(row_pct['No']):
    ax.text(i + width/2, v + 1.5, f"{v:.0f}%", ha='center', va='bottom',
            fontsize=9, fontweight='bold')

ax.set_xticks(x)
ax.set_xticklabels(labels_with_n, rotation=15, ha='right')
ax.set_ylabel("% of students within each language group")
ax.set_xlabel("Mother tongue")
ax.set_title("Learning difficulties by reported home language", fontsize=12)
ax.set_ylim(0, 100)

# Legend on the right
ax.legend(title='Learning difficulties', bbox_to_anchor=(1.02, 1),
          loc='upper left', frameon=False)

# Add note about "Other" languages below the legend
other_note = "Note: 'Other' includes \n Madheshi (n=3) and Munda (n=1)"
ax.text(1.02, 0.82, other_note, transform=ax.transAxes, 
        fontsize=9, style='italic', va='top')

plt.tight_layout()
plt.savefig("images/difficulties_by_mother_tongue.png", dpi=150, bbox_inches='tight')
plt.show()