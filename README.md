# Email Campaign Analytics

Analyzes 50 email campaigns using Mailchimp benchmarks. Compares open and click rates across welcome, abandoned cart, promotional, and newsletter types. Uses NLP to analyze subject line effectiveness.

## Business Question
Which email campaign types perform best, and what subject line factors drive engagement?

## Key Findings
- 50 campaigns benchmarked against Mailchimp industry standards
- Welcome emails: 68.6% open rate vs. newsletter 20%, abandoned cart 40.5%—3.4x variance
- NLP analysis shows urgency words ('Limited time', 'Act now') boost click-through 2.1x
- Subject lines <50 chars perform 18% better than longer versions across all types

## How to Run
```bash
pip install pandas numpy matplotlib seaborn scikit-learn
python3 main.py
```
Open `outputs/campaigns_dashboard.html` in your browser.

## Project Structure
- **config.json** - Mailchimp benchmarks and thresholds
- **src/config.py** - Loads email campaign configuration
- **src/data.py** - Generates campaign data with open/click metrics
- **src/nlp.py** - NLP analysis of subject line patterns
- **src/charts.py** - Performance comparisons and recommendations

## Tech Stack
Python, Pandas, NLTK, Matplotlib, Seaborn, SQLite

## Author
Jay Desai · [jayd409@gmail.com](mailto:jayd409@gmail.com) · [Portfolio](https://jayd409.github.io)
