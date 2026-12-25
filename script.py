
from kronos_finance.model import load_kronos
from kronos_finance.data import load_ohlcv
import pandas as pd

df = load_ohlcv("AAPL", period="2y", interval="1d")
wrapper = load_kronos(model_id="base")
# y_ts = pd.date_range(df["timestamps"].iloc[-1], periods=31, freq="1D")[1:]
y_ts = pd.Series(pd.date_range(df["timestamps"].iloc[-1], periods=31, freq="1D")[1:])
pred = wrapper.predict(
    df=df[["open", "high", "low", "close", "volume", "amount"]].tail(400),
    x_timestamp=df["timestamps"].tail(400), y_timestamp=y_ts, pred_len=30,
)
print(pred.head())