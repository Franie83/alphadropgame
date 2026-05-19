"""
AlphaDrop Game Renderer
Handles all visual rendering of the game
"""

import streamlit as st
import math
import random
from typing import List, Dict, Optional
from utils.game_engine import GameEngine, GameState
from utils.theme_manager import theme_manager

class GameRenderer:
    """Renders the game visuals"""

    def __init__(self, game_engine: GameEngine):
        self.game = game_engine
        self.theme = theme_manager.get_theme()

    def render_background(self) -> str:
        """Render animated background"""
        css = f"""
        <style>
        @keyframes grid-move {{
            0% {{ background-position: 0 0; }}
            100% {{ background-position: 50px 50px; }}
        }}

        .game-background {{
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: 
                linear-gradient(rgba(0, 240, 255, 0.03) 1px, transparent 1px),
                linear-gradient(90deg, rgba(0, 240, 255, 0.03) 1px, transparent 1px);
            background-size: 50px 50px;
            animation: grid-move 20s linear infinite;
            pointer-events: none;
            z-index: 0;
        }}

        .game-container {{
            position: relative;
            z-index: 1;
        }}
        </style>
        <div class="game-background"></div>
        <div class="game-container">
        """
        return css

    def render_hud(self) -> str:
        """Render heads-up display"""
        stats = self.game.get_stats()

        # Overdrive meter
        overdrive_percent = min(100, (self.game.overdrive_meter / 1000) * 100)
        overdrive_color = "#ff00ff" if self.game.overdrive_active else "#00f0ff"

        html = f"""
        <style>
        .hud-container {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 15px 25px;
            background: rgba(10, 10, 26, 0.9);
            border: 1px solid rgba(0, 240, 255, 0.3);
            border-radius: 12px;
            margin-bottom: 20px;
            backdrop-filter: blur(10px);
        }}

        .hud-item {{
            text-align: center;
            padding: 0 15px;
        }}

        .hud-label {{
            font-size: 0.75rem;
            color: #8899aa;
            text-transform: uppercase;
            letter-spacing: 2px;
            margin-bottom: 5px;
        }}

        .hud-value {{
            font-size: 1.8rem;
            font-weight: bold;
            font-family: 'Courier New', monospace;
        }}

        .score-value {{ color: #00f0ff; text-shadow: 0 0 10px #00f0ff; }}
        .combo-value {{ color: #ffff00; text-shadow: 0 0 10px #ffff00; }}
        .level-value {{ color: #00ff88; text-shadow: 0 0 10px #00ff88; }}
        .lives-value {{ color: #ff0044; text-shadow: 0 0 10px #ff0044; }}
        .accuracy-value {{ color: #ffaa00; text-shadow: 0 0 10px #ffaa00; }}
        .wpm-value {{ color: #00d4ff; text-shadow: 0 0 10px #00d4ff; }}

        .overdrive-bar-container {{
            width: 200px;
            height: 8px;
            background: rgba(255, 255, 255, 0.1);
            border-radius: 4px;
            overflow: hidden;
            margin-top: 5px;
        }}

        .overdrive-bar {{
            height: 100%;
            background: linear-gradient(90deg, {overdrive_color}, #ff00ff);
            border-radius: 4px;
            transition: width 0.3s ease;
            box-shadow: 0 0 10px {overdrive_color};
        }}

        .overdrive-active {{
            animation: overdrive-pulse 0.5s ease-in-out infinite alternate;
        }}

        @keyframes overdrive-pulse {{
            from {{ box-shadow: 0 0 5px {overdrive_color}; }}
            to {{ box-shadow: 0 0 20px {overdrive_color}, 0 0 40px #ff00ff; }}
        }}

        .overdrive-text {{
            font-size: 0.7rem;
            color: {overdrive_color};
            margin-top: 3px;
            text-transform: uppercase;
            letter-spacing: 1px;
        }}
        </style>

        <div class="hud-container">
            <div class="hud-item">
                <div class="hud-label">Score</div>
                <div class="hud-value score-value">{stats['score']:,}</div>
            </div>
            <div class="hud-item">
                <div class="hud-label">Combo</div>
                <div class="hud-value combo-value">{stats['combo']}x</div>
                <div style="font-size: 0.7rem; color: #8899aa;">Max: {stats['max_combo']}x</div>
            </div>
            <div class="hud-item">
                <div class="hud-label">Level</div>
                <div class="hud-value level-value">{stats['level']}</div>
            </div>
            <div class="hud-item">
                <div class="hud-label">Lives</div>
                <div class="hud-value lives-value">{'❤️' * stats['lives']}</div>
            </div>
            <div class="hud-item">
                <div class="hud-label">Accuracy</div>
                <div class="hud-value accuracy-value">{stats['accuracy']:.1f}%</div>
            </div>
            <div class="hud-item">
                <div class="hud-label">WPM</div>
                <div class="hud-value wpm-value">{stats['wpm']:.0f}</div>
            </div>
            <div class="hud-item">
                <div class="hud-label">Overdrive</div>
                <div class="overdrive-bar-container">
                    <div class="overdrive-bar" style="width: {overdrive_percent}%"></div>
                </div>
                <div class="overdrive-text">{'ACTIVE!' if self.game.overdrive_active else f'{overdrive_percent:.0f}%'}</div>
            </div>
        </div>
        """
        return html

    def render_game_area(self) -> str:
        """Render the main game area with falling letters"""
        html = """
        <style>
        .game-area {
            position: relative;
            width: 100%;
            height: 500px;
            background: rgba(10, 10, 26, 0.5);
            border: 1px solid rgba(0, 240, 255, 0.2);
            border-radius: 12px;
            overflow: hidden;
            margin-bottom: 20px;
        }

        .falling-letter {
            position: absolute;
            font-family: 'Courier New', monospace;
            font-weight: bold;
            text-align: center;
            user-select: none;
            pointer-events: none;
            transition: transform 0.05s linear;
        }

        .letter-glow {
            text-shadow: 0 0 10px currentColor, 0 0 20px currentColor, 0 0 30px currentColor;
        }

        .particle {
            position: absolute;
            border-radius: 50%;
            pointer-events: none;
        }

        .floating-text {
            position: absolute;
            font-family: 'Courier New', monospace;
            font-weight: bold;
            pointer-events: none;
            animation: float-up 1s ease-out forwards;
        }

        @keyframes float-up {
            0% {
                opacity: 1;
                transform: translateY(0) scale(1);
            }
            100% {
                opacity: 0;
                transform: translateY(-100px) scale(1.5);
            }
        }

        .danger-zone {
            position: absolute;
            bottom: 0;
            left: 0;
            width: 100%;
            height: 60px;
            background: linear-gradient(to top, rgba(255, 0, 68, 0.2), transparent);
            border-top: 2px solid rgba(255, 0, 68, 0.5);
        }

        .overdrive-overlay {
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(255, 0, 255, 0.1);
            pointer-events: none;
            animation: overdrive-flicker 0.1s ease-in-out infinite;
        }

        @keyframes overdrive-flicker {
            0%, 100% { opacity: 0.1; }
            50% { opacity: 0.2; }
        }
        </style>

        <div class="game-area" id="game-area">
        """

        # Render falling letters
        for letter in self.game.letters:
            color = theme_manager.get_letter_color(letter.char)
            glow_class = "letter-glow" if letter.glow or self.game.overdrive_active else ""

            html += f"""
            <div class="falling-letter {glow_class}" 
                 style="left: {letter.x}px; 
                        top: {letter.y}px; 
                        font-size: {letter.size}px; 
                        color: {color};
                        transform: rotate({letter.rotation}deg);
                        opacity: {letter.opacity};">
                {letter.char}
            </div>
            """

        # Render particles
        for particle in self.game.particles:
            html += f"""
            <div class="particle" 
                 style="left: {particle.x}px; 
                        top: {particle.y}px; 
                        width: {particle.size}px; 
                        height: {particle.size}px; 
                        background: {particle.color};
                        opacity: {particle.life / particle.max_life};">
            </div>
            """

        # Render floating texts
        for text in self.game.floating_texts:
            html += f"""
            <div class="floating-text" 
                 style="left: {text.x}px; 
                        top: {text.y}px; 
                        font-size: {text.size}px; 
                        color: {text.color};
                        opacity: {text.life};">
                {text.text}
            </div>
            """

        # Danger zone
        html += '<div class="danger-zone"></div>'

        # Overdrive overlay
        if self.game.overdrive_active:
            html += '<div class="overdrive-overlay"></div>'

        html += '</div>'
        return html

    def render_menu(self) -> str:
        """Render main menu"""
        html = """
        <style>
        .menu-container {
            text-align: center;
            padding: 60px 20px;
        }

        .menu-title {
            font-size: 4rem;
            font-weight: bold;
            background: linear-gradient(45deg, #00f0ff, #ff00ff, #ffff00);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            text-shadow: 0 0 30px rgba(0, 240, 255, 0.5);
            margin-bottom: 10px;
            animation: title-glow 3s ease-in-out infinite;
        }

        @keyframes title-glow {
            0%, 100% { filter: brightness(1); }
            50% { filter: brightness(1.3); }
        }

        .menu-subtitle {
            font-size: 1.2rem;
            color: #8899aa;
            margin-bottom: 40px;
            letter-spacing: 3px;
        }

        .menu-button {
            display: inline-block;
            margin: 10px;
            padding: 15px 40px;
            font-size: 1.1rem;
            font-weight: bold;
            text-transform: uppercase;
            letter-spacing: 2px;
            border: 2px solid #00f0ff;
            background: transparent;
            color: #00f0ff;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.3s ease;
            text-decoration: none;
        }

        .menu-button:hover {
            background: #00f0ff;
            color: #0a0a1a;
            box-shadow: 0 0 30px rgba(0, 240, 255, 0.5);
            transform: translateY(-2px);
        }

        .menu-stats {
            display: flex;
            justify-content: center;
            gap: 30px;
            margin-top: 40px;
            padding: 20px;
            background: rgba(10, 10, 26, 0.8);
            border-radius: 12px;
            border: 1px solid rgba(0, 240, 255, 0.2);
        }

        .menu-stat {
            text-align: center;
        }

        .menu-stat-value {
            font-size: 2rem;
            font-weight: bold;
            color: #00f0ff;
        }

        .menu-stat-label {
            font-size: 0.8rem;
            color: #8899aa;
            text-transform: uppercase;
            letter-spacing: 1px;
        }
        </style>

        <div class="menu-container">
            <div class="menu-title">⚡ ALPHA DROP ⚡</div>
            <div class="menu-subtitle">CYBERPUNK TYPING CHALLENGE</div>
        </div>
        """
        return html

    def render_game_over(self, stats: Dict) -> str:
        """Render game over screen"""
        html = f"""
        <style>
        .game-over-container {{
            text-align: center;
            padding: 40px 20px;
            background: rgba(10, 10, 26, 0.95);
            border: 2px solid #ff0044;
            border-radius: 16px;
            box-shadow: 0 0 50px rgba(255, 0, 68, 0.3);
        }}

        .game-over-title {{
            font-size: 3rem;
            font-weight: bold;
            color: #ff0044;
            text-shadow: 0 0 20px #ff0044;
            margin-bottom: 20px;
        }}

        .game-over-stats {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 20px;
            margin: 30px 0;
        }}

        .game-over-stat {{
            background: rgba(255, 255, 255, 0.05);
            padding: 15px;
            border-radius: 8px;
            border: 1px solid rgba(255, 255, 255, 0.1);
        }}

        .game-over-stat-value {{
            font-size: 1.8rem;
            font-weight: bold;
            color: #00f0ff;
        }}

        .game-over-stat-label {{
            font-size: 0.8rem;
            color: #8899aa;
            text-transform: uppercase;
        }}

        .new-record {{
            color: #ffff00;
            font-size: 1.2rem;
            animation: record-pulse 1s ease-in-out infinite;
        }}

        @keyframes record-pulse {{
            0%, 100% {{ transform: scale(1); }}
            50% {{ transform: scale(1.1); }}
        }}
        </style>

        <div class="game-over-container">
            <div class="game-over-title">💀 GAME OVER 💀</div>

            <div class="game-over-stats">
                <div class="game-over-stat">
                    <div class="game-over-stat-value">{stats['score']:,}</div>
                    <div class="game-over-stat-label">Final Score</div>
                </div>
                <div class="game-over-stat">
                    <div class="game-over-stat-value">{stats['level']}</div>
                    <div class="game-over-stat-label">Level Reached</div>
                </div>
                <div class="game-over-stat">
                    <div class="game-over-stat-value">{stats['max_combo']}x</div>
                    <div class="game-over-stat-label">Max Combo</div>
                </div>
                <div class="game-over-stat">
                    <div class="game-over-stat-value">{stats['accuracy']:.1f}%</div>
                    <div class="game-over-stat-label">Accuracy</div>
                </div>
                <div class="game-over-stat">
                    <div class="game-over-stat-value">{stats['wpm']:.0f}</div>
                    <div class="game-over-stat-label">WPM</div>
                </div>
                <div class="game-over-stat">
                    <div class="game-over-stat-value">{stats['letters_destroyed']}</div>
                    <div class="game-over-stat-label">Letters Destroyed</div>
                </div>
            </div>
        </div>
        """
        return html

    def render_achievement_notification(self, achievement: Dict) -> str:
        """Render achievement unlock notification"""
        html = f"""
        <style>
        @keyframes achievement-slide {{
            0% {{ transform: translateX(100%); opacity: 0; }}
            15% {{ transform: translateX(0); opacity: 1; }}
            85% {{ transform: translateX(0); opacity: 1; }}
            100% {{ transform: translateX(100%); opacity: 0; }}
        }}

        .achievement-notification {{
            position: fixed;
            top: 20px;
            right: 20px;
            background: rgba(10, 10, 26, 0.95);
            border: 2px solid #ffff00;
            border-radius: 12px;
            padding: 20px;
            box-shadow: 0 0 30px rgba(255, 255, 0, 0.3);
            animation: achievement-slide 4s ease-in-out forwards;
            z-index: 1000;
            max-width: 300px;
        }}

        .achievement-icon {{
            font-size: 2.5rem;
            margin-bottom: 10px;
        }}

        .achievement-title {{
            font-size: 1.1rem;
            font-weight: bold;
            color: #ffff00;
            margin-bottom: 5px;
        }}

        .achievement-desc {{
            font-size: 0.9rem;
            color: #8899aa;
        }}
        </style>

        <div class="achievement-notification">
            <div class="achievement-icon">{achievement.get('icon', '🏆')}</div>
            <div class="achievement-title">ACHIEVEMENT UNLOCKED!</div>
            <div style="font-size: 1.2rem; font-weight: bold; color: #00f0ff; margin: 5px 0;">
                {achievement.get('name', 'Unknown')}
            </div>
            <div class="achievement-desc">{achievement.get('description', '')}</div>
        </div>
        """
        return html

    def render_full_game(self):
        """Render the complete game"""
        if self.game.state == GameState.MENU:
            return self.render_menu()
        elif self.game.state == GameState.PLAYING or self.game.state == GameState.OVERDRIVE:
            html = self.render_background()
            html += self.render_hud()
            html += self.render_game_area()
            html += '</div>'  # Close game-container
            return html
        elif self.game.state == GameState.GAME_OVER:
            return self.render_game_over(self.game.get_stats())
        elif self.game.state == GameState.PAUSED:
            return self.render_pause_screen()

        return ""

    def render_pause_screen(self) -> str:
        """Render pause screen"""
        html = """
        <style>
        .pause-overlay {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0, 0, 0, 0.8);
            display: flex;
            align-items: center;
            justify-content: center;
            z-index: 1000;
        }

        .pause-content {
            text-align: center;
            padding: 40px;
            background: rgba(10, 10, 26, 0.95);
            border: 2px solid #00f0ff;
            border-radius: 16px;
            box-shadow: 0 0 50px rgba(0, 240, 255, 0.3);
        }

        .pause-title {
            font-size: 3rem;
            font-weight: bold;
            color: #00f0ff;
            text-shadow: 0 0 20px #00f0ff;
            margin-bottom: 30px;
        }

        .pause-button {
            display: block;
            margin: 15px auto;
            padding: 12px 30px;
            font-size: 1rem;
            font-weight: bold;
            text-transform: uppercase;
            letter-spacing: 2px;
            border: 2px solid #00f0ff;
            background: transparent;
            color: #00f0ff;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.3s ease;
            min-width: 200px;
        }

        .pause-button:hover {
            background: #00f0ff;
            color: #0a0a1a;
            box-shadow: 0 0 20px rgba(0, 240, 255, 0.5);
        }
        </style>

        <div class="pause-overlay">
            <div class="pause-content">
                <div class="pause-title">⏸️ PAUSED</div>
            </div>
        </div>
        """
        return html

# Global renderer instance
game_renderer = None
