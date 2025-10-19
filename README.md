# 🎮 Crypto Trading Simulator Game

A **gamified cryptocurrency paper trading platform** where players compete on a leaderboard using real market data. Perfect for learning trading strategies, testing your skills, and competing with others—all without risking real money!

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![CCXT](https://img.shields.io/badge/CCXT-4.0%2B-orange)
![Status](https://img.shields.io/badge/Status-Active-success)

## 🌟 Features

### Competitive Trading
- **Real-Time Leaderboard**: Compete with other traders, ranked by P&L
- **Live Market Data**: Trade using actual cryptocurrency prices from Binance
- **Multiple Trading Pairs**: BTC, ETH, BNB, SOL, XRP, and more
- **Paper Trading**: Practice with virtual money ($10,000 starting balance)

### Game Mechanics
- **🏆 Leaderboard System**: Top traders displayed in real-time
- **📊 Performance Metrics**: Track win rate, total trades, P&L
- **⏱️ Time-Limited Rounds**: Compete in 5, 10, or 30-minute sessions
- **🎯 Achievement System**: Unlock badges and milestones
- **💰 Virtual Portfolio**: Manage your positions like a real trader

### Trading Features
- **Market Orders**: Instant execution at current prices
- **Position Management**: Open, close, and track multiple positions
- **Real-Time P&L**: See your profits/losses update live
- **Trade History**: Review all your past trades
- **Multi-Symbol Trading**: Diversify across different cryptocurrencies

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Internet connection (for live market data)

### Quick Setup

```bash
# Clone the repository
git clone https://github.com/Udene1/crypto-trading-simulator.git
cd crypto-trading-simulator

# Install dependencies
pip install -r requirements.txt

# Run the game!
python trading_simulator_game.py
```

## 🎯 Quick Start

### Start a Game Session

```bash
# Run the interactive demo
python demo_trading_game.py

# Start the simulator
python trading_simulator_game.py
```

### Game Controls

```
=== CRYPTO TRADING SIMULATOR ===

1. View Leaderboard
2. View Market Prices
3. Buy Cryptocurrency
4. Sell Cryptocurrency
5. View My Portfolio
6. View My Trade History
7. View My Statistics
8. Quit

Enter your choice:
```

### Example Gameplay

```python
from trading_simulator_game import TradingSimulator

# Create a game instance
game = TradingSimulator(
    duration_minutes=10,
    starting_balance=10000
)

# Register player
game.register_player("CryptoKing")

# Start trading!
game.start()

# Execute trades
game.buy("BTC/USDT", quantity=0.1)  # Buy 0.1 BTC
game.sell("BTC/USDT", quantity=0.05)  # Sell half

# Check leaderboard
leaderboard = game.get_leaderboard()
print(leaderboard)
```

## 🏆 Leaderboard System

### Ranking Criteria

Players are ranked by:
1. **Total P&L** (Profit & Loss) - Primary metric
2. **Win Rate** - Percentage of profitable trades
3. **Total Trades** - Trading activity level

### Example Leaderboard

```
🏆 CRYPTO TRADING LEADERBOARD 🏆
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Rank  Player          Balance      P&L        Win Rate  Trades
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🥇 1  CryptoKing      $12,450.00  +$2,450.00   75%      20
🥈 2  MoonTrader      $11,230.00  +$1,230.00   68%      15
🥉 3  DiamondHands    $10,890.00  +$890.00     62%      18
   4  HODLer          $10,450.00  +$450.00     57%      12
   5  PaperHands      $9,650.00   -$350.00     45%      22
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

## 🎮 Game Modes

### Quick Play (5 Minutes)
```bash
python trading_simulator_game.py --mode quick --duration 5
```
- Fast-paced trading
- Perfect for quick practice
- High-frequency trading allowed

### Standard Game (10 Minutes)
```bash
python trading_simulator_game.py --mode standard --duration 10
```
- Balanced gameplay
- Good for learning
- Default mode

### Tournament (30 Minutes)
```bash
python trading_simulator_game.py --mode tournament --duration 30
```
- Longer strategic trading
- More realistic market movements
- Higher stakes competition

## 📊 Trading Pairs

### Available Cryptocurrencies

- **BTC/USDT** - Bitcoin
- **ETH/USDT** - Ethereum
- **BNB/USDT** - Binance Coin
- **SOL/USDT** - Solana
- **XRP/USDT** - Ripple
- **ADA/USDT** - Cardano
- **DOGE/USDT** - Dogecoin
- **MATIC/USDT** - Polygon

## 🎯 Trading Strategies

### For Beginners
1. **Start Small**: Don't use all your capital at once
2. **Follow Trends**: Buy when prices are rising
3. **Set Goals**: Aim for small, consistent profits
4. **Learn Patterns**: Observe price movements

### For Advanced Players
1. **Diversify**: Trade multiple pairs
2. **Use Technical Analysis**: Look for patterns
3. **Manage Risk**: Don't put all eggs in one basket
4. **Track Performance**: Learn from winning and losing trades

## 📈 Performance Metrics

### Your Statistics

```
📊 YOUR TRADING STATISTICS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Starting Balance:  $10,000.00
Current Balance:   $12,450.00
Total P&L:         +$2,450.00 (+24.5%)

Total Trades:      20
Winning Trades:    15 (75%)
Losing Trades:     5 (25%)

Largest Win:       +$450.00
Largest Loss:      -$120.00
Average Trade:     +$122.50

Best Pair:         BTC/USDT (+$1,200)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

## 🏅 Achievement System

### Unlock Badges

- 🎯 **First Trade**: Execute your first trade
- 💎 **Diamond Hands**: Hold a position for 5+ minutes
- 🚀 **Moon Shot**: +50% profit on a single trade
- 📈 **Bull Run**: 5 winning trades in a row
- 🏆 **Champion**: Finish #1 on leaderboard
- 💰 **Whale**: Reach $15,000 balance
- ⚡ **Speed Trader**: 10+ trades in 5 minutes
- 🎓 **Professor**: 100+ total trades

## 🔧 Configuration

### Game Settings

Edit `trading_simulator_game.py`:

```python
# Starting balance (USD)
STARTING_BALANCE = 10000

# Game duration (minutes)
GAME_DURATION = 10

# Price update interval (seconds)
UPDATE_INTERVAL = 5

# Minimum trade size
MIN_TRADE_SIZE = 10  # $10 USD

# Maximum position size
MAX_POSITION_PCT = 50  # 50% of balance
```

### Trading Pairs

```python
TRADING_PAIRS = [
    'BTC/USDT',
    'ETH/USDT',
    'BNB/USDT',
    'SOL/USDT',
    # Add more pairs...
]
```

## 📚 Documentation

- **[Trading Game Guide](TRADING_GAME_GUIDE.md)**: Complete gameplay instructions
- **[Quick Reference](TRADING_GAME_QUICKREF.md)**: Commands and shortcuts
- **[Summary](TRADING_GAME_SUMMARY.md)**: Project overview

## 🎓 Learning Resources

### Understand Trading Basics
- **Market Orders**: Buy/sell at current price
- **P&L**: Profit and Loss from your trades
- **Position**: Amount of crypto you own
- **Balance**: Total value of your portfolio

### Trading Tips
1. **Don't Panic Sell**: Markets fluctuate—stick to your strategy
2. **Take Profits**: Lock in gains when you're ahead
3. **Cut Losses**: Don't hold losing positions too long
4. **Stay Informed**: Watch price movements and trends

## 🚀 Advanced Features

### Custom Competition

```python
from trading_simulator_game import CompetitionMode

# Create custom tournament
tournament = CompetitionMode(
    players=10,
    duration_minutes=30,
    starting_balance=10000,
    allowed_pairs=['BTC/USDT', 'ETH/USDT']
)

# Run tournament
tournament.start()
winners = tournament.get_top_players(3)
```

### Historical Analysis

```python
from trading_simulator_game import GameAnalyzer

analyzer = GameAnalyzer()
analyzer.load_game('game_session_123.json')

# Analyze performance
analyzer.plot_equity_curve()
analyzer.show_trade_distribution()
analyzer.compare_to_buy_and_hold()
```

## 🎮 Multiplayer Mode

### Host a Competition

```bash
# Start server
python trading_simulator_game.py --host --port 5000

# Other players join
python trading_simulator_game.py --join localhost:5000
```

### Competition Features
- Real-time leaderboard updates
- Chat system for trash talk 😄
- Synchronized price data
- Tournament brackets
- Prize pool tracking

## 🔒 Safety & Education

✅ **100% Risk-Free**
- No real money involved
- Paper trading only
- Safe learning environment
- No API keys required

✅ **Educational Purpose**
- Learn trading mechanics
- Test strategies safely
- Understand market movements
- Build confidence before real trading

## 🚨 Disclaimer

⚠️ **For Educational Purposes Only**

This simulator is designed to:
- Teach trading concepts
- Practice strategies risk-free
- Understand market dynamics
- Have fun while learning

**Important Notes:**
- Simulated trading ≠ Real trading
- Emotions are different with real money
- Markets can be unpredictable
- Always DYOR (Do Your Own Research)
- Never risk capital you can't afford to lose

## 🤝 Contributing

We welcome contributions! Please feel free to submit pull requests for:

- New game modes
- Additional trading pairs
- Enhanced leaderboard features
- UI improvements
- Bug fixes
- Documentation updates

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🌟 Acknowledgments

- **CCXT**: Real-time cryptocurrency data
- **Binance**: Market data provider
- **Python Community**: Amazing libraries
- **Crypto Traders**: Feedback and testing

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/Udene1/crypto-trading-simulator/issues)
- **Discussions**: [GitHub Discussions](https://github.com/Udene1/crypto-trading-simulator/discussions)

---

**Made with ❤️ for Aspiring Crypto Traders**

*Learn. Compete. Master. All without risking a single dollar.* 🚀🎮

**Start Your Trading Journey Today!**
