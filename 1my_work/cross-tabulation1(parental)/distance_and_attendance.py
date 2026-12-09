import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Loading the dataset
file_path = "data/primary_standardization.csv"
df = pd.read_csv(file_path)

# --- Ordinal order for attendance ---
att_order = ['Rarely', 'Occasionally', 'Regularly']
df['attendance_ord'] = pd.Categorical(df['how_often_attend_school'],
                                      categories=att_order, ordered=True)

# --- FIX: extract numeric minutes from string column ---
df['distance_num'] = pd.to_numeric(
    df['distance_from_school'].astype(str).str.extract(r'(\d+\.?\d*)')[0],
    errors='coerce'
)
print("Failed distance conversions:", df['distance_num'].isna().sum())
print(df['distance_num'].describe())

# --- AUDIT: rows that would be dropped by the crosstab ---
n_bad_dist = df['distance_num'].isna().sum()
n_bad_att  = df['attendance_ord'].isna().sum()
print(f"Bad distance: {n_bad_dist} | Bad attendance: {n_bad_att}")
if n_bad_dist or n_bad_att:
    print("Sample of rows to be dropped:")
    print(df.loc[df['distance_num'].isna() | df['attendance_ord'].isna(),
                 ['distance_from_school', 'how_often_attend_school']].head(15))

# Explicitly drop rows with either missing value
d = df.dropna(subset=['distance_num', 'attendance_ord']).copy()

# --- Option B: Collapse the sparse tail ---
bins   = [0, 15, 30, 45, np.inf]
labels = ['Up to 15', '16-30', '31-45', 'Above 45']
d['distance_bin_c'] = pd.cut(d['distance_num'],
                             bins=bins, labels=labels, include_lowest=True)

# --- Crosstabs with explicit denominators ---
ct_c = pd.crosstab(d['distance_bin_c'], d['attendance_ord'])
ct_c['row_total'] = ct_c.sum(axis=1)

# Row % computed manually so each row sums to exactly 100
row_pct_c = (ct_c[att_order].div(ct_c['row_total'], axis=0) * 100).round(1)

print("\nCounts (with row totals):\n", ct_c, "\n")
print("Row % (within each distance group):\n", row_pct_c, "\n")
print("Row sum check:", row_pct_c.sum(axis=1).round(1).to_dict())

# --- Visualization 1: Stacked bar ---
colors = {'Rarely': '#ff7f0e', 'Occasionally': '#1f77b4', 'Regularly': '#2ca02c'}
fig, ax = plt.subplots(figsize=(10, 4.5))
left = np.zeros(len(row_pct_c))

for level in att_order:
    vals = row_pct_c[level].values
    ax.barh(row_pct_c.index, vals, left=left, color=colors[level],
            label=level, edgecolor='white')
    for i, v in enumerate(vals):
        if v > 0:
            text_color = 'white' if v > 10 else 'black'
            ax.text(left[i] + v/2, i, f"{v:.0f}%", ha='center', va='center',
                    color=text_color, fontsize=9, fontweight='bold')
    left += vals

ax.set_xlim(0, 100)
ax.set_xlabel("% of students within each distance group")
ax.set_title("Attendance pattern by distance to school (minutes)", fontsize=12)
ax.legend(title='Attendance', loc='upper center',
          bbox_to_anchor=(0.5, -0.18), ncol=3, frameon=False)
ax.invert_yaxis()
plt.tight_layout()
plt.savefig("images/attendance_by_distance.png", dpi=150, bbox_inches='tight')
plt.show()

# --- Visualization 2: Grouped bar chart ---
row_pct_c[att_order].plot(
    kind='bar', figsize=(10, 5),
    color=['#ff7f0e', '#1f77b4', '#2ca02c'], edgecolor='white'
)
plt.ylabel("% of students within each distance group")
plt.xlabel("Distance to school (minutes)")
plt.title("Attendance Pattern by Distance Group (Grouped Bars)", fontsize=12)
plt.xticks(rotation=0)
plt.legend(title='Attendance', bbox_to_anchor=(1.02, 1), loc='upper left')
plt.tight_layout()
plt.savefig("images/attendance_by_distance_grouped-barchart.png", dpi=150, bbox_inches='tight')
plt.show()

# --- Visualization 3: Line chart (trend) ---
plt.figure(figsize=(10, 5))
plt.plot(row_pct_c.index, row_pct_c['Regularly'],
         marker='o', color='#2ca02c', linewidth=2.5, label='Regularly')
plt.plot(row_pct_c.index, row_pct_c['Occasionally'],
         marker='s', color='#1f77b4', linewidth=2, linestyle='--', label='Occasionally')
plt.plot(row_pct_c.index, row_pct_c['Rarely'],
         marker='^', color='#ff7f0e', linewidth=2, linestyle=':', label='Rarely')

plt.ylabel("% of students within each distance group")
plt.xlabel("Distance to school (minutes)")
plt.title("Trend in Attendance Patterns Across Distance Groups", fontsize=12)
plt.ylim(0, 100)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.legend(title='Attendance', loc='center left', bbox_to_anchor=(1.02, 0.5))
plt.tight_layout()
plt.savefig("images/attendance_by_distance-linechart.png", dpi=150, bbox_inches='tight')
plt.show()