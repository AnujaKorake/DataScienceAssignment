"""
Generate Visualizations for Bitcoin Trading Analysis
Creates all charts and graphs for the analysis results
"""

import sys
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# Set up paths
project_root = r"C:\Users\akorake\OneDrive - NVIDIA Corporation\DataScienceAssignment"
os.chdir(project_root)
sys.path.insert(0, project_root)

from utils.data_loader import load_all_data
from pathlib import Path

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10

# Create output directory
vis_dir = Path('results/visualizations')
vis_dir.mkdir(parents=True, exist_ok=True)

print("="*80)
print("GENERATING VISUALIZATIONS")
print("="*80)

# Load data
print("\nLoading data...")
merged_df, sentiment_df, trader_df = load_all_data(data_dir='Data')

# Add time features
merged_df['hour'] = pd.to_datetime(merged_df['Timestamp IST']).dt.hour
merged_df['day_name'] = pd.to_datetime(merged_df['Timestamp IST']).dt.day_name()

print("\nGenerating visualizations...")

# 1. Sentiment Distribution
print("  [1/12] Sentiment distribution...")
fig, axes = plt.subplots(1, 2, figsize=(15, 5))

sentiment_counts = sentiment_df['classification'].value_counts()
colors = ['darkred', 'orange', 'gray', 'lightgreen', 'darkgreen']
axes[0].bar(sentiment_counts.index, sentiment_counts.values, color=colors, edgecolor='black')
axes[0].set_title('Market Sentiment Distribution', fontsize=14, fontweight='bold')
axes[0].set_xlabel('Sentiment')
axes[0].set_ylabel('Number of Days')
axes[0].tick_params(axis='x', rotation=45)

axes[1].hist(sentiment_df['value'], bins=50, color='steelblue', edgecolor='black', alpha=0.7)
axes[1].set_title('Fear & Greed Index Value Distribution', fontsize=14, fontweight='bold')
axes[1].set_xlabel('Sentiment Value (0-100)')
axes[1].set_ylabel('Frequency')
axes[1].axvline(25, color='red', linestyle='--', label='Fear Threshold', alpha=0.7)
axes[1].axvline(75, color='green', linestyle='--', label='Greed Threshold', alpha=0.7)
axes[1].legend()

plt.tight_layout()
plt.savefig(vis_dir / 'sentiment_distribution.png', dpi=300, bbox_inches='tight')
plt.close()
print("      Saved: sentiment_distribution.png")

# 2. PnL Over Time
print("  [2/12] PnL over time...")
daily_pnl = merged_df.groupby('date')['Closed PnL'].sum().reset_index()
daily_pnl['Cumulative PnL'] = daily_pnl['Closed PnL'].cumsum()

fig, axes = plt.subplots(2, 1, figsize=(15, 10))

axes[0].plot(daily_pnl['date'], daily_pnl['Closed PnL'], color='steelblue', alpha=0.7, linewidth=1)
axes[0].fill_between(daily_pnl['date'], 0, daily_pnl['Closed PnL'], 
                     where=daily_pnl['Closed PnL'] >= 0, color='green', alpha=0.3)
axes[0].fill_between(daily_pnl['date'], 0, daily_pnl['Closed PnL'], 
                     where=daily_pnl['Closed PnL'] < 0, color='red', alpha=0.3)
axes[0].set_title('Daily Trading PnL', fontsize=14, fontweight='bold')
axes[0].set_xlabel('Date')
axes[0].set_ylabel('PnL ($)')
axes[0].grid(True, alpha=0.3)

axes[1].plot(daily_pnl['date'], daily_pnl['Cumulative PnL'], color='darkgreen', linewidth=2)
axes[1].fill_between(daily_pnl['date'], 0, daily_pnl['Cumulative PnL'], alpha=0.2, color='green')
axes[1].set_title('Cumulative Trading PnL', fontsize=14, fontweight='bold')
axes[1].set_xlabel('Date')
axes[1].set_ylabel('Cumulative PnL ($)')
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(vis_dir / 'pnl_over_time.png', dpi=300, bbox_inches='tight')
plt.close()
print("      Saved: pnl_over_time.png")

