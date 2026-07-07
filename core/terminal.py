import os
import sys
from core.network import FuturesExchangeClient

def prompt_bot_flow():
    print("\n" + "="*50)
    print("      BINANCE FUTURES INTERACTIVE TRADING BOT      ")
    print("="*50)
    
    ticker = input("🤖 Bot: Enter Trading Pair (e.g., BTCUSDT): ").strip().upper()
    if not ticker:
        print("🤖 Bot [Error]: Ticker cannot be empty.")
        sys.exit(1)
        
    action = input("🤖 Bot: Enter Direction (BUY or SELL): ").strip().upper()
    if action not in ["BUY", "SELL"]:
        print("🤖 Bot [Error]: Direction must be BUY or SELL.")
        sys.exit(1)
        
    style = input("🤖 Bot: Enter Order Type (MARKET or LIMIT): ").strip().upper()
    if style not in ["MARKET", "LIMIT"]:
        print("🤖 Bot [Error]: Order Type must be MARKET or LIMIT.")
        sys.exit(1)
        
    try:
        size = float(input(f"🤖 Bot: Enter Order Quantity (e.g., 0.005): "))
        if size <= 0:
            raise ValueError()
    except ValueError:
        print("🤖 Bot [Error]: Quantity must be a positive number.")
        sys.exit(1)
        
    rate = None
    if style == "LIMIT":
        try:
            rate = float(input("🤖 Bot: Enter Target Price in USDT: "))
            if rate <= 0:
                raise ValueError()
        except ValueError:
            print("🤖 Bot [Error]: Price must be a positive number.")
            sys.exit(1)
            
    return ticker, action, style, size, rate

def process_terminal_flow():
    public_key = os.getenv("BINANCE_API_KEY")
    private_secret = os.getenv("BINANCE_API_SECRET")

    if not public_key or not private_secret:
        print("\n[CRITICAL Error] Missing local .env variables.\n")
        return

    ticker, action, style, size, rate = prompt_bot_flow()

    try:
        broker = FuturesExchangeClient(public_key, private_secret)
    except Exception as network_fault:
        print(f"\n[Engine Connection Fault] {network_fault}\n")
        return

    print("\n" + "="*50 + "\nSUBMITTING RUNTIME ORDER OVERVIEW\n" + "="*50)
    print(f"Ticker Asset: {ticker}\nDirection:    {action}\nOrder Style:  {style}\nSize Unit:    {size}")
    if rate:
        print(f"Limit Target: {rate} USDT")
    print("="*50)

    is_successful, output = broker.execute_trade(
        ticker=ticker,
        action=action,
        style=style,
        size=size,
        rate=rate
    )

    print("\n" + "="*50 + "\nSERVER PROCESSING RECEIPT\n" + "="*50)
    if is_successful:
        print("Outcome Status: SUCCESS")
        print(f"Receipt ID:     {output.get('orderId')}")
        print(f"Current State:  {output.get('status')}")
        print(f"Filled Size:    {output.get('executedQty')}")
        print(f"Execution Rate: {output.get('avgPrice', 'Market Matched')} USDT")
    else:
        print("Outcome Status: REJECTED / CRASHED")
        print(f"Failure Log:    {output}")
    print("="*50 + "\n")