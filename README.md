# Bitcoin Trading Performance & Market Sentiment Analysis

## 📊 Project Overview

This project analyzes the relationship between **trader performance** and **market sentiment** using:
1. **Bitcoin Market Sentiment Dataset** (Fear & Greed Index)
2. **Historical Trader Data** from Hyperliquid (211K+ transactions)

**Objective**: Explore correlations between market sentiment and trader performance to uncover hidden patterns and deliver actionable insights for smarter trading strategies.

---

## 📁 Project Structure

```
DataScienceAssignment/
│
├── Data/                           # Input datasets
│   ├── fear_greed_index.csv       # Bitcoin sentiment data (2,646 records)
│   └── historical_data.csv        # Trader transactions (211K+ records)
│
├── notebooks/                      # Jupyter notebooks for analysis
│   ├── 01_exploratory_data_analysis.ipynb
│   ├── 02_sentiment_performance_analysis.ipynb
│   └── 03_advanced_pattern_discovery.ipynb
│
├── scripts/                        # Python analysis scripts
│   ├── data_preprocessing.py      # Clean and prepare data
│   ├── sentiment_analysis.py      # Analyze sentiment-performance relationship
│   ├── trader_profiling.py        # Profile trader behavior
│   ├── pattern_discovery.py       # Discover hidden patterns
│   └── strategy_insights.py       # Generate trading insights
│
├── utils/                          # Helper utilities
│   ├── data_loader.py             # Load and validate data
│   ├── visualization.py           # Visualization helpers
│   └── metrics.py                 # Custom metrics and calculations
│
├── results/                        # Analysis outputs
│   ├── visualizations/            # Charts and plots
│   └── reports/                   # Analysis reports and CSVs
│
├── requirements.txt                # Python dependencies
└── README.md                       # This file
```

---

## 🚀 Getting Started

### 1. Installation

```bash
# Install required packages
pip install -r requirements.txt
```

### 2. Run Analysis

#### Option A: Interactive Analysis (Jupyter Notebooks)
```bash
jupyter notebook
# Open notebooks in order: 01 → 02 → 03
```

#### Option B: Automated Analysis (Python Scripts)
```bash
# Run complete analysis pipeline
python scripts/data_preprocessing.py
python scripts/sentiment_analysis.py
python scripts/trader_profiling.py
python scripts/pattern_discovery.py
python scripts/strategy_insights.py
```

---

## 📓 Notebook Guide

### **01_exploratory_data_analysis.ipynb**
- Load and understand both datasets
- Data quality assessment
- Basic statistical summaries
- Initial visualizations

### **02_sentiment_performance_analysis.ipynb**
- Merge sentiment with trader data
- Analyze PnL vs. sentiment
- Time series analysis
- Correlation studies

### **03_advanced_pattern_discovery.ipynb**
- Trader behavior segmentation
- Advanced pattern mining
- Predictive insights
- Strategy recommendations

---

## 🔍 Key Analysis Questions

1. **How does market sentiment affect trader profitability?**
   - Do traders perform better during Fear or Greed periods?
   - Which sentiment levels correlate with highest PnL?

2. **What are the hidden trading patterns?**
   - Are there consistent profitable trading strategies?
   - How do different traders react to sentiment changes?

3. **Can we predict successful trading behavior?**
   - What features correlate with positive PnL?
   - Are there leading indicators of trading success?

4. **Trader Segmentation**
   - Can we identify different trader profiles?
   - What characterizes successful vs. unsuccessful traders?

---

## 📊 Datasets Description

### Fear & Greed Index (`fear_greed_index.csv`)
- **Records**: 2,646 daily observations
- **Date Range**: 2018-02-01 to 2025+
- **Columns**:
  - `timestamp`: Unix timestamp
  - `value`: Index value (0-100)
  - `classification`: Fear/Extreme Fear/Neutral/Greed/Extreme Greed
  - `date`: Date in YYYY-MM-DD format

### Historical Trader Data (`historical_data.csv`)
- **Records**: 211,226 transactions
- **Columns**:
  - `Account`: Trader wallet address
  - `Coin`: Trading symbol
  - `Execution Price`: Trade execution price
  - `Size Tokens`: Number of tokens traded
  - `Size USD`: Trade value in USD
  - `Side`: BUY/SELL
  - `Timestamp IST`: Transaction timestamp
  - `Start Position`: Position before trade
  - `Direction`: Trade direction
  - `Closed PnL`: Realized profit/loss
  - `Transaction Hash`: Blockchain transaction ID
  - `Fee`: Transaction fee
  - And more...

---

## 📈 Key Findings & Insights

Results will be generated in `results/reports/` after running the analysis. Key outputs include:

1. **Sentiment-Performance Report**: Correlations and statistical tests
2. **Trader Profiles**: Segmentation and behavior analysis
3. **Pattern Discovery**: Hidden patterns and anomalies
4. **Trading Strategies**: Data-driven recommendations
5. **Visualizations**: Interactive charts and plots

---

## 🛠️ Technical Approach

### Data Preprocessing
- Handle missing values
- Convert timestamps to datetime
- Merge datasets on date
- Feature engineering

### Analysis Methods
1. **Descriptive Statistics**: Mean, median, std deviation of PnL by sentiment
2. **Correlation Analysis**: Pearson/Spearman correlations
3. **Statistical Testing**: T-tests, ANOVA for significance
4. **Time Series Analysis**: Trends, seasonality, patterns
5. **Clustering**: K-means for trader segmentation
6. **Machine Learning**: Feature importance, predictive models

---

## 📝 Additional Recommendations

1. **Risk Management Analysis**
   - Analyze leverage usage during different sentiment periods
   - Identify high-risk trading patterns

2. **Optimal Entry/Exit Analysis**
   - Determine best times to enter/exit based on sentiment
   - Calculate optimal position sizes

3. **Sentiment Leading Indicators**
   - Check if sentiment changes predict price movements
   - Analyze lag effects

4. **Portfolio Analysis**
   - If multiple coins: diversification strategies
   - Correlation between different trading pairs

5. **Real-time Dashboard** (Future Enhancement)
   - Build live monitoring dashboard
   - Alert system for optimal trading conditions

---

## 👥 Contributors

This analysis is part of a Data Science Assignment exploring cryptocurrency trading patterns and market psychology.

---

## 📧 Contact & Support

For questions or issues, please refer to the analysis notebooks and generated reports.

---

## 📄 License

This project is for educational and analytical purposes.

---

**Last Updated**: November 2025

