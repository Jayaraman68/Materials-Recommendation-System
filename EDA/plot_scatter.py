# =========================================================
# DIFFERENT SCATTER PLOTS FOR ALLOY MATERIAL DATASET
# =========================================================

import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import seaborn as sns

# =========================================================
# LOAD DATASET
# =========================================================

df = pd.read_csv('alloy_material.csv')

print("\nDataset Loaded Successfully")
print(df.head())

# =========================================================
# SET PLOT STYLE
# =========================================================

sns.set_style("whitegrid")

# =========================================================
# 1. DENSITY vs YIELD STRENGTH
# =========================================================

plt.figure(figsize=(10, 6))

plt.scatter(

    df['Density'],
    df['Yield_Strength'],

    alpha=0.5

)

plt.title(
    'Density vs Yield Strength'
)

plt.xlabel(
    'Density'
)

plt.ylabel(
    'Yield Strength'
)

plt.figtext(

    0.5,
    0.01,

    'This scatter plot shows the relationship between '
    'Density and Yield Strength of different alloy '
    'materials. Clusters of nearby points indicate '
    'materials with similar mechanical characteristics, '
    'while separated regions represent distinct material '
    'families and engineering behavior.',

    ha='center',

    fontsize=9,

    wrap=True

)

plt.subplots_adjust(bottom=0.25)

plt.savefig(
    'density_vs_yield_strength.png',
    bbox_inches='tight'
)

plt.show()

# =========================================================
# 2. DENSITY vs MAX TEMPERATURE
# =========================================================

plt.figure(figsize=(10, 6))

plt.scatter(

    df['Density'],
    df['Max_Temperature'],

    alpha=0.5

)

plt.title(
    'Density vs Max Temperature'
)

plt.xlabel(
    'Density'
)

plt.ylabel(
    'Max Temperature'
)

plt.figtext(

    0.5,
    0.01,

    'The plot represents the variation between material '
    'Density and Maximum Operating Temperature. It helps '
    'identify lightweight materials capable of sustaining '
    'high thermal conditions, supporting material selection '
    'for aerospace, automotive and high-temperature '
    'engineering applications.',

    ha='center',

    fontsize=9,

    wrap=True

)

plt.subplots_adjust(bottom=0.25)

plt.savefig(
    'density_vs_temperature.png',
    bbox_inches='tight'
)

plt.show()

# =========================================================
# 3. YIELD STRENGTH vs MAX TEMPERATURE
# =========================================================

plt.figure(figsize=(10, 6))

plt.scatter(

    df['Yield_Strength'],
    df['Max_Temperature'],

    alpha=0.5

)

plt.title(
    'Yield Strength vs Max Temperature'
)

plt.xlabel(
    'Yield Strength'
)

plt.ylabel(
    'Max Temperature'
)

plt.figtext(

    0.5,
    0.01,

    'This scatter plot illustrates the relationship between '
    'Yield Strength and Maximum Operating Temperature of '
    'alloy materials. Materials located in the upper-right '
    'region exhibit both high strength and high thermal '
    'stability, making them suitable for advanced engineering '
    'applications.',

    ha='center',

    fontsize=9,

    wrap=True

)

plt.subplots_adjust(bottom=0.25)

plt.savefig(
    'strength_vs_temperature.png',
    bbox_inches='tight'
)

plt.show()

# =========================================================
# 4. THERMAL vs ELECTRICAL CONDUCTIVITY
# =========================================================

plt.figure(figsize=(10, 6))

plt.scatter(

    df['Thermal_Conductivity'],
    df['Electrical_Conductivity'],

    alpha=0.5

)

plt.title(
    'Thermal Conductivity vs Electrical Conductivity'
)

plt.xlabel(
    'Thermal Conductivity'
)

plt.ylabel(
    'Electrical Conductivity'
)

plt.figtext(

    0.5,
    0.01,

    'The scatter plot compares Thermal Conductivity and '
    'Electrical Conductivity of alloy materials. Highly '
    'conductive materials generally appear toward the '
    'upper-right region, while low-conductivity materials '
    'occupy the lower-left region, enabling interpretation '
    'of multifunctional material behavior.',

    ha='center',

    fontsize=9,

    wrap=True

)

plt.subplots_adjust(bottom=0.25)

plt.savefig(
    'thermal_vs_electrical.png',
    bbox_inches='tight'
)

plt.show()

# =========================================================
# 5. 3D SCATTER PLOT
# =========================================================

fig = plt.figure(figsize=(10, 8))

ax = fig.add_subplot(

    111,

    projection='3d'

)

ax.scatter(

    df['Density'],
    df['Yield_Strength'],
    df['Max_Temperature'],

    alpha=0.5

)

ax.set_title(
    '3D Scatter Plot of Alloy Materials'
)

ax.set_xlabel(
    'Density'
)

ax.set_ylabel(
    'Yield Strength'
)

ax.set_zlabel(
    'Max Temperature'
)

plt.figtext(

    0.5,
    0.01,

    'The 3D Scatter Plot visualizes the spatial distribution '
    'of alloy materials using Density, Yield Strength and '
    'Maximum Temperature as engineering axes. Materials '
    'clustered closely indicate similar thermal and mechanical '
    'properties, while distant regions represent distinct '
    'engineering material behavior.',

    ha='center',

    fontsize=9,

    wrap=True

)

plt.subplots_adjust(bottom=0.25)

plt.savefig(
    '3d_scatter_plot.png',
    bbox_inches='tight'
)

plt.show()

# =========================================================
# 6. COLOR-CODED MATERIAL SCATTER PLOT
# =========================================================

plt.figure(figsize=(12, 7))

materials = df['Material'].unique()

for material in materials:

    subset = df[df['Material'] == material]

    plt.scatter(

        subset['Density'],
        subset['Yield_Strength'],

        alpha=0.5,

        label=material

    )

plt.title(
    'Density vs Yield Strength by Material Type'
)

plt.xlabel(
    'Density'
)

plt.ylabel(
    'Yield Strength'
)

plt.legend(
    bbox_to_anchor=(1.05, 1),
    loc='upper left'
)

plt.figtext(

    0.5,
    0.01,

    'This color-coded scatter plot differentiates alloy '
    'materials based on their Density and Yield Strength. '
    'Distinct color clusters represent different alloy '
    'families, helping visualize material separability, '
    'engineering similarity and clustering behavior within '
    'the recommendation dataset.',

    ha='center',

    fontsize=9,

    wrap=True

)

plt.subplots_adjust(bottom=0.25)

plt.savefig(
    'material_colored_scatter.png',
    bbox_inches='tight'
)

plt.show()

# =========================================================
# COMPLETION MESSAGE
# =========================================================

print("\n===================================")
print("ALL SCATTER PLOTS GENERATED")
print("===================================")

print("\nGenerated Plot Files:")

print("1. density_vs_yield_strength.png")
print("2. density_vs_temperature.png")
print("3. strength_vs_temperature.png")
print("4. thermal_vs_electrical.png")
print("5. 3d_scatter_plot.png")
print("6. material_colored_scatter.png")
