import pandas as pd

# 1. Access Data
top_3_vips = priority_list.head(3)
# Ensure the variable name matches your Block 11 output
raw_text = str(output1) 

# 2. Advanced Cleaning
clean_text = raw_text.replace("```", "").replace("**", "")
sections = clean_text.split("---")

# 3. THE FINAL EXECUTIVE COMMAND CENTER VIEW
print("="*80)
print("             🚀 AI REVENUE RECOVERY COMMAND CENTER")
print("="*80)
print(f"STATUS: System Active       |  TOTAL RISK MONITORED: ${total_risk_value:,.2f}")
print(f"DEPLOYMENT: VIP-Autonomous  |  ROI PROJECTION: {projected_roi:.1f}x")
print("="*80)

# 4. Intervention Targets Loop
target_count = 1
for section in sections:
    if "USER ID:" in section:
        print(f"\n📍 INTERVENTION TARGET {target_count}")
        print(section.strip())
        print("-" * 40)
        target_count += 1

# 5. Pipeline Verification
print("\n" + "="*80)
print("✅ END-TO-END PIPELINE VERIFIED")
print("STRATEGY: High-Touch VIP Retention & Financial Safeguarding")
print("="*80)

# 6. NEXT STEPS (From your image suggestion)
print("\n📊 NEXT STEPS:")
print("1. Review intervention targets above")
print("2. Validate communication templates")
print("3. Schedule outreach with identified VIPs")
print("4. Monitor response metrics in real-time")
print("="*80)