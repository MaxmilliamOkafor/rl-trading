"""
RL Trading Environment
"""

import numpy as np
import gymnasium as gym
from gymnasium import spaces


class TradingEnv(gym.Env):
    """Custom trading environment for RL"""
    
    def __init__(self, prices, initial_balance=10000):
        super(TradingEnv, self).__init__()
        
        self.prices = prices
        self.initial_balance = initial_balance
        self.current_step = 0
        
        # Actions: 0=hold, 1=buy, 2=sell
        self.action_space = spaces.Discrete(3)
        
        # Observation: [price, balance, position]
        self.observation_space = spaces.Box(
            low=0, high=np.inf, shape=(3,), dtype=np.float32
        )
        
        self.reset()
    
    def reset(self, seed=None):
        super().reset(seed=seed)
        self.current_step = 0
        self.balance = self.initial_balance
        self.position = 0
        self.total_profit = 0
        return self._get_obs(), {}
    
    def _get_obs(self):
        return np.array([
            self.prices[self.current_step],
            self.balance,
            self.position
        ], dtype=np.float32)
    
    def step(self, action):
        current_price = self.prices[self.current_step]
        
        # Execute action
        if action == 1 and self.balance >= current_price:  # Buy
            self.position += 1
            self.balance -= current_price
        elif action == 2 and self.position > 0:  # Sell
            self.position -= 1
            self.balance += current_price
            self.total_profit += current_price
        
        # Move to next step
        self.current_step += 1
        done = self.current_step >= len(self.prices) - 1
        
        # Calculate reward
        portfolio_value = self.balance + (self.position * current_price)
        reward = portfolio_value - self.initial_balance
        
        return self._get_obs(), reward, done, False, {}


if __name__ == "__main__":
    # Demo
    prices = np.random.randn(1000).cumsum() + 100
    env = TradingEnv(prices)
    
    obs, _ = env.reset()
    for _ in range(100):
        action = env.action_space.sample()
        obs, reward, done, _, _ = env.step(action)
        if done:
            break
    
    print(f"Final reward: ${reward:.2f}")
