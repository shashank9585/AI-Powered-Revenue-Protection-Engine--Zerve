import pandas as pd
import os
import numpy as np

# 'raw_csv' is your variable from the Upload Block
if raw_csv and os.path.exists(str(raw_csv)):
    raw_data = pd.read_csv(raw_csv)
    
    # 1. --- FORCE-CREATE SPEND INTENSITY ---
    # Senior Engineering: Ensure this feature exists regardless of CSV column naming
    if 'total_spend' in raw_data.columns and 'tenure_months' in raw_data.columns:
        raw_data['spend_intensity'] = raw_data['total_spend'] / (raw_data['tenure_months'] + 1)
    else:
        # Fallback: if tenure_months is missing, we use raw spend to prevent SQL crash
        raw_data['spend_intensity'] = raw_data['total_spend'] if 'total_spend' in raw_data.columns else 0

    # Safety Check: Final guarantee that the column exists for the SQL engine
    if 'spend_intensity' not in raw_data.columns:
        raw_data['spend_intensity'] = 0
    
    # 2. Friction Ratio: Support burden vs. Usage
    if 'support_tickets_30d' in raw_data.columns and 'app_visits_30d' in raw_data.columns:
        raw_data['friction_ratio'] = raw_data['support_tickets_30d'] / (raw_data['app_visits_30d'] + 1)
    else:
        raw_data['friction_ratio'] = 0
    
    # 3. Handle Missing Values (Impute medians for safety)
    numeric_cols = raw_data.select_dtypes(include=[np.number]).columns
    raw_data[numeric_cols] = raw_data[numeric_cols].fillna(raw_data[numeric_cols].median())

    # 4. Engagement Score: Normalize and combine engagement metrics
    if 'email_clicks_30d' in raw_data.columns and 'app_visits_30d' in raw_data.columns:
        email_min, email_max = raw_data['email_clicks_30d'].min(), raw_data['email_clicks_30d'].max()
        visit_min, visit_max = raw_data['app_visits_30d'].min(), raw_data['app_visits_30d'].max()
        
        raw_data['engagement_score'] = (
            ((raw_data['email_clicks_30d'] - email_min) / (email_max - email_min + 1)) + 
            ((raw_data['app_visits_30d'] - visit_min) / (visit_max - visit_min + 1))
        ) / 2
    else:
        raw_data['engagement_score'] = 0

    # 5. Churn Risk Flag: Create binary indicator
    if 'churned' in raw_data.columns:
        raw_data['churn_risk'] = raw_data['churned'].astype(int)
    else:
        raw_data['churn_risk'] = 0

    # CRITICAL: Re-register the finalized dataframe for the SQL engine
    raw_data = raw_data.copy()

    print(f"✅ Block 2 Complete: {len(raw_data)} rows mounted.")
    print(f"✅ Features Registered. Columns now: {raw_data.columns.tolist()}")
    print(f"🚀 Features Extended: 'spend_intensity', 'friction_ratio', 'engagement_score', 'churn_risk'")
else:
    # Fallback with ALL engineered columns to prevent SQL crashes
    raw_data = pd.DataFrame(columns=[
        'user_id', 'total_spend', 'support_tickets_30d', 'app_visits_30d', 
        'tenure_months', 'churned', 'email_clicks_30d', 'spend_intensity', 
        'friction_ratio', 'engagement_score', 'churn_risk'
    ])
    print("⏳ Waiting for file upload... Please upload a CSV in the Input Block.")