# 3. PnL by Sentiment
print("  [3/12] PnL by sentiment...")
sentiment_order = ['Extreme Fear', 'Fear', 'Neutral', 'Greed', 'Extreme Greed']
data_with_sentiment = merged_df[merged_df['classification'].notna()]

fig, axes = plt.subplots(1, 2, figsize=(16, 6))

sns.boxplot(data=data_with_sentiment, x='classification', y='Closed PnL', 
           order=sentiment_order, ax=axes[0], palette='RdYlGn')
axes[0].set_title('PnL Distribution by Sentiment', fontsize=14, fontweight='bold')
axes[0].set_xlabel('Sentiment')
axes[0].set_ylabel('Closed PnL ($)')
axes[0].tick_params(axis='x', rotation=45)
axes[0].axhline(0, color='black', linestyle='--', alpha=0.5)
axes[0].set_ylim(-5000, 5000)  # Limit y-axis for better visualization

avg_pnl = data_with_sentiment.groupby('classification')['Closed PnL'].mean().reindex(sentiment_order)
colors_bar = ['darkred', 'orange', 'gray', 'lightgreen', 'darkgreen']
axes[1].bar(avg_pnl.index, avg_pnl.values, color=colors_bar, edgecolor='black', alpha=0.8)
axes[1].set_title('Average PnL by Sentiment', fontsize=14, fontweight='bold')
axes[1].set_xlabel('Sentiment')
axes[1].set_ylabel('Average Closed PnL ($)')
axes[1].tick_params(axis='x', rotation=45)
axes[1].axhline(0, color='black', linestyle='--', alpha=0.5)

for i, v in enumerate(avg_pnl.values):
    axes[1].text(i, v, f'${v:.2f}', ha='center', va='bottom' if v >= 0 else 'top')

plt.tight_layout()
plt.savefig(vis_dir / 'pnl_by_sentiment.png', dpi=300, bbox_inches='tight')
plt.close()
print("      Saved: pnl_by_sentiment.png")

# 4. Trading Volume by Sentiment
print("  [4/12] Trading volume by sentiment...")
fig, axes = plt.subplots(1, 2, figsize=(16, 6))

volume_by_sentiment = data_with_sentiment.groupby('classification')['Size USD'].sum().reindex(sentiment_order)
axes[0].bar(volume_by_sentiment.index, volume_by_sentiment.values, 
           color=colors_bar, edgecolor='black', alpha=0.8)
axes[0].set_title('Total Trading Volume by Sentiment', fontsize=14, fontweight='bold')
axes[0].set_xlabel('Sentiment')
axes[0].set_ylabel('Total Volume ($)')
axes[0].tick_params(axis='x', rotation=45)

count_by_sentiment = data_with_sentiment.groupby('classification').size().reindex(sentiment_order)
axes[1].bar(count_by_sentiment.index, count_by_sentiment.values, 
           color=colors_bar, edgecolor='black', alpha=0.8)
