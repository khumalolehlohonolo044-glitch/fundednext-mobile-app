#!/usr/bin/env python3
"""
📱 FUNDEDNEXT MOBILE TRADING APP
===============================
Android APK version of the Mobile Super Ultimate FundedNext Trader
Built with Kivy/KivyMD for native Android experience
"""

import os
import sys
import time
import json
import threading
from datetime import datetime, timedelta
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup
from kivy.uix.progressbar import ProgressBar
from kivy.clock import Clock
from kivy.metrics import dp
from kivy.core.window import Window

try:
    from kivymd.app import MDApp
    from kivymd.uix.screen import MDScreen
    from kivymd.uix.button import MDRaisedButton, MDIconButton
    from kivymd.uix.label import MDLabel
    from kivymd.uix.textfield import MDTextField
    from kivymd.uix.card import MDCard
    from kivymd.uix.boxlayout import MDBoxLayout
    from kivymd.uix.gridlayout import MDGridLayout
    from kivymd.uix.toolbar import MDTopAppBar
    from kivymd.uix.navigationdrawer import MDNavigationDrawer
    from kivymd.uix.list import OneLineListItem
    KIVYMD_AVAILABLE = True
except ImportError:
    KIVYMD_AVAILABLE = False
    print("KivyMD not available, using basic Kivy")

# Import our mobile trading engine
try:
    from MOBILE_SUPER_ULTIMATE_FUNDEDNEXT import (
        MobileFundedNextTrader, 
        MobileFundedNextConfig,
        log_mobile_action
    )
    TRADER_AVAILABLE = True
except ImportError:
    TRADER_AVAILABLE = False
    print("Trading engine not available")

# =============================================================================
# 📱 ANDROID APP CONFIGURATION
# =============================================================================

class AndroidConfig:
    """Android-specific configuration"""
    
    # App Info
    APP_NAME = "FundedNext Trader"
    APP_VERSION = "1.0.0"
    
    # UI Settings
    THEME_STYLE = "Dark"
    PRIMARY_PALETTE = "Green"
    ACCENT_PALETTE = "Amber"
    
    # Mobile Optimizations
    SCREEN_TIMEOUT = 300  # 5 minutes
    AUTO_REFRESH_INTERVAL = 30  # 30 seconds
    NOTIFICATION_ENABLED = True
    
    # Trading Settings (Android optimized)
    UPDATE_FREQUENCY = 60  # 1 minute for battery
    MAX_LOG_SIZE = 512 * 1024  # 512KB max logs
    CACHE_SIZE = 100  # Max cached items

# =============================================================================
# 📱 MAIN SCREEN
# =============================================================================

