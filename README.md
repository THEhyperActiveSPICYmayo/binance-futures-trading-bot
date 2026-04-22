# Binance Futures Demo Trading Bot

A Python-based CLI trading bot built for Binance Futures Demo Environment.  
Supports MARKET and LIMIT order placement with proper validation, logging, and modular code structure.

---

## 🚀 Features

- Place MARKET orders
- Place LIMIT orders
- BUY / SELL support
- Command-line interface using Typer
- Input validation
- Error handling
- Logging to file
- Modular code structure
- Live price checker
- Account balance checker
- Allowed symbols validation
- Interactive menu mode

---

## 📁 Project Structure

trading_bot/
│── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│── logs/
│── cli.py
│── .env
│── requirements.txt
│── README.md

---

## ⚙️ Setup Instructions

### 1. Clone Repository

```bash
git clone <your-repository-url>
cd trading_bot