# Trading Bot
a small Python application that can place orders on Binance Futures Testnet (USDT-M)

## Features
- **Order Types**: Supports both `MARKET` and `LIMIT` orders.
- **Safety**: Uses a `.env` file to keep API credentials secure.
- **Record**: All requests, responses, and errors are logged to `bot.log`.
- **Validation**: Robust input checking for symbols, quantities, and sides.

## Setup Instructions

### 1. Prerequisites
- Python 3.8+
- A Binance Futures Testnet account and API credentials.

### 2. Installation
Clone the repository and set up a virtual environment:

# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
