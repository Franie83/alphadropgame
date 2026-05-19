"""
Theme Manager for AlphaDrop
Handles all visual themes, colors, and styling
"""

import streamlit as st
from typing import Dict, Any
from dataclasses import dataclass

@dataclass
class Theme:
    """Theme configuration"""
    name: str
    primary: str
    secondary: str
    accent: str
    background: str
    surface: str
    text: str
    text_secondary: str
    success: str
    warning: str
    danger: str
    info: str
    gradient_start: str
    gradient_end: str
    glow: str
    shadow: str
    border: str
    letter_colors: Dict[str, str]
    particle_colors: list
    font_family: str
    border_radius: str
    transition: str

class ThemeManager:
    """Manages game themes"""

    THEMES = {
        "cyberpunk": Theme(
            name="Cyberpunk",
            primary="#00f0ff",
            secondary="#ff00ff",
            accent="#ffff00",
            background="#0a0a1a",
            surface="#1a1a2e",
            text="#e0e0ff",
            text_secondary="#8899aa",
            success="#00ff88",
            warning="#ffaa00",
            danger="#ff0044",
            info="#0088ff",
            gradient_start="#00f0ff",
            gradient_end="#ff00ff",
            glow="0 0 20px #00f0ff",
            shadow="0 0 30px rgba(0, 240, 255, 0.3)",
            border="1px solid rgba(0, 240, 255, 0.3)",
            letter_colors={
                "A": "#ff0044", "B": "#ff4400", "C": "#ff8800", "D": "#ffcc00",
                "E": "#88ff00", "F": "#00ff44", "G": "#00ff88", "H": "#00ffcc",
                "I": "#00ccff", "J": "#0088ff", "K": "#0044ff", "L": "#4400ff",
                "M": "#8800ff", "N": "#cc00ff", "O": "#ff00cc", "P": "#ff0088",
                "Q": "#ff0066", "R": "#ff3333", "S": "#ff6633", "T": "#ff9933",
                "U": "#ffcc33", "V": "#ccff33", "W": "#99ff33", "X": "#66ff33",
                "Y": "#33ff66", "Z": "#33ff99",
                "0": "#ff00ff", "1": "#00ffff", "2": "#ffff00", "3": "#ff6600",
                "4": "#6600ff", "5": "#00ff66", "6": "#ff0066", "7": "#66ff00",
                "8": "#0066ff", "9": "#ff6600",
            },
            particle_colors=["#00f0ff", "#ff00ff", "#ffff00", "#ff0044", "#00ff88"],
            font_family="'Courier New', monospace",
            border_radius="8px",
            transition="all 0.3s ease"
        ),
        "neon": Theme(
            name="Neon Nights",
            primary="#39ff14",
            secondary="#ff073a",
            accent="#bc13fe",
            background="#050505",
            surface="#111111",
            text="#ffffff",
            text_secondary="#aaaaaa",
            success="#39ff14",
            warning="#ffaa00",
            danger="#ff073a",
            info="#00d4ff",
            gradient_start="#39ff14",
            gradient_end="#ff073a",
            glow="0 0 15px #39ff14",
            shadow="0 0 25px rgba(57, 255, 20, 0.3)",
            border="1px solid rgba(57, 255, 20, 0.4)",
            letter_colors={
                "A": "#ff073a", "B": "#ff2a2a", "C": "#ff4d4d", "D": "#ff7070",
                "E": "#ff9393", "F": "#ffb6b6", "G": "#39ff14", "H": "#5cff3d",
                "I": "#7fff66", "J": "#a2ff8f", "K": "#c5ffb8", "L": "#e8ffe1",
                "M": "#bc13fe", "N": "#c93dff", "O": "#d666ff", "P": "#e38fff",
                "Q": "#f0b8ff", "R": "#fce1ff", "S": "#ffea00", "T": "#ffee33",
                "U": "#fff266", "V": "#fff799", "W": "#fffccc", "X": "#ffffff",
                "Y": "#00d4ff", "Z": "#33ddff",
                "0": "#ff073a", "1": "#39ff14", "2": "#bc13fe", "3": "#ffea00",
                "4": "#00d4ff", "5": "#ff6600", "6": "#ff0066", "7": "#66ff00",
                "8": "#0066ff", "9": "#ff6600",
            },
            particle_colors=["#39ff14", "#ff073a", "#bc13fe", "#ffea00", "#00d4ff"],
            font_family="'Segoe UI', sans-serif",
            border_radius="12px",
            transition="all 0.2s ease"
        ),
        "matrix": Theme(
            name="Matrix",
            primary="#00ff41",
            secondary="#008f11",
            accent="#003b00",
            background="#000000",
            surface="#0d0d0d",
            text="#00ff41",
            text_secondary="#008f11",
            success="#00ff41",
            warning="#ffaa00",
            danger="#ff0044",
            info="#00d4ff",
            gradient_start="#00ff41",
            gradient_end="#008f11",
            glow="0 0 10px #00ff41",
            shadow="0 0 20px rgba(0, 255, 65, 0.2)",
            border="1px solid rgba(0, 255, 65, 0.3)",
            letter_colors={
                "A": "#00ff41", "B": "#0aff4a", "C": "#14ff53", "D": "#1eff5c",
                "E": "#28ff65", "F": "#32ff6e", "G": "#3cff77", "H": "#46ff80",
                "I": "#50ff89", "J": "#5aff92", "K": "#64ff9b", "L": "#6effa4",
                "M": "#78ffad", "N": "#82ffb6", "O": "#8cffbf", "P": "#96ffc8",
                "Q": "#a0ffd1", "R": "#aaffda", "S": "#b4ffe3", "T": "#beffec",
                "U": "#c8fff5", "V": "#d2fffe", "W": "#00cc33", "X": "#00b82e",
                "Y": "#00a329", "Z": "#008f24",
                "0": "#00ff41", "1": "#00e63a", "2": "#00cc33", "3": "#00b32c",
                "4": "#009925", "5": "#00801e", "6": "#006617", "7": "#004d10",
                "8": "#003309", "9": "#001a02",
            },
            particle_colors=["#00ff41", "#008f11", "#003b00", "#00cc33", "#006617"],
            font_family="'Courier New', monospace",
            border_radius="0px",
            transition="all 0.1s ease"
        ),
        "sunset": Theme(
            name="Sunset Boulevard",
            primary="#ff6b6b",
            secondary="#feca57",
            accent="#ff9ff3",
            background="#2c003e",
            surface="#3d0054",
            text="#ffeaa7",
            text_secondary="#fab1a0",
            success="#55efc4",
            warning="#fdcb6e",
            danger="#ff6b6b",
            info="#74b9ff",
            gradient_start="#ff6b6b",
            gradient_end="#feca57",
            glow="0 0 20px #ff6b6b",
            shadow="0 0 30px rgba(255, 107, 107, 0.3)",
            border="1px solid rgba(255, 107, 107, 0.3)",
            letter_colors={
                "A": "#ff6b6b", "B": "#ff7f7f", "C": "#ff9393", "D": "#ffa7a7",
                "E": "#ffbbbb", "F": "#ffcfcf", "G": "#feca57", "H": "#fed470",
                "I": "#fede89", "J": "#fee8a2", "K": "#fef2bb", "L": "#fffcdb",
                "M": "#ff9ff3", "N": "#ffb3f5", "O": "#ffc7f7", "P": "#ffdbf9",
                "Q": "#ffeffb", "R": "#ffffff", "S": "#ff6b9d", "T": "#ff7fad",
                "U": "#ff93bd", "V": "#ffa7cd", "W": "#ffbbdd", "X": "#ffcfed",
                "Y": "#ffe3fd", "Z": "#ffffff",
                "0": "#ff6b6b", "1": "#feca57", "2": "#ff9ff3", "3": "#ff6b9d",
                "4": "#55efc4", "5": "#74b9ff", "6": "#a29bfe", "7": "#fd79a8",
                "8": "#e17055", "9": "#00b894",
            },
            particle_colors=["#ff6b6b", "#feca57", "#ff9ff3", "#ff6b9d", "#55efc4"],
            font_family="'Georgia', serif",
            border_radius="16px",
            transition="all 0.4s ease"
        ),
        "ocean": Theme(
            name="Deep Ocean",
            primary="#00d2ff",
            secondary="#3a7bd5",
            accent="#00ff88",
            background="#001220",
            surface="#001a2e",
            text="#e0f7ff",
            text_secondary="#88c0d0",
            success="#00ff88",
            warning="#ffcc00",
            danger="#ff3366",
            info="#00d2ff",
            gradient_start="#00d2ff",
            gradient_end="#3a7bd5",
            glow="0 0 20px #00d2ff",
            shadow="0 0 30px rgba(0, 210, 255, 0.3)",
            border="1px solid rgba(0, 210, 255, 0.3)",
            letter_colors={
                "A": "#00d2ff", "B": "#1ad7ff", "C": "#33dcff", "D": "#4de1ff",
                "E": "#66e6ff", "F": "#80ebff", "G": "#99f0ff", "H": "#b3f5ff",
                "I": "#ccfaff", "J": "#e6ffff", "K": "#3a7bd5", "L": "#4e88d9",
                "M": "#6295dd", "N": "#76a2e1", "O": "#8aafe5", "P": "#9ebce9",
                "Q": "#b2c9ed", "R": "#c6d6f1", "S": "#00ff88", "T": "#1aff99",
                "U": "#33ffaa", "V": "#4dffbb", "W": "#66ffcc", "X": "#80ffdd",
                "Y": "#99ffee", "Z": "#b3ffff",
                "0": "#00d2ff", "1": "#3a7bd5", "2": "#00ff88", "3": "#ffcc00",
                "4": "#ff3366", "5": "#ff6b6b", "6": "#00ccff", "7": "#0099cc",
                "8": "#006699", "9": "#003366",
            },
            particle_colors=["#00d2ff", "#3a7bd5", "#00ff88", "#ffcc00", "#ff3366"],
            font_family="'Trebuchet MS', sans-serif",
            border_radius="10px",
            transition="all 0.3s ease"
        ),
        "retro": Theme(
            name="Retro Arcade",
            primary="#ff6b35",
            secondary="#f7c59f",
            accent="#2ec4b6",
            background="#1a1a2e",
            surface="#16213e",
            text="#e94560",
            text_secondary="#a0a0a0",
            success="#2ec4b6",
            warning="#ff6b35",
            danger="#e94560",
            info="#00d2ff",
            gradient_start="#ff6b35",
            gradient_end="#f7c59f",
            glow="0 0 15px #ff6b35",
            shadow="0 0 25px rgba(255, 107, 53, 0.3)",
            border="2px solid #ff6b35",
            letter_colors={
                "A": "#ff6b35", "B": "#ff7f4f", "C": "#ff9369", "D": "#ffa783",
                "E": "#ffbb9d", "F": "#ffcfb7", "G": "#f7c59f", "H": "#f8cead",
                "I": "#f9d7bb", "J": "#fae0c9", "K": "#fbe9d7", "L": "#fcf2e5",
                "M": "#2ec4b6", "N": "#43cabe", "O": "#58d0c6", "P": "#6dd6ce",
                "Q": "#82dcd6", "R": "#97e2de", "S": "#e94560", "T": "#eb5a72",
                "U": "#ed6f84", "V": "#ef8496", "W": "#f199a8", "X": "#f3aeba",
                "Y": "#f5c3cc", "Z": "#f7d8de",
                "0": "#ff6b35", "1": "#f7c59f", "2": "#2ec4b6", "3": "#e94560",
                "4": "#00d2ff", "5": "#ffcc00", "6": "#ff3366", "7": "#00ff88",
                "8": "#ff6b6b", "9": "#4ecdc4",
            },
            particle_colors=["#ff6b35", "#f7c59f", "#2ec4b6", "#e94560", "#00d2ff"],
            font_family="'Press Start 2P', cursive",
            border_radius="0px",
            transition="all 0.15s ease"
        ),
    }

    def __init__(self):
        self.current_theme = "cyberpunk"

    def get_theme(self, theme_name: str = None) -> Theme:
        """Get a theme by name"""
        name = theme_name or self.current_theme
        return self.THEMES.get(name, self.THEMES["cyberpunk"])

    def set_theme(self, theme_name: str):
        """Set current theme"""
        if theme_name in self.THEMES:
            self.current_theme = theme_name

    def get_all_themes(self) -> Dict[str, str]:
        """Get all available themes"""
        return {key: theme.name for key, theme in self.THEMES.items()}

    def apply_theme_css(self, theme_name: str = None) -> str:
        """Generate CSS for the theme"""
        theme = self.get_theme(theme_name)

        css = f"""
        <style>
        /* AlphaDrop Theme: {theme.name} */
        .stApp {{
            background: linear-gradient(135deg, {theme.background} 0%, {theme.surface} 100%);
            color: {theme.text};
            font-family: {theme.font_family};
        }}

        .cyber-card {{
            background: rgba(26, 26, 46, 0.8);
            border: {theme.border};
            border-radius: {theme.border_radius};
            padding: 20px;
            margin: 10px 0;
            box-shadow: {theme.shadow};
            backdrop-filter: blur(10px);
            transition: {theme.transition};
        }}

        .cyber-card:hover {{
            box-shadow: {theme.glow};
            border-color: {theme.primary};
        }}

        .cyber-title {{
            font-size: 3rem;
            font-weight: bold;
            background: linear-gradient(45deg, {theme.primary}, {theme.secondary});
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            text-shadow: {theme.glow};
            text-align: center;
            margin-bottom: 20px;
        }}

        .cyber-subtitle {{
            font-size: 1.5rem;
            color: {theme.text_secondary};
            text-align: center;
            margin-bottom: 30px;
        }}

        .cyber-button {{
            background: linear-gradient(45deg, {theme.primary}, {theme.secondary});
            color: {theme.background};
            border: none;
            border-radius: {theme.border_radius};
            padding: 12px 30px;
            font-size: 1.1rem;
            font-weight: bold;
            cursor: pointer;
            transition: {theme.transition};
            text-transform: uppercase;
            letter-spacing: 2px;
            box-shadow: {theme.shadow};
        }}

        .cyber-button:hover {{
            transform: translateY(-2px);
            box-shadow: {theme.glow};
        }}

        .cyber-input {{
            background: {theme.surface};
            border: {theme.border};
            border-radius: {theme.border_radius};
            color: {theme.text};
            padding: 12px;
            font-size: 1rem;
            width: 100%;
            transition: {theme.transition};
        }}

        .cyber-input:focus {{
            outline: none;
            border-color: {theme.primary};
            box-shadow: {theme.glow};
        }}

        .score-display {{
            font-size: 2.5rem;
            font-weight: bold;
            color: {theme.primary};
            text-shadow: {theme.glow};
            text-align: center;
        }}

        .combo-display {{
            font-size: 1.5rem;
            color: {theme.accent};
            text-shadow: 0 0 10px {theme.accent};
        }}

        .lives-display {{
            font-size: 1.5rem;
            color: {theme.danger};
        }}

        .level-display {{
            font-size: 1.2rem;
            color: {theme.info};
        }}

        .overdrive-active {{
            animation: overdrive-pulse 0.5s ease-in-out infinite alternate;
        }}

        @keyframes overdrive-pulse {{
            from {{
                box-shadow: 0 0 20px {theme.primary};
            }}
            to {{
                box-shadow: 0 0 40px {theme.secondary}, 0 0 60px {theme.accent};
            }}
        }}

        @keyframes fall {{
            from {{
                transform: translateY(-100px);
                opacity: 0;
            }}
            to {{
                transform: translateY(0);
                opacity: 1;
            }}
        }}

        @keyframes explode {{
            0% {{
                transform: scale(1);
                opacity: 1;
            }}
            50% {{
                transform: scale(1.5);
                opacity: 0.5;
            }}
            100% {{
                transform: scale(2);
                opacity: 0;
            }}
        }}

        @keyframes glow {{
            0%, 100% {{
                text-shadow: 0 0 5px {theme.primary}, 0 0 10px {theme.primary};
            }}
            50% {{
                text-shadow: 0 0 20px {theme.primary}, 0 0 30px {theme.primary}, 0 0 40px {theme.secondary};
            }}
        }}

        .falling-letter {{
            animation: fall 0.3s ease-out;
        }}

        .letter-destroyed {{
            animation: explode 0.3s ease-out forwards;
        }}

        .glow-text {{
            animation: glow 2s ease-in-out infinite;
        }}

        /* Scrollbar styling */
        ::-webkit-scrollbar {{
            width: 8px;
        }}

        ::-webkit-scrollbar-track {{
            background: {theme.background};
        }}

        ::-webkit-scrollbar-thumb {{
            background: {theme.primary};
            border-radius: 4px;
        }}

        ::-webkit-scrollbar-thumb:hover {{
            background: {theme.secondary};
        }}

        /* Progress bar */
        .stProgress > div > div > div > div {{
            background: linear-gradient(90deg, {theme.primary}, {theme.secondary}) !important;
        }}

        /* Select box */
        .stSelectbox > div > div {{
            background: {theme.surface};
            color: {theme.text};
            border: {theme.border};
        }}

        /* Slider */
        .stSlider > div > div > div > div {{
            background: {theme.primary};
        }}

        /* Checkbox */
        .stCheckbox > label > span {{
            color: {theme.text};
        }}
        </style>
        """
        return css

    def get_letter_color(self, letter: str, theme_name: str = None) -> str:
        """Get color for a specific letter"""
        theme = self.get_theme(theme_name)
        return theme.letter_colors.get(letter.upper(), theme.primary)

# Global theme manager instance
theme_manager = ThemeManager()
