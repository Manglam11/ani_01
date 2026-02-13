# 🤖 Binance Futures Trading Bot (Testnet)

A modular Python-based trading bot built for **Binance Futures Testnet**.  
This project demonstrates clean architecture, logging, API handling, and order execution using Python.

Designed as part of a technical evaluation task to showcase backend structure, code quality, and safe trading logic.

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
├── bot.log                 # Runtime log file (auto-created)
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

---

## 📦 Installation

```bash
git clone <repo_url>
cd project_folder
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

## 👨‍💻 Author

Python learner building practical desktop tools and improving consistency.

- **GitHub:** Click[ here](https://github.com/Manglam11)
- **LinkedIn:** Click[ here](https://www.linkedin.com/in/manglam-dubey/)
