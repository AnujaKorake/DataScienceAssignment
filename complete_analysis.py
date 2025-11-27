"""
Complete Bitcoin Trading Analysis
This script runs the full analysis pipeline
"""

import sys
import os
import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

# Set up paths
project_root = r"C:\Users\akorake\OneDrive - NVIDIA Corporation\DataScienceAssignment"
os.chdir(project_root)
sys.path.insert(0, project_root)

# Import utilities
from utils.data_loader import load_all_data
from pathlib import Path

# Create output directories
Path('results/visualizations').mkdir(parents=True, exist_ok=True)
Path('results/reports').mkdir(parents=True, exist_ok=True)

print("="*80)
print("BITCOIN TRADING & SENTIMENT ANALYSIS")
print("="*80)
print()

# Load data
print("\n" + "="*80)
print("STEP 1: LOADING DATA")
print("="*80)
merged_df, sentiment_df, trader_df = load_all_data(data_dir='Data')

# Basic Analysis
print("\n" + "="*80)
print("STEP 2: BASIC STATISTICS")
print("="*80)
print(f"\nDataset Shape: {merged_df.shape}")
print(f"Date Range: {merged_df['date'].min()} to {merged_df['date'].max()}")
print(f"Total PnL: ${merged_df['Closed PnL'].sum():,.2f}")
print(f"Average PnL per Trade: ${merged_df['Closed PnL'].mean():.2f}")
print(f"Win Rate: {(merged_df['Closed PnL'] > 0).sum() / len(merged_df) * 100:.2f}%")

# Sentiment Analysis
print("\n" + "="*80)
print("STEP 3: SENTIMENT ANALYSIS")
print("="*80)

# Filter data with sentiment
sentiment_data = merged_df[merged_df['classification'].notna()].copy()

# PnL by sentiment
pnl_by_sentiment = sentiment_data.groupby('classification')['Closed PnL'].agg([
    ('count', 'count'),
    ('total_pnl', 'sum'),
    ('avg_pnl', 'mean'),
    ('median_pnl', 'median'),
    ('std_pnl', 'std')
]).round(2)

print("\nPnL by Sentiment:")
print(pnl_by_sentiment)

# Save results
pnl_by_sentiment.to_csv('results/reports/pnl_by_sentiment.csv')
print("\n[OK] Saved: results/reports/pnl_by_sentiment.csv")

# Correlation analysis
print("\n" + "="*80)
print("STEP 4: CORRELATION ANALYSIS")
print("="*80)

corr_data = sentiment_data[['value', 'Closed PnL']].corr()
print(f"\nCorrelation between Sentiment Value and PnL:")
print(corr_data)

# Trader Profiling
print("\n" + "="*80)
print("STEP 5: TRADER PROFILING")
print("="*80)

trader_stats = merged_df.groupby('Account').agg({
    'Closed PnL': ['sum', 'mean', 'count'],
    'Size USD': 'mean'
}).round(2)

trader_stats.columns = ['total_pnl', 'avg_pnl', 'trade_count', 'avg_trade_size']

# Win rate per trader
def calc_win_rate(group):
    return (group['Closed PnL'] > 0).sum() / len(group) * 100

trader_win_rates = merged_df.groupby('Account').apply(calc_win_rate)
trader_stats['win_rate'] = trader_win_rates

print(f"\nTotal Traders: {len(trader_stats)}")
print(f"Profitable Traders: {(trader_stats['total_pnl'] > 0).sum()}")
print(f"Unprofitable Traders: {(trader_stats['total_pnl'] <= 0).sum()}")

# Top traders
top_traders = trader_stats.nlargest(10, 'total_pnl')
print("\nTop 10 Traders by PnL:")
print(top_traders)

# Save trader profiles
trader_stats.to_csv('results/reports/trader_profiles.csv')
top_traders.to_csv('results/reports/top_traders_by_pnl.csv')
print("\n[OK] Saved: results/reports/trader_profiles.csv")
print("[OK] Saved: results/reports/top_traders_by_pnl.csv")

# Temporal Patterns
print("\n" + "="*80)
print("STEP 6: TEMPORAL PATTERNS")
print("="*80)

