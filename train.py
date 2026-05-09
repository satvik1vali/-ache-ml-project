import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, roc_auc_score, classification_report
import pickle
import ast

df = pd.read_csv("fingerprint_data.csv")
df['fingerprint'] = df['fingerprint'].apply(ast.literal_eval)

X = np.array(df['fingerprint'].tolist())
y = (df['bioactivity_class'] == 'active').astype(int)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Baseline
lr = LogisticRegression(max_iter=1000)
lr.fit(X_train, y_train)
lr_preds = lr.predict(X_test)
print("=== Logistic Regression (Baseline) ===")
print(f"Accuracy: {accuracy_score(y_test, lr_preds):.3f}")
print(f"ROC-AUC: {roc_auc_score(y_test, lr_preds):.3f}")

# Random Forest
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
rf_preds = rf.predict(X_test)
print("\n=== Random Forest ===")
print(f"Accuracy: {accuracy_score(y_test, rf_preds):.3f}")
print(f"ROC-AUC: {roc_auc_score(y_test, rf_preds):.3f}")
print(classification_report(y_test, rf_preds))

# Save best model
with open("model.pkl", "wb") as f:
    pickle.dump(rf, f)
print("Model saved as model.pkl")