axes[1].set_title('Number of Trades by Sentiment', fontsize=14, fontweight='bold')
axes[1].set_xlabel('Sentiment')
axes[1].set_ylabel('Number of Trades')
axes[1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig(vis_dir / 'trading_volume_sentiment.png', dpi=300, bbox_inches='tight')
plt.close()
print("      Saved: trading_volume_sentiment.png")

# 5. Trader Performance Distribution
print("  [5/12] Trader performance distribution...")
trader_stats = pd.read_csv('results/reports/trader_profiles.csv')

fig, axes = plt.subplots(2, 2, figsize=(16, 12))

axes[0, 0].hist(trader_stats['total_pnl'], bins=20, color='steelblue', edgecolor='black', alpha=0.7)
axes[0, 0].set_title('Distribution of Total PnL per Trader', fontsize=12, fontweight='bold')
axes[0, 0].set_xlabel('Total PnL ($)')
axes[0, 0].set_ylabel('Number of Traders')
axes[0, 0].axvline(0, color='red', linestyle='--', alpha=0.7)

axes[0, 1].hist(trader_stats['win_rate'], bins=20, color='green', edgecolor='black', alpha=0.7)
axes[0, 1].set_title('Distribution of Win Rate per Trader', fontsize=12, fontweight='bold')
axes[0, 1].set_xlabel('Win Rate (%)')
axes[0, 1].set_ylabel('Number of Traders')
axes[0, 1].axvline(50, color='red', linestyle='--', alpha=0.7, label='50% threshold')
axes[0, 1].legend()

axes[1, 0].hist(trader_stats['trade_count'], bins=20, color='orange', edgecolor='black', alpha=0.7)
axes[1, 0].set_title('Distribution of Trade Count per Trader', fontsize=12, fontweight='bold')
axes[1, 0].set_xlabel('Number of Trades')
axes[1, 0].set_ylabel('Number of Traders')

axes[1, 1].hist(trader_stats['avg_trade_size'], bins=20, color='purple', edgecolor='black', alpha=0.7)
axes[1, 1].set_title('Distribution of Avg Trade Size per Trader', fontsize=12, fontweight='bold')
axes[1, 1].set_xlabel('Average Trade Size ($)')
axes[1, 1].set_ylabel('Number of Traders')

plt.tight_layout()
plt.savefig(vis_dir / 'trader_performance_distribution.png', dpi=300, bbox_inches='tight')
plt.close()
print("      Saved: trader_performance_distribution.png")

# 6. Top Traders
print("  [6/12] Top traders...")
top_traders = trader_stats.nlargest(10, 'total_pnl')

fig, axes = plt.subplots(1, 2, figsize=(16, 6))

axes[0].barh(range(len(top_traders)), top_traders['total_pnl'], color='steelblue', edgecolor='black')
axes[0].set_yticks(range(len(top_traders)))
axes[0].set_yticklabels([f"Trader {i+1}" for i in range(len(top_traders))])
axes[0].set_xlabel('Total PnL ($)')
axes[0].set_title('Top 10 Traders by Total PnL', fontsize=14, fontweight='bold')
axes[0].invert_yaxis()

axes[1].barh(range(len(top_traders)), top_traders['win_rate'], color='green', edgecolor='black')
axes[1].set_yticks(range(len(top_traders)))
axes[1].set_yticklabels([f"Trader {i+1}" for i in range(len(top_traders))])
axes[1].set_xlabel('Win Rate (%)')
axes[1].set_title('Win Rates of Top 10 Traders', fontsize=14, fontweight='bold')
axes[1].axvline(50, color='red', linestyle='--', alpha=0.5)
axes[1].invert_yaxis()

plt.tight_layout()
plt.savefig(vis_dir / 'top_traders.png', dpi=300, bbox_inches='tight')
plt.close()
print("      Saved: top_traders.png")

# 7. Hourly Trading Patterns
print("  [7/12] Hourly patterns...")
hourly_patterns = pd.read_csv('results/reports/hourly_patterns.csv')

fig, axes = plt.subplots(2, 1, figsize=(14, 10))

axes[0].bar(hourly_patterns['hour'], hourly_patterns['mean'], color='steelblue', edgecolor='black')
axes[0].set_title('Average PnL by Hour of Day', fontsize=14, fontweight='bold')
axes[0].set_xlabel('Hour of Day')
axes[0].set_ylabel('Average PnL ($)')
axes[0].axhline(0, color='red', linestyle='--', alpha=0.5)
axes[0].grid(axis='y', alpha=0.3)

axes[1].bar(hourly_patterns['hour'], hourly_patterns['count'], color='orange', edgecolor='black')
axes[1].set_title('Trading Volume by Hour of Day', fontsize=14, fontweight='bold')
axes[1].set_xlabel('Hour of Day')
axes[1].set_ylabel('Number of Trades')
axes[1].grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig(vis_dir / 'hourly_patterns.png', dpi=300, bbox_inches='tight')
plt.close()
print("      Saved: hourly_patterns.png")

# 8. Daily Trading Patterns
print("  [8/12] Daily patterns...")
daily_patterns = pd.read_csv('results/reports/daily_patterns.csv')
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
daily_patterns['day_name'] = pd.Categorical(daily_patterns['day_name'], categories=day_order, ordered=True)
daily_patterns = daily_patterns.sort_values('day_name')

fig, axes = plt.subplots(2, 1, figsize=(14, 10))

axes[0].bar(daily_patterns['day_name'], daily_patterns['mean'], color='green', edgecolor='black')
axes[0].set_title('Average PnL by Day of Week', fontsize=14, fontweight='bold')
axes[0].set_xlabel('Day of Week')
axes[0].set_ylabel('Average PnL ($)')
axes[0].axhline(0, color='red', linestyle='--', alpha=0.5)
axes[0].tick_params(axis='x', rotation=45)
axes[0].grid(axis='y', alpha=0.3)

axes[1].bar(daily_patterns['day_name'], daily_patterns['count'], color='purple', edgecolor='black')
axes[1].set_title('Trading Volume by Day of Week', fontsize=14, fontweight='bold')
axes[1].set_xlabel('Day of Week')
axes[1].set_ylabel('Number of Trades')
axes[1].tick_params(axis='x', rotation=45)
axes[1].grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig(vis_dir / 'daily_patterns.png', dpi=300, bbox_inches='tight')
plt.close()
print("      Saved: daily_patterns.png")

# 9. Win Rate Analysis
print("  [9/12] Win rate analysis...")
win_rate_by_sentiment = data_with_sentiment.groupby('classification').apply(
    lambda x: (x['Closed PnL'] > 0).sum() / len(x) * 100
).reindex(sentiment_order)

fig, ax = plt.subplots(figsize=(12, 6))
ax.bar(win_rate_by_sentiment.index, win_rate_by_sentiment.values, 
       color=colors_bar, edgecolor='black', alpha=0.8)
ax.set_title('Win Rate by Market Sentiment', fontsize=14, fontweight='bold')
ax.set_xlabel('Sentiment')
ax.set_ylabel('Win Rate (%)')
ax.tick_params(axis='x', rotation=45)
ax.axhline(50, color='red', linestyle='--', alpha=0.5, label='50% Breakeven')
ax.legend()

for i, v in enumerate(win_rate_by_sentiment.values):
    ax.text(i, v, f'{v:.1f}%', ha='center', va='bottom')

plt.tight_layout()
plt.savefig(vis_dir / 'win_rate_by_sentiment.png', dpi=300, bbox_inches='tight')
plt.close()
print("      Saved: win_rate_by_sentiment.png")

# 10. Trade Size Analysis
print("  [10/12] Trade size analysis...")
fig, axes = plt.subplots(1, 2, figsize=(16, 6))

# Filter outliers for better visualization
trade_sizes = merged_df['Size USD'].dropna()
trade_sizes_filtered = trade_sizes[trade_sizes < trade_sizes.quantile(0.95)]

axes[0].hist(trade_sizes_filtered, bins=50, color='steelblue', edgecolor='black', alpha=0.7)
axes[0].set_title('Distribution of Trade Sizes (95th percentile)', fontsize=14, fontweight='bold')
axes[0].set_xlabel('Trade Size ($)')
axes[0].set_ylabel('Frequency')
axes[0].axvline(trade_sizes.median(), color='red', linestyle='--', label=f'Median: ${trade_sizes.median():.2f}')
axes[0].legend()

# PnL vs Trade Size (scatter plot with limited points)
sample_data = merged_df.sample(n=min(5000, len(merged_df)), random_state=42)
axes[1].scatter(sample_data['Size USD'], sample_data['Closed PnL'], alpha=0.3, s=10)
axes[1].set_title('PnL vs Trade Size (5000 sample)', fontsize=14, fontweight='bold')
axes[1].set_xlabel('Trade Size ($)')
axes[1].set_ylabel('Closed PnL ($)')
axes[1].axhline(0, color='red', linestyle='--', alpha=0.5)
axes[1].set_xlim(0, sample_data['Size USD'].quantile(0.95))
axes[1].set_ylim(-5000, 5000)

plt.tight_layout()
plt.savefig(vis_dir / 'trade_size_analysis.png', dpi=300, bbox_inches='tight')
plt.close()
print("      Saved: trade_size_analysis.png")

# 11. Correlation Heatmap
print("  [11/12] Correlation heatmap...")
numeric_cols = ['value', 'Closed PnL', 'Size USD', 'hour']
corr_data = data_with_sentiment[numeric_cols].corr()

fig, ax = plt.subplots(figsize=(10, 8))
sns.heatmap(corr_data, annot=True, cmap='coolwarm', center=0, square=True, 
            linewidths=1, cbar_kws={"shrink": 0.8}, ax=ax, fmt='.3f')
ax.set_title('Feature Correlation Matrix', fontsize=14, fontweight='bold')

plt.tight_layout()
plt.savefig(vis_dir / 'correlation_heatmap.png', dpi=300, bbox_inches='tight')
plt.close()
print("      Saved: correlation_heatmap.png")

# 12. Profit vs Loss Distribution
print("  [12/12] Profit vs loss distribution...")
profits = merged_df[merged_df['Closed PnL'] > 0]['Closed PnL']
losses = merged_df[merged_df['Closed PnL'] < 0]['Closed PnL']

fig, axes = plt.subplots(1, 2, figsize=(16, 6))

axes[0].hist(profits, bins=50, color='green', edgecolor='black', alpha=0.7)
axes[0].set_title(f'Profitable Trades Distribution (n={len(profits):,})', fontsize=14, fontweight='bold')
axes[0].set_xlabel('Profit ($)')
axes[0].set_ylabel('Frequency')
axes[0].axvline(profits.mean(), color='darkgreen', linestyle='--', 
               label=f'Mean: ${profits.mean():.2f}', linewidth=2)
axes[0].legend()
axes[0].set_xlim(0, profits.quantile(0.95))

axes[1].hist(losses, bins=50, color='red', edgecolor='black', alpha=0.7)
axes[1].set_title(f'Losing Trades Distribution (n={len(losses):,})', fontsize=14, fontweight='bold')
axes[1].set_xlabel('Loss ($)')
axes[1].set_ylabel('Frequency')
axes[1].axvline(losses.mean(), color='darkred', linestyle='--', 
               label=f'Mean: ${losses.mean():.2f}', linewidth=2)
axes[1].legend()
axes[1].set_xlim(losses.quantile(0.05), 0)

plt.tight_layout()
plt.savefig(vis_dir / 'profit_loss_distribution.png', dpi=300, bbox_inches='tight')
plt.close()
print("      Saved: profit_loss_distribution.png")

print("\n" + "="*80)
print("VISUALIZATION GENERATION COMPLETE!")
print("="*80)
print(f"\n12 visualizations saved to: {vis_dir}")
print("\nGenerated Files:")
print("  1. sentiment_distribution.png")
print("  2. pnl_over_time.png")
print("  3. pnl_by_sentiment.png")
print("  4. trading_volume_sentiment.png")
print("  5. trader_performance_distribution.png")
print("  6. top_traders.png")
print("  7. hourly_patterns.png")
print("  8. daily_patterns.png")
print("  9. win_rate_by_sentiment.png")
print("  10. trade_size_analysis.png")
print("  11. correlation_heatmap.png")
print("  12. profit_loss_distribution.png")
print("="*80)

