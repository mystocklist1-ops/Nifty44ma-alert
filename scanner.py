import os
import requests
import yfinance as yf
import pandas as pd

TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

NIFTY_100 = [
    "ABB.NS", "ADANIENSOL.NS", "ADANIENT.NS", "ADANIGREEN.NS", "ADANIPORTS.NS",
    "ADANIPOWER.NS", "ATGL.NS", "AMBUJACEM.NS", "APOLLOHOSP.NS", "ASIANPAINT.NS",
    "DMART.NS", "AXISBANK.NS", "BAJAJ-AUTO.NS", "BAJFINANCE.NS", "BAJAJFINSV.NS",
    "BAJAJHLDNG.NS", "BANKBARODA.NS", "BEL.NS", "BHEL.NS", "BPCL.NS",
    "BHARTIARTL.NS", "BOSCHLTD.NS", "BRITANNIA.NS", "CANBK.NS", "CHOLAFIN.NS",
    "CIPLA.NS", "COALINDIA.NS", "DLF.NS", "DABUR.NS", "DIVISLAB.NS",
    "DRREDDY.NS", "EICHERMOT.NS", "GAIL.NS", "GODREJCP.NS", "GRASIM.NS",
    "HCLTECH.NS", "HDFCBANK.NS", "HDFCLIFE.NS", "HAVELLS.NS", "HEROMOTOCO.NS",
    "HINDALCO.NS", "HAL.NS", "HINDUNILVR.NS", "ICICIBANK.NS", "ICICIGI.NS",
    "ICICIPRULI.NS", "ITC.NS", "IOC.NS", "IRCTC.NS", "IRFC.NS",
    "INDUSINDBK.NS", "NAUKRI.NS", "INFY.NS", "INDIGO.NS", "JSWSTEEL.NS",
    "JINDALSTEL.NS", "JIOFIN.NS", "KOTAKBANK.NS", "LTIM.NS", "LT.NS",
    "LICI.NS", "M&M.NS", "MARICO.NS", "MARUTI.NS", "NTPC.NS",
    "NESTLEIND.NS", "ONGC.NS", "PIDILITIND.NS", "PFC.NS", "POWERGRID.NS",
    "PNB.NS", "RECLTD.NS", "RELIANCE.NS", "SBICARD.NS", "SBILIFE.NS",
    "SRF.NS", "MOTHERSON.NS", "SHREECEM.NS", "SHRIRAMFIN.NS", "SIEMENS.NS",
    "SBIN.NS", "SUNPHARMA.NS", "TVSMOTOR.NS", "TCS.NS", "TATACONSUM.NS",
    "TATAMOTORS.NS", "TATAPOWER.NS", "TATASTEEL.NS", "TECHM.NS", "TITAN.NS",
    "TORNTPHARM.NS", "TRENT.NS", "ULTRACEMCO.NS", "UNIONBANK.NS", "UNITDSPR.NS",
    "VBL.NS", "VEDL.NS", "WIPRO.NS", "ETERNAL.NS", "ZYDUSLIFE.NS"
]

def send_telegram(msg):
    url = f"https://telegram.org{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg, "parse_mode": "Markdown"})

matched = []

for symbol in NIFTY_100:
    try:
        df = yf.download(symbol, period="4mo", interval="1d", progress=False)
        if len(df) < 46:
            continue
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        df["SMA44"] = df["Close"].rolling(window=44).mean()
        today = df.iloc[-1]
        yesterday = df.iloc[-2]

        rising_44 = today["SMA44"] > yesterday["SMA44"]
        touched_44 = today["Low"] <= (today["SMA44"] * 1.005)
        closed_above = today["Close"] >= today["SMA44"]

        if rising_44 and touched_44 and closed_above:
            name = symbol.replace(".NS", "")
            matched.append(f"• *{name}* | Price: ₹{round(today['Close'], 2)} | 44 SMA: ₹{round(today['SMA44'], 2)}")
    except Exception:
        pass

if matched:
    header = "🚀 *Nifty 100 - Rising 44 SMA Support Alert*\n\n"
    send_telegram(header + "\n".join(matched))
