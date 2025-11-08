import os
from pathlib import Path
from flask import Flask, url_for, render_template_string, jsonify

# --- Config ---
BASE_DIR = Path(__file__).parent.resolve()
STATIC_DIR = BASE_DIR / "static"
UPLOAD_DIR = STATIC_DIR / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXT = {"jpg","jpeg","png","gif","webp"}

app = Flask(__name__)

# --- Routes ---
@app.route("/")
def index():
    return render_template_string(INDEX_HTML)

@app.route("/photos")
def photos():
    # Serve list of uploaded photos (URLs) for the game to use as snacks
    imgs = []
    for p in sorted(UPLOAD_DIR.glob("*")):
        if p.suffix.lower().lstrip(".") in ALLOWED_EXT:
            imgs.append(url_for('static', filename=f"uploads/{p.name}"))
    # Fallback to a silly builtin image if empty
    return jsonify({"images": imgs})

# --- HTML Templates (inline for single-file convenience) ---
INDEX_HTML = r"""
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1"/>
  <title>Rohan Mulch Simulator</title>
  <style>
    :root{ 
      --bg:#0e0f13; 
      --fg:#e7e9ee; 
      --accent:#7cffc4; 
      --accent-dark:#49d3a0;
      --dim:#a3a7b3; 
      --card-bg:#121420;
      --border:#232631;
    }
    *{ box-sizing:border-box; }
    body{ 
      margin:0; 
      background: linear-gradient(135deg, #0e0f13 0%, #1a1d25 100%);
      color:var(--fg); 
      font-family: ui-sans-serif,system-ui,-apple-system,Segoe UI,Roboto, sans-serif;
      min-height:100vh;
      position:relative;
    }
    body::before{
      content:'';
      position:fixed;
      top:0;left:0;right:0;bottom:0;
      background:radial-gradient(circle at 20% 50%, rgba(124,255,196,0.05) 0%, transparent 50%),
                  radial-gradient(circle at 80% 80%, rgba(124,255,196,0.03) 0%, transparent 50%);
      pointer-events:none;
      z-index:0;
    }
    header{ 
      display:flex; 
      gap:12px; 
      align-items:center; 
      justify-content:center; 
      padding:24px 12px; 
      border-bottom:1px solid var(--border);
      background:rgba(18,20,32,0.95);
      backdrop-filter:blur(10px);
      position:fixed;
      top:0;
      left:0;
      right:0;
      width:100%;
      z-index:1000;
      box-shadow:0 2px 20px rgba(0,0,0,0.3);
    }
    h1{ 
      font-size:clamp(24px,3.5vw,36px); 
      margin:0; 
      letter-spacing:1px; 
      background:linear-gradient(135deg, #7cffc4 0%, #49d3a0 100%);
      -webkit-background-clip:text;
      -webkit-text-fill-color:transparent;
      background-clip:text;
      text-shadow:0 0 30px rgba(124,255,196,0.3);
      font-weight:800;
    }
    .wrap{ 
      max-width:1400px; 
      margin:0 auto; 
      padding:24px 16px; 
      padding-top:100px; /* Space for fixed header */
      position:relative;
      z-index:1;
    }
    .main-container{
      display:flex;
      gap:30px;
      align-items:flex-start;
      justify-content:center;
      flex-wrap:wrap;
    }
    .controls-panel{
      flex:0 0 auto;
      min-width:200px;
      background:rgba(18,20,32,0.9);
      backdrop-filter:blur(10px);
      border:1px solid var(--border);
      border-radius:20px;
      padding:25px;
      box-shadow: 0 20px 60px rgba(0,0,0,.5);
      display:flex;
      flex-direction:column;
      gap:20px;
      align-items:stretch;
    }
    .controls-title{
      font-size:20px;
      font-weight:700;
      color:var(--accent);
      text-align:center;
      margin:0 0 10px 0;
    }
    .controls-group{
      display:flex;
      flex-direction:column;
      gap:12px;
    }
    .controls-buttons{
      display:flex;
      flex-direction:column;
      gap:10px;
    }
    .controls-buttons button{
      width:100%;
    }
    .controls-stats{
      display:flex;
      flex-direction:column;
      gap:10px;
    }
    .controls-stats .pill{
      text-align:center;
    }
    .board{ 
      display:flex; 
      flex-direction:column; 
      align-items:center; 
      gap:20px; 
      flex:0 0 auto;
    }
    canvas{ 
      background:linear-gradient(135deg, #111319 0%, #0f1118 100%);
      border:2px solid var(--border);
      border-radius:20px; 
      box-shadow: 0 20px 60px rgba(0,0,0,.5), 0 0 0 1px rgba(124,255,196,0.1);
      width:600px;
      height:600px;
      image-rendering: crisp-edges;
      transition:transform 0.2s ease, box-shadow 0.2s ease;
    }
    .preview-panel{
      flex:1;
      min-width:300px;
      max-width:500px;
      background:rgba(18,20,32,0.9);
      backdrop-filter:blur(10px);
      border:1px solid var(--border);
      border-radius:20px;
      padding:30px;
      box-shadow: 0 20px 60px rgba(0,0,0,.5);
      display:flex;
      flex-direction:column;
      align-items:center;
      gap:20px;
    }
    .preview-title{
      font-size:24px;
      font-weight:800;
      background:linear-gradient(135deg, #7cffc4 0%, #49d3a0 100%);
      -webkit-background-clip:text;
      -webkit-text-fill-color:transparent;
      background-clip:text;
      text-align:center;
      margin:0;
    }
    .preview-image-container{
      width:100%;
      aspect-ratio:1;
      border-radius:20px;
      overflow:hidden;
      border:2px solid var(--accent);
      background:#0f1118;
      display:flex;
      align-items:center;
      justify-content:center;
      box-shadow:0 0 30px rgba(124,255,196,0.3);
    }
    .preview-image{
      width:100%;
      height:100%;
      object-fit:cover;
      image-rendering:auto;
    }
    .preview-placeholder{
      width:100%;
      height:100%;
      display:flex;
      align-items:center;
      justify-content:center;
      color:var(--dim);
      font-size:18px;
      text-align:center;
    }
    @media (max-width: 1400px){
      .main-container{
        flex-wrap:wrap;
        justify-content:center;
      }
      .controls-panel{
        order:2;
        width:100%;
        max-width:600px;
        flex-direction:row;
        flex-wrap:wrap;
      }
      .controls-panel .controls-group{
        flex:1;
        min-width:150px;
      }
      .board{
        order:1;
      }
      .preview-panel{
        order:3;
        max-width:600px;
        width:100%;
      }
    }
    @media (max-width: 900px){
      .controls-panel{
        flex-direction:column;
      }
    }
    canvas:hover{
      transform:translateY(-2px);
      box-shadow: 0 25px 70px rgba(0,0,0,.6), 0 0 20px rgba(124,255,196,0.2);
    }
    .row{ 
      display:flex; 
      gap:12px; 
      flex-wrap:wrap; 
      align-items:center; 
      justify-content:center; 
    }
    button{ 
      background:linear-gradient(135deg, var(--accent) 0%, var(--accent-dark) 100%);
      color:#0e0f13; 
      border:none; 
      padding:12px 20px; 
      border-radius:12px; 
      font-weight:700; 
      cursor:pointer;
      font-size:15px;
      transition:all 0.2s ease;
      box-shadow:0 4px 15px rgba(124,255,196,0.3);
      position:relative;
      overflow:hidden;
    }
    button::before{
      content:'';
      position:absolute;
      top:50%;left:50%;
      width:0;height:0;
      border-radius:50%;
      background:rgba(255,255,255,0.3);
      transform:translate(-50%,-50%);
      transition:width 0.3s ease, height 0.3s ease;
    }
    button:hover::before{
      width:200px;
      height:200px;
    }
    button:hover{
      transform:translateY(-2px);
      box-shadow:0 6px 20px rgba(124,255,196,0.4);
    }
    button:active{ 
      transform:translateY(0px);
      box-shadow:0 2px 10px rgba(124,255,196,0.3);
    }
    .pill{ 
      background:rgba(26,29,37,0.8);
      backdrop-filter:blur(10px);
      color:var(--fg); 
      padding:10px 16px; 
      border-radius:999px; 
      border:1px solid var(--border);
      font-size:14px;
      transition:all 0.2s ease;
    }
    .pill:hover{
      background:rgba(26,29,37,1);
      border-color:var(--accent);
    }
    .pill b{
      color:var(--accent);
      font-weight:700;
    }
    a{ 
      color:var(--accent); 
      text-decoration:none;
      transition:all 0.2s ease;
    }
    a:hover{
      text-shadow:0 0 10px rgba(124,255,196,0.5);
    }
    footer{ 
      text-align:center; 
      padding:30px 18px; 
      color:var(--dim);
      margin-top:40px;
      border-top:1px solid var(--border);
      background:rgba(18,20,32,0.5);
    }
    footer code{
      background:rgba(26,29,37,0.8);
      padding:4px 8px;
      border-radius:6px;
      font-size:13px;
      color:var(--accent);
    }
    small.pill{
      font-size:13px;
      opacity:0.8;
    }
    @keyframes pulse{
      0%,100%{ opacity:1; }
      50%{ opacity:0.6; }
    }
    .pulse{
      animation:pulse 2s ease-in-out infinite;
    }
  </style>
</head>
<body>
  <header>
    <h1>Rohan Mulch Simulator</h1>
  </header>
  <div class="wrap">
    <div class="main-container">
      <div class="controls-panel">
        <h2 class="controls-title">Controls</h2>
        <div class="controls-group">
          <div class="controls-buttons">
            <button id="start">Start</button>
            <button id="pause">Pause</button>
            <button id="reset">Reset</button>
          </div>
          <div class="controls-stats">
            <span class="pill">Score: <b id="score">0</b></span>
            <span class="pill">Best: <b id="best">0</b></span>
            <span class="pill">Speed: <b id="speed">Normal</b></span>
          </div>
        </div>
        <div style="margin-top:10px;">
          <small class="pill" style="display:block; text-align:center; font-size:12px; opacity:0.8;">
            Use arrow keys or WASD<br>
            Eat the photos, grow long, don't bonk.
          </small>
        </div>
      </div>
      <div class="board">
        <canvas id="game" width="600" height="600"></canvas>
      </div>
      <div class="preview-panel">
        <h2 class="preview-title">Next Mulch to Devour</h2>
        <div class="preview-image-container">
          <img id="previewImage" class="preview-image" src="" alt="Next food" style="display:none;">
          <div id="previewPlaceholder" class="preview-placeholder">Waiting for game to start...</div>
        </div>
      </div>
    </div>
  </div>
<script>
(function(){
  const canvas = document.getElementById('game');
  const ctx = canvas.getContext('2d');
  const TILE = 60;               // grid tile size (px) - bigger for larger images
  const GRID = canvas.width / TILE; // assumes square

  const scoreEl = document.getElementById('score');
  const bestEl  = document.getElementById('best');
  const speedEl = document.getElementById('speed');

  const btnStart = document.getElementById('start');
  const btnPause = document.getElementById('pause');
  const btnReset = document.getElementById('reset');

  let images = [];   // loaded Image objects
  let snacks = [];   // queue of ready-to-draw images

  // Load images from server
  async function loadSnackImages(){
    try{
      const res = await fetch('/photos');
      const data = await res.json();
      const urls = data.images || [];
      // If no uploads yet, use a silly placeholder
      if(urls.length === 0){
        // Simple gradient-generated data URL
        urls.push(placeholderDataURL());
      }
      images = await Promise.all(urls.map(loadImage));
      snacks = images.slice();
    }catch(e){
      console.error(e);
    }
  }

  function loadImage(src){
    return new Promise((resolve,reject)=>{
      const im = new Image();
      im.onload = ()=>resolve(im);
      im.onerror = reject;
      im.src = src;
    });
  }

  function placeholderDataURL(){
    const c = document.createElement('canvas');
    c.width = 128; c.height = 128;
    const x = c.getContext('2d');
    const g = x.createLinearGradient(0,0,128,128);
    g.addColorStop(0,'#ffdd57'); g.addColorStop(1,'#ff7ab6');
    x.fillStyle = g; x.fillRect(0,0,128,128);
    x.fillStyle = '#111';
    x.font = 'bold 16px sans-serif';
    x.fillText('BRO', 44, 68);
    return c.toDataURL();
  }

  // Game state
  let snake, dir, nextDir, food, running=false, tickMs=140, timer=null, score=0, best=Number(localStorage.getItem('bestScore')||0);
  bestEl.textContent = best;

  function reset(){
    snake = [{x: Math.floor(GRID/2), y: Math.floor(GRID/2)}];
    dir = {x:1, y:0};
    nextDir = {x:1, y:0};
    score = 0; scoreEl.textContent = score;
    placeFood();
    draw();
  }

  function start(){ if(!running){ running = true; loop(); } }
  function pause(){ running = false; if(timer) clearTimeout(timer); }
  function loop(){
    if(!running) return;
    step();
    draw();
    timer = setTimeout(loop, tickMs);
  }

  function step(){
    // update direction
    dir = nextDir;
    const head = {x: snake[0].x + dir.x, y: snake[0].y + dir.y};

    // wrap-around edges (arcade style) - snake appears on opposite side
    if(head.x < 0) head.x = GRID-1; 
    if(head.x >= GRID) head.x = 0;
    if(head.y < 0) head.y = GRID-1; 
    if(head.y >= GRID) head.y = 0;

    // check self-collision - game ends ONLY if snake hits itself
    // Check against all body segments (excluding the tail if we're about to remove it)
    // But actually, we should check before adding the head, and exclude the tail
    // that will be removed if no food is eaten
    const willEatFood = (head.x === food.x && head.y === food.y);
    const bodyToCheck = willEatFood ? snake : snake.slice(0, -1); // Exclude tail if not eating
    
    // Check if new head position collides with any body segment
    if(bodyToCheck.some(seg => seg.x === head.x && seg.y === head.y)){
      gameOver();
      return;
    }

    snake.unshift(head);

    // check food
    if(head.x === food.x && head.y === food.y){
      score++; scoreEl.textContent = score;
      placeFood();
      // every few snacks, increase speed a bit
      if(score % 5 === 0 && tickMs > 70){ tickMs -= 10; updateSpeedLabel(); }
    } else {
      snake.pop();
    }
  }

  function draw(){
    // bg grid
    ctx.fillStyle = '#0f1118';
    ctx.fillRect(0,0,canvas.width,canvas.height);

    // grid lines (subtle)
    ctx.strokeStyle = '#161925';
    ctx.lineWidth = 1;
    for(let i=0;i<=GRID;i++){
      ctx.beginPath(); ctx.moveTo(i*TILE,0); ctx.lineTo(i*TILE,canvas.height); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(0,i*TILE); ctx.lineTo(canvas.width,i*TILE); ctx.stroke();
    }

    // snake
    for(let i=0;i<snake.length;i++){
      const s = snake[i];
      ctx.fillStyle = i===0 ? '#7cffc4' : '#49d3a0';
      const pad = i===0 ? 2 : 4;
      ctx.fillRect(s.x*TILE+pad, s.y*TILE+pad, TILE-2*pad, TILE-2*pad);
    }

    // food: draw image - make it much bigger and more visible
    if(food && food.img){
      const x = food.x*TILE; 
      const y = food.y*TILE;
      // Draw image with minimal padding for maximum size
      const padding = 1;
      ctx.save();
      // Rounded rectangle mask for nicer look
      ctx.beginPath();
      const r = 10;
      const w = TILE - padding * 2;
      const h = TILE - padding * 2;
      ctx.moveTo(x + padding + r, y + padding);
      ctx.arcTo(x + padding + w, y + padding, x + padding + w, y + padding + h, r);
      ctx.arcTo(x + padding + w, y + padding + h, x + padding, y + padding + h, r);
      ctx.arcTo(x + padding, y + padding + h, x + padding, y + padding, r);
      ctx.arcTo(x + padding, y + padding, x + padding + w, y + padding, r);
      ctx.closePath();
      ctx.clip();
      // Draw image filling almost the entire tile - much bigger now
      ctx.drawImage(food.img, x + padding, y + padding, w, h);
      ctx.restore();
    }
  }

  function randInt(n){ return Math.floor(Math.random()*n); }

  function placeFood(){
    // choose empty tile
    let x,y,ok=false;
    while(!ok){
      x = randInt(GRID); y = randInt(GRID);
      ok = !snake.some(seg => seg.x===x && seg.y===y);
    }
    // rotate snack image
    if(snacks.length===0 && images.length>0) snacks = images.slice();
    let img = images.length ? snacks.splice(randInt(snacks.length),1)[0] : null;
    food = {x,y,img};
    // Update preview panel with new food
    updatePreview();
  }

  function gameOver(){
    pause();
    if(score > best){ best = score; localStorage.setItem('bestScore', String(best)); }
    bestEl.textContent = best;
    // quick flash effect
    ctx.fillStyle = 'rgba(255,68,68,0.22)';
    ctx.fillRect(0,0,canvas.width,canvas.height);
  }

  // Preview panel elements
  const previewImage = document.getElementById('previewImage');
  const previewPlaceholder = document.getElementById('previewPlaceholder');

  function updatePreview(){
    if(food && food.img){
      previewImage.src = food.img.src;
      previewImage.style.display = 'block';
      previewPlaceholder.style.display = 'none';
    } else {
      previewImage.style.display = 'none';
      previewPlaceholder.style.display = 'flex';
    }
  }

  // Controls - prevent arrow keys from scrolling the page
  window.addEventListener('keydown', (e)=>{
    const k = e.key.toLowerCase();
    // Prevent default for arrow keys and WASD to stop page scrolling
    if(["arrowup","arrowdown","arrowleft","arrowright","w","a","s","d"].includes(k)){
      e.preventDefault();
    }
    if(["arrowup","w"].includes(k) && dir.y!==1){ nextDir={x:0,y:-1}; }
    if(["arrowdown","s"].includes(k) && dir.y!==-1){ nextDir={x:0,y:1}; }
    if(["arrowleft","a"].includes(k) && dir.x!==1){ nextDir={x:-1,y:0}; }
    if(["arrowright","d"].includes(k) && dir.x!==-1){ nextDir={x:1,y:0}; }
  });

  btnStart.onclick = ()=>{ start(); };
  btnPause.onclick = ()=>{ pause(); };
  btnReset.onclick = ()=>{ tickMs=140; updateSpeedLabel(); reset(); };

  function updateSpeedLabel(){
    speedEl.textContent = tickMs>=130? 'Chill' : tickMs>=100? 'Normal' : tickMs>=80? 'Spicy' : 'Turbo';
  }

  // boot
  (async function init(){
    await loadSnackImages();
    updateSpeedLabel();
    reset();
    updatePreview(); // Show initial food in preview
  })();
})();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    # Ensure static/uploads exists
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    port = int(os.environ.get("PORT", 5000))
    # Use 127.0.0.1 for local dev, 0.0.0.0 for production (Render)
    host = "127.0.0.1" if os.environ.get("FLASK_ENV") != "production" else "0.0.0.0"
    print(f"\n{'='*50}")
    print("🐍 rohan stinky - Snake Game Server")
    print(f"{'='*50}")
    print(f"Server starting at: http://{host}:{port}")
    print(f"Open your browser and visit: http://127.0.0.1:{port}")
    print(f"{'='*50}\n")
    app.run(host=host, port=port, debug=True)
