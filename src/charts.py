import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))
from utils import save_html

def chart_monthly_open_trend(df):
    fig, ax = plt.subplots(figsize=(11, 5))
    df_copy = df.copy()
    df_copy['month'] = df_copy['date'].dt.to_period('M')
    monthly = df_copy.pivot_table(values='open_rate', index='month', columns='type', aggfunc='mean')
    for col in monthly.columns:
        ax.plot(range(len(monthly)), monthly[col].values, marker='o', label=col)
    ax.set_xlabel('Period')
    ax.set_ylabel('Open Rate')
    ax.set_title('Monthly Open Rate Trend by Campaign Type')
    ax.legend()
    ax.grid(True, alpha=0.3)
    return fig

def chart_click_vs_open(df):
    fig, ax = plt.subplots(figsize=(10, 6))
    colors = {'Newsletter': 'blue', 'Promo': 'red', 'Drip': 'green', 'Re-engagement': 'orange'}
    for ctype in df['type'].unique():
        subset = df[df['type'] == ctype]
        ax.scatter(subset['open_rate'], subset['click_rate'], label=ctype,
                  s=50, alpha=0.6, color=colors.get(ctype, 'gray'))
    ax.set_xlabel('Open Rate')
    ax.set_ylabel('Click Rate')
    ax.set_title('Click Rate vs Open Rate by Campaign Type')
    ax.legend()
    ax.grid(True, alpha=0.3)
    return fig

def chart_revenue_by_type(df):
    fig, ax = plt.subplots(figsize=(10, 5))
    revenue_by_type = df.groupby('type')['revenue_generated'].sum().sort_values()
    ax.barh(revenue_by_type.index, revenue_by_type.values, color='steelblue')
    ax.set_xlabel('Total Revenue ($)')
    ax.set_title('Revenue by Campaign Type')
    return fig

def chart_effectiveness_dist(df):
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.hist(df['effectiveness_score'], bins=20, color='teal', alpha=0.7, edgecolor='black')
    ax.set_xlabel('Effectiveness Score')
    ax.set_ylabel('Frequency')
    ax.set_title('Subject Line Effectiveness Score Distribution')
    ax.axvline(df['effectiveness_score'].mean(), color='red', linestyle='--',
              label=f"Mean: {df['effectiveness_score'].mean():.1f}")
    ax.legend()
    return fig

def chart_top_revenue(df):
    fig, ax = plt.subplots(figsize=(10, 6))
    top = df.nlargest(10, 'revenue_generated')
    ax.barh(range(len(top)), top['revenue_generated'].values, color='darkgreen')
    ax.set_yticks(range(len(top)))
    ax.set_yticklabels([f"Campaign {i+1}" for i in range(len(top))])
    ax.set_xlabel('Revenue ($)')
    ax.set_title('Top 10 Campaigns by Revenue')
    return fig

def chart_monthly_heatmap(df):
    df_copy = df.copy()
    df_copy['month'] = df_copy['date'].dt.month
    heatmap_data = df_copy.pivot_table(values='open_rate', index='month',
                                       columns='type', aggfunc='mean')
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.heatmap(heatmap_data, annot=True, fmt='.2f', cmap='YlGnBu', ax=ax,
               cbar_kws={'label': 'Open Rate'})
    ax.set_xlabel('Campaign Type')
    ax.set_ylabel('Month')
    ax.set_title('Open Rate Heatmap (Month vs Campaign Type)')
    return fig

def build_dashboard(df):
    charts = [
        ('Monthly Open Rate Trend', chart_monthly_open_trend(df)),
        ('Click vs Open Rate', chart_click_vs_open(df)),
        ('Revenue by Campaign Type', chart_revenue_by_type(df)),
        ('Subject Effectiveness Score Distribution', chart_effectiveness_dist(df)),
        ('Top 10 Campaigns by Revenue', chart_top_revenue(df)),
        ('Open Rate Heatmap', chart_monthly_heatmap(df)),
    ]

    top_campaigns = df.nlargest(3, 'revenue_generated')
    kpis = [
        ('Total Campaigns', len(df)),
        ('Avg Open Rate', f"{df['open_rate'].mean()*100:.1f}%"),
        ('Total Revenue', f"${df['revenue_generated'].sum():,.0f}"),
        ('Top Campaign by Revenue', top_campaigns.iloc[0]['name'].replace('_', ' · ')),
    ]

    save_html(charts, 'Email Campaign Analytics Dashboard', kpis,
             'outputs/email_dashboard.html')
