# Quick Reference Cheat Sheet

## 🚀 Quick Commands

```bash
# Install everything
pip install -r requirements.txt

# Run complete analysis
python run_analysis.py

# Run individual analyses
python scripts/data_preprocessing.py
python scripts/sentiment_analysis.py
python scripts/trader_profiling.py
python scripts/pattern_discovery.py
python scripts/strategy_insights.py

# Run notebooks
cd notebooks
python 01_exploratory_data_analysis.py
python 02_sentiment_performance_analysis.py
python 03_advanced_pattern_discovery.py
```

---

## 📊 Key Files to Check

**Input Data:**
- `Data/fear_greed_index.csv` - Market sentiment
- `Data/historical_data.csv` - Trading data

**Main Results:**
- `results/reports/preprocessed_data.csv` - Clean merged data
- `results/reports/sentiment_correlation_results.csv` - Correlation stats
- `results/reports/trader_profiles.csv` - All trader metrics
- `results/reports/trading_strategy_recommendations.txt` - Strategies

**Visualizations:**
- `results/visualizations/pnl_by_sentiment.png`
- `results/visualizations/trader_clusters.png`
- `results/visualizations/temporal_patterns.png`

---

## 📈 Key Metrics Reference

| Metric | Good | Excellent | Formula |
|--------|------|-----------|---------|
| Win Rate | >50% | >60% | (Wins / Total) × 100 |
| Profit Factor | >1 | >2 | Gross Profit / Gross Loss |
| Risk/Reward | >1.5 | >2 | Avg Win / Avg Loss |
| Sharpe Ratio | >1 | >2 | Return / Std Dev |

---

## 🎯 Analysis Workflow

```
1. Data Preprocessing
   ↓
2. Sentiment Analysis (Does sentiment matter?)
   ↓
3. Trader Profiling (Who's successful?)
   ↓
4. Pattern Discovery (What patterns exist?)
   ↓
5. Strategy Insights (How to trade better?)
```

---

## 💡 Key Questions Answered

1. **Does sentiment affect profitability?** → `sentiment_correlation_results.csv`
2. **When should I trade?** → `hourly_patterns.csv`, `daily_patterns.csv`
3. **What position size?** → `position_size_patterns.csv`
4. **Who are the best traders?** → `top_traders_by_pnl.csv`
5. **What strategies work?** → `trading_strategy_recommendations.txt`

---

## 🔧 Troubleshooting Quick Fixes

**Import errors:** `pip install -r requirements.txt`
**File not found:** Check you're in project root
**Slow processing:** Normal for 211K records (~5-10 min)
**Memory issues:** Close other programs

---

## 📝 Project Structure Summary

```
DataScienceAssignment/
├── Data/              # Input CSVs
├── notebooks/         # Analysis scripts (.py)
├── scripts/           # Automated pipelines
├── utils/             # Helper functions
├── results/           # Outputs (CSV + PNG)
├── run_analysis.py    # Master script
└── README.md          # Main docs
```

---

## ✅ Completion Checklist

- [ ] Install dependencies (`pip install -r requirements.txt`)
- [ ] Run data preprocessing
- [ ] Run sentiment analysis
- [ ] Run trader profiling
- [ ] Run pattern discovery
- [ ] Run strategy insights
- [ ] Review visualizations in `results/visualizations/`
- [ ] Review reports in `results/reports/`
- [ ] Read strategy recommendations
- [ ] Document key findings

---

**Need help?** Check `PROJECT_GUIDE.md` for detailed explanations!

