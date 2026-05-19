"""
AlphaDrop Game Engine - Server-side state management
The actual game loop runs in JavaScript; this manages state and scoring
"""

import random
import time
import math
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass, field, asdict
from enum import Enum
import json

class GameState(Enum):
    """Game states"""
    MENU = "menu"
    PLAYING = "playing"
    PAUSED = "paused"
    GAME_OVER = "game_over"

@dataclass
class GameConfig:
    """Game configuration sent to JS frontend"""
    difficulty: str = "normal"
    theme: str = "cyberpunk"
    sound_enabled: bool = True
    particles_enabled: bool = True

    def to_dict(self):
        return asdict(self)

class GameEngine:
    """Server-side game state manager"""

    def __init__(self):
        self.state = GameState.MENU
        self.config = GameConfig()

        # Stats accumulated during a game session
        self.session_score = 0
        self.session_level = 1
        self.session_max_combo = 0
        self.session_accuracy = 100.0
        self.session_wpm = 0
        self.session_letters_destroyed = 0
        self.session_duration = 0
        self.session_overdrive_activations = 0
        self.session_lives = 5

        # Difficulty settings for JS
        self.difficulty_settings = {
            "easy": {"spawnRate": 1200, "fallSpeed": 1.0, "speedMult": 0.7},
            "normal": {"spawnRate": 800, "fallSpeed": 1.8, "speedMult": 1.0},
            "hard": {"spawnRate": 500, "fallSpeed": 3.0, "speedMult": 1.5},
            "insane": {"spawnRate": 300, "fallSpeed": 4.5, "speedMult": 2.0}
        }

    def start_game(self, difficulty: str = "normal", theme: str = "cyberpunk"):
        """Start a new game session"""
        self.state = GameState.PLAYING
        self.config.difficulty = difficulty
        self.config.theme = theme

        # Reset session stats
        self.session_score = 0
        self.session_level = 1
        self.session_max_combo = 0
        self.session_accuracy = 100.0
        self.session_wpm = 0
        self.session_letters_destroyed = 0
        self.session_duration = 0
        self.session_overdrive_activations = 0
        self.session_lives = 5

    def get_js_config(self) -> str:
        """Get game config as JSON for JavaScript"""
        settings = self.difficulty_settings.get(self.config.difficulty, self.difficulty_settings["normal"])
        config = {
            "difficulty": self.config.difficulty,
            "theme": self.config.theme,
            "soundEnabled": self.config.sound_enabled,
            "particlesEnabled": self.config.particles_enabled,
            "spawnRate": settings["spawnRate"],
            "fallSpeed": settings["fallSpeed"],
            "speedMult": settings["speedMult"],
            "letters": "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
            "numbers": "0123456789",
            "special": "!@#$%^&*()"
        }
        return json.dumps(config)

    def end_game(self, stats: Dict):
        """End game with stats from JS frontend"""
        self.state = GameState.GAME_OVER
        self.session_score = stats.get('score', 0)
        self.session_level = stats.get('level', 1)
        self.session_max_combo = stats.get('maxCombo', 0)
        self.session_accuracy = stats.get('accuracy', 100.0)
        self.session_wpm = stats.get('wpm', 0)
        self.session_letters_destroyed = stats.get('lettersDestroyed', 0)
        self.session_duration = stats.get('duration', 0)
        self.session_overdrive_activations = stats.get('overdriveActivations', 0)
        self.session_lives = stats.get('lives', 0)

    def get_stats(self) -> Dict:
        """Get current game statistics"""
        return {
            "score": self.session_score,
            "level": self.session_level,
            "max_combo": self.session_max_combo,
            "accuracy": self.session_accuracy,
            "wpm": self.session_wpm,
            "letters_destroyed": self.session_letters_destroyed,
            "duration": self.session_duration,
            "overdrive_activations": self.session_overdrive_activations,
            "lives": self.session_lives,
            "difficulty": self.config.difficulty
        }

    def pause(self):
        if self.state == GameState.PLAYING:
            self.state = GameState.PAUSED

    def resume(self):
        if self.state == GameState.PAUSED:
            self.state = GameState.PLAYING

    def is_game_over(self) -> bool:
        return self.state == GameState.GAME_OVER

# Global game engine instance
game_engine = GameEngine()
