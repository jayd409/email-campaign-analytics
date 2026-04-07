import re
import numpy as np
import pandas as pd

POWER_WORDS = ['exclusive', 'limited', 'free', 'save', 'new', 'you', 'your',
               'now', 'today', 'deal', 'offer', 'secret', 'revealed']
SPAM_WORDS = ['guaranteed', 'winner', 'cash prize', 'act now', 'click here',
              'buy now', 'earn money']

def score_subject(subject):
    if not subject:
        return 0.0, []

    s = subject.lower()
    hits = [w for w in POWER_WORDS if w in s]
    spam = [w for w in SPAM_WORDS if w in s]
    word_count = len(s.split())
    has_num = bool(re.search(r'\d', s))
    has_q = s.strip().endswith('?')

    score = (
        50
        + len(hits) * 8
        - len(spam) * 12
        + (5 if has_num else 0)
        + (5 if has_q else 0)
        - max(0, word_count - 9) * 3
    )
    return round(min(100, max(0, score)), 1), hits

def analyze_subjects(df):
    df = df.copy()
    results = [score_subject(s) for s in df['subject_line']]
    df['effectiveness_score'] = [r[0] for r in results]
    df['power_words'] = [','.join(r[1]) for r in results]
    return df
