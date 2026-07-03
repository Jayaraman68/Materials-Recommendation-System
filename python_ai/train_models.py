# =====================================================
# MATERIAL RECOMMENDATION SYSTEM
# TRAIN MODELS FILE
# =====================================================

import pandas as pd
import joblib
import os

from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import NearestNeighbors
from sklearn.metrics.pairwise import cosine_similarity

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

print("\n===================================")
print("DATASET LOADED SUCCESSFULLY")
print("===================================")

print(df.head())

# =====================================================
# REMOVE MISSING VALUES
# =====================================================

df = df.dropna()

# =====================================================
# FEATURE SELECTION
# =====================================================

features = [

    'Density',
    'Yield_Strength',
    'Max_Temperature'

]

# =====================================================
# INPUT FEATURES
# =====================================================

X = df[features]

# =====================================================
# NORMALIZATION
# =====================================================

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

print("\n===================================")
print("NORMALIZATION COMPLETED")
print("===================================")

# =====================================================
# KNN MODEL
# =====================================================

knn_model = NearestNeighbors(

    n_neighbors=10,

    metric='euclidean'

)

knn_model.fit(X_scaled)

print("\n===================================")
print("KNN MODEL TRAINED")
print("===================================")

# =====================================================
# COSINE SIMILARITY MATRIX
# =====================================================

cosine_sim = cosine_similarity(X_scaled)

print("\n===================================")
print("COSINE SIMILARITY GENERATED")
print("===================================")

# =====================================================
# SAVE MODEL FILES
# =====================================================

knn_model_path = os.path.join(

    BASE_DIR,

    'knn_model.pkl'

)

scaler_path = os.path.join(

    BASE_DIR,

    'scaler.pkl'

)

cosine_path = os.path.join(

    BASE_DIR,

    'cosine_similarity.pkl'

)

# =====================================================
# SAVE KNN MODEL
# =====================================================

joblib.dump(

    knn_model,

    knn_model_path

)

# =====================================================
# SAVE SCALER
# =====================================================

joblib.dump(

    scaler,

    scaler_path

)

# =====================================================
# SAVE COSINE SIMILARITY
# =====================================================

joblib.dump(

    cosine_sim,

    cosine_path

)

# =====================================================
# COMPLETION MESSAGE
# =====================================================

print("\n===================================")
print("MODELS SAVED SUCCESSFULLY")
print("===================================")

print("\nSaved Files:")

print("1. knn_model.pkl")
print("2. scaler.pkl")
print("3. cosine_similarity.pkl")

print("\n===================================")
print("TRAINING COMPLETED")
print("===================================")
