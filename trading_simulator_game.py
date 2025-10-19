"""
Trading Simulator Game - Paper Trading Competition Platform
Learn trading with virtual currency, compete on leaderboards, earn achievements!
"""

import pandas as pd
import numpy as np
import json
import os
from datetime import datetime, timedelta
import ccxt
import matplotlib.pyplot as plt
from collections import defaultdict
import hashlib

class TradingSimulator:
    """
    Paper Trading Simulator with Gamification
    
    Features:
    - Virtual currency ($10,000 starting capital)
    - Real-time price data
    - Multiple trading strategies to unlock
    - Achievement system
    - Leaderboards
    - Daily challenges
    - Trading levels (Newbie → Pro → Legend)
    """
    
    def __init__(self, player_name, starting_capital=10000):
        """
        Initialize trading simulator
        
        Args:
            player_name: Player's name/username
            starting_capital: Starting virtual money
        """
        self.player_name = player_name
        self.player_id = self._generate_player_id(player_name)
        self.starting_capital = starting_capital
        self.capital = starting_capital
        self.positions = []
        self.trade_history = []
        self.achievements = []
        self.daily_challenges = []
        
        # Game stats
        self.level = 1
        self.xp = 0
        self.trades_count = 0
        self.wins = 0
        self.losses = 0
        self.total_profit = 0
        self.max_drawdown = 0
        self.longest_win_streak = 0
        self.current_win_streak = 0
        
        # Available symbols (unlock more as you level up)
        self.unlocked_symbols = ['BTC/USDT']
        self.all_symbols = [
            'BTC/USDT', 'ETH/USDT', 'SOL/USDT', 'BNB/USDT', 
            'XRP/USDT', 'ADA/USDT', 'DOGE/USDT', 'MATIC/USDT'
        ]
        
        # Exchange connection
        self.exchange = self._init_exchange()
        
        # Load player data if exists
        self._load_player_data()
        
        print(f"\n🎮 Welcome to Trading Simulator, {player_name}!")
        print(f"💰 Starting Capital: ${self.capital:,.2f}")
        print(f"⭐ Level: {self.level}")
        print(f"🎯 XP: {self.xp}")
    
    def _generate_player_id(self, name):
        """Generate unique player ID"""
        return hashlib.md5(name.encode()).hexdigest()[:8]
    
    def _init_exchange(self):
        """Initialize exchange for real-time prices"""
        try:
            exchange = ccxt.binance({
                'enableRateLimit': True,
                'options': {'defaultType': 'future'}
            })
            exchange.load_markets()
            return exchange
        except:
            print("⚠️  Offline mode - using simulated prices")
            return None
    
    def _load_player_data(self):
        """Load saved player progress"""
        filename = f"player_{self.player_id}.json"
        if os.path.exists(filename):
            with open(filename, 'r') as f:
                data = json.load(f)
                self.capital = data.get('capital', self.starting_capital)
                self.level = data.get('level', 1)
                self.xp = data.get('xp', 0)
                self.trades_count = data.get('trades_count', 0)
                self.wins = data.get('wins', 0)
                self.losses = data.get('losses', 0)
                self.total_profit = data.get('total_profit', 0)
                self.achievements = data.get('achievements', [])
                self.unlocked_symbols = data.get('unlocked_symbols', ['BTC/USDT'])
                self.trade_history = data.get('trade_history', [])
                print(f"✅ Loaded saved progress!")
    
    def _save_player_data(self):
        """Save player progress"""
        data = {
            'player_name': self.player_name,
            'player_id': self.player_id,
            'capital': self.capital,
            'level': self.level,
            'xp': self.xp,
            'trades_count': self.trades_count,
            'wins': self.wins,
            'losses': self.losses,
            'total_profit': self.total_profit,
            'achievements': self.achievements,
            'unlocked_symbols': self.unlocked_symbols,
            'trade_history': self.trade_history[-100:],  # Keep last 100 trades
            'last_save': datetime.now().isoformat()
        }
        filename = f"player_{self.player_id}.json"
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
    
    def get_current_price(self, symbol):
        """Get current market price"""
        try:
            if self.exchange:
                ticker = self.exchange.fetch_ticker(symbol)
                return ticker['last']
            else:
                # Simulated prices
                prices = {
                    'BTC/USDT': 67000 + np.random.uniform(-500, 500),
                    'ETH/USDT': 3000 + np.random.uniform(-50, 50),
                    'SOL/USDT': 150 + np.random.uniform(-5, 5),
                    'BNB/USDT': 600 + np.random.uniform(-10, 10),
                    'XRP/USDT': 0.60 + np.random.uniform(-0.02, 0.02),
                    'ADA/USDT': 0.40 + np.random.uniform(-0.01, 0.01),
                    'DOGE/USDT': 0.15 + np.random.uniform(-0.01, 0.01),
                    'MATIC/USDT': 0.80 + np.random.uniform(-0.05, 0.05)
                }
                return prices.get(symbol, 100)
        except Exception as e:
            print(f"⚠️  Price fetch error: {e}")
            return None
    
    def buy(self, symbol, size_pct=10, stop_loss_pct=2, take_profit_pct=5):
        """
        Open a long position
        
        Args:
            symbol: Trading pair (e.g., 'BTC/USDT')
            size_pct: Percentage of capital to use (1-100)
            stop_loss_pct: Stop loss percentage
            take_profit_pct: Take profit percentage
        """
        if symbol not in self.unlocked_symbols:
            print(f"🔒 {symbol} is locked! Reach level {self._required_level(symbol)} to unlock.")
            return False
        
        price = self.get_current_price(symbol)
        if not price:
            print("❌ Cannot get price")
            return False
        
        # Calculate position size
        position_value = self.capital * (size_pct / 100)
        if position_value < 10:
            print("❌ Minimum position size: $10")
            return False
        
        if position_value > self.capital:
            print("❌ Insufficient capital!")
            return False
        
        quantity = position_value / price
        
        # Create position
        position = {
            'id': len(self.trade_history) + 1,
            'symbol': symbol,
            'side': 'LONG',
            'entry_price': price,
            'quantity': quantity,
            'position_value': position_value,
            'stop_loss': price * (1 - stop_loss_pct / 100),
            'take_profit': price * (1 + take_profit_pct / 100),
            'opened_at': datetime.now().isoformat(),
            'status': 'OPEN'
        }
        
        self.positions.append(position)
        self.capital -= position_value
        
        print(f"\n✅ LONG POSITION OPENED")
        print(f"Symbol: {symbol}")
        print(f"Entry: ${price:,.2f}")
        print(f"Quantity: {quantity:.6f}")
        print(f"Value: ${position_value:,.2f}")
        print(f"Stop Loss: ${position['stop_loss']:,.2f} (-{stop_loss_pct}%)")
        print(f"Take Profit: ${position['take_profit']:,.2f} (+{take_profit_pct}%)")
        print(f"Remaining Capital: ${self.capital:,.2f}")
        
        # Award XP for opening trade
        self._award_xp(10, "Opened trade")
        
        return True
    
    def short(self, symbol, size_pct=10, stop_loss_pct=2, take_profit_pct=5):
        """
        Open a short position
        
        Args:
            symbol: Trading pair
            size_pct: Percentage of capital to use
            stop_loss_pct: Stop loss percentage
            take_profit_pct: Take profit percentage
        """
        if self.level < 3:
            print(f"🔒 Short selling unlocked at level 3! Current level: {self.level}")
            return False
        
        if symbol not in self.unlocked_symbols:
            print(f"🔒 {symbol} is locked!")
            return False
        
        price = self.get_current_price(symbol)
        if not price:
            return False
        
        position_value = self.capital * (size_pct / 100)
        if position_value < 10 or position_value > self.capital:
            print("❌ Invalid position size")
            return False
        
        quantity = position_value / price
        
        position = {
            'id': len(self.trade_history) + 1,
            'symbol': symbol,
            'side': 'SHORT',
            'entry_price': price,
            'quantity': quantity,
            'position_value': position_value,
            'stop_loss': price * (1 + stop_loss_pct / 100),
            'take_profit': price * (1 - take_profit_pct / 100),
            'opened_at': datetime.now().isoformat(),
            'status': 'OPEN'
        }
        
        self.positions.append(position)
        self.capital -= position_value
        
        print(f"\n✅ SHORT POSITION OPENED")
        print(f"Symbol: {symbol}")
        print(f"Entry: ${price:,.2f}")
        print(f"Quantity: {quantity:.6f}")
        print(f"Value: ${position_value:,.2f}")
        print(f"Stop Loss: ${position['stop_loss']:,.2f} (+{stop_loss_pct}%)")
        print(f"Take Profit: ${position['take_profit']:,.2f} (-{take_profit_pct}%)")
        
        self._award_xp(15, "Opened short trade")
        
        return True
    
    def close_position(self, position_id):
        """Close a position manually"""
        position = None
        for pos in self.positions:
            if pos['id'] == position_id and pos['status'] == 'OPEN':
                position = pos
                break
        
        if not position:
            print(f"❌ Position {position_id} not found or already closed")
            return False
        
        current_price = self.get_current_price(position['symbol'])
        if not current_price:
            return False
        
        # Calculate P&L
        if position['side'] == 'LONG':
            pnl = (current_price - position['entry_price']) * position['quantity']
            pnl_pct = ((current_price / position['entry_price']) - 1) * 100
        else:  # SHORT
            pnl = (position['entry_price'] - current_price) * position['quantity']
            pnl_pct = ((position['entry_price'] / current_price) - 1) * 100
        
        # Return capital + profit/loss
        closing_value = position['position_value'] + pnl
        self.capital += closing_value
        
        # Update position
        position['status'] = 'CLOSED'
        position['exit_price'] = current_price
        position['pnl'] = pnl
        position['pnl_pct'] = pnl_pct
        position['closed_at'] = datetime.now().isoformat()
        
        # Update stats
        self.trades_count += 1
        self.total_profit += pnl
        
        if pnl > 0:
            self.wins += 1
            self.current_win_streak += 1
            self.longest_win_streak = max(self.longest_win_streak, self.current_win_streak)
            print(f"\n💰 WIN! Position closed")
        else:
            self.losses += 1
            self.current_win_streak = 0
            print(f"\n📉 LOSS. Position closed")
        
        print(f"Symbol: {position['symbol']}")
        print(f"Entry: ${position['entry_price']:,.2f}")
        print(f"Exit: ${current_price:,.2f}")
        print(f"P&L: ${pnl:,.2f} ({pnl_pct:+.2f}%)")
        print(f"New Capital: ${self.capital:,.2f}")
        
        # Move to history
        self.trade_history.append(position)
        
        # Award XP
        xp_amount = max(10, int(abs(pnl_pct) * 2))
        self._award_xp(xp_amount, f"Closed trade with {pnl_pct:+.2f}% P&L")
        
        # Check achievements
        self._check_achievements()
        
        # Save progress
        self._save_player_data()
        
        return True
    
    def check_stops(self):
        """Check if any positions hit stop loss or take profit"""
        for position in self.positions:
            if position['status'] != 'OPEN':
                continue
            
            current_price = self.get_current_price(position['symbol'])
            if not current_price:
                continue
            
            # Check stop loss
            if position['side'] == 'LONG' and current_price <= position['stop_loss']:
                print(f"\n🛑 STOP LOSS HIT: {position['symbol']} #{position['id']}")
                self.close_position(position['id'])
            elif position['side'] == 'SHORT' and current_price >= position['stop_loss']:
                print(f"\n🛑 STOP LOSS HIT: {position['symbol']} #{position['id']}")
                self.close_position(position['id'])
            
            # Check take profit
            elif position['side'] == 'LONG' and current_price >= position['take_profit']:
                print(f"\n🎯 TAKE PROFIT HIT: {position['symbol']} #{position['id']}")
                self.close_position(position['id'])
            elif position['side'] == 'SHORT' and current_price <= position['take_profit']:
                print(f"\n🎯 TAKE PROFIT HIT: {position['symbol']} #{position['id']}")
                self.close_position(position['id'])
    
    def view_positions(self):
        """View all open positions"""
        if not self.positions:
            print("\n📊 No open positions")
            return
        
        print(f"\n{'='*80}")
        print(f"📊 OPEN POSITIONS ({len(self.positions)})")
        print(f"{'='*80}")
        
        for pos in self.positions:
            if pos['status'] != 'OPEN':
                continue
            
            current_price = self.get_current_price(pos['symbol'])
            if not current_price:
                continue
            
            # Calculate unrealized P&L
            if pos['side'] == 'LONG':
                pnl = (current_price - pos['entry_price']) * pos['quantity']
                pnl_pct = ((current_price / pos['entry_price']) - 1) * 100
            else:
                pnl = (pos['entry_price'] - current_price) * pos['quantity']
                pnl_pct = ((pos['entry_price'] / current_price) - 1) * 100
            
            status_emoji = "💰" if pnl > 0 else "📉"
            
            print(f"\nPosition #{pos['id']} - {pos['symbol']} {pos['side']} {status_emoji}")
            print(f"  Entry: ${pos['entry_price']:,.2f}")
            print(f"  Current: ${current_price:,.2f}")
            print(f"  Size: {pos['quantity']:.6f} (${pos['position_value']:,.2f})")
            print(f"  Unrealized P&L: ${pnl:,.2f} ({pnl_pct:+.2f}%)")
            print(f"  Stop Loss: ${pos['stop_loss']:,.2f}")
            print(f"  Take Profit: ${pos['take_profit']:,.2f}")
    
    def view_stats(self):
        """View player statistics"""
        win_rate = (self.wins / self.trades_count * 100) if self.trades_count > 0 else 0
        total_value = self.capital + sum(
            pos['position_value'] for pos in self.positions if pos['status'] == 'OPEN'
        )
        roi = ((total_value / self.starting_capital) - 1) * 100
        
        print(f"\n{'='*80}")
        print(f"📈 PLAYER STATS - {self.player_name}")
        print(f"{'='*80}")
        print(f"\n💰 CAPITAL")
        print(f"  Available: ${self.capital:,.2f}")
        print(f"  In Positions: ${sum(p['position_value'] for p in self.positions if p['status'] == 'OPEN'):,.2f}")
        print(f"  Total Value: ${total_value:,.2f}")
        print(f"  ROI: {roi:+.2f}%")
        
        print(f"\n🎯 TRADING PERFORMANCE")
        print(f"  Total Trades: {self.trades_count}")
        print(f"  Wins: {self.wins} 💰")
        print(f"  Losses: {self.losses} 📉")
        print(f"  Win Rate: {win_rate:.1f}%")
        print(f"  Total Profit: ${self.total_profit:,.2f}")
        print(f"  Longest Win Streak: {self.longest_win_streak}")
        
        print(f"\n⭐ LEVEL & XP")
        print(f"  Level: {self.level}")
        print(f"  XP: {self.xp} / {self._xp_for_next_level()}")
        print(f"  Progress: {self._level_progress_bar()}")
        
        print(f"\n🏆 ACHIEVEMENTS")
        print(f"  Unlocked: {len(self.achievements)}")
        if self.achievements:
            for ach in self.achievements[-5:]:  # Show last 5
                print(f"    🏅 {ach}")
        
        print(f"\n🔓 UNLOCKED SYMBOLS")
        print(f"  {', '.join(self.unlocked_symbols)}")
    
    def _award_xp(self, amount, reason=""):
        """Award XP and check for level up"""
        self.xp += amount
        print(f"✨ +{amount} XP", end="")
        if reason:
            print(f" ({reason})", end="")
        print()
        
        # Check level up
        while self.xp >= self._xp_for_next_level():
            self._level_up()
    
    def _xp_for_next_level(self):
        """XP required for next level"""
        return 100 * self.level
    
    def _level_progress_bar(self):
        """Visual progress bar"""
        progress = (self.xp / self._xp_for_next_level())
        bar_length = 20
        filled = int(bar_length * progress)
        bar = "█" * filled + "░" * (bar_length - filled)
        return f"[{bar}] {progress*100:.0f}%"
    
    def _level_up(self):
        """Level up player"""
        self.level += 1
        self.xp -= self._xp_for_next_level()
        
        print(f"\n🎉 LEVEL UP! You are now level {self.level}!")
        
        # Unlock rewards
        if self.level == 2:
            self._unlock_symbol('ETH/USDT')
        elif self.level == 3:
            print("🔓 Short selling unlocked!")
            self._unlock_symbol('SOL/USDT')
        elif self.level == 4:
            self._unlock_symbol('BNB/USDT')
        elif self.level == 5:
            print("🔓 Advanced indicators unlocked!")
            self._unlock_symbol('XRP/USDT')
        elif self.level == 10:
            print("🔓 All symbols unlocked!")
            self.unlocked_symbols = self.all_symbols.copy()
        
        self._save_player_data()
    
    def _unlock_symbol(self, symbol):
        """Unlock a trading symbol"""
        if symbol not in self.unlocked_symbols:
            self.unlocked_symbols.append(symbol)
            print(f"🔓 {symbol} unlocked!")
    
    def _required_level(self, symbol):
        """Get required level for a symbol"""
        levels = {
            'BTC/USDT': 1,
            'ETH/USDT': 2,
            'SOL/USDT': 3,
            'BNB/USDT': 4,
            'XRP/USDT': 5,
            'ADA/USDT': 6,
            'DOGE/USDT': 7,
            'MATIC/USDT': 8
        }
        return levels.get(symbol, 1)
    
    def _check_achievements(self):
        """Check if player earned any achievements"""
        new_achievements = []
        
        # Trading achievements
        if self.trades_count == 1 and "First Trade" not in self.achievements:
            new_achievements.append("First Trade")
        
        if self.trades_count == 10 and "10 Trades" not in self.achievements:
            new_achievements.append("10 Trades")
        
        if self.trades_count == 100 and "Century Club" not in self.achievements:
            new_achievements.append("Century Club")
        
        # Winning achievements
        if self.wins == 1 and "First Win" not in self.achievements:
            new_achievements.append("First Win")
        
        if self.longest_win_streak == 5 and "Hot Streak" not in self.achievements:
            new_achievements.append("Hot Streak (5 wins)")
        
        if self.longest_win_streak == 10 and "Unstoppable" not in self.achievements:
            new_achievements.append("Unstoppable (10 wins)")
        
        # Profit achievements
        win_rate = (self.wins / self.trades_count * 100) if self.trades_count > 0 else 0
        if win_rate >= 60 and self.trades_count >= 20 and "Profitable Trader" not in self.achievements:
            new_achievements.append("Profitable Trader (60% WR)")
        
        if self.total_profit >= 1000 and "Millionaire Mindset" not in self.achievements:
            new_achievements.append("Millionaire Mindset ($1K profit)")
        
        # Award achievements
        for ach in new_achievements:
            self.achievements.append(ach)
            print(f"\n🏆 ACHIEVEMENT UNLOCKED: {ach}!")
            self._award_xp(50, "Achievement")
    
    def leaderboard(self):
        """Show leaderboard of all players"""
        print(f"\n{'='*80}")
        print(f"🏆 GLOBAL LEADERBOARD")
        print(f"{'='*80}")
        
        # Load all player files
        players = []
        for filename in os.listdir('.'):
            if filename.startswith('player_') and filename.endswith('.json'):
                try:
                    with open(filename, 'r') as f:
                        data = json.load(f)
                        players.append(data)
                except:
                    continue
        
        if not players:
            print("\nNo players found. Be the first!")
            return
        
        # Sort by total value
        players.sort(key=lambda p: p.get('capital', 0) + p.get('total_profit', 0), reverse=True)
        
        print(f"\n{'Rank':<6}{'Player':<20}{'Level':<8}{'Capital':<15}{'Win Rate':<12}{'Trades':<10}")
        print("-" * 80)
        
        for i, player in enumerate(players[:10], 1):  # Top 10
            name = player.get('player_name', 'Unknown')
            level = player.get('level', 1)
            capital = player.get('capital', 0)
            trades = player.get('trades_count', 0)
            wins = player.get('wins', 0)
            win_rate = (wins / trades * 100) if trades > 0 else 0
            
            # Highlight current player
            marker = "👑" if player.get('player_id') == self.player_id else "  "
            
            print(f"{marker} {i:<4}{name:<20}{level:<8}${capital:<14,.2f}{win_rate:<11.1f}%{trades:<10}")
    
    def reset_account(self):
        """Reset account (for practice)"""
        confirm = input(f"\n⚠️  Reset {self.player_name}'s account? All progress will be lost. (yes/no): ")
        if confirm.lower() == 'yes':
            self.capital = self.starting_capital
            self.positions = []
            self.trade_history = []
            self.achievements = []
            self.level = 1
            self.xp = 0
            self.trades_count = 0
            self.wins = 0
            self.losses = 0
            self.total_profit = 0
            self.unlocked_symbols = ['BTC/USDT']
            self._save_player_data()
            print("✅ Account reset successfully!")
        else:
            print("❌ Reset cancelled")


