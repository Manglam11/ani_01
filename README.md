# 🤖 Binance Futures Trading Bot (Testnet)

A modular Python-based trading bot built for **Binance Futures Testnet**.  
This project demonstrates clean architecture, logging, API handling, and order execution using Python.

---
## 🚀 Project Overview

This bot connects to the **Binance Futures Testnet** and allows:

- Market order execution  
- Limit order execution  
- Structured logging  
- Secure API handling via `.env`  
- Modular and production-style code structure  

All trades are executed on **testnet only** (no real funds involved).

---

## 🧠 Features

- Clean modular architecture  
- Centralized logging system  
- Environment variable security  
- Time sync fix for Binance API  
- Error handling with logs  
- Easy CLI testing  

---

## 🛠️ Tech Stack

- Python 3.10+
- Binance Futures API
- python-binance
- dotenv
- logging module

---

## 📁 Project Structure
```
Trading_Bot/
│
├── bot/
│ ├── client.py # Binance client setup + time sync
│ ├── logging_config.py # Central logging configuration
│ ├── orders.py # Market & limit order logic
│
├── cli.py # CLI entry for testing orders
├── bot.log  # Runtime log file (auto-created)
├── .env # API keys (not committed)
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🔐 Environment Setup

Create a `.env` file in root:
- API_KEY= your_testnet_key
- API_SECRET= your_testnet_secret

Testnet base URL used:
```
https://testnet.binancefuture.com
```
---

## 📦 Installation

```bash
git clone https://github.com/Manglam11/ani_01.git
cd Trading_Bot
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```
---

## ▶️ Run the Bot
``` 
python cli.py
```

### This will test:

- Market order
- Limit order
--- 

### CLI Usage Examples

Market order:

``` python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002 ```

Limit order:

``` python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 65000 ```

## 🧾 Output Example

```
Order Request Summary
---------------------
Symbol   : BTCUSDT
Side     : BUY
Type     : MARKET
Quantity : 0.002

Order Response
--------------
orderId: xxxx
status: FILLED

SUCCESS: Order placed
```

---
## 📝 Logging

All bot activity is logged in:
```bot.log```

The log file is generated automatically in the project root when the bot runs.

### Logs include:

- Order attempts
- Success responses
- Errors

#### Example log:

``` 
2026-02-13 12:10:00 - INFO - Placing MARKET order BUY BTCUSDT qty=0.002
2026-02-13 12:10:01 - INFO - Order success
```
## ⚠️ Safety Note
This bot is configured for:

**Binance Futures TESTNET only**

- No real trades are executed.
- Safe for testing and evaluation.

## 🧪 Example Functions
Market Order
- ``` place_market_order("BTCUSDT", "BUY", 0.002) ```

Limit Order
- ``` place_limit_order("BTCUSDT", "BUY", 0.002, 50000) ```

---

## ⭐ Bonus Implemented

- Enhanced CLI UX  
- Interactive mode  
- Validation messages  
- Structured logging  

---

## 👨‍💻 Author

Python learner building practical desktop tools and improving through consistency.

- **GitHub:** Click[ here](https://github.com/Manglam11)
- **LinkedIn:** Click[ here](https://www.linkedin.com/in/manglam-dubey/)
