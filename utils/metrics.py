"""
Metrics Utility
Custom metrics and calculations for trading analysis
"""

import pandas as pd
import numpy as np


def calculate_win_rate(pnl_series):
    """Calculate win rate from PnL series"""
    profitable = (pnl_series > 0).sum()
    total = len(pnl_series)
    return (profitable / total * 100) if total > 0 else 0


def calculate_profit_factor(pnl_series):
    """Calculate profit factor (gross profit / gross loss)"""
    gross_profit = pnl_series[pnl_series > 0].sum()
    gross_loss = abs(pnl_series[pnl_series < 0].sum())
    return gross_profit / gross_loss if gross_loss > 0 else np.inf


def calculate_sharpe_ratio(returns, risk_free_rate=0):
    """Calculate Sharpe ratio"""
    excess_returns = returns - risk_free_rate
    return excess_returns.mean() / excess_returns.std() if excess_returns.std() > 0 else 0


def calculate_max_drawdown(cumulative_returns):
    """Calculate maximum drawdown"""
    running_max = cumulative_returns.expanding().max()
    drawdown = (cumulative_returns - running_max) / running_max
    return drawdown.min()


def calculate_risk_reward_ratio(pnl_series):
    """Calculate risk/reward ratio (avg win / avg loss)"""
    avg_win = pnl_series[pnl_series > 0].mean()
    avg_loss = abs(pnl_series[pnl_series < 0].mean())
    return avg_win / avg_loss if avg_loss > 0 else np.inf


def get_trading_metrics(df, pnl_col='Closed PnL'):
    """
    Calculate comprehensive trading metrics
    
    Args:
        df: DataFrame with trading data
        pnl_col: Name of PnL column
        
    Returns:
        dict: Dictionary of metrics
    """
    pnl = df[pnl_col].dropna()
    
    metrics = {
        'total_trades': len(pnl),
        'winning_trades': (pnl > 0).sum(),
        'losing_trades': (pnl < 0).sum(),
        'win_rate': calculate_win_rate(pnl),
        'total_pnl': pnl.sum(),
        'avg_pnl': pnl.mean(),
        'median_pnl': pnl.median(),
        'std_pnl': pnl.std(),
        'avg_win': pnl[pnl > 0].mean() if (pnl > 0).any() else 0,
        'avg_loss': pnl[pnl < 0].mean() if (pnl < 0).any() else 0,
        'profit_factor': calculate_profit_factor(pnl),
        'risk_reward_ratio': calculate_risk_reward_ratio(pnl),
        'sharpe_ratio': calculate_sharpe_ratio(pnl),
    }
    
    return metrics


if __name__ == "__main__":
    print("Metrics utility loaded successfully!")
