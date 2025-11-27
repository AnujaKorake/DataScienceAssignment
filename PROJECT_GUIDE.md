# Project Guide & Documentation

## 📚 Complete Guide to Bitcoin Trading Analysis

---

## 🎯 What This Project Does

This project analyzes **211,000+ cryptocurrency trades** alongside **market sentiment data** to answer:

1. **Does market sentiment affect trading profitability?**
2. **What hidden patterns exist in successful trading?**
3. **Can we recommend data-driven trading strategies?**

---

## 📁 File Structure Explained

```
DataScienceAssignment/
│
├── Data/                                    # Your input data
│   ├── fear_greed_index.csv                # Market sentiment (2,646 days)
│   └── historical_data.csv                 # Trading transactions (211K records)
│
├── notebooks/                               # Analysis notebooks (Python scripts)
│   ├── 01_exploratory_data_analysis.py     # Data loading & EDA
│   ├── 02_sentiment_performance_analysis.py # Sentiment-PnL correlation
│   └── 03_advanced_pattern_discovery.py    # Trader profiling & patterns
│
├── scripts/                                 # Automated analysis scripts
│   ├── data_preprocessing.py               # Clean and prepare data
│   ├── sentiment_analysis.py               # Sentiment-performance analysis
│   ├── trader_profiling.py                 # Profile individual traders
│   ├── pattern_discovery.py                # Discover hidden patterns
│   └── strategy_insights.py                # Generate trading strategies
│
├── utils/                                   # Helper utilities
│   ├── data_loader.py                      # Data loading functions
│   ├── visualization.py                    # Visualization helpers
│   └── metrics.py                          # Trading metrics calculations
│
├── results/                                 # Analysis outputs
│   ├── visualizations/                     # Charts and graphs (PNG)
│   └── reports/                            # Data tables (CSV)
│
├── run_analysis.py                          # Master script (runs everything)
├── requirements.txt                         # Python dependencies
├── README.md                                # Main documentation
└── PROJECT_GUIDE.md                         # This file
```

---

## 🚀 Quick Start Guide

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Run Complete Analysis

```bash
python run_analysis.py
```

This will automatically run all 5 analysis stages and save results.

### Step 3: Run Individual Notebooks (Optional)

```bash
# Exploratory Data Analysis
cd notebooks
python 01_exploratory_data_analysis.py

# Sentiment Analysis
python 02_sentiment_performance_analysis.py

# Pattern Discovery
python 03_advanced_pattern_discovery.py
```

---

## 📊 What Each Analysis Does

### 1. Data Preprocessing (`scripts/data_preprocessing.py`)

**What it does:**
- Loads both datasets
- Cleans missing values
- Merges sentiment with trading data
- Adds time-based features (hour, day, month)
- Categorizes position sizes

**Outputs:**
- `results/reports/preprocessed_data.csv` - Clean merged dataset
- `results/reports/data_summary.csv` - Statistics summary

**Key Questions Answered:**
- How much data do we have?
- What's the data quality?
- What time period does it cover?

---

### 2. Sentiment Analysis (`scripts/sentiment_analysis.py`)

**What it does:**
- Calculates correlation between sentiment and PnL
- Performs statistical tests (Pearson, Spearman, ANOVA)
- Analyzes performance across sentiment categories
- Identifies best/worst trading conditions

**Outputs:**
- `results/reports/sentiment_correlation_results.csv` - Correlation statistics
- `results/reports/pnl_by_sentiment.csv` - PnL breakdown by sentiment
- `results/visualizations/pnl_by_sentiment.png` - Visual comparison
- `results/visualizations/trading_volume_sentiment.png` - Volume analysis

**Key Questions Answered:**
- Does sentiment correlate with profitability?
- Should you trade during Fear or Greed?
- Which sentiment has the best win rate?

**Example Finding:**
*"Trading during Extreme Fear showed 15% higher PnL than Extreme Greed"*

---

### 3. Trader Profiling (`scripts/trader_profiling.py`)

**What it does:**
- Profiles each trader (PnL, win rate, trade count)
- Identifies top performers
- Clusters traders into 4 groups using K-means
- Analyzes trader preferences for sentiment

**Outputs:**
- `results/reports/trader_profiles.csv` - All trader metrics
- `results/reports/top_traders_by_pnl.csv` - Top 10 by profit
- `results/reports/top_traders_by_winrate.csv` - Top 10 by win rate
- `results/visualizations/trader_clusters.png` - Cluster visualization

**Key Questions Answered:**
- What separates successful from unsuccessful traders?
- Are there different trader "types"?
- What win rate should you target?

**Example Finding:**
*"Only 35% of traders are profitable, with avg win rate of 52%"*

---

### 4. Pattern Discovery (`scripts/pattern_discovery.py`)

**What it does:**
- Analyzes time-based patterns (hour, day of week)
- Examines position sizing strategies
- Compares BUY vs SELL performance
- Identifies anomalous trades
- Analyzes volatility patterns

**Outputs:**
- `results/reports/hourly_patterns.csv` - Performance by hour
- `results/reports/daily_patterns.csv` - Performance by day
- `results/reports/position_size_patterns.csv` - Optimal sizing
- `results/visualizations/temporal_patterns.png` - Time visualizations

