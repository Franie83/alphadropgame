"""
AlphaDrop Game Configuration
Cyberpunk-themed typing game settings
"""

import json
from pathlib import Path
from dataclasses import dataclass, asdict
from typing import Dict, List, Optional

@dataclass
class GameConfig:
    """Core game configuration"""
    # Display
    SCREEN_WIDTH: int = 1200
    SCREEN_HEIGHT: int = 800
    FPS: int = 60

    # Gameplay
    INITIAL_FALL_SPEED: float = 1.5
    MAX_FALL_SPEED: float = 8.0
    SPEED_INCREMENT: float = 0.15
    SPAWN_RATE_INITIAL: int = 45  # frames between spawns
    SPAWN_RATE_MIN: int = 12
    SPAWN_RATE_DECREMENT: int = 2

    # Scoring
    BASE_POINTS: int = 10
    COMBO_MULTIPLIER: float = 1.5
    MAX_COMBO: int = 50
    PERFECT_BONUS: int = 50

    # Overdrive
    OVERDRIVE_THRESHOLD: int = 1000
    OVERDRIVE_DURATION: int = 300  # frames (5 seconds at 60fps)
    OVERDRIVE_MULTIPLIER: float = 3.0

    # Lives
    MAX_LIVES: int = 5

    # Letters
    LETTERS: str = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    NUMBERS: str = "0123456789"
    SPECIAL_CHARS: str = "!@#$%^&*()"

    # Difficulty scaling
    DIFFICULTY_LEVELS: List[Dict] = None

    def __post_init__(self):
        if self.DIFFICULTY_LEVELS is None:
            self.DIFFICULTY_LEVELS = [
                {"level": 1, "speed_mult": 1.0, "spawn_mult": 1.0, "chars": "LETTERS"},
                {"level": 2, "speed_mult": 1.3, "spawn_mult": 1.2, "chars": "LETTERS"},
                {"level": 3, "speed_mult": 1.6, "spawn_mult": 1.4, "chars": "LETTERS_NUMBERS"},
                {"level": 4, "speed_mult": 2.0, "spawn_mult": 1.6, "chars": "LETTERS_NUMBERS"},
                {"level": 5, "speed_mult": 2.5, "spawn_mult": 1.8, "chars": "ALL"},
            ]

    def save(self, path: str = "config.json"):
        """Save configuration to JSON"""
        with open(path, 'w') as f:
            json.dump(asdict(self), f, indent=2)

    @classmethod
    def load(cls, path: str = "config.json") -> "GameConfig":
        """Load configuration from JSON"""
        with open(path, 'r') as f:
            data = json.load(f)
        return cls(**data)

# Global config instance
CONFIG = GameConfig()
