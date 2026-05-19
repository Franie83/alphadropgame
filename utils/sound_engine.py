"""
Sound Engine for AlphaDrop
Handles all audio effects, music, and sound synthesis
"""

import streamlit as st
import base64
import json
from pathlib import Path
from typing import Optional, Dict
import time

class SoundEngine:
    """Handles all game audio"""

    def __init__(self):
        self.sounds = {}
        self.music_playing = False
        self.sound_enabled = True
        self.music_enabled = True
        self.volume = 0.7
        self._init_sounds()

    def _init_sounds(self):
        """Initialize sound effects"""
        # We'll use Web Audio API through JavaScript for browser-based sound
        self.sound_effects = {
            "type": "🎹",
            "destroy": "💥",
            "combo": "🔥",
            "overdrive": "🌊",
            "game_over": "💀",
            "level_up": "📈",
            "life_lost": "❤️",
            "perfect": "✨",
            "achievement": "🏆",
            "spawn": "✉️",
            "warning": "⚠️",
            "menu_hover": "👆",
            "menu_click": "🖱️",
        }

    def play_sound(self, sound_name: str):
        """Play a sound effect"""
        if not self.sound_enabled:
            return

        # Use Streamlit's native audio or JavaScript audio
        sound_js = f"""
        <script>
        (function() {{
            const audio = new Audio();
            audio.volume = {self.volume};
            // Play synthesized sound based on type
            const ctx = new (window.AudioContext || window.webkitAudioContext)();
            const osc = ctx.createOscillator();
            const gain = ctx.createGain();

            switch("{sound_name}") {{
                case "type":
                    osc.frequency.setValueAtTime(800, ctx.currentTime);
                    osc.frequency.exponentialRampToValueAtTime(400, ctx.currentTime + 0.1);
                    gain.gain.setValueAtTime(0.3, ctx.currentTime);
                    gain.gain.exponentialRampToValueAtTime(0.01, ctx.currentTime + 0.1);
                    break;
                case "destroy":
                    osc.frequency.setValueAtTime(600, ctx.currentTime);
                    osc.frequency.exponentialRampToValueAtTime(100, ctx.currentTime + 0.2);
                    gain.gain.setValueAtTime(0.4, ctx.currentTime);
                    gain.gain.exponentialRampToValueAtTime(0.01, ctx.currentTime + 0.2);
                    break;
                case "combo":
                    osc.frequency.setValueAtTime(1000, ctx.currentTime);
                    osc.frequency.exponentialRampToValueAtTime(2000, ctx.currentTime + 0.15);
                    gain.gain.setValueAtTime(0.3, ctx.currentTime);
                    gain.gain.exponentialRampToValueAtTime(0.01, ctx.currentTime + 0.15);
                    break;
                case "overdrive":
                    osc.type = 'sawtooth';
                    osc.frequency.setValueAtTime(200, ctx.currentTime);
                    osc.frequency.linearRampToValueAtTime(800, ctx.currentTime + 0.5);
                    gain.gain.setValueAtTime(0.2, ctx.currentTime);
                    gain.gain.linearRampToValueAtTime(0.01, ctx.currentTime + 0.5);
                    break;
                case "game_over":
                    osc.type = 'sawtooth';
                    osc.frequency.setValueAtTime(400, ctx.currentTime);
                    osc.frequency.exponentialRampToValueAtTime(50, ctx.currentTime + 1.0);
                    gain.gain.setValueAtTime(0.4, ctx.currentTime);
                    gain.gain.exponentialRampToValueAtTime(0.01, ctx.currentTime + 1.0);
                    break;
                case "level_up":
                    osc.frequency.setValueAtTime(523, ctx.currentTime);
                    osc.frequency.setValueAtTime(659, ctx.currentTime + 0.1);
                    osc.frequency.setValueAtTime(784, ctx.currentTime + 0.2);
                    gain.gain.setValueAtTime(0.3, ctx.currentTime);
                    gain.gain.exponentialRampToValueAtTime(0.01, ctx.currentTime + 0.4);
                    break;
                case "life_lost":
                    osc.type = 'square';
                    osc.frequency.setValueAtTime(300, ctx.currentTime);
                    osc.frequency.exponentialRampToValueAtTime(100, ctx.currentTime + 0.3);
                    gain.gain.setValueAtTime(0.3, ctx.currentTime);
                    gain.gain.exponentialRampToValueAtTime(0.01, ctx.currentTime + 0.3);
                    break;
                case "perfect":
                    osc.frequency.setValueAtTime(1000, ctx.currentTime);
                    osc.frequency.setValueAtTime(1200, ctx.currentTime + 0.1);
                    osc.frequency.setValueAtTime(1500, ctx.currentTime + 0.2);
                    gain.gain.setValueAtTime(0.3, ctx.currentTime);
                    gain.gain.exponentialRampToValueAtTime(0.01, ctx.currentTime + 0.4);
                    break;
                case "achievement":
                    osc.frequency.setValueAtTime(800, ctx.currentTime);
                    osc.frequency.setValueAtTime(1000, ctx.currentTime + 0.1);
                    osc.frequency.setValueAtTime(1200, ctx.currentTime + 0.2);
                    osc.frequency.setValueAtTime(1600, ctx.currentTime + 0.3);
                    gain.gain.setValueAtTime(0.3, ctx.currentTime);
                    gain.gain.exponentialRampToValueAtTime(0.01, ctx.currentTime + 0.5);
                    break;
                default:
                    osc.frequency.setValueAtTime(440, ctx.currentTime);
                    gain.gain.setValueAtTime(0.2, ctx.currentTime);
                    gain.gain.exponentialRampToValueAtTime(0.01, ctx.currentTime + 0.1);
            }}

            osc.connect(gain);
            gain.connect(ctx.destination);
            osc.start(ctx.currentTime);
            osc.stop(ctx.currentTime + 1.0);
        }})();
        </script>
        """

        # Inject the sound
        st.markdown(sound_js, unsafe_allow_html=True)

    def play_music(self, track_name: str = "main"):
        """Play background music"""
        if not self.music_enabled:
            return

        # Background music using Web Audio API
        music_js = f"""
        <script>
        (function() {{
            if (window.gameMusic) {{
                window.gameMusic.stop();
            }}

            const ctx = new (window.AudioContext || window.webkitAudioContext)();
            const tempo = 120;
            const beat = 60 / tempo;

            // Cyberpunk bassline
            const bassNotes = [65.41, 65.41, 73.42, 65.41, 58.27, 58.27, 65.41, 58.27];

            function playBass(time, freq) {{
                const osc = ctx.createOscillator();
                const gain = ctx.createGain();
                osc.type = 'sawtooth';
                osc.frequency.setValueAtTime(freq, time);
                gain.gain.setValueAtTime(0.15, time);
                gain.gain.exponentialRampToValueAtTime(0.01, time + beat * 0.8);
                osc.connect(gain);
                gain.connect(ctx.destination);
                osc.start(time);
                osc.stop(time + beat);
            }}

            // Schedule bassline
            const startTime = ctx.currentTime;
            for (let i = 0; i < 32; i++) {{
                const note = bassNotes[i % bassNotes.length];
                playBass(startTime + i * beat, note);
            }}
        }})();
        </script>
        """

        st.markdown(music_js, unsafe_allow_html=True)
        self.music_playing = True

    def stop_music(self):
        """Stop background music"""
        stop_js = """
        <script>
        if (window.gameMusic) {
            window.gameMusic.stop();
            window.gameMusic = null;
        }
        </script>
        """
        st.markdown(stop_js, unsafe_allow_html=True)
        self.music_playing = False

    def set_volume(self, volume: float):
        """Set volume (0.0 to 1.0)"""
        self.volume = max(0.0, min(1.0, volume))

    def toggle_sound(self, enabled: bool):
        """Toggle sound effects"""
        self.sound_enabled = enabled

    def toggle_music(self, enabled: bool):
        """Toggle music"""
        self.music_enabled = enabled
        if not enabled and self.music_playing:
            self.stop_music()

# Global sound engine instance
sound_engine = SoundEngine()
