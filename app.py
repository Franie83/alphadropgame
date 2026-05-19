"""
AlphaDrop - Complete Working Typing Game
No f-string conflicts - uses string concatenation for JavaScript
"""

import streamlit as st
import streamlit.components.v1 as components
import json
import os

st.set_page_config(
    page_title="AlphaDrop - Typing Arcade Game",
    page_icon="⚡",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #0a0a1a 0%, #1a1a3e 100%);
    }
    
    .title-container {
        text-align: center;
        padding: 40px 20px;
        animation: fadeIn 1s ease;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(-20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .main-title {
        font-size: 4rem;
        font-weight: bold;
        background: linear-gradient(45deg, #00f0ff, #ff00ff, #ffff00);
        background-size: 300% 300%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: gradientShift 3s ease infinite;
        letter-spacing: 5px;
    }
    
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    .subtitle {
        font-size: 1.2rem;
        color: #8899aa;
        letter-spacing: 3px;
        margin-top: 10px;
    }
    
    .stat-card {
        background: linear-gradient(135deg, rgba(0, 240, 255, 0.1), rgba(255, 0, 255, 0.1));
        border: 1px solid rgba(0, 240, 255, 0.3);
        border-radius: 10px;
        padding: 15px;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .stat-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 5px 20px rgba(0, 240, 255, 0.2);
    }
    
    .stat-value {
        font-size: 2rem;
        font-weight: bold;
        color: #00f0ff;
        text-shadow: 0 0 10px #00f0ff;
    }
    
    .stat-label {
        font-size: 0.75rem;
        color: #8899aa;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    
    .stButton > button {
        background: linear-gradient(45deg, #00f0ff, #ff00ff) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 12px 24px !important;
        font-weight: bold !important;
        text-transform: uppercase !important;
        letter-spacing: 2px !important;
        transition: all 0.3s ease !important;
        width: 100% !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 0 20px rgba(0, 240, 255, 0.5) !important;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'game_active' not in st.session_state:
    st.session_state.game_active = False
if 'high_score' not in st.session_state:
    st.session_state.high_score = 0
if 'player_name' not in st.session_state:
    st.session_state.player_name = "Player"
if 'difficulty' not in st.session_state:
    st.session_state.difficulty = "normal"
if 'current_page' not in st.session_state:
    st.session_state.current_page = "menu"

# Load high score
high_score_file = "alphadrop_highscore.json"
if os.path.exists(high_score_file):
    try:
        with open(high_score_file, 'r') as f:
            data = json.load(f)
            st.session_state.high_score = data.get('high_score', 0)
    except:
        pass

def save_high_score(score):
    try:
        with open(high_score_file, 'w') as f:
            json.dump({'high_score': score}, f)
    except:
        pass

def render_menu():
    st.markdown("""
    <div class="title-container">
        <div class="main-title">⚡ ALPHA DROP ⚡</div>
        <div class="subtitle">CYBERPUNK TYPING CHALLENGE</div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🎮 PLAY GAME", use_container_width=True):
            st.session_state.current_page = "game_setup"
            st.rerun()
        
        if st.button("❓ HOW TO PLAY", use_container_width=True):
            st.session_state.current_page = "tutorial"
            st.rerun()
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-value">{st.session_state.high_score}</div>
            <div class="stat-label">HIGH SCORE</div>
        </div>
        """, unsafe_allow_html=True)

def render_game_setup():
    st.markdown("<h1 style='text-align: center; color: #00f0ff;'>🎮 GAME SETUP 🎮</h1>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        player_name = st.text_input("Enter your name:", value=st.session_state.player_name, max_chars=20)
        
        difficulty = st.select_slider(
            "Select Difficulty:",
            options=["easy", "normal", "hard", "insane"],
            value=st.session_state.difficulty,
            format_func=lambda x: x.upper()
        )
        
        st.session_state.player_name = player_name
        st.session_state.difficulty = difficulty
        
        if st.button("🚀 START GAME", use_container_width=True):
            st.session_state.game_active = True
            st.session_state.current_page = "game"
            st.rerun()
        
        if st.button("⬅️ BACK", use_container_width=True):
            st.session_state.current_page = "menu"
            st.rerun()

def render_game():
    """Main game rendering - NO f-string conflicts"""
    
    # Difficulty settings
    settings = {
        "easy": {"spawnRate": 1200, "fallSpeed": 1.2, "lives": 7},
        "normal": {"spawnRate": 800, "fallSpeed": 1.8, "lives": 5},
        "hard": {"spawnRate": 500, "fallSpeed": 2.5, "lives": 3},
        "insane": {"spawnRate": 350, "fallSpeed": 3.5, "lives": 2}
    }.get(st.session_state.difficulty, {"spawnRate": 800, "fallSpeed": 1.8, "lives": 5})
    
    # Create hearts string
    hearts = '❤️' * settings['lives']
    
    # Build HTML using string concatenation (NO f-string for JavaScript)
    html_start = '''
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>AlphaDrop</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; user-select: none; }
            body { background: linear-gradient(180deg, #0a0a1a 0%, #1a1a3e 100%); font-family: 'Courier New', monospace; overflow: hidden; }
            .game-container { width: 100%; height: 100vh; position: relative; }
            .hud { position: fixed; top: 0; left: 0; right: 0; background: rgba(0,0,0,0.85); padding: 15px 20px; z-index: 100; display: grid; grid-template-columns: repeat(5, 1fr); gap: 10px; border-bottom: 2px solid #00f0ff; backdrop-filter: blur(10px); }
            .hud-item { text-align: center; }
            .hud-value { font-size: 28px; font-weight: bold; color: #00f0ff; text-shadow: 0 0 10px #00f0ff; font-family: 'Courier New', monospace; }
            .hud-label { font-size: 10px; text-transform: uppercase; letter-spacing: 2px; color: #8899aa; margin-top: 5px; }
            .overdrive-bar { position: fixed; top: 95px; left: 0; right: 0; padding: 10px 20px; background: rgba(0,0,0,0.5); z-index: 100; }
            .overdrive-fill { height: 8px; background: linear-gradient(90deg, #00f0ff, #ff00ff); border-radius: 4px; transition: width 0.3s; box-shadow: 0 0 10px #00f0ff; }
            canvas { position: fixed; top: 130px; left: 0; width: 100%; height: calc(100% - 180px); cursor: crosshair; }
            .controls { position: fixed; bottom: 20px; left: 0; right: 0; display: flex; gap: 10px; padding: 10px 20px; z-index: 100; }
            button { flex: 1; padding: 12px; background: linear-gradient(45deg, #00f0ff, #ff00ff); border: none; color: white; font-weight: bold; text-transform: uppercase; border-radius: 8px; cursor: pointer; transition: transform 0.2s; font-family: 'Courier New', monospace; }
            button:hover { transform: translateY(-2px); box-shadow: 0 5px 20px rgba(0, 240, 255, 0.5); }
            .game-over { position: fixed; top: 50%; left: 50%; transform: translate(-50%, -50%); background: rgba(0,0,0,0.95); padding: 40px; border: 2px solid #ff0044; border-radius: 20px; text-align: center; z-index: 1000; min-width: 400px; backdrop-filter: blur(10px); }
            .game-over h2 { color: #ff0044; font-size: 3rem; margin-bottom: 20px; text-shadow: 0 0 20px #ff0044; }
            .game-over-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 20px; margin: 30px 0; }
            .game-over-value { font-size: 2rem; font-weight: bold; color: #00f0ff; text-shadow: 0 0 10px #00f0ff; }
            .game-over-label { font-size: 0.8rem; color: #8899aa; margin-top: 5px; }
        </style>
    </head>
    <body>
        <div class="game-container">
            <div class="hud">
                <div class="hud-item"><div class="hud-value" id="score">0</div><div class="hud-label">SCORE</div></div>
                <div class="hud-item"><div class="hud-value" id="combo">0x</div><div class="hud-label">COMBO</div></div>
                <div class="hud-item"><div class="hud-value" id="level">1</div><div class="hud-label">LEVEL</div></div>
                <div class="hud-item"><div class="hud-value" id="lives">''' + hearts + '''</div><div class="hud-label">LIVES</div></div>
                <div class="hud-item"><div class="hud-value" id="accuracy">100%</div><div class="hud-label">ACCURACY</div></div>
            </div>
            <div class="overdrive-bar"><div class="overdrive-fill" id="overdrive-fill" style="width: 0%"></div></div>
            <canvas id="game-canvas"></canvas>
            <div class="controls">
                <button onclick="togglePause()">⏸️ PAUSE</button>
                <button onclick="location.reload()">🏠 MAIN MENU</button>
            </div>
        </div>
        
        <script>
            const canvas = document.getElementById('game-canvas');
            const ctx = canvas.getContext('2d');
            
            let gameActive = true;
            let paused = false;
            let animationId = null;
            
            let score = 0;
            let combo = 0;
            let maxCombo = 0;
            let level = 1;
            let lives = ''' + str(settings['lives']) + ''';
            let overdriveMeter = 0;
            let overdriveActive = false;
            let overdriveTimer = 0;
            
            let totalKeystrokes = 0;
            let correctKeystrokes = 0;
            let lettersDestroyed = 0;
            
            let letters = [];
            let particles = [];
            let lastTime = 0;
            let lastSpawn = 0;
            
            const SPAWN_RATE = ''' + str(settings['spawnRate']) + ''';
            const FALL_SPEED = ''' + str(settings['fallSpeed']) + ''';
            const LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
            
            function resizeCanvas() {
                canvas.width = window.innerWidth;
                canvas.height = window.innerHeight - 180;
            }
            
            window.addEventListener('resize', resizeCanvas);
            resizeCanvas();
            
            class FallingLetter {
                constructor(char, x, y) {
                    this.char = char;
                    this.x = x;
                    this.y = y;
                    this.speed = FALL_SPEED + Math.random() * 1.5;
                    this.size = 36;
                    const hue = (char.charCodeAt(0) - 65) * 10;
                    this.color = `hsl(${hue}, 80%, 60%)`;
                }
                update() { this.y += this.speed; }
                draw() {
                    ctx.save();
                    if (overdriveActive) { ctx.shadowBlur = 20; ctx.shadowColor = this.color; }
                    ctx.font = `bold ${this.size}px 'Courier New', monospace`;
                    ctx.fillStyle = this.color;
                    ctx.textAlign = 'center';
                    ctx.textBaseline = 'middle';
                    ctx.fillText(this.char, this.x, this.y);
                    ctx.restore();
                }
            }
            
            class Particle {
                constructor(x, y, color) {
                    this.x = x; this.y = y;
                    this.vx = (Math.random() - 0.5) * 6;
                    this.vy = (Math.random() - 0.5) * 6 - 2;
                    this.life = 1;
                    this.color = color;
                    this.size = 3;
                }
                update() {
                    this.x += this.vx;
                    this.y += this.vy;
                    this.vy += 0.3;
                    this.life -= 0.02;
                }
                draw() {
                    ctx.globalAlpha = this.life;
                    ctx.fillStyle = this.color;
                    ctx.fillRect(this.x, this.y, this.size, this.size);
                    ctx.globalAlpha = 1;
                }
            }
            
            function spawnLetter() {
                const char = LETTERS[Math.floor(Math.random() * LETTERS.length)];
                const x = 50 + Math.random() * (canvas.width - 100);
                letters.push(new FallingLetter(char, x, -30));
            }
            
            function updateHUD() {
                document.getElementById('score').innerHTML = Math.floor(score);
                document.getElementById('combo').innerHTML = combo + 'x';
                document.getElementById('level').innerHTML = level;
                let livesText = '';
                for (let i = 0; i < lives; i++) livesText += '❤️';
                document.getElementById('lives').innerHTML = livesText;
                const accuracy = totalKeystrokes > 0 ? (correctKeystrokes / totalKeystrokes * 100).toFixed(1) : '100';
                document.getElementById('accuracy').innerHTML = accuracy + '%';
                const overdrivePercent = Math.min(100, (overdriveMeter / 1000) * 100);
                document.getElementById('overdrive-fill').style.width = overdrivePercent + '%';
            }
            
            function handleKeypress(key) {
                if (!gameActive || paused) return;
                key = key.toUpperCase();
                totalKeystrokes++;
                
                let hit = null;
                let highestY = -1;
                for (let i = 0; i < letters.length; i++) {
                    if (letters[i].char === key && letters[i].y > highestY) {
                        hit = letters[i];
                        highestY = letters[i].y;
                    }
                }
                
                if (hit) {
                    letters = letters.filter(l => l !== hit);
                    correctKeystrokes++;
                    lettersDestroyed++;
                    combo++;
                    if (combo > maxCombo) maxCombo = combo;
                    
                    let points = 10 + Math.min(combo, 30) * 1.5;
                    if (overdriveActive) points *= 3;
                    score += points;
                    
                    overdriveMeter += 15;
                    if (overdriveMeter >= 1000 && !overdriveActive) {
                        overdriveActive = true;
                        overdriveTimer = 100;
                        overdriveMeter = 0;
                    }
                    
                    for (let i = 0; i < 15; i++) {
                        particles.push(new Particle(hit.x, hit.y, hit.color));
                    }
                    
                    const newLevel = 1 + Math.floor(lettersDestroyed / 25);
                    if (newLevel > level) { level = newLevel; }
                    updateHUD();
                } else {
                    combo = 0;
                    overdriveMeter = Math.max(0, overdriveMeter - 10);
                    updateHUD();
                }
            }
            
            function updateGame(currentTime) {
                if (!gameActive || paused) {
                    animationId = requestAnimationFrame(updateGame);
                    return;
                }
                
                const delta = Math.min(16, currentTime - lastTime);
                lastTime = currentTime;
                
                if (currentTime - lastSpawn > SPAWN_RATE) {
                    spawnLetter();
                    lastSpawn = currentTime;
                }
                
                for (let i = letters.length - 1; i >= 0; i--) {
                    letters[i].update();
                    if (letters[i].y > canvas.height + 50) {
                        letters.splice(i, 1);
                        lives--;
                        combo = 0;
                        overdriveMeter = Math.max(0, overdriveMeter - 50);
                        updateHUD();
                        if (lives <= 0) { endGame(); return; }
                    }
                }
                
                if (overdriveActive) {
                    overdriveTimer--;
                    if (overdriveTimer <= 0) {
                        overdriveActive = false;
                        updateHUD();
                    }
                }
                
                for (let i = particles.length - 1; i >= 0; i--) {
                    particles[i].update();
                    if (particles[i].life <= 0) particles.splice(i, 1);
                }
                
                draw();
                animationId = requestAnimationFrame(updateGame);
            }
            
            function draw() {
                ctx.clearRect(0, 0, canvas.width, canvas.height);
                ctx.fillStyle = '#0a0a1a';
                ctx.fillRect(0, 0, canvas.width, canvas.height);
                
                ctx.strokeStyle = 'rgba(0, 240, 255, 0.05)';
                for (let i = 0; i < canvas.width; i += 50) {
                    ctx.beginPath();
                    ctx.moveTo(i, 0);
                    ctx.lineTo(i, canvas.height);
                    ctx.stroke();
                }
                for (let i = 0; i < canvas.height; i += 50) {
                    ctx.beginPath();
                    ctx.moveTo(0, i);
                    ctx.lineTo(canvas.width, i);
                    ctx.stroke();
                }
                
                const dangerZone = canvas.height - 80;
                ctx.fillStyle = 'rgba(255, 0, 68, 0.1)';
                ctx.fillRect(0, dangerZone, canvas.width, 80);
                ctx.strokeStyle = 'rgba(255, 0, 68, 0.5)';
                ctx.setLineDash([5, 5]);
                ctx.beginPath();
                ctx.moveTo(0, dangerZone);
                ctx.lineTo(canvas.width, dangerZone);
                ctx.stroke();
                ctx.setLineDash([]);
                
                if (overdriveActive) {
                    ctx.fillStyle = 'rgba(255, 0, 255, 0.05)';
                    ctx.fillRect(0, 0, canvas.width, canvas.height);
                }
                
                for (const letter of letters) letter.draw();
                for (const particle of particles) particle.draw();
            }
            
            function endGame() {
                gameActive = false;
                if (animationId) cancelAnimationFrame(animationId);
                
                const finalScoreValue = Math.floor(score);
                const accuracyValue = totalKeystrokes > 0 ? (correctKeystrokes / totalKeystrokes * 100) : 100;
                const wpmValue = ((Date.now() - lastTime) / 1000) > 0 ? Math.round((correctKeystrokes / 5) / (((Date.now() - lastTime) / 1000) / 60)) : 0;
                
                const currentHigh = parseInt(localStorage.getItem('alphadrop_high_score') || '0');
                if (finalScoreValue > currentHigh) {
                    localStorage.setItem('alphadrop_high_score', finalScoreValue);
                }
                
                const gameOverHTML = '<div class="game-over" id="game-over-screen"><h2>💀 GAME OVER 💀</h2><div class="game-over-grid">' +
                    '<div><div class="game-over-value">' + finalScoreValue + '</div><div class="game-over-label">FINAL SCORE</div></div>' +
                    '<div><div class="game-over-value">' + level + '</div><div class="game-over-label">LEVEL</div></div>' +
                    '<div><div class="game-over-value">' + maxCombo + 'x</div><div class="game-over-label">MAX COMBO</div></div>' +
                    '<div><div class="game-over-value">' + accuracyValue.toFixed(1) + '%</div><div class="game-over-label">ACCURACY</div></div>' +
                    '<div><div class="game-over-value">' + wpmValue + '</div><div class="game-over-label">WPM</div></div>' +
                    '<div><div class="game-over-value">' + lettersDestroyed + '</div><div class="game-over-label">DESTROYED</div></div>' +
                    '</div><button onclick="location.reload()" style="padding: 12px 24px; background: linear-gradient(45deg, #00f0ff, #ff00ff); border: none; color: white; border-radius: 8px; cursor: pointer; font-weight: bold;">🔄 PLAY AGAIN</button></div>';
                
                document.body.insertAdjacentHTML('beforeend', gameOverHTML);
            }
            
            function togglePause() {
                paused = !paused;
                if (!paused) {
                    lastTime = performance.now();
                    animationId = requestAnimationFrame(updateGame);
                }
            }
            
            document.addEventListener('keydown', (e) => {
                if (e.key.length === 1 && e.key.match(/[a-zA-Z]/) && gameActive && !paused) {
                    e.preventDefault();
                    handleKeypress(e.key);
                }
                if (e.key === 'Escape' || e.key === 'p' || e.key === 'P') { togglePause(); }
            });
            
            canvas.addEventListener('click', () => { canvas.focus(); });
            
            lastTime = performance.now();
            lastSpawn = lastTime;
            animationId = requestAnimationFrame(updateGame);
            updateHUD();
        </script>
    </body>
    </html>
    '''
    
    components.html(html_start, height=700, scrolling=False)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("⬅️ MAIN MENU", use_container_width=True):
            st.session_state.current_page = "menu"
            st.rerun()

def render_tutorial():
    st.markdown("<h1 style='text-align: center; color: #00f0ff;'>❓ HOW TO PLAY ❓</h1>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
        <div style="background: rgba(10, 10, 26, 0.8); border: 1px solid rgba(0, 240, 255, 0.3); border-radius: 20px; padding: 30px;">
            <h3 style="color: #ffff00;">🎯 Objective</h3>
            <p>Type the falling letters before they reach the bottom of the screen!</p>
            
            <h3 style="color: #ffff00; margin-top: 20px;">⌨️ Controls</h3>
            <p>• Simply <strong>type the letter</strong> you see falling</p>
            <p>• Press <strong>ESC</strong> or <strong>P</strong> to pause</p>
            
            <h3 style="color: #ffff00; margin-top: 20px;">📈 Scoring</h3>
            <p>• <strong>10 points</strong> per correct letter</p>
            <p>• <strong>Combo bonus:</strong> Each consecutive hit adds +1.5x bonus!</p>
            <p>• <strong>Overdrive:</strong> Fill the meter for 3x points!</p>
            
            <h3 style="color: #ffff00; margin-top: 20px;">⚡ Tips</h3>
            <p>• Type FAST but ACCURATE</p>
            <p>• Build long combos for massive scores</p>
            <p>• Don't let letters reach the danger zone!</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("⬅️ BACK TO MENU", use_container_width=True):
            st.session_state.current_page = "menu"
            st.rerun()

def main():
    if st.session_state.current_page == "menu":
        render_menu()
    elif st.session_state.current_page == "game_setup":
        render_game_setup()
    elif st.session_state.current_page == "game":
        render_game()
    elif st.session_state.current_page == "tutorial":
        render_tutorial()

if __name__ == "__main__":
    main()