# import pandas as pd
# import joblib
# import os
# from sklearn.preprocessing import LabelEncoder
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.model_selection import train_test_split
# from sklearn.metrics import accuracy_score

# # =========================
# # PATHS
# # =========================
# BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# # 🔁 CHANGE FILE NAME IF NEEDED
# DATA_PATH = os.path.join(BASE_DIR, "data", "your_huge_dataset.csv")

# MODEL_DIR = os.path.join(BASE_DIR, "models")
# os.makedirs(MODEL_DIR, exist_ok=True)

# print("📂 Loading dataset...")
# df = pd.read_csv(DATA_PATH)

# print("✅ Original Dataset shape:", df.shape)

# # =========================
# # REMOVE RARE DISEASES (LESS THAN 2 SAMPLES)
# # =========================
# disease_counts = df.iloc[:, 0].value_counts()

# valid_diseases = disease_counts[disease_counts >= 2].index
# df = df[df.iloc[:, 0].isin(valid_diseases)]

# print("🧹 After removing rare diseases:", df.shape)
# print("🦠 Remaining diseases:", df.iloc[:, 0].nunique())

# # =========================
# # SPLIT FEATURES + LABEL
# # =========================
# y = df.iloc[:, 0]
# X = df.iloc[:, 1:]

# # Ensure numeric
# X = X.apply(pd.to_numeric, errors="coerce").fillna(0).astype("int8")

# print("🧠 Number of symptoms:", X.shape[1])

# # =========================
# # ENCODE LABELS
# # =========================
# encoder = LabelEncoder()
# y_encoded = encoder.fit_transform(y)

# # =========================
# # TRAIN TEST SPLIT
# # =========================
# X_train, X_test, y_train, y_test = train_test_split(
#     X,
#     y_encoded,
#     test_size=0.2,
#     random_state=42,
#     stratify=y_encoded
# )

# print("📊 Train size:", X_train.shape)
# print("📊 Test size:", X_test.shape)

# # =========================
# # MEMORY OPTIMIZED RANDOM FOREST
# # =========================
# print("🤖 Training Random Forest (Memory Optimized)...")

# model = RandomForestClassifier(
#     n_estimators=80,        # Reduced trees
#     max_depth=20,           # Limit tree depth
#     min_samples_split=5,
#     min_samples_leaf=2,
#     class_weight="balanced",
#     random_state=42,
#     n_jobs=1                # IMPORTANT: Prevent memory crash
# )

# model.fit(X_train, y_train)

# # =========================
# # EVALUATION
# # =========================
# y_pred = model.predict(X_test)
# accuracy = accuracy_score(y_test, y_pred)

# print("\n✅ Model Accuracy:", round(accuracy * 100, 2), "%")

# # =========================
# # SAVE MODEL FILES
# # =========================
# joblib.dump(model, os.path.join(MODEL_DIR, "symptom_model.joblib"))
# joblib.dump(encoder, os.path.join(MODEL_DIR, "label_encoder.joblib"))
# joblib.dump(list(X.columns), os.path.join(MODEL_DIR, "symptom_columns.pkl"))

# print("\n💾 Model saved successfully in /models folder!")
# print("🚀 Training Completed Successfully!")

# import pandas as pd
# import joblib
# import os
# from sklearn.preprocessing import LabelEncoder
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.model_selection import train_test_split
# from sklearn.metrics import accuracy_score

# # =========================
# # PATHS
# # =========================
# BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# # 🔁 Change filename if needed
# DATA_PATH = os.path.join(BASE_DIR, "data", "your_huge_dataset.csv")

# MODEL_DIR = os.path.join(BASE_DIR, "models")
# os.makedirs(MODEL_DIR, exist_ok=True)

# print("📂 Loading dataset...")
# df = pd.read_csv(DATA_PATH)

# print("✅ Original Dataset shape:", df.shape)

