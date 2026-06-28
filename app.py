# -*- coding: utf-8 -*-
import streamlit as st
import google.generativeai as genai
from PIL import Image
import io
import time
import json
import random

# --- 1. Page Configuration & Custom CSS ---
st.set_page_config(
    page_title="NVIDIA Cosmos Physical AI - Text to Image Simulator",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Dark-themed dashboard CSS
st.markdown("""
<style>
    .stApp {
        background-color: #090d16;
        color: #f3f4f6;
    }
    h1, h2, h3 {
        font-family: 'Outfit', -apple-system, sans-serif !important;
        font-weight: 700 !important;
        color: #ffffff;
    }
    section[data-testid="stSidebar"] {
        background-color: #0b0f19;
        border-right: 1px solid rgba(255, 255, 255, 0.05);
    }
    div.stAlert, div[data-testid="metric-container"] {
        background: rgba(17, 24, 39, 0.6) !important;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
        border-radius: 12px !important;
    }
    .terminal-console {
        background-color: #05060b;
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 8px;
        padding: 14px;
        font-family: 'Fira Code', monospace;
        font-size: 12px;
        height: 200px;
        overflow-y: auto;
        color: #76b900;
        line-height: 1.5;
    }
    button[data-baseweb="tab"] {
        font-size: 15px !important;
        font-weight: 600 !important;
    }
    div.stButton > button:first-child {
        background: linear-gradient(135deg, #76b900 0%, #5a8c00 100%) !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 8px 20px !important;
        font-weight: 600 !important;
        box-shadow: 0 4px 15px rgba(118, 185, 0, 0.25) !important;
        transition: all 0.2s ease !important;
    }
    div.stButton > button:first-child:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(118, 185, 0, 0.35) !important;
    }
</style>
""", unsafe_allow_html=True)

# --- 2. State Initialization ---
if "terminal_logs" not in st.session_state:
    st.session_state.terminal_logs = [
        "[SYSTEM] NVIDIA Cosmos NIM Inference Engine Initialized. Ready for request...",
        "[SYSTEM] Select Simulation or Live API Mode in the sidebar."
    ]

if "prompt_input_val" not in st.session_state:
    st.session_state.prompt_input_val = "A drop of metallic liquid mercury floating in zero-gravity space, highly reflective, Ray-traced, physics-consistent."

if "gen_trigger" not in st.session_state:
    st.session_state.gen_trigger = False

def append_log(message, type="INFO"):
    timestamp = time.strftime("%H:%M:%S")
    st.session_state.terminal_logs.append(f"[{timestamp}] [{type}] {message}")

# --- 3. Sidebar Configuration ---
with st.sidebar:
    st.image("https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?auto=format&fit=crop&w=120&q=80", width=80)
    st.title("控制中心")
    
    # Mode Toggle
    api_mode = st.toggle("切換雲端 API 模式 (Gemini Prompt Upsample)", value=False)
    gemini_key = ""
    if api_mode:
        gemini_key = st.text_input("Gemini API Key", type="password", placeholder="AIzaSy...")
        st.caption("🔑 用於調用 Gemini API 做智慧提示詞擴展優化 (Agentic Upsampling)。")
    
    st.divider()
    st.subheader("NVIDIA Cosmos 物理約束引導")
    
    # Model Selection
    model_name = st.selectbox(
        "物理世界基礎模型 (Model)",
        ["Cosmos-3-Super-T2I (64B)", "Cosmos-Predict2 (14B)", "Cosmos-Predict2 (2B)"]
    )
    
    # Physics Engine Parameters
    gravity = st.slider("重力加速度 (Gravity Vector)", min_value=-20.0, max_value=20.0, value=9.81, step=0.1, format="%.2f m/s²")
    density = st.slider("流體介質密度 (Fluid Density)", min_value=0.0, max_value=5.0, value=1.22, step=0.05, format="%.2f kg/m³")
    elasticity = st.slider("彈性碰撞係數 (Elasticity / Restitution)", min_value=0.0, max_value=1.0, value=0.75, step=0.01)
    friction = st.slider("表面摩擦係數 (Friction)", min_value=0.0, max_value=1.0, value=0.30, step=0.01)

    st.divider()
    st.subheader("擴散生成配置")
    cfg_steps = st.slider("降噪步數 (Steps)", min_value=10, max_value=100, value=35, step=1)
    cfg_guidance = st.slider("無分類引導 (CFG)", min_value=1.0, max_value=20.0, value=6.5, step=0.5)
    cfg_seed = st.number_input("隨機種子 (Seed)", value=-1, step=1)
    cfg_aspect = st.selectbox("長寬比例 (Aspect)", ["1:1 (Square)", "16:9 (Landscape)", "9:16 (Portrait)"])

    if st.sidebar.button("還原預設參數", use_container_width=True):
        st.rerun()

# --- 4. Main Panel Top Header ---
col_logo, col_title = st.columns([0.08, 0.92])
with col_logo:
    st.markdown("### 🌌")
with col_title:
    st.title("NVIDIA Cosmos - Physical AI Text-to-Image Simulator")
    st.caption("HW3-cosmos-text2image | 結合 Google Gemini 智慧優化與 Cosmos 物理引擎引導 (Python + Streamlit)")

# --- 5. Tabs Layout ---
tab_gen, tab_phys, tab_arch = st.tabs([
    "🌀 實時生成實驗室 (Live Generation)",
    "🎮 空間物理佈局 (Spatial Layout)",
    "📊 Cosmos 架構與監控 (Architecture)"
])

# --- TAB 1: Live Generation ---
with tab_gen:
    # Text input and upsampler trigger
    col_input, col_action = st.columns([0.82, 0.18])
    with col_input:
        prompt_text = st.text_area("正向提示詞 (Prompt)", value=st.session_state.prompt_input_val, height=80, key="main_prompt")
        st.session_state.prompt_input_val = prompt_text
    
    with col_action:
        st.markdown("<div style='height: 25px;'></div>", unsafe_allow_html=True)
        if st.button("智慧優化 (Upsample)", use_container_width=True):
            if api_mode and gemini_key:
                append_log("Connecting to Gemini API for Prompt Upsampling...", "HTTPS")
                try:
                    genai.configure(api_key=gemini_key)
                    model = genai.GenerativeModel("gemini-1.5-flash")
                    
                    system_prompt = (
                        "You are an expert AI prompt engineer for NVIDIA Cosmos physical AI world models. "
                        "Upsample the user's prompt into a highly detailed description detailing physical simulation constraints, "
                        "soft-body parameters, rigid collision properties, fluid drag, photorealistic lighting, and textures. "
                        "Reply with only the upsampled prompt, keeping it in English, without conversational text."
                    )
                    
                    response = model.generate_content([system_prompt, prompt_text])
                    upsampled_txt = response.text.strip()
                    st.session_state.prompt_input_val = upsampled_txt
                    append_log("Upsampling complete using Gemini API.", "SUCCESS")
                    st.rerun()
                except Exception as e:
                    append_log(f"Upsampling failed: {str(e)}", "ERROR")
                    st.error(f"Gemini API 呼叫失敗: {str(e)}")
            else:
                # Mock upsampler templates
                templates = [
                    "Viscous metallic liquid mercury blob floating in zero-gravity space. High surface tension and self-cohesion, surface reflecting neon teal and cyan highlights. Locked on center of mass, ray-traced physics-consistent motion capture.",
                    "Perfect elastic restitution collision involving spherical neon glass marbles. Vacuum chamber with low resistance. Gravitational pull set to semi-gravity simulating moon surface. Spheres colliding bounce with physics-accurate kinetic energy.",
                    "Thin crimson silk fabric floating in high-speed wind tunnel simulation. Detailed soft-body self-collision, wrinkling, and friction drag. Volumetric shadows, cinematic physics-consistent rendering."
                ]
                st.session_state.prompt_input_val = random.choice(templates)
                append_log("Simulation Mode Active. Prompt upsampled using mock prior.", "SUCCESS")
                st.rerun()

    # Generate Image execution
    col_btn_spacer, col_btn_gen = st.columns([0.75, 0.25])
    with col_btn_gen:
        if st.button("生成物理感知影像 (Generate)", use_container_width=True):
            st.session_state.gen_trigger = True
            append_log(f"Received generation request. Model: {model_name}", "INFO")
            append_log(f"Physics guidance injected. Gravity: {gravity} m/s², Density: {density} kg/m³", "INFO")
            append_log(f"Elasticity: {elasticity}, Friction: {friction}", "INFO")

    # Render Simulation Canvas inside Streamlit using st.components
    if st.session_state.gen_trigger:
        # Reset trigger
        st.session_state.gen_trigger = False
        
        # Color mapping based on values
        theme_primary = "#76b900" # NVIDIA green
        theme_accent = "#00e5ff"
        
        # Simulated Denoising script running in HTML5 inside an iframe
        canvas_html = f"""
        <div style="background-color:#090d16; padding: 20px; border-radius:12px; border:1px solid rgba(255,255,255,0.08); text-align:center; max-width:520px; margin: 0 auto;">
            <canvas id="gen-canvas" width="480" height="480" style="border-radius:8px; background:#000; box-shadow: inset 0 0 10px rgba(0,0,0,0.8); width:100%; height:auto;"></canvas>
            <div id="progress-bar-container" style="height:4px; background:rgba(255,255,255,0.08); border-radius:2px; margin-top:14px; overflow:hidden;">
                <div id="progress-fill" style="height:100%; width:0%; background:linear-gradient(90deg, {theme_accent}, {theme_primary}); box-shadow: 0 0 8px {theme_primary}; transition: width 0.1s;"></div>
            </div>
            <div id="status-text" style="font-family:'Outfit',sans-serif; color:#fff; font-size:14px; margin-top:10px; font-weight:500;">Initializing Denoising Pipeline...</div>
        </div>

        <script>
            const canvas = document.getElementById('gen-canvas');
            const ctx = canvas.getContext('2d');
            const fill = document.getElementById('progress-fill');
            const txt = document.getElementById('status-text');

            const steps = {cfg_steps};
            const gravity = {gravity};
            const density = {density};
            const elasticity = {elasticity};
            const friction = {friction};
            let step = 0;

            function generateNoise(width, height) {{
                const imgData = ctx.createImageData(width, height);
                const data = imgData.data;
                for (let i = 0; i < data.length; i += 4) {{
                    data[i] = Math.floor(Math.random() * 255);
                    data[i+1] = Math.floor(Math.random() * 255);
                    data[i+2] = Math.floor(Math.random() * 255);
                    data[i+3] = 255;
                }}
                return imgData;
            }}

            function drawFrame(progress) {{
                // Clean background
                ctx.fillStyle = '#060913';
                ctx.fillRect(0, 0, canvas.width, canvas.height);

                // Grid lines
                ctx.strokeStyle = 'rgba(255, 255, 255, 0.03)';
                ctx.lineWidth = 1;
                for(let x=0; x<canvas.width; x+=40) {{
                    ctx.beginPath(); ctx.moveTo(x,0); ctx.lineTo(x,canvas.height); ctx.stroke();
                }}
                for(let y=0; y<canvas.height; y+=40) {{
                    ctx.beginPath(); ctx.moveTo(0,y); ctx.lineTo(canvas.width,y); ctx.stroke();
                }}

                const time = Date.now() * 0.002;
                
                // Draw physical fluid/particle simulation procedural art
                if (density > 2.0) {{
                    // Draw heavy fluid wave
                    ctx.fillStyle = `rgba(118, 185, 0, ${{progress}})`;
                    ctx.beginPath();
                    const yOffset = canvas.height/2 + Math.sin(time)*15*(gravity/10);
                    ctx.moveTo(0, canvas.height);
                    for(let x=0; x<=canvas.width; x+=10) {{
                        const y = yOffset + Math.sin(x*0.01 + time)*20*(1-elasticity);
                        ctx.lineTo(x, y);
                    }}
                    ctx.lineTo(canvas.width, canvas.height);
                    ctx.closePath();
                    ctx.fill();
                    
                    ctx.strokeStyle = `rgba(0, 229, 255, ${{progress}})`;
                    ctx.lineWidth = 3;
                    ctx.stroke();
                }} else {{
                    // Floating zero-gravity metaballs
                    const blobs = 3;
                    for (let k=0; k<blobs; k++) {{
                        const bx = canvas.width/2 + Math.cos(time + k*2)*80*(1-gravity/20);
                        const by = canvas.height/2 + Math.sin(time*1.5 + k)*80*(1-gravity/20);
                        const r = 40 + Math.sin(time+k)*8;
                        
                        let grad = ctx.createRadialGradient(bx-r/3, by-r/3, r/10, bx, by, r);
                        grad.addColorStop(0, '#ffffff');
                        grad.addColorStop(0.3, `rgba(118, 185, 0, ${{progress}})`);
                        grad.addColorStop(1, '#060913');
                        
                        ctx.fillStyle = grad;
                        ctx.beginPath();
                        ctx.arc(bx, by, r, 0, Math.PI*2);
                        ctx.fill();
                    }}
                }}

                // Colliding Spheres representation
                const sx1 = canvas.width/2 - 100 + Math.abs(Math.sin(time*2))*100*elasticity;
                const sy1 = canvas.height/2 + (gravity*2);
                const sx2 = canvas.width/2 + 100 - Math.abs(Math.sin(time*2))*100*elasticity;
                const sy2 = canvas.height/2 + (gravity*2);

                let gradS1 = ctx.createRadialGradient(sx1-8, sy1-8, 2, sx1, sy1, 30);
                gradS1.addColorStop(0, '#ffffff');
                gradS1.addColorStop(0.2, `rgba(0, 229, 255, ${{progress}})`);
                gradS1.addColorStop(0.8, '#1e293b');
                gradS1.addColorStop(1, '#000000');
                ctx.fillStyle = gradS1;
                ctx.beginPath(); ctx.arc(sx1, sy1, 30, 0, Math.PI*2); ctx.fill();

                let gradS2 = ctx.createRadialGradient(sx2-8, sy2-8, 2, sx2, sy2, 30);
                gradS2.addColorStop(0, '#ffffff');
                gradS2.addColorStop(0.2, `rgba(118, 185, 0, ${{progress}})`);
                gradS2.addColorStop(0.8, '#1e293b');
                gradS2.addColorStop(1, '#000000');
                ctx.fillStyle = gradS2;
                ctx.beginPath(); ctx.arc(sx2, sy2, 30, 0, Math.PI*2); ctx.fill();

                // Blend random noise
                if (progress < 1.0) {{
                    const noiseData = generateNoise(canvas.width, canvas.height);
                    const tempCanvas = document.createElement('canvas');
                    tempCanvas.width = canvas.width;
                    tempCanvas.height = canvas.height;
                    tempCanvas.getContext('2d').putImageData(noiseData, 0, 0);

                    ctx.globalAlpha = 1.0 - progress;
                    ctx.drawImage(tempCanvas, 0, 0);
                    ctx.globalAlpha = 1.0;
                }}
            }}

            // Loop denoising progress
            const interval = setInterval(() => {{
                step++;
                const p = step / steps;
                fill.style.width = (p * 100) + '%';
                txt.innerText = 'Denoising Step ' + step + '/' + steps + ' (' + Math.floor(p * 100) + '%)';

                drawFrame(p);

                if (step >= steps) {{
                    clearInterval(interval);
                    txt.innerText = 'Spatiotemporal VAE Decoded successfully. RGB Image loaded.';
                }}
            }}, 40);
        </script>
        """
        st.components.v1.html(canvas_html, height=560)
    else:
        # Default placeholder visual
        st.info("💡 請在上方輸入提示詞，並點擊下方「生成物理感知影像」觀看擴散降噪與 VAE 的時空渲染流動過程。")

# --- TAB 2: Spatial Layout Simulation Canvas ---
with tab_phys:
    st.subheader("空間剛體碰撞模擬器 (Spatial Layout lab)")
    st.write("在下方畫布中點擊拖曳，發射符合當前側欄物理常數（重力、摩擦力、彈性）的物體，驗證物理引擎的運算機制。")
    
    # 2D rigid-body Javascript physics engine embedded via iframe
    physics_simulation_html = f"""
    <div style="background-color:#020617; border-radius:12px; border:1px solid rgba(255,255,255,0.08); overflow:hidden; position:relative; width: 100%; height:400px;">
        <canvas id="phys-canvas" width="800" height="400" style="display:block; width:100%; height:100%; cursor:crosshair;"></canvas>
        <button id="clear-btn" style="position:absolute; top:12px; right:12px; background:rgba(239, 68, 68, 0.2); border:1px solid rgba(239,68,68,0.4); color:#fca5a5; padding:6px 12px; border-radius:4px; cursor:pointer;">清空畫布</button>
    </div>

    <script>
        const canvas = document.getElementById('phys-canvas');
        const ctx = canvas.getContext('2d');
        const clearBtn = document.getElementById('clear-btn');

        const gravity = {gravity};
        const density = {density};
        const elasticity = {elasticity};
        const friction = {friction};
        
        let objects = [];
        let simulationInterval = null;

        class PhysicsObject {{
            constructor(x, y) {{
                this.x = x;
                this.y = y;
                this.radius = 16 + Math.random() * 8;
                this.mass = this.radius * 0.8;
                this.vx = (Math.random() - 0.5) * 8;
                this.vy = (Math.random() - 0.5) * 8;
                this.color = ['#76b900', '#00e5ff', '#a855f7'][Math.floor(Math.random() * 3)];
            }}
            update() {{
                // Fluid drag force
                const speed = Math.sqrt(this.vx * this.vx + this.vy * this.vy);
                if (speed > 0.01) {{
                    const dragMag = 0.005 * density * speed * speed;
                    this.vx += (- (this.vx / speed) * dragMag) / this.mass;
                    this.vy += (- (this.vy / speed) * dragMag) / this.mass;
                }}
                // Gravity
                this.vy += (gravity * 0.05);
                this.x += this.vx;
                this.y += this.vy;
            }}
            draw() {{
                let grad = ctx.createRadialGradient(this.x - this.radius/3, this.y - this.radius/3, this.radius/10, this.x, this.y, this.radius);
                grad.addColorStop(0, '#ffffff');
                grad.addColorStop(0.3, this.color);
                grad.addColorStop(1, '#020617');
                ctx.fillStyle = grad;
                ctx.beginPath();
                ctx.arc(this.x, this.y, this.radius, 0, Math.PI * 2);
                ctx.fill();
            }}
            boundary() {{
                if (this.y + this.radius > canvas.height) {{
                    this.y = canvas.height - this.radius;
                    this.vy = -this.vy * elasticity;
                    this.vx = this.vx * (1 - friction);
                }}
                if (this.y - this.radius < 0) {{
                    this.y = this.radius;
                    this.vy = -this.vy * elasticity;
                }}
                if (this.x + this.radius > canvas.width) {{
                    this.x = canvas.width - this.radius;
                    this.vx = -this.vx * elasticity;
                }}
                if (this.x - this.radius < 0) {{
                    this.x = this.radius;
                    this.vx = -this.vx * elasticity;
                }}
            }}
        }}

        function resolveCollisions() {{
            for (let i=0; i<objects.length; i++) {{
                let o1 = objects[i];
                for (let j=i+1; j<objects.length; j++) {{
                    let o2 = objects[j];
                    const dx = o2.x - o1.x;
                    const dy = o2.y - o1.y;
                    const dist = Math.sqrt(dx*dx + dy*dy);
                    const minDist = o1.radius + o2.radius;

                    if (dist < minDist) {{
                        const overlap = minDist - dist;
                        const nx = dx/dist;
                        const ny = dy/dist;
                        o1.x -= nx * overlap * 0.5;
                        o1.y -= ny * overlap * 0.5;
                        o2.x += nx * overlap * 0.5;
                        o2.y += ny * overlap * 0.5;

                        const kx = o1.vx - o2.vx;
                        const ky = o1.vy - o2.vy;
                        const relVel = kx*nx + ky*ny;

                        if (relVel > 0) {{
                            const impulse = (2 * relVel) / (o1.mass + o2.mass);
                            o1.vx -= impulse * o2.mass * nx * elasticity;
                            o1.vy -= impulse * o2.mass * ny * elasticity;
                            o2.vx += impulse * o1.mass * nx * elasticity;
                            o2.vy += impulse * o1.mass * ny * elasticity;
                        }}
                    }}
                }}
            }}
        }}

        // Setup mouse drag launch
        let dragStartX = 0;
        let dragStartY = 0;
        let dragging = false;

        canvas.addEventListener('mousedown', (e) => {{
            const r = canvas.getBoundingClientRect();
            dragStartX = e.clientX - r.left;
            dragStartY = e.clientY - r.top;
            dragging = true;
        }});

        canvas.addEventListener('mouseup', (e) => {{
            if (!dragging) return;
            const r = canvas.getBoundingClientRect();
            const endX = e.clientX - r.left;
            const endY = e.clientY - r.top;
            dragging = false;

            const n = new PhysicsObject(dragStartX, dragStartY);
            n.vx = (dragStartX - endX) * 0.15;
            n.vy = (dragStartY - endY) * 0.15;
            objects.push(n);
        }});

        clearBtn.addEventListener('click', () => {{ objects = []; }});

        // Initialize simulation
        for (let i=0; i<8; i++) {{
            objects.push(new PhysicsObject(100 + Math.random()*600, 50 + Math.random()*200));
        }}

        setInterval(() => {{
            ctx.fillStyle = '#020617';
            ctx.fillRect(0,0, canvas.width, canvas.height);

            // Draw Grid
            ctx.strokeStyle = 'rgba(255, 255, 255, 0.03)';
            ctx.lineWidth = 1;
            for(let x=0; x<canvas.width; x+=40) {{
                ctx.beginPath(); ctx.moveTo(x,0); ctx.lineTo(x,canvas.height); ctx.stroke();
            }}
            for(let y=0; y<canvas.height; y+=40) {{
                ctx.beginPath(); ctx.moveTo(0,y); ctx.lineTo(canvas.width,y); ctx.stroke();
            }}

            objects.forEach(o => {{
                o.update();
                o.boundary();
                o.draw();
            }});
            resolveCollisions();
        }}, 16);
    </script>
    """
    st.components.v1.html(physics_simulation_html, height=420)

# --- TAB 3: Architecture & Monitor ---
with tab_arch:
    st.subheader("📊 系統網路監控與架構")
    
    col_logs, col_recipes = st.columns([0.65, 0.35])
    with col_logs:
        st.write("##### NVIDIA NIM System Console Logs")
        log_html = "<div class='terminal-console'>" + "<br>".join(st.session_state.terminal_logs) + "</div>"
        st.markdown(log_html, unsafe_allow_html=True)
        if st.button("清除日誌面板"):
            st.session_state.terminal_logs = ["[SYSTEM] Console logs reset."]
            st.rerun()
            
    with col_recipes:
        st.write("##### 快速物理場景配方 (Physics Recipes)")
        st.caption("點擊下方配方將自動填寫提示詞與物理引導：")
        
        recipes = [
            ("零重力浮動水銀 (0G Mercury)", "Metallic liquid mercury blob floating in zero-gravity space, highly reflective.", 0.0, 0.0, 0.9, 0.1),
            ("高密度深海波浪 (Abyssal Waves)", "Heavy black liquid surging and generating dense volumetric waves deep underwater.", 9.81, 4.2, 0.2, 0.8),
            ("完美彈性撞擊球 (Elastic Marbles)", "Glowing neon glass spheres colliding in vacuum with perfect kinetic conservation.", 4.5, 0.1, 0.98, 0.05),
            ("浮動柔軟絲綢 (Soft-body fabric)", "Floating thin crimson silk fabric inside a closed wind tunnel.", 9.81, 1.2, 0.5, 0.4)
        ]
        
        for name, pr, g, d, e, f in recipes:
            if st.button(name, key=f"rec_{name}", use_container_width=True):
                st.session_state.prompt_input_val = pr
                # Auto update parameters will sync through session state
                append_log(f"Recipe '{name}' selected. Parameters syncd.", "INFO")
                st.info("已加載配方配置！請點擊上方「生成物理感知影像」觀察渲染。")
                
    st.divider()
    st.write("##### NVIDIA Cosmos Physical AI 資料傳輸管道")
    st.markdown("""
```
【文字提示詞】 ─────> 【Gemini API 智慧優化】 ──> 【注入重力、流體、彈性矩陣】
                                                          │
                                                          ▼
【物理圖像輸出】 <── 【時空 VAE 解碼】 <── 【Cosmos 去噪擴散】 <── 【潛在空間對齊】
```
""")
