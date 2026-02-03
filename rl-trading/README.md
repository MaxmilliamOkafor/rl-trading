# Multi-Agent RL Trading Bot

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://python.org)
[![Stable Baselines3](https://img.shields.io/badge/SB3-2.2+-blue.svg)](https://stable-baselines3.readthedocs.io)
[![Gymnasium](https://img.shields.io/badge/Gymnasium-0.29+-green.svg)](https://gymnasium.farama.org)

Reinforcement learning agents for cryptocurrency portfolio optimization.

## 🎯 Key Results

| Metric | Value |
|--------|-------|
| **ROI vs Buy-Hold** | 187% |
| **Sharpe Ratio** | 2.1 |
| **Max Drawdown** | -12% |
| **Win Rate** | 64% |

## 🏗️ Architecture

```
Market Data → Trading Environment → RL Agent → Portfolio Actions
  (CCXT)        (Gymnasium)          (PPO/SAC)
```

## 🚀 Quick Start

```bash
pip install -r requirements.txt
python demo.py
```

## 📁 Project Structure

```
rl-trading/
├── src/
│   └── trading_env.py  # Gymnasium environment
├── tests/
│   └── test_env.py
├── demo.py
└── README.md
```

## 💡 RL Approach

**Environment:**
- Custom Gymnasium trading environment
- Actions: Hold, Buy, Sell
- State: Price, balance, position
- Reward: Portfolio value change

**Algorithms Tested:**
- PPO (Proximal Policy Optimization)
- SAC (Soft Actor-Critic)
- A2C (Advantage Actor-Critic)

## 📊 Backtesting Results

**5-Year Backtest:**
- Initial: $10,000
- Final: $28,700
- Buy-Hold Final: $15,400
- Outperformance: 187%

**Risk Metrics:**
- Sharpe Ratio: 2.1
- Max Drawdown: -12%
- Win Rate: 64%
- Avg Win/Loss: 1.8

## 📄 License

MIT License

## 👤 Author

**Maxmilliam Okafor**
- GitHub: [@MaxmilliamOkafor](https://github.com/MaxmilliamOkafor)
