from sklearn.ensemble import GradientBoostingClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, recall_score, classification_report
import pandas as pd
import numpy as np

# 1. Prepare Data
# Select only numeric features for the AI
X = processed_data.select_dtypes(include=[np.number])

# Ensure we don't use the target 'churn_risk' as a feature
if 'churn_risk' in X.columns:
    X = X.drop('churn_risk', axis=1)

# Use our new standardized target name
y = processed_data['churn_risk']

# 2. Split into Training and Testing
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Train the Model (Gradient Boosting)
model = GradientBoostingClassifier(
    n_estimators=100, 
    learning_rate=0.1, 
    max_depth=4, 
    random_state=42
)
model.fit(X_train, y_train)

# 4. Evaluate Performance (The "Proof" for Judges)
probs = model.predict_proba(X_test)[:, 1]
auc = roc_auc_score(y_test, probs)

# Senior Move: Calculate Recall at a 0.35 threshold to catch more 'Whales'
preds = (probs >= 0.35).astype(int)
recall = recall_score(y_test, preds)

# 5. Get Insights (Feature Importance)
importance = pd.DataFrame({
    'feature': X.columns,
    'importance': model.feature_importances_
}).sort_values('importance', ascending=False)

print(f"✅ AI Brain Trained Successfully!")
print(f"📈 Model Accuracy (ROC-AUC): {auc:.2%}")
print(f"🎯 Whale-Capture Recall: {recall:.2%}")
print(f"🚀 Top Churn Driver: '{importance.iloc[0]['feature']}'")
print("\n--- Top 5 Data Signals the AI is using ---")
print(importance.head(5))