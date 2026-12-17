# Script file to get the datafrom YFinance
import pandas as pd
import numpy as np

def get_returns(prices: pd.DataFrame, kind: str = "simple") -> pd.DataFrame:
    """Daily returns from a price table (rows = dates, columns = tickers).

    kind="simple": P_t / P_{t-1} - 1   (see Math/Returns.md)
    kind="log":    ln(P_t / P_{t-1})
    The first row (no previous price) is dropped.
    Raises ValueError if kind is unknown.
    """
    # set up the right timeseries
    P_t = prices
    P_t1= prices.pd.shift(1)
    # apply returns formulas
    if kind == "simple":
        return (P_t/P_t1)-1
    elif kind == "log":
        return np.log(P_t/P_t1)
    else:
        raise ValueError ("Unknown kind of returns"
                          "Choose between: 1. simple  2. log")