def main():
    """Main game loop"""
    print("""
╔══════════════════════════════════════════════════════════════╗
║         CRYPTO TRADING SIMULATOR - PAPER TRADING GAME        ║
║         Learn Trading • Compete • Win Achievements           ║
╚══════════════════════════════════════════════════════════════╝

🎮 Features:
  • $10,000 virtual capital
  • Real-time crypto prices
  • Level up system (1-50)
  • Unlock new coins as you progress
  • Achievement system
  • Global leaderboard
  • Short selling (unlock at level 3)
  
🎯 Goal: Grow your capital and climb the leaderboard!
""")
    
    # Get or create player
    player_name = input("Enter your player name: ").strip()
    if not player_name:
        player_name = "Trader" + str(np.random.randint(1000, 9999))
    
    sim = TradingSimulator(player_name)
    
    # Main menu loop
    while True:
        print(f"\n{'='*80}")
        print(f"💰 Capital: ${sim.capital:,.2f} | ⭐ Level {sim.level} | 🎯 XP: {sim.xp}/{sim._xp_for_next_level()}")
        print(f"{'='*80}")
        print("\n📋 MENU:")
        print("  1. Buy (Long)")
        print("  2. Short")
        print("  3. View Open Positions")
        print("  4. Close Position")
        print("  5. Check Stops")
        print("  6. View Stats")
        print("  7. Leaderboard")
        print("  8. Reset Account")
        print("  9. Quit")
        
        choice = input("\nEnter choice (1-9): ").strip()
        
        if choice == '1':
            # Buy
            print(f"\nUnlocked symbols: {', '.join(sim.unlocked_symbols)}")
            symbol = input("Symbol (e.g., BTC/USDT): ").strip().upper()
            if '/' not in symbol:
                symbol = symbol + '/USDT'
            
            try:
                size = float(input("Position size % (1-100): ").strip() or 10)
                sl = float(input("Stop loss % (1-10): ").strip() or 2)
                tp = float(input("Take profit % (1-50): ").strip() or 5)
                sim.buy(symbol, size, sl, tp)
            except ValueError:
                print("❌ Invalid input")
        
        elif choice == '2':
            # Short
            print(f"\nUnlocked symbols: {', '.join(sim.unlocked_symbols)}")
            symbol = input("Symbol (e.g., BTC/USDT): ").strip().upper()
            if '/' not in symbol:
                symbol = symbol + '/USDT'
            
            try:
                size = float(input("Position size % (1-100): ").strip() or 10)
                sl = float(input("Stop loss % (1-10): ").strip() or 2)
                tp = float(input("Take profit % (1-50): ").strip() or 5)
                sim.short(symbol, size, sl, tp)
            except ValueError:
                print("❌ Invalid input")
        
        elif choice == '3':
            # View positions
            sim.view_positions()
        
        elif choice == '4':
            # Close position
            sim.view_positions()
            try:
                pos_id = int(input("\nEnter position ID to close: ").strip())
                sim.close_position(pos_id)
            except ValueError:
                print("❌ Invalid position ID")
        
        elif choice == '5':
            # Check stops
            print("\n🔍 Checking stop losses and take profits...")
            sim.check_stops()
        
        elif choice == '6':
            # View stats
            sim.view_stats()
        
        elif choice == '7':
            # Leaderboard
            sim.leaderboard()
        
        elif choice == '8':
            # Reset
            sim.reset_account()
        
        elif choice == '9':
            # Quit
            sim._save_player_data()
            print("\n👋 Progress saved! See you next time!")
            break
        
        else:
            print("❌ Invalid choice")


if __name__ == "__main__":
    main()