# # =========================
# # KEEP TOP 400 MOST FREQUENT DISEASES
# # =========================
# disease_counts = df.iloc[:, 0].value_counts()

# top_diseases = disease_counts.head(400).index
# df = df[df.iloc[:, 0].isin(top_diseases)]

# print("🧹 After keeping top 400 diseases:", df.shape)
# print("🦠 Remaining diseases:", df.iloc[:, 0].nunique())

# # =========================
# # SPLIT FEATURES + LABEL
# # =========================
# y = df.iloc[:, 0]
# X = df.iloc[:, 1:]

# # Reduce memory usage
# X = X.apply(pd.to_numeric, errors="coerce").fillna(0).astype("int8")

# print("🧠 Number of symptoms:", X.shape[1])

# # =========================
# # ENCODE LABELS
# # =========================
# encoder = LabelEncoder()
# y_encoded = encoder.fit_transform(y)

# # =========================
# # TRAIN TEST SPLIT
# # =========================
# X_train, X_test, y_train, y_test = train_test_split(
#     X,
#     y_encoded,
#     test_size=0.2,
#     random_state=42,
#     stratify=y_encoded
# )

# print("📊 Train size:", X_train.shape)
# print("📊 Test size:", X_test.shape)

# # =========================
# # IMPROVED RANDOM FOREST
# # =========================
# print("🤖 Training Improved Random Forest...")

# model = RandomForestClassifier(
#     n_estimators=120,      # Slightly more trees
#     max_depth=25,          # Slightly deeper trees
#     min_samples_split=4,
#     min_samples_leaf=1,
#     class_weight="balanced",
#     random_state=42,
#     n_jobs=1               # Keep safe for 8GB RAM
# )

# model.fit(X_train, y_train)

# # =========================
# # EVALUATION
# # =========================
# y_pred = model.predict(X_test)
# accuracy = accuracy_score(y_test, y_pred)

# print("\n✅ Model Accuracy:", round(accuracy * 100, 2), "%")

# # =========================
# # SAVE MODEL FILES
# # =========================
# joblib.dump(model, os.path.join(MODEL_DIR, "symptom_model.joblib"))
# joblib.dump(encoder, os.path.join(MODEL_DIR, "label_encoder.joblib"))
# joblib.dump(list(X.columns), os.path.join(MODEL_DIR, "symptom_columns.pkl"))

# print("\n💾 Model saved successfully in /models folder!")
# print("🚀 Training Completed Successfully!")
#73%
import pandas as pd
import joblib
import os
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import ExtraTreesClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# =========================
# PATHS
# =========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 🔁 Change filename if needed
DATA_PATH = os.path.join(BASE_DIR, "data", "your_huge_dataset.csv")

MODEL_DIR = os.path.join(BASE_DIR, "models")
os.makedirs(MODEL_DIR, exist_ok=True)

print("📂 Loading dataset...")
df = pd.read_csv(DATA_PATH)

print("✅ Original Dataset shape:", df.shape)

# =========================
# KEEP TOP 400 MOST FREQUENT DISEASES
# =========================
disease_counts = df.iloc[:, 0].value_counts()

top_diseases = disease_counts.head(400).index
df = df[df.iloc[:, 0].isin(top_diseases)]

print("🧹 After keeping top 400 diseases:", df.shape)
print("🦠 Remaining diseases:", df.iloc[:, 0].nunique())

# =========================
# SPLIT FEATURES + LABEL
# =========================
y = df.iloc[:, 0]
X = df.iloc[:, 1:]

# Reduce memory usage (very important)
X = X.apply(pd.to_numeric, errors="coerce").fillna(0).astype("int8")

print("🧠 Number of symptoms:", X.shape[1])

# =========================
# ENCODE LABELS
# =========================
encoder = LabelEncoder()
y_encoded = encoder.fit_transform(y)