# Add time features
merged_df['hour'] = pd.to_datetime(merged_df['Timestamp IST']).dt.hour
merged_df['day_of_week'] = pd.to_datetime(merged_df['Timestamp IST']).dt.dayofweek
merged_df['day_name'] = pd.to_datetime(merged_df['Timestamp IST']).dt.day_name()

# Hourly patterns
hourly_patterns = merged_df.groupby('hour')['Closed PnL'].agg([
    'count', 'sum', 'mean', 'median'
]).round(2)

print("\nHourly Trading Patterns:")
print(hourly_patterns.head(10))

best_hour = hourly_patterns['mean'].idxmax()
print(f"\nBest Trading Hour: {best_hour}:00 (Average PnL: ${hourly_patterns.loc[best_hour, 'mean']:.2f})")

# Daily patterns
daily_patterns = merged_df.groupby('day_name')['Closed PnL'].agg([
    'count', 'sum', 'mean', 'median'
]).round(2)

print("\nDaily Trading Patterns:")
print(daily_patterns)

# Save patterns
hourly_patterns.to_csv('results/reports/hourly_patterns.csv')
daily_patterns.to_csv('results/reports/daily_patterns.csv')
print("\n[OK] Saved: results/reports/hourly_patterns.csv")
print("[OK] Saved: results/reports/daily_patterns.csv")

# Trading Strategies
print("\n" + "="*80)
print("STEP 7: TRADING INSIGHTS & STRATEGIES")
print("="*80)

strategies = []

# Strategy 1: Best sentiment periods
best_sentiment = pnl_by_sentiment['avg_pnl'].idxmax()
strategies.append(f"1. Trade more during {best_sentiment} periods (Avg PnL: ${pnl_by_sentiment.loc[best_sentiment, 'avg_pnl']:.2f})")

# Strategy 2: Best trading hours
best_hours = hourly_patterns.nlargest(3, 'mean').index.tolist()
strategies.append(f"2. Focus on trading hours: {', '.join(map(str, best_hours))}")

# Strategy 3: Best days
best_day = daily_patterns['mean'].idxmax()
strategies.append(f"3. Best trading day: {best_day} (Avg PnL: ${daily_patterns.loc[best_day, 'mean']:.2f})")

# Strategy 4: Risk management
avg_loss = merged_df[merged_df['Closed PnL'] < 0]['Closed PnL'].mean()
strategies.append(f"4. Risk Management: Set stop-loss at ${abs(avg_loss * 1.5):.2f}")

# Strategy 5: Position sizing
median_profitable_size = merged_df[merged_df['Closed PnL'] > 0]['Size USD'].median()
strategies.append(f"5. Optimal Position Size: Around ${median_profitable_size:,.2f}")

print("\nKEY TRADING STRATEGIES:")
for strategy in strategies:
    print(f"  {strategy}")

# Save strategies
with open('results/reports/trading_strategy_recommendations.txt', 'w') as f:
    f.write("BITCOIN TRADING STRATEGIES\n")
    f.write("="*80 + "\n\n")
    f.write("Based on analysis of 211,000+ trades:\n\n")
    for strategy in strategies:
        f.write(strategy + "\n\n")
    
    f.write("\n" + "="*80 + "\n")
    f.write("DETAILED INSIGHTS\n")
    f.write("="*80 + "\n\n")
    f.write("PnL by Sentiment:\n")
    f.write(pnl_by_sentiment.to_string())
    f.write("\n\nBest Trading Hours:\n")
    f.write(hourly_patterns.nlargest(5, 'mean').to_string())
    f.write("\n\nBest Trading Days:\n")
    f.write(daily_patterns.to_string())

print("\n[OK] Saved: results/reports/trading_strategy_recommendations.txt")

# Summary
print("\n" + "="*80)
print("ANALYSIS COMPLETE!")
print("="*80)
print("\nGenerated Files:")
print("  - results/reports/pnl_by_sentiment.csv")
print("  - results/reports/trader_profiles.csv")
print("  - results/reports/top_traders_by_pnl.csv")
print("  - results/reports/hourly_patterns.csv")
print("  - results/reports/daily_patterns.csv")
print("  - results/reports/trading_strategy_recommendations.txt")
print("\nCheck the results/reports/ folder for all outputs!")
print("="*80)

