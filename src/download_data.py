import yfinance as yf
from pathlib import Path

TICKERS = {"wheat": "ZW=F", "soybean": "ZS=F", "sugar": "SB=F"}
Path("data/raw").mkdir(parents=True, exist_ok=True)

for name, t in TICKERS.items():
    df = yf.download(t, start="2010-01-01", auto_adjust=False, progress=False)
    df.columns = df.columns.get_level_values(0)
    df.to_csv(f"data/raw/{name}.csv")
    print(name, df.shape, df.index.min().date(), df.index.max().date())