# =========================
# TRAIN TEST SPLIT
# =========================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y_encoded,
    test_size=0.2,
    random_state=42,
    stratify=y_encoded
)

print("📊 Train size:", X_train.shape)
print("📊 Test size:", X_test.shape)

# =========================
# EXTRA TREES MODEL
# =========================
print("🤖 Training Extra Trees Classifier...")

model = ExtraTreesClassifier(
    n_estimators=150,
    max_depth=30,
    min_samples_split=3,
    min_samples_leaf=1,
    class_weight="balanced",
    random_state=42,
    n_jobs=1   # Keep safe for 8GB RAM
)

model.fit(X_train, y_train)

# =========================
# EVALUATION
# =========================
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print("\n✅ Model Accuracy:", round(accuracy * 100, 2), "%")

# =========================
# SAVE MODEL FILES
# =========================
joblib.dump(model, os.path.join(MODEL_DIR, "symptom_model.joblib"))
joblib.dump(encoder, os.path.join(MODEL_DIR, "label_encoder.joblib"))
joblib.dump(list(X.columns), os.path.join(MODEL_DIR, "symptom_columns.pkl"))

print("\n💾 Model saved successfully in /models folder!")
print("🚀 Training Completed Successfully!")

# import pandas as pd
# import joblib
# import os
# import re
# from sklearn.preprocessing import LabelEncoder
# from sklearn.model_selection import train_test_split
# from sklearn.metrics import accuracy_score
# from lightgbm import LGBMClassifier

# # =========================
# # PATHS
# # =========================
# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# DATA_PATH = os.path.join(BASE_DIR, "data", "your_huge_dataset.csv")
# MODEL_DIR = os.path.join(BASE_DIR, "models")
# os.makedirs(MODEL_DIR, exist_ok=True)

# print("📂 Loading dataset...")
# df = pd.read_csv(DATA_PATH)

# print("✅ Original Dataset shape:", df.shape)

# # =========================
# # KEEP TOP 400 MOST FREQUENT DISEASES
# # =========================
# disease_counts = df.iloc[:, 0].value_counts()
# top_diseases = disease_counts.head(400).index
# df = df[df.iloc[:, 0].isin(top_diseases)]

# print("🧹 After keeping top 400 diseases:", df.shape)
# print("🦠 Remaining diseases:", df.iloc[:, 0].nunique())

# # =========================
# # SPLIT FEATURES + LABEL
# # =========================
# y = df.iloc[:, 0]
# X = df.iloc[:, 1:]

# # Convert to numeric & reduce memory
# X = X.apply(pd.to_numeric, errors="coerce").fillna(0).astype("int8")

# # =========================
# # 🔥 CLEAN FEATURE NAMES (IMPORTANT FIX)
# # =========================
# clean_columns = []

# for col in X.columns:
#     # Replace any non-alphanumeric character with underscore
#     new_col = re.sub(r'[^A-Za-z0-9_]+', '_', col)
#     clean_columns.append(new_col)

# X.columns = clean_columns

# print("🧠 Number of symptoms:", X.shape[1])

# # =========================
# # ENCODE LABELS
# # =========================
# encoder = LabelEncoder()
# y_encoded = encoder.fit_transform(y)

# # =========================
# # TRAIN TEST SPLIT
# # =========================
# X_train, X_test, y_train, y_test = train_test_split(
#     X,
#     y_encoded,
#     test_size=0.2,
#     random_state=42,
#     stratify=y_encoded
# )

# print("📊 Train size:", X_train.shape)
# print("📊 Test size:", X_test.shape)

# # =========================
# # LIGHTGBM MODEL
# # =========================
# print("🤖 Training LightGBM Classifier...")

# model = LGBMClassifier(
#     n_estimators=200,
#     learning_rate=0.1,
#     num_leaves=64,
#     objective="multiclass",
#     class_weight="balanced",
#     random_state=42,
#     n_jobs=1
# )

# model.fit(X_train, y_train)