class MainScreen(MDScreen if KIVYMD_AVAILABLE else Screen):
    """Main dashboard screen"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'main'
        self.trader = None
        self.build_ui()
    
    def build_ui(self):
        """Build main UI"""
        if KIVYMD_AVAILABLE:
            self.build_md_ui()
        else:
            self.build_basic_ui()
    
    def build_md_ui(self):
        """Build Material Design UI"""
        layout = MDBoxLayout(orientation='vertical', spacing=dp(10), padding=dp(20))
        
        # Header
        header = MDTopAppBar(
            title="FundedNext Mobile Trader",
            elevation=3
        )
        layout.add_widget(header)
        
        # Status Card
        self.status_card = MDCard(
            MDBoxLayout(
                MDLabel(
                    text="📱 FundedNext Mobile Trader\n🤖 Ready to Trade",
                    theme_text_color="Primary",
                    halign="center",
                    size_hint_y=None,
                    height=dp(100)
                ),
                orientation='vertical',
                padding=dp(20)
            ),
            size_hint_y=None,
            height=dp(120),
            elevation=2
        )
        layout.add_widget(self.status_card)
        
        # Account Info Card
        self.account_card = MDCard(
            MDBoxLayout(
                MDLabel(
                    text="💰 Account Info\nBalance: $25,000.00\nEquity: $25,000.00\nP&L: $0.00",
                    theme_text_color="Primary",
                    halign="center",
                    size_hint_y=None,
                    height=dp(80)
                ),
                orientation='vertical',
                padding=dp(20)
            ),
            size_hint_y=None,
            height=dp(100),
            elevation=2
        )
        layout.add_widget(self.account_card)
        
        # Action Buttons
        buttons_layout = MDGridLayout(cols=2, spacing=dp(10), size_hint_y=None, height=dp(200))
        
        self.start_btn = MDRaisedButton(
            text="🚀 Start Trading",
            size_hint_y=None,
            height=dp(60),
            on_release=self.start_trading
        )
        buttons_layout.add_widget(self.start_btn)
        
        self.stop_btn = MDRaisedButton(
            text="⏹️ Stop Trading",
            size_hint_y=None,
            height=dp(60),
            on_release=self.stop_trading,
            disabled=True
        )
        buttons_layout.add_widget(self.stop_btn)
        
        self.config_btn = MDRaisedButton(
            text="⚙️ Settings",
            size_hint_y=None,
            height=dp(60),
            on_release=self.open_settings
        )
        buttons_layout.add_widget(self.config_btn)
        
        self.status_btn = MDRaisedButton(
            text="📊 Status",
            size_hint_y=None,
            height=dp(60),
            on_release=self.show_status
        )
        buttons_layout.add_widget(self.status_btn)
        
        layout.add_widget(buttons_layout)
        
        self.add_widget(layout)
    
    def build_basic_ui(self):
        """Build basic Kivy UI"""
        layout = BoxLayout(orientation='vertical', spacing=10, padding=20)
        
        # Header
        header = Label(
            text='📱 FundedNext Mobile Trader',
            size_hint_y=None,
            height=60,
            font_size='20sp'
        )
        layout.add_widget(header)
        
        # Status
        self.status_label = Label(
            text='🤖 Ready to Trade\n💰 Balance: $25,000.00',
            size_hint_y=None,
            height=100,
            font_size='16sp'
        )
        layout.add_widget(self.status_label)
        
        # Buttons
        buttons_layout = GridLayout(cols=2, spacing=10, size_hint_y=None, height=200)
        
        self.start_btn = Button(
            text='🚀 Start Trading',
            size_hint_y=None,
            height=80,
            font_size='16sp'
        )
        self.start_btn.bind(on_release=self.start_trading)
        buttons_layout.add_widget(self.start_btn)
        
        self.stop_btn = Button(
            text='⏹️ Stop Trading',
            size_hint_y=None,
            height=80,
            font_size='16sp',
            disabled=True
        )
        self.stop_btn.bind(on_release=self.stop_trading)
        buttons_layout.add_widget(self.stop_btn)
        
        self.config_btn = Button(
            text='⚙️ Settings',
            size_hint_y=None,
            height=80,
            font_size='16sp'
        )
        self.config_btn.bind(on_release=self.open_settings)
        buttons_layout.add_widget(self.config_btn)
        
        self.status_btn = Button(
            text='📊 Status',
            size_hint_y=None,
            height=80,
            font_size='16sp'
        )
        self.status_btn.bind(on_release=self.show_status)
        buttons_layout.add_widget(self.status_btn)
        
        layout.add_widget(buttons_layout)
        self.add_widget(layout)
    
    def start_trading(self, *args):
        """Start trading session"""
        if not TRADER_AVAILABLE:
            self.show_popup("Error", "Trading engine not available")
            return
        
        try:
            if not self.trader:
                self.trader = MobileFundedNextTrader()
            
            # Show account selection popup
            self.show_account_selection()
            
        except Exception as e:
            self.show_popup("Error", f"Failed to start trading: {e}")
    
    def show_account_selection(self):
        """Show account selection popup"""
        content = BoxLayout(orientation='vertical', spacing=10, padding=20)
        
        content.add_widget(Label(text='Select FundedNext Account:', size_hint_y=None, height=40))
        
        # Account buttons
        accounts = [
            ("Evaluation $25K", "evaluation", 25000),
            ("Evaluation $50K", "evaluation", 50000),
            ("Evaluation $100K", "evaluation", 100000),
            ("Funded $25K", "funded", 25000),
            ("Funded $50K", "funded", 50000),
            ("Funded $100K", "funded", 100000)
        ]
        
        for name, phase, amount in accounts:
            btn = Button(
                text=name,
                size_hint_y=None,
                height=50,
                font_size='14sp'
            )
            btn.bind(on_release=lambda x, p=phase, a=amount: self.start_trading_session(p, a))
            content.add_widget(btn)
        
        popup = Popup(
            title='Select Account',
            content=content,
            size_hint=(0.8, 0.8)
        )
        popup.open()
        self.account_popup = popup
    
    def start_trading_session(self, phase, amount):
        """Start actual trading session"""
        try:
            self.account_popup.dismiss()
            
            # Start trading
            if self.trader.start_trading(phase, amount):
                self.start_btn.disabled = True
                self.stop_btn.disabled = False
                
                # Start trading loop in background
                self.trading_thread = threading.Thread(
                    target=self.trader.mobile_trading_loop, 
                    daemon=True
                )
                self.trading_thread.start()
                
                # Start UI updates
                Clock.schedule_interval(self.update_ui, AndroidConfig.AUTO_REFRESH_INTERVAL)
                
                self.show_popup("Success", f"Trading started!\nPhase: {phase}\nAmount: ${amount:,}")
            else:
                self.show_popup("Error", "Failed to start trading session")
                
        except Exception as e:
            self.show_popup("Error", f"Trading start error: {e}")
    
    def stop_trading(self, *args):
        """Stop trading session"""
        try:
            if self.trader and self.trader.running:
                self.trader.stop_trading()
                
                self.start_btn.disabled = False
                self.stop_btn.disabled = True
                
                # Stop UI updates
                Clock.unschedule(self.update_ui)
                
                self.show_popup("Success", "Trading stopped successfully")
            
        except Exception as e:
            self.show_popup("Error", f"Stop trading error: {e}")
    
    def update_ui(self, dt):
        """Update UI with latest data"""
        try:
            if not self.trader or not self.trader.running:
                return
            
            # Get current status
            status = self.trader.get_mobile_status()
            
            if 'error' in status:
                return
            
            # Update status display
            if KIVYMD_AVAILABLE:
                self.update_md_status(status)
            else:
                self.update_basic_status(status)
                
        except Exception as e:
            log_mobile_action("ui", f"UI update error: {e}")
    
    def update_md_status(self, status):
        """Update Material Design status"""
        try:
            # Update status card
            trading_status = "🟢 Trading Active" if status['running'] else "🔴 Trading Stopped"
            mt5_status = "🟢 MT5 Connected" if status['mt5_connected'] else "🔴 MT5 Disconnected"
            
            status_text = f"📱 FundedNext Mobile Trader\n{trading_status}\n{mt5_status}"
            
            # Update account card
            if status['challenge']:
                c = status['challenge']
                account_text = f"💰 Account Info\nBalance: ${c['current_balance']:.2f}\nDaily P&L: ${c['daily_pnl']:.2f}\nProfit: {c['profit_progress']:.1f}%"
            else:
                account_text = "💰 Account Info\nBalance: $25,000.00\nEquity: $25,000.00\nP&L: $0.00"
            
            # Update UI elements (simplified for demo)
            
        except Exception as e:
            log_mobile_action("ui", f"MD status update error: {e}")
    
    def update_basic_status(self, status):
        """Update basic Kivy status"""
        try:
            trading_status = "🟢 Active" if status['running'] else "🔴 Stopped"
            mt5_status = "🟢 Connected" if status['mt5_connected'] else "🔴 Disconnected"
            
            if status['challenge']:
                c = status['challenge']
                status_text = f"🤖 Trading: {trading_status}\n🔗 MT5: {mt5_status}\n💰 Balance: ${c['current_balance']:.2f}\n📊 P&L: ${c['daily_pnl']:.2f}"
            else:
                status_text = f"🤖 Trading: {trading_status}\n🔗 MT5: {mt5_status}\n💰 Balance: $25,000.00"
            
            self.status_label.text = status_text
            
        except Exception as e:
            log_mobile_action("ui", f"Basic status update error: {e}")
    
    def open_settings(self, *args):
        """Open settings screen"""
        app = App.get_running_app()
        app.screen_manager.current = 'settings'
    
    def show_status(self, *args):
        """Show detailed status"""
        app = App.get_running_app()
        app.screen_manager.current = 'status'
    
    def show_popup(self, title, message):
        """Show popup message"""
        content = BoxLayout(orientation='vertical', spacing=10, padding=20)
        content.add_widget(Label(text=message, text_size=(300, None), halign='center'))
        
        close_btn = Button(text='OK', size_hint_y=None, height=50)
        content.add_widget(close_btn)
        
        popup = Popup(title=title, content=content, size_hint=(0.8, 0.6))
        close_btn.bind(on_release=popup.dismiss)
        popup.open()

# =============================================================================
# 📱 SETTINGS SCREEN
# =============================================================================

class SettingsScreen(MDScreen if KIVYMD_AVAILABLE else Screen):
    """Settings configuration screen"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'settings'
        self.build_ui()
    
    def build_ui(self):
        """Build settings UI"""
        layout = BoxLayout(orientation='vertical', spacing=10, padding=20)
        
        # Header
        header = Label(
            text='⚙️ Settings',
            size_hint_y=None,
            height=60,
            font_size='20sp'
        )
        layout.add_widget(header)
        
        # MT5 Settings
        mt5_layout = BoxLayout(orientation='vertical', spacing=5)
        mt5_layout.add_widget(Label(text='🔗 MT5 Configuration:', size_hint_y=None, height=30))
        
        self.account_input = TextInput(
            hint_text='MT5 Account Number',
            size_hint_y=None,
            height=40,
            multiline=False
        )
        mt5_layout.add_widget(self.account_input)
        
        self.password_input = TextInput(
            hint_text='MT5 Password',
            size_hint_y=None,
            height=40,
            multiline=False,
            password=True
        )
        mt5_layout.add_widget(self.password_input)
        
        self.server_input = TextInput(
            hint_text='MT5 Server',
            text='FundedNext-Server 3',
            size_hint_y=None,
            height=40,
            multiline=False
        )
        mt5_layout.add_widget(self.server_input)
        
        layout.add_widget(mt5_layout)
        
        # Email Settings
        email_layout = BoxLayout(orientation='vertical', spacing=5)
        email_layout.add_widget(Label(text='📧 Email Configuration:', size_hint_y=None, height=30))
        
        self.email_input = TextInput(
            hint_text='Email Address',
            size_hint_y=None,
            height=40,
            multiline=False
        )
        email_layout.add_widget(self.email_input)
        
        self.email_pass_input = TextInput(
            hint_text='Email Password',
            size_hint_y=None,
            height=40,
            multiline=False,
            password=True
        )
        email_layout.add_widget(self.email_pass_input)
        
        layout.add_widget(email_layout)
        
        # Buttons
        buttons_layout = BoxLayout(orientation='horizontal', spacing=10, size_hint_y=None, height=60)
        
        save_btn = Button(text='💾 Save', font_size='16sp')
        save_btn.bind(on_release=self.save_settings)
        buttons_layout.add_widget(save_btn)
        
        test_btn = Button(text='🔧 Test MT5', font_size='16sp')
        test_btn.bind(on_release=self.test_mt5)
        buttons_layout.add_widget(test_btn)
        
        back_btn = Button(text='↩️ Back', font_size='16sp')
        back_btn.bind(on_release=self.go_back)
        buttons_layout.add_widget(back_btn)
        
        layout.add_widget(buttons_layout)
        self.add_widget(layout)
        
        # Load existing settings
        self.load_settings()
    
    def save_settings(self, *args):
        """Save settings to file"""
        try:
            settings = {
                'mt5_account': self.account_input.text,
                'mt5_password': self.password_input.text,
                'mt5_server': self.server_input.text,
                'email_user': self.email_input.text,
                'email_pass': self.email_pass_input.text
            }
            
            with open('android_settings.json', 'w') as f:
                json.dump(settings, f)
            
            self.show_popup("Success", "Settings saved successfully!")
            
        except Exception as e:
            self.show_popup("Error", f"Failed to save settings: {e}")
    
    def load_settings(self):
        """Load settings from file"""
        try:
            if os.path.exists('android_settings.json'):
                with open('android_settings.json', 'r') as f:
                    settings = json.load(f)
                
                self.account_input.text = settings.get('mt5_account', '')
                self.password_input.text = settings.get('mt5_password', '')
                self.server_input.text = settings.get('mt5_server', 'FundedNext-Server 3')
                self.email_input.text = settings.get('email_user', '')
                self.email_pass_input.text = settings.get('email_pass', '')
                
        except Exception as e:
            log_mobile_action("settings", f"Failed to load settings: {e}")
    
    def test_mt5(self, *args):
        """Test MT5 connection"""
        try:
            if TRADER_AVAILABLE:
                # Create temporary trader for testing
                from MOBILE_SUPER_ULTIMATE_FUNDEDNEXT import MobileMT5Manager, config
                
                # Update config with current settings
                config.MT5_ACCOUNT = int(self.account_input.text) if self.account_input.text.isdigit() else None
                config.MT5_PASSWORD = self.password_input.text
                config.MT5_SERVER = self.server_input.text
                
                mt5_manager = MobileMT5Manager()
                if mt5_manager.connect():
                    self.show_popup("Success", "MT5 connection successful!")
                else:
                    self.show_popup("Error", "MT5 connection failed!")
            else:
                self.show_popup("Info", "Trading engine not available for testing")
                
        except Exception as e:
            self.show_popup("Error", f"MT5 test error: {e}")
    
    def go_back(self, *args):
        """Go back to main screen"""
        app = App.get_running_app()
        app.screen_manager.current = 'main'
    
    def show_popup(self, title, message):
        """Show popup message"""
        content = BoxLayout(orientation='vertical', spacing=10, padding=20)
        content.add_widget(Label(text=message, text_size=(300, None), halign='center'))
        
        close_btn = Button(text='OK', size_hint_y=None, height=50)
        content.add_widget(close_btn)
        
        popup = Popup(title=title, content=content, size_hint=(0.8, 0.6))
        close_btn.bind(on_release=popup.dismiss)
        popup.open()

