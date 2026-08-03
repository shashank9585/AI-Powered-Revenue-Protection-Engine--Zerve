import pandas as pd

# 1. Use the 'df' from the Block 3 SQL output
analysis_df = df.copy()

# 2. Calculate Strategic KPIs (The $10.6M Story)
# We assume 'churn_risk' of 1 is our baseline for immediate risk
at_risk_segment = analysis_df[analysis_df['churn_risk'] == 1]

total_revenue_at_risk = at_risk_segment['total_spend'].sum()
avg_vip_spend = analysis_df[analysis_df['segment'] == 'VIP']['total_spend'].mean()

# 3. EXECUTIVE SUMMARY OUTPUT
print("============================================================")
print("             📊 STRATEGIC REVENUE AUDIT")
print("============================================================")
print(f"💰 CURRENT REVENUE AT RISK:      ${total_revenue_at_risk:,.2f}")
print(f"💎 AVERAGE VIP ACCOUNT VALUE:    ${avg_vip_spend:,.2f}")
print(f"⚠️ HIGH-RISK ACCOUNTS DETECTED:  {len(at_risk_segment)}")
print("============================================================")

# 4. Prepare for Machine Learning
# We pass this clean 'analysis_df' to Block 6
processed_data = analysis_df.copy()