# # =========================
# # EVALUATION
# # =========================
# y_pred = model.predict(X_test)
# accuracy = accuracy_score(y_test, y_pred)

# print("\n✅ Model Accuracy:", round(accuracy * 100, 2), "%")

# # =========================
# # SAVE MODEL
# # =========================
# joblib.dump(model, os.path.join(MODEL_DIR, "symptom_model.joblib"))
# joblib.dump(encoder, os.path.join(MODEL_DIR, "label_encoder.joblib"))
# joblib.dump(list(X.columns), os.path.join(MODEL_DIR, "symptom_columns.pkl"))

# print("\n💾 Model saved successfully in /models folder!")
# print("🚀 Training Completed Successfully!")
# import pandas as pd
# import numpy as np
# import joblib
# import os
# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import LabelEncoder
# from sklearn.metrics import accuracy_score, top_k_accuracy_score
# from xgboost import XGBClassifier

# print("📂 Loading dataset...")

# # =============================
# # LOAD DATASET
# # =============================

# df = pd.read_csv("data/your_huge_dataset.csv")
# print("✅ Original Dataset shape:", df.shape)

# # =============================
# # CLEAN COLUMN NAMES (IMPORTANT)
# # =============================

# df.columns = (
#     df.columns
#     .str.replace('[^A-Za-z0-9_]+', '_', regex=True)
#     .str.strip('_')
# )

# target_column = "diseases"

# # =============================
# # KEEP TOP 300 DISEASES
# # =============================

# top_n = 300
# top_diseases = df[target_column].value_counts().nlargest(top_n).index
# df = df[df[target_column].isin(top_diseases)]

# print("🦠 Remaining diseases:", df[target_column].nunique())
# print("📊 Dataset after filtering:", df.shape)

# # =============================
# # SPLIT FEATURES & LABEL
# # =============================

# X = df.drop(target_column, axis=1)
# y = df[target_column]

# print("🧠 Number of symptoms:", X.shape[1])

# # =============================
# # ENCODE LABELS
# # =============================

# label_encoder = LabelEncoder()
# y_encoded = label_encoder.fit_transform(y)

# # =============================
# # TRAIN TEST SPLIT
# # =============================

# X_train, X_test, y_train, y_test = train_test_split(
#     X,
#     y_encoded,
#     test_size=0.2,
#     stratify=y_encoded,
#     random_state=42
# )

# print("📊 Train size:", X_train.shape)
# print("📊 Test size:", X_test.shape)

# # =============================
# # FAST OPTIMIZED XGBOOST MODEL
# # =============================

# print("🤖 Training Optimized XGBoost...")

# model = XGBClassifier(
#     n_estimators=150,        # Reduced for speed
#     learning_rate=0.1,
#     max_depth=5,             # Reduced depth
#     objective="multi:softprob",
#     eval_metric="mlogloss",
#     tree_method="hist",      # Fast & RAM efficient
#     n_jobs=-1,
#     random_state=42
# )

# model.fit(X_train, y_train)

# # =============================
# # EVALUATION
# # =============================

# y_pred = model.predict(X_test)
# accuracy = accuracy_score(y_test, y_pred)

# y_proba = model.predict_proba(X_test)
# top3_acc = top_k_accuracy_score(y_test, y_proba, k=3)

# print("\n✅ Model Accuracy:", round(accuracy * 100, 2), "%")
# print("🔥 Top-3 Accuracy:", round(top3_acc * 100, 2), "%")

# # =============================
# # SAVE MODEL FILES
# # =============================

# os.makedirs("models", exist_ok=True)

# joblib.dump(model, "models/symptom_model.joblib")
# joblib.dump(label_encoder, "models/label_encoder.joblib")
# joblib.dump(list(X.columns), "models/symptom_columns.pkl")

# print("💾 Model saved successfully in /models folder!")
# print("🚀 Training Completed Successfully!")




