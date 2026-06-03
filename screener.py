import yfinance as yf
import polars as pl

def get_ticker_history(ticker: str, period: str = "1mo") -> pl.DataFrame:
    """Fetch historical price data for a single ticker."""
    data = yf.Ticker(ticker).history(period=period)
    return pl.from_pandas(data)



if __name__ == "__main__":
    print(get_ticker_history("MRVL"))