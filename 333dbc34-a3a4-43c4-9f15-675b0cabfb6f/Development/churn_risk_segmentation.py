import pandas as pd
import numpy as np

# 1. Configuration & Data Prep
threshold = 0.70 
X_all = processed_data.select_dtypes(include=[np.number])
if 'churn_risk' in X_all.columns:
    X_all = X_all.drop('churn_risk', axis=1)

# 2. Risk Scoring & Financial Weighting
processed_data['risk_score'] = model.predict_proba(X_all)[:, 1]
processed_data['value_at_risk'] = processed_data['total_spend'] * processed_data['risk_score']

# 3. Strategy Logic (Priority Segmentation)
spend_threshold = processed_data['total_spend'].quantile(0.8)

def assign_action(row):
    if row['risk_score'] > 0.85 and row['total_spend'] >= spend_threshold:
        return "🚨 IMMEDIATE PRIORITY: 1-on-1 VIP Outreach"
    elif row['risk_score'] > threshold:
        return "📧 Automated Retention Email + Discount"
    elif row.get('friction_ratio', 0) > 0.5:
        return "🛠️ Support Ticket Escalation"
    else:
        return "✅ Monitor Only"

processed_data['suggested_action'] = processed_data.apply(assign_action, axis=1)

# 4. Financial Impact Metrics
at_risk_df = processed_data[processed_data['risk_score'] > threshold].copy()
total_risk_value = at_risk_df['total_spend'].sum()
total_retention_budget = total_risk_value * 0.02
projected_roi = ((total_risk_value - total_retention_budget) / total_retention_budget) if total_retention_budget > 0 else 0

# 5. THE EXECUTIVE DASHBOARD OUTPUT
print("============================================================")
print("          🚀 REVENUE PROTECTION COMMAND CENTER")
print("============================================================")
print(f"💰 Total Revenue at Risk:      ${total_risk_value:,.2f}")
print(f"🎯 Strategic Budget (2%):      ${total_retention_budget:,.2f}")
print(f"📈 Projected Recovery ROI:     {projected_roi:.1f}x")
print(f"👥 High-Risk Customers:        {len(at_risk_df)}")
print("============================================================\n")

# 6. Action Distribution (From your image)
print("📊 Action Distribution:")
print("-" * 30)
action_counts = processed_data['suggested_action'].value_counts()
for action, count in action_counts.items():
    print(f"{action}: {count}")
print("-" * 30 + "\n")

# 7. Top 5 Recovery Targets
priority_list = at_risk_df[['user_id', 'total_spend', 'risk_score', 'suggested_action']].sort_values(by='total_spend', ascending=False)
print(f"🎯 Top 5 High-Value Targets (Risk > {threshold*100:.0f}%):")
print(priority_list.head(5).to_string(index=False))

# 8. Export for CRM
at_risk_df.sort_values(by='value_at_risk', ascending=False).to_csv('churn_intervention_plan.csv', index=False)
print(f"\n✅ Intervention plan exported as 'churn_intervention_plan.csv'")

# 9. Summary Statistics by Action Type (The new suggestion from your image!)
print("\n📝 Revenue Impact by Action Type:")
print("-" * 50)
for action in processed_data['suggested_action'].unique():
    action_group = processed_data[processed_data['suggested_action'] == action]
    action_revenue = action_group['total_spend'].sum()
    action_risk = action_group['value_at_risk'].sum()
    print(f"{action}")
    print(f"   Revenue: ${action_revenue:,.2f} | At Risk: ${action_risk:,.2f}")
print("-" * 50)