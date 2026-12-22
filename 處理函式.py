"""處理函式.py — 本組的處理函式（報告要寫出這個檔名）

先放一個範例：TIR（目標範圍內的比例）。換成你們題目需要的函式。
"""
COL = "血糖"


def tir(frame, low=70, high=180):
    """回傳血糖在 low–high（含兩端）之間的百分比，取到小數第一位。

    frame 是 None 或空的，回傳 None（不要讓程式除以 0 而中斷）。
    """
    if frame is None or len(frame) == 0:
        return None
    g = frame[COL]
    return round(g.between(low, high).mean() * 100, 1)

import pandas as pd

def hourly_summary(frame, time_col="時間", glucose_col="血糖"):
    """
    計算一天 24 個小時的血糖筆數與平均血糖。
    如果 frame 是 None 或空的，回傳 None（避免後續測資 H3 空組中斷）。
    """
    if frame is None or len(frame) == 0:
        return None

    temp = frame.copy()
    temp[time_col] = pd.to_datetime(temp[time_col])
    temp["小時"] = temp[time_col].dt.hour

    summary = (
        temp.groupby("小時")[glucose_col]
        .agg(筆數="count", 平均血糖="mean")
        .reset_index()
    )
    summary["平均血糖"] = summary["平均血糖"].round(1)
    return summary
