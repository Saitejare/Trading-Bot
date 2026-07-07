# Interactive Binance Futures Trading Bot (USDT-M)

A production-ready Python command-line application built to execute trades on the Binance Futures Testnet (USDT-M). This application uses a conversational step-by-step prompt workflow and logs all operations directly to a database and a log file.

---

## File Structure

```text
binance_bot/
│
├── storage/
│   ├── activity.log  # Written history of execution events
│   └── ledger.db     # SQLite Database storing transaction rows
│
├── .env.example      # Example configuration keys layout
├── README.md         # Documentation and setup instructions
├── requirements.txt  # Project library dependencies
└── run.py            # Complete application script file
```

## Setup Steps

### 1. Replicate Project Files
Make sure your folder contains `run.py`, `requirements.txt`, and `.env.example`.

### 2. Install Project Dependencies
Run this command in your terminal to install the Binance exchange connection library:

```bash
pip install python-binance
```

### 3. Setup Your Environment Variables
Copy the template file to create your active configurations sheet:

```bash
cp .env.example .env
```

Open your new `.env` file and input your actual tokens:

```plaintext
BINANCE_API_KEY=your_actual_futures_testnet_api_key
BINANCE_API_SECRET=your_actual_futures_testnet_api_secret
```

## How to Run Examples
To start the bot, run the script from your terminal:

```bash
python run.py
```

### Example 1: Placing a MARKET Order

```plaintext
==================================================
      BINANCE FUTURES INTERACTIVE TRADING BOT      
==================================================
🤖 Bot: Which coin pair do you want to trade? (e.g., BTCUSDT): BTCUSDT
🤖 Bot: Do you want to BUY or SELL?: BUY
🤖 Bot: Use a MARKET or LIMIT order?: MARKET
🤖 Bot: Enter the quantity size (e.g., 0.005): 0.03
```

### Example 2: Placing a LIMIT Order

```plaintext
==================================================
      BINANCE FUTURES INTERACTIVE TRADING BOT      
==================================================
🤖 Bot: Which coin pair do you want to trade? (e.g., BTCUSDT): BTCUSDT
🤖 Bot: Do you want to BUY or SELL?: SELL
🤖 Bot: Use a MARKET or LIMIT order?: LIMIT
🤖 Bot: Enter the quantity size (e.g., 0.005): 0.03
🤖 Bot: At what target price (USDT) should it trigger?: 95000
```

## System Assumptions

- **Testnet Destination:** The code runs exclusively against the mock Binance Testnet environment (`testnet.binancefuture.com`) to avoid spending real capital.
- **Asset Balances:** Assumes the Testnet account keys being used have a mock USDT balance available to meet standard position margin requirements.
- **Valid Trading Lots:** Assumes the user inputs quantities that match or exceed minimum trade bounds enforced by the exchange order books.

---

## Part 2: What You Need to Do Next (Step-by-Step)

To finish item #2 in your assignment image ("Log files from at least: one MARKET order, one LIMIT order"), execute these steps:

### Step 1: Run Your Bot Twice
1. Execute `python run.py` in your terminal. Enter **BTCUSDT**, **BUY**, **MARKET**, and a valid quantity (e.g., `0.02` or `0.03`). Complete the order.
2. Execute `python run.py` a second time. Enter **BTCUSDT**, **SELL**, **LIMIT**, a valid quantity (e.g., `0.02` or `0.03`), and a high target price like **95000**. Complete the order.

### Step 2: Extract Your Log File
Go into your newly created **`storage/`** folder and look for the file named **`activity.log`**. Open it up. It will contain lines looking like this:

```text
2026-07-07 18:35:10 | INFO | Successfully connected to the Binance Futures Testnet server.
2026-07-07 18:35:12 | INFO | Sending request: BUY 0.03 BTCUSDT using a MARKET order.
2026-07-07 18:35:14 | INFO | Trade Success! Order ID: 1984720194 | Status: FILLED

2026-07-07 18:36:01 | INFO | Successfully connected to the Binance Futures Testnet server.
2026-07-07 18:36:04 | INFO | Sending request: SELL 0.03 BTCUSDT using a LIMIT order.
2026-07-07 18:36:06 | INFO | Trade Success! Order ID: 1984720255 | Status: NEW
```
