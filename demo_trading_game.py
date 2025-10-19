"""
Trading Simulator Game - Quick Demo
Automated demonstration of game features
"""

from trading_simulator_game import TradingSimulator
import time

print("""
╔══════════════════════════════════════════════════════════════╗
║         TRADING SIMULATOR GAME - DEMO MODE                   ║
║         Watch automated gameplay demonstration               ║
╚══════════════════════════════════════════════════════════════╝

This demo will show you:
✓ Creating a player
✓ Opening long positions
✓ Opening short positions
✓ Closing trades
✓ Leveling up
✓ Unlocking achievements
✓ Viewing statistics

Let's begin!
""")

time.sleep(2)

# Create demo player
print("\n" + "="*80)
print("STEP 1: Creating Player")
print("="*80)
player = TradingSimulator("DemoTrader", starting_capital=10000)

time.sleep(2)

# View initial stats
print("\n" + "="*80)
print("STEP 2: Initial Statistics")
print("="*80)
player.view_stats()

time.sleep(3)

# Open first long position
print("\n" + "="*80)
print("STEP 3: Opening Long Position on BTC")
print("="*80)
player.buy('BTC/USDT', size_pct=20, stop_loss_pct=2, take_profit_pct=5)

time.sleep(3)

# Open second position
print("\n" + "="*80)
print("STEP 4: Opening Another Long Position")
print("="*80)
player.buy('BTC/USDT', size_pct=15, stop_loss_pct=3, take_profit_pct=8)

time.sleep(3)

# View open positions
print("\n" + "="*80)
print("STEP 5: Viewing Open Positions")
print("="*80)
player.view_positions()

time.sleep(3)

# Close first position
print("\n" + "="*80)
print("STEP 6: Closing First Position")
print("="*80)
if player.positions:
    player.close_position(player.positions[0]['id'])

time.sleep(3)

# Check stops
print("\n" + "="*80)
print("STEP 7: Checking Stop Loss / Take Profit")
print("="*80)
player.check_stops()

time.sleep(3)

# Try to open a short (will fail if level < 3)
print("\n" + "="*80)
print("STEP 8: Attempting Short Position (requires level 3)")
print("="*80)
player.short('BTC/USDT', size_pct=10, stop_loss_pct=2, take_profit_pct=5)

time.sleep(3)

# View final stats
print("\n" + "="*80)
print("STEP 9: Final Statistics")
print("="*80)
player.view_stats()

time.sleep(2)

# Show leaderboard
print("\n" + "="*80)
print("STEP 10: Global Leaderboard")
print("="*80)
player.leaderboard()

print("\n" + "="*80)
print("✅ DEMO COMPLETE!")
print("="*80)
print("""
What you just saw:
✓ Player creation with $10,000 capital
✓ Opening long positions
✓ Position management
✓ Closing trades for profit/loss
✓ XP and leveling system
✓ Achievement tracking
✓ Global leaderboard

To play the full game:
   python trading_simulator_game.py

To compete with others:
   python trading_competition.py

Read the guide:
   TRADING_GAME_GUIDE.md

Happy trading! 🎮💰
""")
