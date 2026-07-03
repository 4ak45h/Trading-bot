# Trading Bot for Binance Futures Testnet

This project provides a small, production-style Python CLI application for placing Binance USDT-M Futures orders on the Binance Futures Testnet.

## Project Overview

The application supports:
- BUY and SELL orders
- MARKET orders
- LIMIT orders
- Clean CLI input validation
- Structured logging to a file
- Friendly error handling for API and network failures

## Folder Structure

```text
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
├── logs/
│   └── trading.log
├── cli.py
├── README.md
├── requirements.txt
├── .env.example
└── .gitignore
```

## Installation

Python 3.11+ is recommended.

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Setup

1. Create a Binance Futures Testnet account.
2. Generate API credentials.
3. Copy [.env.example](.env.example) to .env and fill in your values.

```bash
copy .env.example .env
```

Then edit .env with your keys:

```env
API_KEY=your_testnet_api_key
API_SECRET=your_testnet_api_secret
```

## Example Commands

Market order:

```bash
python trading_bot/cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.001
```

Limit order:

```bash
python trading_bot/cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.001 --price 108000
```

Dry run (useful for testing without sending a real request):

```bash
python trading_bot/cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.001 --dry-run
```

## Expected Output

The CLI prints a formatted order summary and result details, including:
- Order ID
- Status
- Executed Quantity
- Average Price
- Success or Failure

## Logging

Logs are written to [logs/trading.log](logs/trading.log) with timestamps and details for requests, responses, and exceptions.

## Assumptions

- The bot targets Binance Futures Testnet only.
- The Binance API credentials must be valid for the testnet environment.
- The order quantity and price must satisfy Binance’s minimum requirements.
