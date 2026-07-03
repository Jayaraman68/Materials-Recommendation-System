# =====================================================
# SEPARATE BOX PLOTS FOR MATERIAL PROPERTIES
# =====================================================

import pandas as pd
import matplotlib.pyplot as plt

# =====================================================
# LOAD DATASET
# =====================================================

df = pd.read_csv("alloy_material.csv")

# =====================================================
# CLEAN MATERIAL NAMES
# =====================================================

df['Material'] = (

    df['Material']

    .astype(str)

    .str.strip()

    .str.title()

)

# =====================================================
# DISPLAY UNIQUE MATERIALS
# =====================================================

print("\n===================================")
print("UNIQUE MATERIALS")
print("===================================\n")

print(df['Material'].unique())

print(

    "\nTotal Unique Materials :",

    df['Material'].nunique()

)

# =====================================================
# CHECK REQUIRED COLUMNS
# =====================================================

required_columns = [

    'Material',
    'Density',
    'Yield_Strength',
    'Max_Temperature'

]

for column in required_columns:

    if column not in df.columns:

        raise Exception(

            f"Missing column: {column}"

        )

# =====================================================
# 1. DENSITY BOX PLOT
# =====================================================

plt.figure(figsize=(14, 7))

df.boxplot(

    column='Density',

    by='Material',

    grid=False,

    rot=45

)

plt.title(

    'Density Distribution by Material'

)

plt.xlabel(

    'Material'

)

plt.ylabel(

    'Density (g/cm³)'

)

plt.suptitle('')

plt.figtext(

    0.5,

    -0.05,

    'This box plot shows the variation and spread of '
    'Density values for each alloy material. '
    'The median line indicates the central density '
    'value, while the box and whiskers represent '
    'distribution and possible outliers.',

    ha='center',

    fontsize=10,

    wrap=True

)

plt.tight_layout()

plt.savefig(

    'density_boxplot.png',

    bbox_inches='tight'

)

plt.show()

# =====================================================
# 2. YIELD STRENGTH BOX PLOT
# =====================================================

plt.figure(figsize=(14, 7))

df.boxplot(

    column='Yield_Strength',

    by='Material',

    grid=False,

    rot=45

)

plt.title(

    'Yield Strength Distribution by Material'

)

plt.xlabel(

    'Material'

)

plt.ylabel(

    'Yield Strength (MPa)'

)

plt.suptitle('')

plt.figtext(

    0.5,

    -0.05,

    'This box plot visualizes the spread and variation '
    'of Yield Strength values among different alloy '
    'materials. It helps compare mechanical strength '
    'range, consistency and variability.',

    ha='center',

    fontsize=10,

    wrap=True

)

plt.tight_layout()

plt.savefig(

    'yield_strength_boxplot.png',

    bbox_inches='tight'

)

plt.show()

# =====================================================
# 3. MAX TEMPERATURE BOX PLOT
# =====================================================

plt.figure(figsize=(14, 7))

df.boxplot(

    column='Max_Temperature',

    by='Material',

    grid=False,

    rot=45

)

plt.title(

    'Maximum Temperature Distribution by Material'

)

plt.xlabel(

    'Material'

)

plt.ylabel(

    'Maximum Temperature (°C)'

)

plt.suptitle('')

plt.figtext(

    0.5,

    -0.05,

    'This box plot represents the distribution of '
    'Maximum Operating Temperature for each alloy '
    'material. It enables comparison of thermal '
    'stability and temperature handling capability.',

    ha='center',

    fontsize=10,

    wrap=True

)

plt.tight_layout()

plt.savefig(

    'max_temperature_boxplot.png',

    bbox_inches='tight'

)

plt.show()

# =====================================================
# COMPLETION MESSAGE
# =====================================================

print("\n===================================")
print("SEPARATE BOX PLOTS GENERATED")
print("===================================\n")

print("Generated Files:")

print("1. density_boxplot.png")
print("2. yield_strength_boxplot.png")
print("3. max_temperature_boxplot.png")
