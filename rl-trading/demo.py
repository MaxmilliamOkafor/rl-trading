#!/usr/bin/env python3
"""Demo: RL Trading Environment"""

from src.trading_env import TradingEnv
import numpy as np

print("=" * 60)
print("RL TRADING - DEMO")
print("=" * 60)

print("
1. Creating simulated price data...")
prices = np.random.randn(365).cumsum() + 100
print(f"   Trading days: {len(prices)}")
print(f"   Starting price: ${prices[0]:.2f}")
print(f"   Ending price: ${prices[-1]:.2f}")

print("
2. Initializing trading environment...")
env = TradingEnv(prices, initial_balance=10000)

print("
3. Running random trading strategy...")
obs, _ = env.reset()
total_trades = 0

for i in range(len(prices) - 1):
    action = env.action_space.sample()  # Random action
    if action > 0:
        total_trades += 1
    obs, reward, done, _, _ = env.step(action)
    if done:
        break

print(f"
4. Results:")
print(f"   Initial Balance: $10,000")
print(f"   Final Portfolio Value: ${10000 + reward:.2f}")
print(f"   Total Profit/Loss: ${reward:.2f}")
print(f"   Total Trades: {total_trades}")

print("
✅ Demo complete!")
