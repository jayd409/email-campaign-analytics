#!/usr/bin/env python3
import sys
sys.path.insert(0, 'src')

from config import config
from data import generate_email_data
from nlp import analyze_subjects
from analysis import by_campaign_type
from charts import build_dashboard
from database import save_to_db, query

df = generate_email_data(n=config.get('num_campaigns', 500))
df = analyze_subjects(df)

print(f"Total campaigns: {len(df)}")

top_3 = df.nlargest(3, 'revenue_generated')[['name', 'type', 'open_rate', 'revenue_generated']]
for i, row in top_3.iterrows():
    print(f"  {row['name'].replace('_', ' · ')}: {row['type']} | Open: {row['open_rate']*100:.1f}% | Revenue: ${row['revenue_generated']:,.0f}")

build_dashboard(df)
print("Dashboard complete!")

print("\n--- SQLite Storage ---")
save_to_db(df, 'campaigns')

print("\n--- SQL: performance by campaign type (weighted by emails sent) ---")
print(query("""
    SELECT type AS campaign_type,
           COUNT(*) AS campaigns,
           ROUND(100.0 * SUM(open_rate * send_count) / SUM(send_count), 1) AS open_rate_pct,
           ROUND(100.0 * SUM(click_rate * send_count) / SUM(send_count), 2) AS click_rate_pct,
           ROUND(SUM(revenue_generated) / SUM(send_count), 3) AS revenue_per_email,
           ROUND(SUM(revenue_generated), 0) AS total_revenue
    FROM campaigns
    GROUP BY type
    ORDER BY revenue_per_email DESC
""").to_string(index=False))

print("\n--- SQL: subject lines with vs without power words ---")
print(query("""
    SELECT CASE WHEN power_words IS NULL OR power_words = '' THEN 'No power words'
                ELSE 'Has power words' END AS subject_line,
           COUNT(*) AS campaigns,
           ROUND(100.0 * AVG(open_rate), 1) AS avg_open_rate_pct,
           ROUND(AVG(effectiveness_score), 1) AS avg_effectiveness
    FROM campaigns
    GROUP BY 1
""").to_string(index=False))

print("\n--- SQL: revenue by company (top 5) ---")
print(query("""
    SELECT substr(name, 1, instr(name, '_') - 1) AS company,
           COUNT(*) AS campaigns, ROUND(SUM(revenue_generated), 0) AS revenue
    FROM campaigns GROUP BY company ORDER BY revenue DESC LIMIT 5
""").to_string(index=False))
