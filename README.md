# Binance Futures Testnet Trading Bot

## Overview

This is a simplified trading bot built in Python that places MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

The application features:

- Structured and modular architecture
- CLI-based user input
- Input validation
- Logging of API requests and responses
- Exception handling
- Separation of client, validation, and order logic

---

## Project Structure
trading_bot/
│
├── bot/
│ ├── init.py
│ ├── client.py
│ ├── orders.py
│ ├── validators.py
│ ├── logging_config.py
│ └── cli.py
│
├── logs/
├── .env (not committed)
├── README.md
├── requirements.txt
└── .gitignore


---

## Setup Instructions

### 1. Clone Repository
git clone <https://github.com/Sansy15/trading_bot.git>
cd trading_bot

### 2. Create Virtual Environment
python -m venv venv


Activate:
Windows: venv\Scripts\activate

### 3. Install Dependencies

pip install -r requirements.txt


---

## Binance Futures Testnet Setup

1. Register at:
   https://testnet.binancefuture.com

2. Create API keys under API Management.

3. Create a `.env` file in the root directory:
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_secret_key


---

## Usage

### MARKET Order
python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002

### LIMIT Order
python -m bot.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 70000

---

## Output

The CLI prints:

- Order request summary
- Order ID
- Status
- Executed Quantity
- Average Price
- Success/Failure message

Logs are written to:
logs/trading_bot.log


---

## Assumptions

- Only USDT-M Futures are supported.
- Minimum notional rules are enforced by Binance.
- Testnet environment only.
- Quantity precision validation is delegated to Binance API.

---

## Logging

All API requests, responses, and errors are logged to a file using Python's logging module.

---

## Error Handling

The application handles:

- Invalid input values
- Binance API errors
- Network failures
- Unexpected exceptions

---

## Author

Sanskruti