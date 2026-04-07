#!/usr/bin/env python3
import sys
sys.path.insert(0, 'src')

from config import config
from data import generate_email_data
from nlp import analyze_subjects
from analysis import by_campaign_type
from charts import build_dashboard
from database import save_to_db, query

df = generate_email_data(n=config.get('num_campaigns', 50))
df = analyze_subjects(df)

print(f"Total campaigns: {len(df)}")

top_3 = df.nlargest(3, 'revenue_generated')[['name', 'type', 'open_rate', 'revenue_generated']]
for i, row in top_3.iterrows():
    print(f"  {row['name']}: {row['type']} | Open: {row['open_rate']*100:.1f}% | Revenue: ${row['revenue_generated']:,.0f}")

build_dashboard(df)
print("Dashboard complete!")

print("\n--- SQLite Storage ---")
save_to_db(df, 'campaigns')
