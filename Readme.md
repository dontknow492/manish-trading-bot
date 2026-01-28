# 🤖 Binance Futures CLI Trading Bot

A **professional, modular command-line trading bot** for **Binance Futures**, designed with **safety, testability, and clean architecture** at its core.

> If trading bots are aircraft, this one comes with a **flight simulator**, **black box recorder**, and **pre-flight checklist**.

---

## ✨ Key Highlights

- 🧪 **Paper Trading (Simulator Mode)** — test strategies without risking capital
- 🔁 **Dual-Core Engine** — seamless switch between PAPER & REAL trading
- 🛡 **Strong Validation Layer** — blocks bad orders before they hit the exchange
- 🧱 **Clean Architecture** — strict separation of concerns
- 📝 **High-Performance Logging** — powered by `loguru` with rotation
- 🧑‍💻 **Interactive & Scriptable CLI** — beginner-friendly and automation-ready

---

## 📑 Table of Contents

- [Project Overview & Intuition](#-project-overview--intuition)
- [Architecture & Modules](#-architecture--modules)
- [Installation & Setup](#-installation--setup)
- [Configuration](#-configuration)
- [Usage Guide](#-usage-guide)
- [Logging & Debugging](#-logging--debugging)
- [Disclaimer](#-disclaimer)

---

## 🧐 Project Overview & Intuition

Most trading bots behave like **opaque black boxes** — when something goes wrong, money disappears and nobody knows why.

This project flips that model by prioritizing:

- **Transparency** — every action is logged
- **Simulation** — test everything before going live
- **Safety Gates** — invalid orders never reach Binance

### ✈️ The “Flight Simulator” Model

Before flying a real jet, pilots train in a simulator. This bot follows the same philosophy.

| Mode | Description |
|----|------------|
| **PAPER** | Fully local simulation using mock clients (safe, no keys needed) |
| **REAL** | Live Binance Futures trading via API |

> ⚠️ **Rule #1:** Never skip the simulator.

---

## 🏗 Architecture & Modules

The codebase follows **Clean Architecture** and **Separation of Concerns** — each file has one clear responsibility.

```text
manish-trading_bot/
├── logs/
├── trading_bot/
    ├── __init__.py          # Package marker
    ├── cli.py               # 🧑‍✈️ The Commander (CLI interface)
    ├── client.py            # 🔀 The Switchboard (REAL vs PAPER routing)
    ├── validators.py        # 🛡 The Bouncer (input validation)
    └── logging_config.py    # 📦 The Black Box (logging & rotation)
```
---
### 1️⃣ Requirements

- **Python 3.8+**
- A terminal (Linux, macOS, Windows)

---

## ⚙️ Installation & Setup

This project uses **modern Python packaging** via `pyproject.toml`.

### Requirements

- **Python 3.10+**

---
### Setup
```bash
# Clone the repository
git clone https://github.com/dontknow492/manish-trading-bot.git
cd manish-trading-bot
```

### Option A: Poetry (Recommended)


```bash
# Install dependencies
poetry install

# Activate virtual environment
poetry shell
```

---

### Option B: Pip

```bash
pip install .
```






> ✅ **Tip:** Use a virtual environment (`venv`) to keep things clean.

---

### 🧑‍✈️ `cli.py` — The Commander

- Handles user interaction
- Launches **interactive mode** when arguments are missing
- Passes clean, validated intent to the client layer

**Script Running**
```bash
python -m trading_bot.cli
```
**Sample Flow**
```text
--- Interactive Mode ---
Enter Symbol (e.g., BTCUSDT): BTCUSDT
Enter Side (BUY/SELL): BUY
Enter Type (MARKET/LIMIT): LIMIT
Enter Quantity: 0.001
Enter Price: 50000

```

> It never trades — it only gives orders.

---

### 🔀 `client.py` — The Switchboard

- Central execution layer
- Implements a **Wrapper / Factory Pattern**
- Routes requests to:
  - `MockBinanceClient` (PAPER)
  - `BinanceClient` (REAL)

✅ Eliminates `if TRADING_MODE == ...` checks everywhere else.

---

### 🛡 `validators.py` — The Bouncer

- Pure validation functions
- Catches:
  - Negative prices
  - Invalid symbols
  - Type mismatches (`"100"` vs `100.0`)

> Bad data never enters the system.

---

### 📦 `logging_config.py` — The Black Box

Powered by **loguru**:

- 🎨 Colored console logs
- 📁 File logs: `logs/trading_bot.log`
- 🔁 Automatic rotation (5MB per file)

Your disk stays safe. Your trades stay traceable.

---

## 🔧 Configuration

Secrets are managed via environment variables.

> ❌ Never commit API keys to GitHub.

### `.env` Configuration

```env
# --- TRADING MODE ---
# PAPER = Simulator (Safe)
# REAL  = Live Trading
TRADING_MODE=PAPER

# --- NETWORK ---
# True  = Binance Testnet
# False = Real Futures Market
BINANCE_TESTNET=True

# --- API CREDENTIALS ---
# Required only if TRADING_MODE=REAL
BINANCE_API_KEY=your_key_here
BINANCE_API_SECRET=your_secret_here
```

---

## 🚀 Usage Guide

### 1️⃣ Interactive Mode (Beginner-Friendly)

Run without arguments — the bot will guide you step-by-step.

```bash
python -m trading_bot.cli
```

**Sample Flow**
```text
--- Interactive Mode ---
Symbol (BTCUSDT): BTCUSDT
Side (BUY/SELL): BUY
Quantity: 0.1
✅ Order placed successfully
```

---

### 2️⃣ Commander Mode (Automation)

Pass all arguments directly — ideal for scripts & cron jobs.

```bash
python -m trading_bot.cli \
  --symbol ETHUSDT \
  --side SELL \
  --type LIMIT \
  --quantity 1.5 \
  --price 2500
```

---

### CLI Argument Reference

| Flag | Description | Type | Example |
|----|------------|------|--------|
| `--symbol` | Trading pair | str | BTCUSDT |
| `--side` | Buy or Sell | str | BUY |
| `--type` | Order type | str | MARKET, LIMIT |
| `--quantity` | Order size | float | 0.05 |
| `--price` | Limit price | float | 50000 |

---

## 📜 Logging & Debugging

Logs are your **single source of truth**.

- 🖥 **Console:** Human-readable INFO logs
- 📁 **File:** Full DEBUG logs in `logs/trading_bot.log`

### Example Log Output

```text
2026-01-28 14:00:01 | INFO  | [REAL] BUY LIMIT 0.1 BTCUSDT
2026-01-28 14:00:02 | DEBUG | Payload: {'symbol': 'BTCUSDT', 'price': '50000'}
2026-01-28 14:00:02 | INFO  | Order ID: 88721331 | Status: NEW
```

---

## 🛡 Disclaimer

> This project is for **educational purposes only**.

Cryptocurrency trading carries significant risk. The authors are **not responsible** for financial losses. Always test thoroughly in **PAPER mode** before deploying real capital.

---

⭐ If this project helped you, consider starring the repository — it genuinely helps.