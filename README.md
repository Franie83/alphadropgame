# ⚡ AlphaDrop - Cyberpunk Typing Challenge

A fully-featured, production-level typing game built with **Streamlit** and **Python**.

## 🎮 Features

- **Cyberpunk UI** - Stunning neon-themed visual design with 6 unique themes
- **Falling Letter Gameplay** - Type letters before they hit the bottom
- **Combo System** - Build combos for massive score multipliers
- **Overdrive Mode** - Fill your meter and activate 3x scoring
- **Difficulty Levels** - Easy, Normal, Hard, and Insane modes
- **Leaderboards** - Global and difficulty-filtered rankings
- **Achievements** - 20+ unlockable achievements with progress tracking
- **Player Statistics** - Detailed stats, WPM tracking, accuracy analysis
- **Sound Engine** - Synthesized audio effects using Web Audio API
- **Keyboard Visualizer** - Visual keyboard with QWERTY/Dvorak/Colemak support
- **Persistent Storage** - SQLite database for all game data
- **6 Themes** - Cyberpunk, Neon, Matrix, Sunset, Ocean, Retro Arcade
- **Particle Effects** - Explosion animations when destroying letters
- **Game History** - Track all your past games

## 🚀 Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run the game
streamlit run app.py
```

## 📁 Project Structure

```
alphadrop/
├── app.py                    # Main Streamlit application
├── config.py                 # Game configuration
├── requirements.txt          # Python dependencies
├── utils/
│   ├── database.py          # SQLite database manager
│   ├── game_engine.py       # Core game logic
│   ├── sound_engine.py      # Audio synthesis
│   └── theme_manager.py     # Visual themes
├── components/
│   ├── game_renderer.py     # Visual rendering
│   └── keyboard.py          # Keyboard visualizer
├── assets/
│   ├── sounds/              # Sound assets
│   ├── themes/              # Theme assets
│   └── animations/          # Animation assets
├── data/
│   └── alphadrop.db         # SQLite database
└── tests/                   # Unit tests
```

## 🎯 How to Play

1. Launch the game with `streamlit run app.py`
2. Enter your player name
3. Select difficulty level
4. Click "START GAME"
5. Type the falling letters as fast as you can!
6. Build combos and activate Overdrive for maximum scores

## 🏆 Scoring

- **Base Points**: 10 per letter
- **Combo Bonus**: +1.5x per combo level (max 50x)
- **Overdrive**: 3x multiplier when active
- **Level Bonus**: Higher levels = faster spawns = more points

## 🎨 Themes

| Theme | Description |
|-------|-------------|
| Cyberpunk | Classic neon cyan/magenta/yellow |
| Neon Nights | Vibrant green/red/purple |
| Matrix | Green terminal aesthetic |
| Sunset Boulevard | Warm purple/orange gradients |
| Deep Ocean | Cool blue/cyan tones |
| Retro Arcade | Orange/cyan pixel art style |

## 🏅 Achievements

20+ achievements including:
- Score milestones (100, 500, 1000, 5000, 10000)
- Combo challenges (5x, 10x, 25x, 50x)
- Survival modes (2 min, 5 min)
- Overdrive activations
- Accuracy perfection
- Letter destruction counts
- Game play counts

## ⚙️ Settings

- **Theme Selection**: Choose from 6 visual themes
- **Audio Controls**: Toggle sound effects and music
- **Difficulty**: Set default difficulty level
- **Keyboard Layout**: QWERTY, Dvorak, or Colemak
- **Visual Effects**: Toggle animations and particles

## 🛠️ Technical Details

- **Framework**: Streamlit
- **Database**: SQLite3
- **Audio**: Web Audio API (JavaScript synthesis)
- **Styling**: Custom CSS with CSS animations
- **State Management**: Streamlit session state
- **Game Loop**: Auto-refresh with time.sleep()

## 📝 License

MIT License - Feel free to use and modify!

---

**Made with ⚡ by AlphaDrop Team**
