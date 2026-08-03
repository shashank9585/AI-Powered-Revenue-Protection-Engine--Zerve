-- Updated Block 3 to include signup_date
SELECT 
    user_id, 
    segment, 
    signup_date,          -- Added this line to fix the KeyError
    total_spend, 
    spend_intensity,
    friction_ratio,
    engagement_score,
    support_tickets_30d,
    app_visits_30d,
    days_since_last_order,
    churn_risk
FROM raw_data
WHERE total_spend > 0 
ORDER BY total_spend DESC;