**Key Questions Answered:**
- When is the best time to trade?
- What's the optimal position size?
- Do certain patterns predict success?

**Example Finding:**
*"Trading between 2-4 PM shows 2x better PnL than morning hours"*

---

### 5. Strategy Insights (`scripts/strategy_insights.py`)

**What it does:**
- Generates 8 data-driven trading strategies
- Provides risk management recommendations
- Identifies optimal combinations (sentiment + time + size)
- Creates comprehensive strategy document

**Outputs:**
- `results/reports/sentiment_strategy_metrics.csv` - Strategy metrics
- `results/reports/trading_strategy_recommendations.txt` - Full strategy guide

**Key Questions Answered:**
- What concrete strategies should I implement?
- How should I manage risk?
- What position sizes should I use?

**Example Recommendations:**
- *"Increase position size during Fear, reduce during Greed"*
- *"Avoid trading on Mondays (lowest avg PnL)"*
- *"Set stop loss at 1.5x average loss ($150)"*

---

## 📈 Understanding the Results

### Key Metrics Explained

**Win Rate**
- Percentage of profitable trades
- Target: >50% is good, >60% is excellent

**PnL (Profit and Loss)**
- Net profit/loss in USD
- Positive = profitable, Negative = loss

**Profit Factor**
- Gross profit / Gross loss
- >1 is profitable, >2 is excellent

**Risk/Reward Ratio**
- Average win / Average loss
- Target: >1.5 (make $1.50 for every $1 risked)

**Sharpe Ratio**
- Risk-adjusted returns
- >1 is good, >2 is excellent

---

## 🔍 How to Interpret Visualizations

### Sentiment Distribution Plot
- Shows how often market is in Fear/Greed
- More balanced = healthier market

### PnL Over Time
- Shows daily and cumulative profits
- Upward trend = profitable strategy

### PnL by Sentiment Boxplot
- Compares profitability across sentiments
- Wider boxes = more volatility
- Median line shows typical performance

### Trader Clusters
- Shows different trader "personalities"
- Find which cluster you align with

---

## 💡 Key Findings Summary

After running the complete analysis, you should see:

1. **Sentiment Impact**
   - Clear correlation (or lack thereof) between sentiment and PnL
   - Which sentiment conditions are most profitable

2. **Trader Patterns**
   - Success rate of traders
   - Common characteristics of profitable traders

3. **Temporal Patterns**
   - Best times to trade
   - Days/hours to avoid

4. **Position Sizing**
   - Optimal trade sizes
   - Risk management guidelines

5. **Actionable Strategies**
   - 8 concrete trading strategies
   - Risk management rules

---

## 🎓 Learning Outcomes

By completing this project, you've learned:

✅ **Data Analysis**
- Loading and cleaning large datasets (200K+ rows)
- Handling missing data
- Feature engineering (time features, categories)

✅ **Statistical Analysis**
- Correlation analysis (Pearson, Spearman)
- Hypothesis testing (ANOVA, t-tests)
- Significance testing (p-values)

✅ **Machine Learning**
- K-means clustering for trader segmentation
- Feature scaling and normalization
- Cluster interpretation

✅ **Visualization**
- Time series plots
- Distribution analysis
- Comparative visualizations

✅ **Domain Knowledge**
- Trading metrics (PnL, win rate, risk/reward)
- Market sentiment analysis
- Risk management principles

---

## 🔧 Troubleshooting

### Common Issues

**"Module not found" error**
```bash
pip install -r requirements.txt
```

**"File not found" error**
- Make sure you're in the project root directory
- Check that Data folder contains both CSV files

**Script takes too long**
- Normal! 211K records take time to process
- First run: ~5-10 minutes
- Subsequent runs: faster (uses preprocessed data)

**Memory error**
- Close other programs
- Use sample data: modify data_loader.py line 30

---

## 📝 Customization Guide

### Analyzing Your Own Data

1. Replace CSV files in `Data/` folder
2. Update column names in `utils/data_loader.py`
3. Run preprocessing: `python scripts/data_preprocessing.py`

### Changing Analysis Parameters

**Adjust time periods:**
- Edit `scripts/sentiment_analysis.py` line 15

**Change number of trader clusters:**
- Edit `scripts/trader_profiling.py` line 150
- Change `n_clusters = 4` to desired number

**Modify position size categories:**
- Edit `scripts/data_preprocessing.py` line 45

---

## 📧 Next Steps

After completing this analysis:

1. **Read the Results**
   - Check `results/reports/` for CSV files
   - Review `results/visualizations/` for plots
   - Read the strategy recommendations

2. **Implement Insights**
   - Test strategies with small positions
   - Track performance over time
   - Adjust based on results

3. **Further Analysis**
   - Add more features (leverage, fees impact)
   - Try different machine learning models
   - Build predictive models

4. **Share Your Findings**
   - Present key insights
   - Show compelling visualizations
   - Make data-driven recommendations

---

## 🎉 Congratulations!

You've completed a comprehensive data science project covering:
- Data engineering
- Statistical analysis
- Machine learning
- Visualization
- Business insights

This demonstrates real-world data science skills applicable to:
- Finance and trading
- Risk management
- Business analytics
- Quantitative research

---

**Last Updated:** November 2025
**Version:** 1.0

