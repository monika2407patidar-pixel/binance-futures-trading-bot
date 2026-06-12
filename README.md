# Binance Futures Testnet Trading Bot

## Overview
A Python-based CLI trading bot that places Market and Limit orders on Binance Futures Testnet (USDT-M).

## Features
- Market and Limit orders
- BUY and SELL support
- CLI-based input
- Input validation
- Structured code
- Logging of requests, responses, and errors

## Setup
1. Create Binance Futures Testnet account
2. Generate API keys
3. Install dependencies:
   pip install -r requirements.txt

## Run Examples

### Market Order
python bot/cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.01

### Limit Order
python bot/cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.01 --price 30000

## Logs
All logs are saved in logs/bot.log

## Assumptions
- Uses python-binance library
- Testnet only (no real funds)
