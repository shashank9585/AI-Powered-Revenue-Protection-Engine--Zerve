# 🧠 AI-Powered Revenue Protection Engine

An end-to-end revenue intelligence system that helps Direct-to-Consumer (D2C) businesses identify, prioritize, and recover high-value customers at risk of churn by combining machine learning, SQL analytics, and AI-driven business intelligence.

---

## 🚨 Problem

Traditional churn prediction models focus only on **who is likely to leave**, without considering the financial impact of losing each customer.

This often leads to:

- Retention efforts spent on low-value customers
- High-value (VIP) customers slipping through unnoticed
- Limited business context for decision-making
- Poor prioritization of retention budgets

---

## 💡 Solution

This project combines data engineering, SQL analytics, machine learning, and Generative AI into a single revenue intelligence workflow that:

- Predicts customer churn probability
- Estimates potential revenue at risk
- Identifies high-value customer segments
- Prioritizes customers based on business impact
- Recommends personalized retention strategies
- Simulates ROI before executing campaigns
- Generates AI-assisted communication for customer recovery

---

# 🏗️ System Architecture

### 1. Data Processing & Feature Engineering

Customer transaction and behavioral data are transformed into meaningful business signals, including:

- Spend Intensity
- Engagement Score
- Friction Ratio
- Purchase Behavior Features

These engineered features improve model performance while providing interpretable business insights.

---

### 2. SQL-Based Customer Intelligence

Advanced SQL pipelines segment customers into actionable business personas, including:

- VIP At Risk
- Hidden VIP
- Frustrated Customers
- Active Revenue Users

These segments enable targeted retention strategies instead of generic campaigns.

---

### 3. Machine Learning Pipeline

A Gradient Boosting-based churn prediction model estimates customer churn probability.

Model objectives:

- Maximize Recall for valuable customers
- Detect churn earlier
- Reduce false negatives
- Support revenue-first decision making

---

### 4. Revenue Intelligence Layer

Instead of ranking customers only by churn probability, the engine calculates business impact.

Key metrics include:

- Risk Score
- Revenue at Risk
- Customer Priority Score

Formula:

**Revenue at Risk = Customer Spend × Churn Probability**

This allows businesses to focus on customers whose loss would have the greatest financial impact.

---

### 5. Decision Intelligence Engine

Business rules automatically convert model predictions into recommended actions.

Examples include:

- High Risk + High Value → Dedicated VIP Outreach
- Medium Risk → Personalized Retention Campaign
- High Friction → Customer Support Escalation
- Low Risk → Monitor

---

### 6. ROI Simulation

Before launching campaigns, the system estimates:

- Recovery Potential
- Estimated Campaign Cost
- Expected ROI
- Budget Allocation

This enables data-driven investment decisions for retention teams.

---

### 7. Visualization Layer

Interactive dashboards highlight:

- Revenue vs Risk Analysis
- Whale Detection
- Customer Segmentation
- Retention Strategy Distribution
- Revenue Opportunity Breakdown

---

### 8. GenAI Integration

Generative AI assists business teams by producing:

- Executive strategy summaries
- Customer-specific win-back messages
- Business justifications
- Retention recommendations

---

# 📂 Modular Codebase Architecture

This repository contains the exported, modular code from the Zerve AI workflow platform, organized within the **`src/`** directory.

| Module | Description |
|---------|-------------|
| 📊 **src/load_csv_data.py** | Loads and validates customer datasets for downstream processing. |
| 📊 **src/feature_engineering.py** | Creates behavioral features including Spend Intensity, Engagement Score, and Friction Ratio. |
| 🗄️ **src/standardize_d2c_enterprise.sql** | Cleans and standardizes enterprise customer data for analysis. |
| 🗄️ **src/top_vip_recovery.sql** | Performs advanced SQL segmentation to identify VIP customers and prioritize recovery opportunities. |
| 🤖 **src/train_xgboost_churn.py** | Trains the XGBoost churn prediction model with custom threshold tuning and performance optimization. |

The modular architecture mirrors the original Zerve workflow, making each stage of the pipeline independently understandable, reusable, and easier to maintain.

---

# ⚙️ Technology Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- SQL
- Zerve AI Platform
- Generative AI (Gemma)
- Data Visualization

---

# 📊 Key Results

- **$10.6M** Revenue Monitored
- **49× Estimated ROI Potential**
- End-to-End Revenue Intelligence Pipeline
- AI-Assisted Customer Retention Strategy Generation
- Business-Driven Customer Prioritization

---

# 🚀 Project Status

- ✅ Built during the **Zerve AI Hackathon**
- ✅ Workflow successfully deployed on the Zerve AI Platform
- ✅ Modular source code exported for public reference
- ✅ Documentation available for architecture and implementation

---

# 📌 Note

Due to current platform export limitations, only the modular components of the workflow are included in this repository.

The original end-to-end pipeline—including orchestration, execution flow, and visual workflow—is hosted on the Zerve AI platform. This repository focuses on documenting the underlying architecture, exported source modules, and implementation approach.

---

# 🔭 Future Improvements

- SHAP-based model explainability
- Real-time streaming data pipeline
- Customer clustering using unsupervised learning
- Reinforcement Learning-based decision engine
- Automated campaign orchestration
- Continuous model retraining

---

# 🤝 Acknowledgements

Built during the **Zerve AI Hackathon** using the **Zerve AI Platform**, bringing together data engineering, SQL analytics, machine learning, and Generative AI into a unified revenue intelligence workflow.
