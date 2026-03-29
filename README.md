<<<<<<< HEAD
# Binance Futures Testnet Trading Bot

A clean, production-quality Python CLI application for placing orders on the Binance Futures Testnet (USDT-M).

## Features
- Market and Limit orders.
- Buy and Sell support.
- Bonus: Stop-Market and Stop-Limit order support.
- Input validation for symbols and order parameters.
- Structured logging to `logs/app.log`.
- Robust error handling.

## Requirements
- Python 3.7+
- A Binance Testnet Account (Futures)

## Installation

1. Clone the repository or download the files.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

Set your Binance Testnet API keys as environment variables:

**Windows (PowerShell):**
```powershell
$env:BINANCE_API_KEY='your_api_key'
$env:BINANCE_API_SECRET='your_api_secret'
```

**Linux/macOS:**
```bash
export BINANCE_API_KEY='your_api_key'
export BINANCE_API_SECRET='your_api_secret'
```

Alternatively, create a `.env` file in the root directory:
```text
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
```

## Usage

Run the bot using the `bot.cli` module.

### Market Buy
```bash
python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Limit Sell
```bash
python -m bot.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 65000
```

### Stop-Limit
```bash
python -m bot.cli --symbol BTCUSDT --side BUY --type STOP_LIMIT --quantity 0.01 --price 60000 --stop_price 59500
```

## Logs
Logs are stored in `logs/app.log`. They include details of API requests, responses, and errors.

## Project Structure
- `bot/`: Source code package.
- `logs/`: Directory for log files.
- `requirements.txt`: Python dependencies.
- `README.md`: Documentation.
=======
# Trading-Bot
>>>>>>> a32a90ee717ccc3e66c160a8c206b6f67ed1cfd3
