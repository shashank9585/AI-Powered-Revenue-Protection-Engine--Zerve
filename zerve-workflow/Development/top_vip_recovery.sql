-- The Senior Tiered Priority Retention Engine
SELECT 
    user_id, 
    segment, 
    total_spend, 
    engagement_score,
    friction_ratio,
    CASE 
        WHEN segment = 'VIP' AND churn_risk = 1 THEN '🚨 PRIORITY 1: VIP AT RISK'
        WHEN total_spend > 8000 AND segment = 'Regular' AND churn_risk = 1 THEN '💎 PRIORITY 2: HIDDEN VIP'
        -- Using our engineered scores for better accuracy
        WHEN engagement_score > 0.6 AND friction_ratio > 0.4 THEN '🔥 PRIORITY 3: FRUSTRATED FAN'
        ELSE '⚠️ PRIORITY 4: STANDARD RISK'
    END as retention_persona
FROM df  -- Connecting to the clean output of Block 3
WHERE churn_risk = 1
ORDER BY 
    CASE 
        WHEN segment = 'VIP' THEN 1 
        WHEN total_spend > 8000 AND segment = 'Regular' THEN 2
        WHEN engagement_score > 0.6 AND friction_ratio > 0.4 THEN 3
        ELSE 4 
    END ASC, 
    total_spend DESC
LIMIT 30;