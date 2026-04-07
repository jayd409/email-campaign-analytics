import pandas as pd
import numpy as np

def by_campaign_type(df):
    return df.groupby('type').agg({
        'open_rate': 'mean',
        'click_rate': 'mean',
        'revenue_generated': 'sum'
    }).reset_index().round(4)

def monthly_trend(df):
    df = df.copy()
    df['month'] = df['date'].dt.to_period('M')
    return df.pivot_table(
        values='open_rate',
        index='month',
        columns='type',
        aggfunc='mean'
    )

def top_campaigns(df, n=10):
    return df.nlargest(n, 'revenue_generated')[
        ['campaign_id', 'name', 'type', 'open_rate', 'click_rate', 'revenue_generated']
    ]

def bottom_campaigns(df, n=10):
    return df.nsmallest(n, 'open_rate')[
        ['campaign_id', 'name', 'type', 'open_rate', 'click_rate', 'revenue_generated']
    ]

def correlation_analysis(df):
    return df[['effectiveness_score', 'open_rate', 'click_rate']].corr()

def monthly_heatmap_data(df):
    df = df.copy()
    df['month'] = df['date'].dt.month
    return df.pivot_table(
        values='open_rate',
        index='month',
        columns='type',
        aggfunc='mean'
    )
