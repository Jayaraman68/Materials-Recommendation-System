import pandas as pd
import numpy as np
import joblib
import json
import sys
import os

# =====================================================
# BASE DIRECTORY
# =====================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# =====================================================
# LOAD DATASET
# =====================================================

dataset_path = os.path.join(
    BASE_DIR,
    'dataset.csv'
)

df = pd.read_csv(dataset_path)

# =====================================================
# LOAD MODELS
# =====================================================

scaler = joblib.load(
    os.path.join(BASE_DIR, 'scaler.pkl')
)

# =====================================================
# FEATURES
# =====================================================

features = [
    'Density',
    'Yield_Strength',
    'Max_Temperature'
]

# =====================================================
# USER INPUT
# =====================================================

density = float(sys.argv[1])

yield_strength = float(sys.argv[2])

max_temperature = float(sys.argv[3])

# =====================================================
# 5% THRESHOLD FILTERING
# =====================================================

tolerance = 0.05

filtered_df = df[

    (df['Density'] >= density * (1 - tolerance)) &
    (df['Density'] <= density * (1 + tolerance)) &

    (df['Yield_Strength'] >= yield_strength * (1 - tolerance)) &
    (df['Yield_Strength'] <= yield_strength * (1 + tolerance)) &

    
    (df['Max_Temperature'] <= max_temperature )

]

# =====================================================
# NO MATCH
# =====================================================

if len(filtered_df) == 0:

    print(json.dumps({

        "success": False,

        "message": "No matching materials found"

    }))

    sys.exit()

# =====================================================
# USER INPUT DATAFRAME
# =====================================================

user_input = pd.DataFrame([{

    'Density': density,
    'Yield_Strength': yield_strength,
    'Max_Temperature': max_temperature

}])

user_scaled = scaler.transform(user_input)

# =====================================================
# RECOMMENDATIONS
# =====================================================

recommendations = []

for index, row in filtered_df.iterrows():

    row_values = pd.DataFrame([{

        'Density': row['Density'],
        'Yield_Strength': row['Yield_Strength'],
        'Max_Temperature': row['Max_Temperature']

    }])

    row_scaled = scaler.transform(row_values)

    distance = np.linalg.norm(

        row_scaled - user_scaled

    )

    match_score = max(

        0,

        100 - (distance * 20)

    )

    recommendations.append({

        "material": str(row['Material']),

        "match_score": round(float(match_score), 2),

        "process": str(row['Process']),

        "thermal_conductivity": str(
            row['Thermal_Conductivity']
        ),

        "electrical_conductivity": str(
            row['Electrical_Conductivity']
        ),

        "uses": str(row['Uses'])

    })

# =====================================================
# SORT RESULTS
# =====================================================

recommendations = sorted(

    recommendations,

    key=lambda x: x['match_score'],

    reverse=True

)

# =====================================================
# FINAL OUTPUT
# =====================================================

print(json.dumps({

    "success": True,

    "recommendations": recommendations[:20]

}))
