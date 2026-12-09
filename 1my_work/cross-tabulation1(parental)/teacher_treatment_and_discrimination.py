import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Loading the dataset
file_path = "data/primary_standardization.csv"
df = pd.read_csv(file_path)

# --- Clean recodes (normalize case/whitespace) ---
df['teacher_treat'] = df['how_teachers_treat_students_from_the_musahar_community'] \
    .astype(str).str.strip()
df['discrim'] = df['felt_discriminated_at_school'] \
    .astype(str).str.strip()

# --- Drop missing ---
d = df.dropna(subset=['teacher_treat', 'discrim']).copy()

# --- Crosstab: counts + row % ---
ct = pd.crosstab(d['teacher_treat'], d['discrim'])
ct['row_total'] = ct.sum(axis=1)

row_pct = (ct[['Yes', 'No']].div(ct['row_total'], axis=0) * 100).round(1)
print("Counts (with row totals):\n", ct, "\n")
print("Row % (within each teacher-treatment group):\n", row_pct, "\n")
print("Row sum check:", row_pct.sum(axis=1).round(1).to_dict())

# --- Grouped bar chart ---
labels = [f"{idx}  (n={ct.loc[idx,'row_total']})" for idx in row_pct.index]

fig, ax = plt.subplots(figsize=(8, 5))
x = np.arange(len(row_pct))
width = 0.38

ax.bar(x - width/2, row_pct['Yes'], width, color='#1f77b4',
       label='Yes — felt discriminated', edgecolor='white')
ax.bar(x + width/2, row_pct['No'],  width, color='#ff7f0e',
       label='No — not discriminated',  edgecolor='white')

for i, v in enumerate(row_pct['Yes']):
    ax.text(i - width/2, v + 1.5, f"{v:.1f}%", ha='center', va='bottom',
            fontsize=9, fontweight='bold')
for i, v in enumerate(row_pct['No']):
    ax.text(i + width/2, v + 1.5, f"{v:.1f}%", ha='center', va='bottom',
            fontsize=9, fontweight='bold')

ax.set_xticks(x)
ax.set_xticklabels(labels)
ax.set_ylabel("% of students within each teacher-treatment group")
ax.set_xlabel("How teachers treat Musahar students")
ax.set_title("Perceived discrimination by teacher treatment", fontsize=12)
ax.set_ylim(0, 100)

ax.legend(title='Felt discriminated', bbox_to_anchor=(1.02, 1),
          loc='upper left', frameon=False)

plt.tight_layout()
plt.savefig("images/discrimination_by_teacher_treatment.png",
            dpi=150, bbox_inches='tight')
plt.show()