# =============================================================================
# 📱 STATUS SCREEN
# =============================================================================

class StatusScreen(MDScreen if KIVYMD_AVAILABLE else Screen):
    """Detailed status screen"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'status'
        self.build_ui()
    
    def build_ui(self):
        """Build status UI"""
        layout = BoxLayout(orientation='vertical', spacing=10, padding=20)
        
        # Header
        header = Label(
            text='📊 Trading Status',
            size_hint_y=None,
            height=60,
            font_size='20sp'
        )
        layout.add_widget(header)
        
        # Status display
        self.status_display = Label(
            text='Loading status...',
            text_size=(None, None),
            halign='left',
            valign='top',
            font_size='14sp'
        )
        layout.add_widget(self.status_display)
        
        # Buttons
        buttons_layout = BoxLayout(orientation='horizontal', spacing=10, size_hint_y=None, height=60)
        
        refresh_btn = Button(text='🔄 Refresh', font_size='16sp')
        refresh_btn.bind(on_release=self.refresh_status)
        buttons_layout.add_widget(refresh_btn)
        
        back_btn = Button(text='↩️ Back', font_size='16sp')
        back_btn.bind(on_release=self.go_back)
        buttons_layout.add_widget(back_btn)
        
        layout.add_widget(buttons_layout)
        self.add_widget(layout)
        
        # Auto-refresh
        Clock.schedule_interval(self.refresh_status, 30)
    
    def refresh_status(self, *args):
        """Refresh status display"""
        try:
            app = App.get_running_app()
            main_screen = app.screen_manager.get_screen('main')
            
            if main_screen.trader and main_screen.trader.running:
                status = main_screen.trader.get_mobile_status()
                
                if 'error' not in status:
                    status_text = self.format_status(status)
                    self.status_display.text = status_text
                else:
                    self.status_display.text = f"❌ Error: {status['error']}"
            else:
                self.status_display.text = "🤖 Trading not active\n\nStart trading from the main screen to see detailed status information."
                
        except Exception as e:
            self.status_display.text = f"❌ Status error: {e}"
    
    def format_status(self, status):
        """Format status for display"""
        try:
            lines = []
            lines.append("📱 FUNDEDNEXT MOBILE STATUS")
            lines.append("=" * 30)
            
            # System status
            lines.append(f"🤖 Trading: {'Active' if status['running'] else 'Stopped'}")
            lines.append(f"⏸️ Paused: {'Yes' if status['paused'] else 'No'}")
            lines.append(f"🔗 MT5: {'Connected' if status['mt5_connected'] else 'Disconnected'}")
            
            # Challenge info
            if status['challenge']:
                c = status['challenge']
                lines.append("")
                lines.append("🎯 CHALLENGE STATUS:")
                lines.append(f"   Phase: {c['phase'].upper()}")
                lines.append(f"   Status: {c['status'].upper()}")
                lines.append(f"   Balance: ${c['current_balance']:.2f}")
                lines.append(f"   Daily P&L: ${c['daily_pnl']:.2f}")
                lines.append(f"   Total P&L: ${c['total_pnl']:.2f}")
                lines.append(f"   Profit Progress: {c['profit_progress']:.1f}%")
                lines.append(f"   Win Rate: {c['win_rate']:.1%}")
                lines.append(f"   Trades Today: {c['trades_today']}")
            
            # Account info
            if status['account']:
                acc = status['account']
                lines.append("")
                lines.append("💰 ACCOUNT INFO:")
                lines.append(f"   Login: {acc['login']}")
                lines.append(f"   Balance: ${acc['balance']:.2f}")
                lines.append(f"   Equity: ${acc['equity']:.2f}")
                lines.append(f"   Free Margin: ${acc['free_margin']:.2f}")
            
            # Session stats
            if status['session_stats']:
                s = status['session_stats']
                uptime = datetime.now() - s['start_time']
                lines.append("")
                lines.append("📊 SESSION STATS:")
                lines.append(f"   Uptime: {str(uptime).split('.')[0]}")
                lines.append(f"   Trades: {s['trades_executed']}")
                lines.append(f"   Symbols: {len(s['symbols_traded'])}")
            
            lines.append("")
            lines.append(f"🕐 Last Update: {status['last_update']}")
            
            return "\n".join(lines)
            
        except Exception as e:
            return f"❌ Status formatting error: {e}"
    
    def go_back(self, *args):
        """Go back to main screen"""
        app = App.get_running_app()
        app.screen_manager.current = 'main'

# =============================================================================
# 📱 MAIN APP CLASS
# =============================================================================

class FundedNextMobileApp(MDApp if KIVYMD_AVAILABLE else App):
    """Main Android app class"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.title = AndroidConfig.APP_NAME
        
        if KIVYMD_AVAILABLE:
            self.theme_cls.theme_style = AndroidConfig.THEME_STYLE
            self.theme_cls.primary_palette = AndroidConfig.PRIMARY_PALETTE
            self.theme_cls.accent_palette = AndroidConfig.ACCENT_PALETTE
    
    def build(self):
        """Build the app"""
        # Set window size for desktop testing
        if sys.platform != 'android':
            Window.size = (360, 640)  # Mobile screen size
        
        # Create screen manager
        self.screen_manager = ScreenManager()
        
        # Add screens
        self.screen_manager.add_widget(MainScreen())
        self.screen_manager.add_widget(SettingsScreen())
        self.screen_manager.add_widget(StatusScreen())
        
        return self.screen_manager
    
    def on_start(self):
        """Called when app starts"""
        log_mobile_action("app", "FundedNext Mobile App started")
    
    def on_stop(self):
        """Called when app stops"""
        try:
            # Stop trading if running
            main_screen = self.screen_manager.get_screen('main')
            if main_screen.trader and main_screen.trader.running:
                main_screen.trader.stop_trading()
            
            log_mobile_action("app", "FundedNext Mobile App stopped")
        except:
            pass

# =============================================================================
# 🚀 MAIN EXECUTION
# =============================================================================

def main():
    """Main execution function"""
    try:
        # Initialize logging for Android
        log_mobile_action("app", "Starting FundedNext Mobile App")
        
        # Create and run app
        app = FundedNextMobileApp()
        app.run()
        
    except Exception as e:
        print(f"❌ App startup error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    main()