"""
================================================================================
DIAMOND MASER - COMPLETE HISTORICAL 3D ANIMATION (60 seconds)
Covers: NH3 MASER (1953) → Ruby MASER (1956) → LASER (1960) → Diamond MASER (2018)
All concepts: Population inversion, Boltzmann distribution, NV centers, CW operation
================================================================================
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import matplotlib.animation as animation
from IPython.display import Video, HTML
import warnings
warnings.filterwarnings('ignore')

# ============================================================
# DISPLAY SETTINGS
# ============================================================
%matplotlib inline

plt.rcParams.update({
    'font.size': 11,
    'axes.labelsize': 10,
    'axes.titlesize': 12,
    'figure.dpi': 120,
})

print("="*60)
print("DIAMOND MASER - HISTORICAL 3D ANIMATION")
print("1953 NH3 → 1956 Ruby → 1960 LASER → 2018 Diamond NV")
print("="*60)

# ============================================================
# CREATE 3D FIGURE
# ============================================================
fig = plt.figure(figsize=(14, 8))
ax = fig.add_subplot(111, projection='3d')
fig.patch.set_facecolor('black')
ax.set_facecolor('black')

# Initial setup
ax.set_xlim(-3, 3)
ax.set_ylim(-3, 3)
ax.set_zlim(0, 5)
ax.set_xlabel('Space', color='white', fontsize=9)
ax.set_ylabel('Time', color='white', fontsize=9)
ax.set_zlabel('Amplitude', color='white', fontsize=9)
ax.tick_params(colors='white')
ax.grid(True, alpha=0.15)

# Title and text elements
title = ax.text2D(0.5, 0.95, "", transform=fig.transFigure, 
                   color='cyan', fontsize=14, fontweight='bold', ha='center')
subtitle = ax.text2D(0.5, 0.90, "", transform=fig.transFigure,
                      color='yellow', fontsize=10, ha='center')
eq_text = ax.text2D(0.05, 0.08, "", transform=fig.transFigure,
                     color='lime', fontsize=9, ha='left', va='bottom')
fact_text = ax.text2D(0.05, 0.15, "", transform=fig.transFigure,
                       color='white', fontsize=8, ha='left', va='bottom')
progress_bar = ax.text2D(0.5, 0.02, "", transform=fig.transFigure,
                          color='cyan', fontsize=9, ha='center')

# ============================================================
# SCENES DATA (Historical timeline)
# ============================================================
scenes = [
    {"year": 1951, "title": "Charles Townes' Insight", 
     "text": "Need coherent microwave source | Quantum transitions as amplifier",
     "eq": "E = hν (Microwave photons)", "fact": "Classical electronics insufficient",
     "color": "red", "z_wave": 0.5},
    
    {"year": 1953, "title": "First MASER - Ammonia (NH₃)", 
     "text": "23.87 GHz | State selector | Population inversion",
     "eq": "NH₃ tunneling → 2 energy levels | ΔE = h·23.87 GHz",
     "fact": "First coherent microwave amplifier", "color": "orange", "z_wave": 1.0},
    
    {"year": 1956, "title": "Ruby MASER - Bloembergen", 
     "text": "3-level solid-state | Al₂O₃:Cr³⁺ | Need T < 4K",
     "eq": "k_B T (300K) ≈ 25 meV | hν ≈ 0.012 meV → 2000× thermal noise",
     "fact": "Cryogenic cooling required", "color": "gold", "z_wave": 1.5},
    
    {"year": 1960, "title": "LASER Dominates", 
     "text": "Theodore Maiman | Ruby LASER | 694 nm | Room temperature",
     "eq": "E_optical ≈ 2 eV >> k_B T (300K) → No cryogenics",
     "fact": "LASER became practical → MASER in shadow", "color": "lime", "z_wave": 2.0},
    
    {"year": 2012, "title": "First RT MASER (Pentacene)", 
     "text": "Oxborrow, Breeze & Alford | Pulsed only | Photodegradation",
     "eq": "Room temperature maser demonstrated", "fact": "But pulsed mode only",
     "color": "cyan", "z_wave": 2.5},
    
    {"year": 2018, "title": "Diamond NV MASER - Breeze et al.", 
     "text": "First CW room-temperature | NV centers | 2.87 GHz | Chip-scale",
     "eq": "NV: D_gs = 2.87 GHz | T₁ = 6ms | g_eff = g√N",
     "fact": "CW operation | No photodegradation | Scalable",
     "color": "magenta", "z_wave": 3.0},
    
    {"year": 2026, "title": "Your Role at Saarland", 
     "text": "Chip integration | FEM simulations | Bloch equations | g√N optimization",
     "eq": "g_eff = g√N | ΔN_th = κV_eff/(σc) | Q > 10⁴",
     "fact": "Bringing quantum masers to chip scale", "color": "white", "z_wave": 3.5},
]

# ============================================================
# ANIMATION FUNCTION
# ============================================================
FPS = 10
DURATION = 60
TOTAL_FRAMES = FPS * DURATION
frames_per_scene = TOTAL_FRAMES // len(scenes)

# Create data for 3D wave
x = np.linspace(-3, 3, 80)
y = np.linspace(-3, 3, 80)
X, Y = np.meshgrid(x, y)

def update(frame):
    ax.clear()
    
    # Setup 3D view
    ax.set_xlim(-3, 3)
    ax.set_ylim(-3, 3)
    ax.set_zlim(0, 5)
    ax.set_xlabel('Space', color='white', fontsize=9)
    ax.set_ylabel('Time', color='white', fontsize=9)
    ax.set_zlabel('Amplitude', color='white', fontsize=9)
    ax.tick_params(colors='white')
    ax.grid(True, alpha=0.15)
    ax.set_facecolor('black')
    fig.patch.set_facecolor('black')
    
    # Current scene
    scene_idx = min(frame // frames_per_scene, len(scenes) - 1)
    progress_in_scene = (frame % frames_per_scene) / frames_per_scene
    scene = scenes[scene_idx]
    
    # Update texts
    title.set_text(f"{scene['year']}: {scene['title']}")
    title.set_color(scene['color'])
    subtitle.set_text(scene['text'])
    subtitle.set_color(scene['color'])
    eq_text.set_text(f"📐 {scene['eq']}")
    fact_text.set_text(f"💡 {scene['fact']}")
    
    # Progress bar
    total_progress = frame / TOTAL_FRAMES
    bar_len = int(total_progress * 40)
    bar = "█" * bar_len + "░" * (40 - bar_len)
    progress_bar.set_text(f"[{bar}] {int(total_progress*100)}% | {DURATION - int(total_progress*DURATION)}s left")
    
    # ========== 3D ANIMATED WAVE ==========
    # Wave evolves over time
    t_val = frame * 0.15
    r = np.sqrt(X**2 + Y**2)
    
    # Different wave patterns per era
    if scene_idx <= 1:  # NH3 era - simple wave
        Z = np.sin(r * 2 - t_val) * np.exp(-r**2/4) * scene['z_wave']
    elif scene_idx <= 3:  # Ruby/LASER era - sharper peaks
        Z = np.sinc(r * 1.5 - t_val) * scene['z_wave'] * np.exp(-r**2/6)
    else:  # Diamond era - complex coherent wave
        Z = (np.sin(r * 2.5 - t_val) + 0.5 * np.sin(r * 5 - 2*t_val)) * np.exp(-r**2/5) * scene['z_wave']
    
    # Add NV center spikes for diamond era
    if scene_idx >= 5:
        # Add red spikes representing NV centers
        for angle in np.linspace(0, 2*np.pi, 8):
            x_spike = 2.2 * np.cos(angle + frame*0.05)
            y_spike = 2.2 * np.sin(angle + frame*0.05)
            ax.scatter([x_spike], [y_spike], [4.2], c='red', s=50, alpha=0.8)
    
    # Plot surface
    surf = ax.plot_surface(X, Y, Z, cmap='plasma', alpha=0.85, edgecolor='none')
    
    # Rotating view
    ax.view_init(elev=25, azim=frame * 0.6)
    
    # Title
    ax.set_title(f"Diamond Maser Evolution: {scene['year']}", color=scene['color'], fontsize=11)
    
    return surf,

# ============================================================
# CREATE AND SAVE ANIMATION
# ============================================================
print("\n🎬 Generating 60-second historical 3D animation...")
print(f"Total frames: {TOTAL_FRAMES} | FPS: {FPS} | Duration: {DURATION}s")

# Create animation
anim = FuncAnimation(fig, update, frames=TOTAL_FRAMES, interval=100, blit=False)

# Save video
output_file = 'diamond_maser_history_60s.mp4'
print(f"\n💾 Saving as {output_file}...")

try:
    anim.save(output_file, writer='ffmpeg', fps=FPS, dpi=120)
    print("✅ Video saved with ffmpeg")
except:
    try:
        anim.save(output_file, writer='pillow', fps=FPS, dpi=120)
        print("✅ Video saved with pillow")
    except:
        from matplotlib.animation import FFMpegWriter
        writer = FFMpegWriter(fps=FPS, bitrate=1800)
        anim.save(output_file, writer=writer)
        print("✅ Video saved with FFMpegWriter")

# ============================================================
# DISPLAY VIDEO
# ============================================================
print("\n" + "="*60)
print("✅ HISTORICAL 3D ANIMATION COMPLETE!")
print("="*60)

from IPython.display import Video as IPythonVideo
display(IPythonVideo(output_file, embed=True, width=900, height=600))

# ============================================================
# SUMMARY
# ============================================================
print("\n" + "="*60)
print("📋 WHAT THIS VIDEO COVERS")
print("="*60)
print("""
1951 - Charles Townes' Insight: Use quantum transitions as amplifier
1953 - First MASER (NH₃): 23.87 GHz, population inversion, state selector
1956 - Ruby MASER: 3-level solid-state, but needs T < 4K (liquid helium)
       → Thermal noise problem: k_B T >> hν at 300K (2000× larger)
1960 - LASER dominates: Visible light, room temperature, practical applications
2012 - First RT MASER (Pentacene): But pulsed only, photodegradation
2018 - Diamond NV MASER: First CW room-temperature, 2.87 GHz, chip-scale
       → Advantages: Optical pumping, rigid lattice, high thermal conductivity
2026 - Your role: Chip integration, FEM, Bloch equations, g√N optimization
""")
print("="*60)
print("🎯 READY FOR YOUR PhD INTERVIEW PRESENTATION!")
print("="*60)