import pandas as pd
import numpy as np

# 1. Grab data from the previous SQL block (df)
df_final = df.copy()

# 2. Tenure Calculation with Safety Catch
if 'signup_date' in df_final.columns:
    df_final['signup_date'] = pd.to_datetime(df_final['signup_date'])
    # Use the latest date in the data as "today"
    ref_date = df_final['signup_date'].max()
    df_final['tenure_days'] = (ref_date - df_final['signup_date']).dt.days
else:
    # Fallback if date is missing
    df_final['tenure_days'] = 0

# 3. Handle Categorical Data (One-Hot Encoding)
# This turns the 'segment' text into numbers the AI can understand
if 'segment' in df_final.columns:
    df_final = pd.get_dummies(df_final, columns=['segment'], prefix='seg')

# 4. Final Output for the AI Brain
processed_data = df_final

print(f"✅ Block 6 Fixed & Complete!")
print(f"📊 Features now available: {processed_data.columns.tolist()}")