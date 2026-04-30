import plotly.express as px
import plotly.graph_objects as go

# 1. Interactive Scatter: The "Whale" Finder
# Using 'suggested_action' for color since 'segment' was encoded into dummies
fig1 = px.scatter(processed_data, 
                  x='risk_score', 
                  y='total_spend',
                  color='suggested_action',  # Use suggested_action here
                  size='total_spend', 
                  hover_data=['user_id'],
                  title="🔍 Whale Finder: Revenue vs. Churn Risk (Bubble Size = Value)",
                  labels={'risk_score': 'Churn Probability', 'total_spend': 'Total Spend ($)'},
                  template='plotly_white')

fig1.add_vline(x=threshold, line_dash="dash", line_color="red", annotation_text="Danger Zone")
fig1.show()

# 2. Interactive Sunburst: The Strategic Breakdown
# Using 'suggested_action' as the primary path
fig2 = px.sunburst(processed_data[processed_data['risk_score'] > threshold], 
                  path=['suggested_action'], 
                  values='total_spend',
                  title="🥧 Strategic Breakdown: Revenue at Risk by Action Type",
                  color_continuous_scale='RdBu')
fig2.show()

# 3. Horizontal Bar: VIP Rescue List
fig3 = px.bar(priority_list.head(10), 
              x='total_spend', 
              y='user_id', 
              orientation='h',
              color='risk_score',
              title="💎 Top 10 VIP Rescue List",
              labels={'total_spend': 'Account Value ($)', 'user_id': 'Customer ID'},
              template='plotly_dark', 
              color_continuous_scale='OrRd')

fig3.update_layout(yaxis={'categoryorder':'total ascending'})
fig3.show()