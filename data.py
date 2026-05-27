import yfinance as yf
import requests

def get_stock(ticker):
    stock = yf.Ticker(ticker)
    hist = stock.history(period="1mo")
    info = stock.info
    return hist, info

def get_crypto(coin_id):
    url = f"https://api.coingecko.com/api/v3/coins/{coin_id}/market_chart"
    parmas = {"vs_currency": "usd", "days": 30}
    r = requests.get(url, params=parmas)
    return r.json()