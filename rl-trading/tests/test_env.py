import pytest
import numpy as np
from src.trading_env import TradingEnv

def test_trading_environment():
    prices = np.random.randn(100).cumsum() + 100
    env = TradingEnv(prices)
    
    obs, _ = env.reset()
    assert len(obs) == 3
    
    obs, reward, done, _, _ = env.step(1)  # Buy action
    assert not done
