#Run "pip install yfinance" in a terminal

import yfinance as yf
difstock = ["GOOGL", "NVDA", "RBLX", "GRANDMA39567-USD", "AMD", "DIS", "NKE", "PAJAMAS-USD" , "NFLX", "MCD"]

for i in range(0,10):
    stock = yf.Ticker(difstock[i])
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info

    print(info["longName"])
    print(info["website"])
    print("Stocks Current Price:", current_price)
    print()

urstock = input("Choose a stock to search up? : ")
stock = yf.Ticker(urstock)
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info
print(info["longName"])
print(info["website"])
print("Your stocks Current Price:", current_price)