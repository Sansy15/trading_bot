# Binance Futures Testnet Trading Bot

## Overview

This project implements a simplified trading bot for Binance Futures Testnet (USDT-M) using Python.

The application supports:

- MARKET orders
- LIMIT orders
- STOP (Stop-Market) orders
- BUY and SELL sides
- CLI-based input validation
- Structured logging
- Exception handling
- Clean modular architecture

---

## Architecture

The application follows separation of concerns:

- `client.py` → Binance API client wrapper
- `orders.py` → Order placement logic
- `validators.py` → Input validation
- `logging_config.py` → Logging configuration
- `cli.py` → CLI entry point

---

## Setup Instructions

### 1. Clone Repository


git clone <repo-url>
cd trading_bot


### 2. Create Virtual Environment


python -m venv venv


Activate:

Windows:

venv\Scripts\activate


Mac/Linux:

source venv/bin/activate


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

## Usage Examples

### MARKET Order


python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002


### LIMIT Order


python -m bot.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 70000


### STOP Order


python -m bot.cli --symbol BTCUSDT --side SELL --type STOP --quantity 0.002 --stop-price 59000


---

## Output

The CLI displays:

- Order request summary
- Order ID
- Status
- Executed Quantity
- Average Price
- Success / failure message

Logs are written to:


logs/trading_bot.log


---

## Error Handling

The application handles:

- Invalid input values
- Binance API errors
- Network failures
- Unexpected exceptions

---

## Assumptions

- USDT-M Futures only
- Testnet environment only
- Minimum notional enforced by Binance
- Quantity precision delegated to exchange

---

## Author

Sanskruti