"""
Database Manager for AlphaDrop
Handles leaderboards, achievements, player stats, and game history
"""

import sqlite3
import json
import hashlib
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass

@dataclass
class PlayerStats:
    """Player statistics"""
    total_games: int = 0
    total_score: int = 0
    highest_score: int = 0
    total_keystrokes: int = 0
    accuracy: float = 0.0
    longest_combo: int = 0
    overdrive_activations: int = 0
    letters_destroyed: int = 0
    play_time_minutes: float = 0.0

@dataclass
class Achievement:
    """Achievement data"""
    id: str
    name: str
    description: str
    icon: str
    condition: str
    unlocked: bool = False
    unlocked_at: Optional[str] = None
    progress: int = 0
    max_progress: int = 1

class DatabaseManager:
    """Manages all database operations"""

    def __init__(self, db_path: str = "data/alphadrop.db"):
        self.db_path = db_path
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self.init_database()

    def get_connection(self) -> sqlite3.Connection:
        """Get database connection"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def init_database(self):
        """Initialize database tables"""
        conn = self.get_connection()
        cursor = conn.cursor()

        # Leaderboard table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS leaderboard (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                player_name TEXT NOT NULL,
                score INTEGER NOT NULL,
                level INTEGER NOT NULL,
                combo_max INTEGER NOT NULL,
                accuracy REAL NOT NULL,
                duration_seconds INTEGER NOT NULL,
                difficulty TEXT NOT NULL,
                overdrive_used INTEGER NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Player stats table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS player_stats (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                player_name TEXT UNIQUE NOT NULL,
                total_games INTEGER DEFAULT 0,
                total_score INTEGER DEFAULT 0,
                highest_score INTEGER DEFAULT 0,
                total_keystrokes INTEGER DEFAULT 0,
                accuracy REAL DEFAULT 0.0,
                longest_combo INTEGER DEFAULT 0,
                overdrive_activations INTEGER DEFAULT 0,
                letters_destroyed INTEGER DEFAULT 0,
                play_time_minutes REAL DEFAULT 0.0,
                last_played TIMESTAMP,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Achievements table - RECREATE if missing condition column
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS achievements (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                player_name TEXT NOT NULL,
                achievement_id TEXT NOT NULL,
                name TEXT NOT NULL,
                description TEXT NOT NULL,
                icon TEXT NOT NULL,
                condition TEXT DEFAULT '',
                unlocked BOOLEAN DEFAULT 0,
                unlocked_at TIMESTAMP,
                progress INTEGER DEFAULT 0,
                max_progress INTEGER DEFAULT 1,
                UNIQUE(player_name, achievement_id)
            )
        """)

        # Check if condition column exists, add if missing (for existing DBs)
        try:
            cursor.execute("SELECT condition FROM achievements LIMIT 1")
        except sqlite3.OperationalError:
            cursor.execute("ALTER TABLE achievements ADD COLUMN condition TEXT DEFAULT ''")

        # Game sessions table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS game_sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                player_name TEXT NOT NULL,
                score INTEGER NOT NULL,
                level INTEGER NOT NULL,
                lives_remaining INTEGER NOT NULL,
                combo_max INTEGER NOT NULL,
                accuracy REAL NOT NULL,
                duration_seconds INTEGER NOT NULL,
                letters_typed TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Settings table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS settings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                player_name TEXT UNIQUE NOT NULL,
                theme TEXT DEFAULT 'cyberpunk',
                sound_enabled BOOLEAN DEFAULT 1,
                music_enabled BOOLEAN DEFAULT 1,
                difficulty TEXT DEFAULT 'normal',
                keyboard_layout TEXT DEFAULT 'qwerty',
                animations_enabled BOOLEAN DEFAULT 1,
                particles_enabled BOOLEAN DEFAULT 1,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.commit()
        conn.close()

        # Initialize default achievements
        self.init_achievements()

    def init_achievements(self):
        """Initialize default achievements"""
        default_achievements = [
            ("first_blood", "First Blood", "Destroy your first letter", "🎯", "destroy_1", 1),
            ("novice", "Novice Typist", "Score 100 points", "🥉", "score_100", 100),
            ("adept", "Adept Typist", "Score 500 points", "🥈", "score_500", 500),
            ("expert", "Expert Typist", "Score 1000 points", "🥇", "score_1000", 1000),
            ("master", "Master Typist", "Score 5000 points", "💎", "score_5000", 5000),
            ("legend", "Legend", "Score 10000 points", "👑", "score_10000", 10000),
            ("combo_5", "Combo Starter", "Reach a 5x combo", "🔥", "combo_5", 5),
            ("combo_10", "Combo Master", "Reach a 10x combo", "⚡", "combo_10", 10),
            ("combo_25", "Combo King", "Reach a 25x combo", "🌟", "combo_25", 25),
            ("combo_50", "Combo God", "Reach a 50x combo", "🚀", "combo_50", 50),
            ("survivor", "Survivor", "Survive for 2 minutes", "⏱️", "survive_120", 120),
            ("marathon", "Marathon", "Survive for 5 minutes", "🏃", "survive_300", 300),
            ("overdrive", "Overdrive", "Activate overdrive mode", "🌊", "overdrive_1", 1),
            ("overdrive_10", "Overdrive Addict", "Activate overdrive 10 times", "🌀", "overdrive_10", 10),
            ("perfect", "Perfect Game", "Complete a game with 100% accuracy", "💯", "perfect_1", 1),
            ("speed_demon", "Speed Demon", "Type 100 letters in one game", "💨", "letters_100", 100),
            ("destroyer", "Destroyer", "Destroy 1000 letters total", "💥", "total_letters_1000", 1000),
            ("night_owl", "Night Owl", "Play 10 games", "🦉", "games_10", 10),
            ("dedication", "Dedication", "Play 50 games", "🏆", "games_50", 50),
            ("addicted", "Addicted", "Play 100 games", "🎮", "games_100", 100),
        ]

        conn = self.get_connection()
        cursor = conn.cursor()

        for ach in default_achievements:
            cursor.execute("""
                INSERT OR IGNORE INTO achievements 
                (player_name, achievement_id, name, description, icon, condition, max_progress)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, ("default", ach[0], ach[1], ach[2], ach[3], ach[4], ach[5]))

        conn.commit()
        conn.close()

    def save_score(self, player_name: str, score: int, level: int, combo_max: int,
                   accuracy: float, duration_seconds: int, difficulty: str, overdrive_used: int) -> int:
        """Save a score to the leaderboard"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO leaderboard 
            (player_name, score, level, combo_max, accuracy, duration_seconds, difficulty, overdrive_used)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (player_name, score, level, combo_max, accuracy, duration_seconds, difficulty, overdrive_used))

        score_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return score_id

    def get_leaderboard(self, limit: int = 100, difficulty: Optional[str] = None) -> List[Dict]:
        """Get leaderboard entries"""
        conn = self.get_connection()
        cursor = conn.cursor()

        if difficulty:
            cursor.execute("""
                SELECT * FROM leaderboard 
                WHERE difficulty = ?
                ORDER BY score DESC
                LIMIT ?
            """, (difficulty, limit))
        else:
            cursor.execute("""
                SELECT * FROM leaderboard 
                ORDER BY score DESC
                LIMIT ?
            """, (limit,))

        results = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return results

    def get_player_best(self, player_name: str) -> Optional[Dict]:
        """Get player's best score"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM leaderboard 
            WHERE player_name = ?
            ORDER BY score DESC
            LIMIT 1
        """, (player_name,))

        result = cursor.fetchone()
        conn.close()
        return dict(result) if result else None

    def update_player_stats(self, player_name: str, stats: PlayerStats):
        """Update player statistics"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO player_stats 
            (player_name, total_games, total_score, highest_score, total_keystrokes,
             accuracy, longest_combo, overdrive_activations, letters_destroyed, play_time_minutes, last_played)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(player_name) DO UPDATE SET
                total_games = total_games + excluded.total_games,
                total_score = total_score + excluded.total_score,
                highest_score = MAX(highest_score, excluded.highest_score),
                total_keystrokes = total_keystrokes + excluded.total_keystrokes,
                accuracy = (accuracy * total_games + excluded.accuracy) / (total_games + 1),
                longest_combo = MAX(longest_combo, excluded.longest_combo),
                overdrive_activations = overdrive_activations + excluded.overdrive_activations,
                letters_destroyed = letters_destroyed + excluded.letters_destroyed,
                play_time_minutes = play_time_minutes + excluded.play_time_minutes,
                last_played = excluded.last_played
        """, (player_name, stats.total_games, stats.total_score, stats.highest_score,
              stats.total_keystrokes, stats.accuracy, stats.longest_combo,
              stats.overdrive_activations, stats.letters_destroyed, stats.play_time_minutes,
              datetime.now().isoformat()))

        conn.commit()
        conn.close()

    def get_player_stats(self, player_name: str) -> Optional[PlayerStats]:
        """Get player statistics"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM player_stats WHERE player_name = ?
        """, (player_name,))

        result = cursor.fetchone()
        conn.close()

        if result:
            return PlayerStats(
                total_games=result['total_games'],
                total_score=result['total_score'],
                highest_score=result['highest_score'],
                total_keystrokes=result['total_keystrokes'],
                accuracy=result['accuracy'],
                longest_combo=result['longest_combo'],
                overdrive_activations=result['overdrive_activations'],
                letters_destroyed=result['letters_destroyed'],
                play_time_minutes=result['play_time_minutes']
            )
        return None

    def unlock_achievement(self, player_name: str, achievement_id: str) -> bool:
        """Unlock an achievement for a player"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM achievements 
            WHERE player_name = ? AND achievement_id = ? AND unlocked = 0
        """, (player_name, achievement_id))

        if not cursor.fetchone():
            conn.close()
            return False

        cursor.execute("""
            UPDATE achievements 
            SET unlocked = 1, unlocked_at = ?, progress = max_progress
            WHERE player_name = ? AND achievement_id = ?
        """, (datetime.now().isoformat(), player_name, achievement_id))

        conn.commit()
        conn.close()
        return True

    def update_achievement_progress(self, player_name: str, achievement_id: str, progress: int) -> bool:
        """Update achievement progress"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE achievements 
            SET progress = MIN(progress + ?, max_progress)
            WHERE player_name = ? AND achievement_id = ?
        """, (progress, player_name, achievement_id))

        cursor.execute("""
            SELECT * FROM achievements 
            WHERE player_name = ? AND achievement_id = ? AND progress >= max_progress AND unlocked = 0
        """, (player_name, achievement_id))

        should_unlock = cursor.fetchone() is not None

        if should_unlock:
            self.unlock_achievement(player_name, achievement_id)

        conn.commit()
        conn.close()
        return should_unlock

    def get_achievements(self, player_name: str) -> List[Dict]:
        """Get all achievements for a player"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM achievements WHERE player_name = ?
            ORDER BY unlocked DESC, id ASC
        """, (player_name,))

        results = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return results

    def get_unlocked_achievements(self, player_name: str) -> List[Dict]:
        """Get unlocked achievements"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM achievements 
            WHERE player_name = ? AND unlocked = 1
            ORDER BY unlocked_at DESC
        """, (player_name,))

        results = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return results

    def save_settings(self, player_name: str, settings: Dict):
        """Save player settings"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO settings 
            (player_name, theme, sound_enabled, music_enabled, difficulty, keyboard_layout, animations_enabled, particles_enabled)
            VALUES (:player_name, :theme, :sound_enabled, :music_enabled, :difficulty, :keyboard_layout, :animations_enabled, :particles_enabled)
            ON CONFLICT(player_name) DO UPDATE SET
                theme = excluded.theme,
                sound_enabled = excluded.sound_enabled,
                music_enabled = excluded.music_enabled,
                difficulty = excluded.difficulty,
                keyboard_layout = excluded.keyboard_layout,
                animations_enabled = excluded.animations_enabled,
                particles_enabled = excluded.particles_enabled,
                updated_at = CURRENT_TIMESTAMP
        """, {**settings, "player_name": player_name})

        conn.commit()
        conn.close()

    def get_settings(self, player_name: str) -> Dict:
        """Get player settings"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM settings WHERE player_name = ?
        """, (player_name,))

        result = cursor.fetchone()
        conn.close()

        if result:
            return {
                "theme": result['theme'],
                "sound_enabled": bool(result['sound_enabled']),
                "music_enabled": bool(result['music_enabled']),
                "difficulty": result['difficulty'],
                "keyboard_layout": result['keyboard_layout'],
                "animations_enabled": bool(result['animations_enabled']),
                "particles_enabled": bool(result['particles_enabled'])
            }

        return {
            "theme": "cyberpunk",
            "sound_enabled": True,
            "music_enabled": True,
            "difficulty": "normal",
            "keyboard_layout": "qwerty",
            "animations_enabled": True,
            "particles_enabled": True
        }

    def save_game_session(self, player_name: str, score: int, level: int, lives_remaining: int,
                         combo_max: int, accuracy: float, duration_seconds: int, letters_typed: str):
        """Save a game session"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO game_sessions 
            (player_name, score, level, lives_remaining, combo_max, accuracy, duration_seconds, letters_typed)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (player_name, score, level, lives_remaining, combo_max, accuracy, duration_seconds, letters_typed))

        conn.commit()
        conn.close()

    def get_game_history(self, player_name: str, limit: int = 50) -> List[Dict]:
        """Get game history for a player"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM game_sessions 
            WHERE player_name = ?
            ORDER BY created_at DESC
            LIMIT ?
        """, (player_name, limit))

        results = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return results

    def get_rank(self, player_name: str) -> int:
        """Get player's rank on leaderboard"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT COUNT(*) + 1 as rank
            FROM leaderboard
            WHERE score > (SELECT MAX(score) FROM leaderboard WHERE player_name = ?)
        """, (player_name,))

        result = cursor.fetchone()
        conn.close()
        return result['rank'] if result else 0

    def get_stats_summary(self) -> Dict:
        """Get global statistics summary"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute('SELECT COUNT(*) as total_players FROM player_stats')
        total_players = cursor.fetchone()['total_players']

        cursor.execute('SELECT COUNT(*) as total_games FROM game_sessions')
        total_games = cursor.fetchone()['total_games']

        cursor.execute('SELECT MAX(score) as highest_score FROM leaderboard')
        highest_score = cursor.fetchone()['highest_score'] or 0

        cursor.execute('SELECT SUM(letters_destroyed) as total_letters FROM player_stats')
        total_letters = cursor.fetchone()['total_letters'] or 0

        conn.close()

        return {
            "total_players": total_players,
            "total_games": total_games,
            "highest_score": highest_score,
            "total_letters_destroyed": total_letters
        }

# Global database instance
db = DatabaseManager()
