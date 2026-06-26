import pandas as pd
import numpy as np
from scipy import stats
from sklearn.ensemble import IsolationForest

def detect_zscore(series, threshold=3.0):
    z_scores=np.abs(stats.zscore(series.dropna()))
    return z_scores > threshold

def detect_iqr(series):
    Q1=series.quantile(0.25)
    Q3=series.quantile(0.75)
    IQR=Q3-Q1
    return(series < Q1 - 1.5 * IQR) | (series > Q3 + IQR)

def detect_isolation_forest(series, contamination=0.05):
    model=IsolationForest(contamination=contamination, random_state=42)
    values=series.dropna().values.reshape(-1,1)
    preds=model.fit_predict(values)
    return preds == -1

def run_detection(df, column, method="Z-Score"):
    series=df[column]
    if method == "Z-Score":
        mask = detect_zscore(series)
    elif method == "IQR":
        mask = detect_iqr(series)
    else:
        mask = detect_isolation_forest(series)

    df["is_anomaly"] = mask
    return df
