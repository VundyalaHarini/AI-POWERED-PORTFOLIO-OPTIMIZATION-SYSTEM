# Simple mean-variance optimizer (Markowitz) returning weights that maximize Sharpe for given risk-free rate.
import numpy as np
import pandas as pd

def mean_variance_opt(returns: pd.DataFrame, risk_free=0.0):
    # returns: DataFrame of asset returns (columns=tickers)
    mu = returns.mean() * 252
    cov = returns.cov() * 252
    n = len(mu)
    inv_cov = np.linalg.pinv(cov.values)
    ones = np.ones(n)
    # maximize Sharpe => weights proportional to inv_cov * (mu - rf)
    excess = (mu - risk_free).values
    raw = inv_cov.dot(excess)
    if raw.sum() == 0:
        w = np.repeat(1/n, n)
    else:
        w = raw / raw.sum()
    weights = pd.Series(w, index=returns.columns)
    # ensure non-negative (simple long-only)
    weights = weights.clip(lower=0)
    if weights.sum() == 0:
        weights = pd.Series(np.repeat(1/n, n), index=returns.columns)
    weights = weights / weights.sum()
    return weights.to_dict()
