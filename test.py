from kiteconnect import KiteConnect
import os

# Your API key
api_key = "qpiqd07vg97azj0j"  # Replace this with your actual API key

# Initialize KiteConnect
kite = KiteConnect(api_key=api_key)

# Load the access token from file
access_token_path = "access_token.txt"

if not os.path.exists(access_token_path):
    raise FileNotFoundError("access_token.txt not found. Please login and save the access token first.")

with open(access_token_path, "r") as f:
    access_token = f.read().strip()

# Set the access token
kite.set_access_token(access_token)

# List of 10 NSE stock symbols
symbols = [
    "NSE:RELIANCE",
    "NSE:TCS",
    "NSE:INFY",
    "NSE:HDFCBANK",
    "NSE:ICICIBANK",
    "NSE:ITC",
    "NSE:SBIN",
    "NSE:AXISBANK",
    "NSE:WIPRO",
    "NSE:BAJFINANCE"
]

# Fetch quote data
try:
    quotes = kite.quote(symbols)

    # Print data for each stock
    for symbol in symbols:
        data = quotes[symbol]
        print(f"\nStock: {symbol}")
        print("  Current Price:", data["last_price"])
        print("  Open:", data["ohlc"]["open"])
        print("  Previous Close:", data["ohlc"]["close"])
        print("  Volume:", data["volume"])

except Exception as e:
    print("Error fetching data:", e)
