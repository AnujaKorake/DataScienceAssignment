"""
Data Loader Utility
Handles loading, validation, and basic preprocessing of datasets
"""

import pandas as pd
import numpy as np
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')


class DataLoader:
    """Load and validate the datasets"""
    
    def __init__(self, data_dir='Data'):
        self.data_dir = Path(data_dir)
        
    def load_fear_greed_index(self):
        """Load Fear & Greed Index data"""
        print("Loading Fear & Greed Index data...")
        df = pd.read_csv(self.data_dir / 'fear_greed_index.csv')
        
        # Convert date column to datetime
        df['date'] = pd.to_datetime(df['date'])
        df['timestamp'] = pd.to_datetime(df['timestamp'], unit='s')
        
        print(f"[OK] Loaded {len(df):,} records")
        print(f"  Date range: {df['date'].min()} to {df['date'].max()}")
        print(f"  Sentiment distribution:\n{df['classification'].value_counts()}\n")
        
        return df
    
    def load_historical_data(self, sample_size=None):
        """
        Load Historical Trader Data
        
        Args:
            sample_size: If provided, returns random sample of this size (for faster testing)
        """
        print("Loading Historical Trader data...")
        df = pd.read_csv(self.data_dir / 'historical_data.csv')
        
        # Parse timestamp
        df['Timestamp IST'] = pd.to_datetime(df['Timestamp IST'], format='%d-%m-%Y %H:%M')
        df['date'] = df['Timestamp IST'].dt.date
        df['date'] = pd.to_datetime(df['date'])
        
        # Convert numeric columns
        numeric_cols = ['Execution Price', 'Size Tokens', 'Size USD', 'Closed PnL', 'Fee']
        for col in numeric_cols:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce')
        
        print(f"[OK] Loaded {len(df):,} transaction records")
        print(f"  Date range: {df['date'].min()} to {df['date'].max()}")
        print(f"  Unique traders: {df['Account'].nunique()}")
        print(f"  Unique coins: {df['Coin'].nunique()}")
        print(f"  Total PnL: ${df['Closed PnL'].sum():,.2f}\n")
        
        if sample_size and sample_size < len(df):
            print(f"Sampling {sample_size:,} records for analysis...")
            df = df.sample(n=sample_size, random_state=42)
        
        return df
    
    def merge_datasets(self, trader_df, sentiment_df):
        """Merge trader data with sentiment data on date"""
        print("Merging datasets...")
        
        # Ensure date columns are in correct format
        trader_df['date'] = pd.to_datetime(trader_df['date'])
        sentiment_df['date'] = pd.to_datetime(sentiment_df['date'])
        
        # Merge on date
        merged = trader_df.merge(
            sentiment_df[['date', 'value', 'classification']], 
            on='date', 
            how='left'
        )
        
        print(f"[OK] Merged dataset: {len(merged):,} records")
        print(f"  Records with sentiment data: {merged['classification'].notna().sum():,}")
        print(f"  Records without sentiment data: {merged['classification'].isna().sum():,}\n")
        
        return merged
    
    def get_data_summary(self, df):
        """Get summary statistics of a dataframe"""
        summary = {
            'total_records': len(df),
            'date_range': f"{df['date'].min()} to {df['date'].max()}",
            'columns': df.columns.tolist(),
            'missing_values': df.isnull().sum().to_dict(),
            'memory_usage': f"{df.memory_usage(deep=True).sum() / 1024**2:.2f} MB"
        }
        return summary


def load_all_data(data_dir='Data', sample_size=None):
    """
    Convenience function to load and merge all data
    
    Args:
        data_dir: Directory containing the data files
        sample_size: Optional sample size for historical data
        
    Returns:
        tuple: (merged_df, sentiment_df, trader_df)
    """
    loader = DataLoader(data_dir)
    
    sentiment_df = loader.load_fear_greed_index()
    trader_df = loader.load_historical_data(sample_size=sample_size)
    merged_df = loader.merge_datasets(trader_df, sentiment_df)
    
    return merged_df, sentiment_df, trader_df


if __name__ == "__main__":
    # Test the data loader
    print("=" * 70)
    print("DATA LOADER TEST")
    print("=" * 70 + "\n")
    
    merged_df, sentiment_df, trader_df = load_all_data()
    
    print("\n" + "=" * 70)
    print("DATA LOADING COMPLETE")
    print("=" * 70)
