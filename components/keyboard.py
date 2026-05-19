"""
Keyboard Visualizer for AlphaDrop
Shows a visual keyboard with key highlighting
"""

import streamlit as st
from typing import Dict, List, Set

class KeyboardVisualizer:
    """Visual keyboard component"""

    # QWERTY layout
    QWERTY_LAYOUT = [
        ["`", "1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "-", "="],
        ["Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P", "[", "]", "\\"],
        ["A", "S", "D", "F", "G", "H", "J", "K", "L", ";", "'"],
        ["Z", "X", "C", "V", "B", "N", "M", ",", ".", "/"],
    ]

    # Dvorak layout
    DVORAK_LAYOUT = [
        ["`", "1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "[", "]"],
        ["'", ",", ".", "P", "Y", "F", "G", "C", "R", "L", "/", "=", "\\"],
        ["A", "O", "E", "U", "I", "D", "H", "T", "N", "S", "-"],
        [";", "Q", "J", "K", "X", "B", "M", "W", "V", "Z"],
    ]

    # Colemak layout
    COLEMAK_LAYOUT = [
        ["`", "1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "-", "="],
        ["Q", "W", "F", "P", "G", "J", "L", "U", "Y", ";", "[", "]", "\\"],
        ["A", "R", "S", "T", "D", "H", "N", "E", "I", "O", "'"],
        ["Z", "X", "C", "V", "B", "K", "M", ",", ".", "/"],
    ]

    def __init__(self, layout: str = "qwerty"):
        self.layout = layout.lower()
        self.active_keys: Set[str] = set()
        self.target_keys: Set[str] = set()
        self.pressed_keys: Set[str] = set()

    def get_layout(self) -> List[List[str]]:
        """Get current keyboard layout"""
        layouts = {
            "qwerty": self.QWERTY_LAYOUT,
            "dvorak": self.DVORAK_LAYOUT,
            "colemak": self.COLEMAK_LAYOUT,
        }
        return layouts.get(self.layout, self.QWERTY_LAYOUT)

    def set_layout(self, layout: str):
        """Set keyboard layout"""
        self.layout = layout.lower()

    def set_target_keys(self, keys: List[str]):
        """Set keys that are targets (falling letters)"""
        self.target_keys = set(k.upper() for k in keys)

    def set_active_keys(self, keys: List[str]):
        """Set currently active (pressed) keys"""
        self.active_keys = set(k.upper() for k in keys)

    def render(self, theme_colors: Dict[str, str] = None) -> str:
        """Render the keyboard as HTML/CSS"""
        layout = self.get_layout()

        colors = theme_colors or {
            "background": "#1a1a2e",
            "key_default": "#2a2a4e",
            "key_active": "#00f0ff",
            "key_target": "#ff00ff",
            "key_pressed": "#00ff88",
            "text_default": "#e0e0ff",
            "text_active": "#000000",
            "border": "rgba(0, 240, 255, 0.3)",
            "glow": "0 0 10px #00f0ff"
        }

        html = f"""
        <style>
        .keyboard-container {{
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 4px;
            padding: 15px;
            background: {colors['background']};
            border-radius: 12px;
            border: 1px solid {colors['border']};
        }}

        .keyboard-row {{
            display: flex;
            gap: 4px;
            justify-content: center;
        }}

        .keyboard-key {{
            width: 36px;
            height: 36px;
            display: flex;
            align-items: center;
            justify-content: center;
            border-radius: 6px;
            font-family: 'Courier New', monospace;
            font-size: 14px;
            font-weight: bold;
            transition: all 0.1s ease;
            cursor: default;
            user-select: none;
        }}

        .key-default {{
            background: {colors['key_default']};
            color: {colors['text_default']};
            border: 1px solid {colors['border']};
        }}

        .key-target {{
            background: {colors['key_target']};
            color: {colors['text_active']};
            border: 2px solid {colors['key_target']};
            box-shadow: 0 0 15px {colors['key_target']};
            animation: target-pulse 1s ease-in-out infinite;
        }}

        .key-active {{
            background: {colors['key_active']};
            color: {colors['text_active']};
            border: 2px solid {colors['key_active']};
            box-shadow: {colors['glow']};
            transform: scale(0.95);
        }}

        .key-pressed {{
            background: {colors['key_pressed']};
            color: {colors['text_active']};
            border: 2px solid {colors['key_pressed']};
            box-shadow: 0 0 15px {colors['key_pressed']};
            transform: scale(0.9);
        }}

        @keyframes target-pulse {{
            0%, 100% {{ opacity: 1; }}
            50% {{ opacity: 0.7; }}
        }}
        </style>

        <div class="keyboard-container">
        """

        for row in layout:
            html += '<div class="keyboard-row">'
            for key in row:
                key_upper = key.upper()

                if key_upper in self.active_keys:
                    key_class = "key-active"
                elif key_upper in self.pressed_keys:
                    key_class = "key-pressed"
                elif key_upper in self.target_keys:
                    key_class = "key-target"
                else:
                    key_class = "key-default"

                html += f'<div class="keyboard-key {key_class}">{key}</div>'
            html += '</div>'

        html += '</div>'
        return html

    def render_streamlit(self, theme_colors: Dict[str, str] = None):
        """Render keyboard in Streamlit"""
        html = self.render(theme_colors)
        st.markdown(html, unsafe_allow_html=True)

# Global keyboard instance
keyboard_visualizer = KeyboardVisualizer()
