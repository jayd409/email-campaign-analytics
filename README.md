# Email Campaign Analytics

Which emails actually get opened, clicked and turned into revenue? This project compares campaign types and subject-line styles to show what holds people's attention and what quietly gets ignored.

**Live case study:** https://jayd409.github.io/projects/email-campaign-analytics/

## Business question
Which email campaign types and subject-line styles drive opens, clicks and revenue?

## Approach
- Generates 500 campaigns across seven types using published industry benchmark rates as the means.
- Scores subject lines for "power words" and an effectiveness score.
- Uses SQL to compare send-weighted open rate, click rate and revenue per email by campaign type.

## Key results
- 500 campaigns, 28.5% average open rate, $6,602,807 total revenue.
- Welcome emails lead on every measure: 67.9% open rate, 14.26% click rate and $1.043 revenue per email.
- Re-engagement emails perform worst: 12.0% open rate and $0.031 per email.
- Subject lines with power words average a lower open rate (26.1%) than those without (35.0%). This is a mix effect: power words are used mostly in promotional and re-engagement campaigns, which have low open rates regardless of wording.

## Data
Simulated around published email-marketing benchmark rates. Simulated with a fixed random seed, so every run produces identical results.

## How to run
Requires Python 3.9 or newer.

```bash
git clone https://github.com/jayd409/email-campaign-analytics.git
cd email-campaign-analytics
pip install -r requirements.txt
python main.py
```

Then open `outputs/email_dashboard.html` in a browser.

## Outputs
- `outputs/email_dashboard.html`
- `outputs/data.db` (SQLite database)

## Project structure
```
.gitignore
config.json
main.py
requirements.txt
src/analysis.py
src/charts.py
src/config.py
src/data.py
src/database.py
src/nlp.py
src/utils.py
```

## Tech stack
Python, pandas, NumPy, SQLite, Matplotlib, Seaborn

## Author
Jay Desai · [desai.p.jay@gmail.com](mailto:desai.p.jay@gmail.com) · [Portfolio](https://jayd409.github.io) · [GitHub](https://github.com/jayd409)
