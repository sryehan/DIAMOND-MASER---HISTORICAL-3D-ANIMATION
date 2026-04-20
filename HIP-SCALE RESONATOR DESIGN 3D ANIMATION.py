"""
================================================================================
DIAMOND MASER - CHIP-SCALE RESONATOR DESIGN 3D ANIMATION (60 seconds)
FIXED: No fill_between errors, clean 3D plotting
Covers: λ/2 resonator, Sapphire vs FR4, β coupling, CST workflow
================================================================================
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from IPython.display import Video
import warnings
warnings.filterwarnings('ignore')

%matplotlib inline

plt.rcParams.update({
    'font.size': 11,
    'axes.labelsize': 10,
    'axes.titlesize': 12,
    'figure.dpi': 120,
})

print("="*60)
print("DIAMOND MASER - CHIP-SCALE RESONATOR DESIGN 3D ANIMATION")
print("λ/2 Resonator | Sapphire vs FR4 | β Coupling | CST Workflow")
print("="*60)

# ============================================================
# CREATE 3D FIGURE
# ============================================================
fig = plt.figure(figsize=(14, 8))
ax = fig.add_subplot(111, projection='3d')
fig.patch.set_facecolor('black')
ax.set_facecolor('black')

# Text elements
title = ax.text2D(0.5, 0.95, "", transform=fig.transFigure, 
                   color='cyan', fontsize=14, fontweight='bold', ha='center')
subtitle = ax.text2D(0.5, 0.90, "", transform=fig.transFigure,
                      color='yellow', fontsize=10, ha='center')
eq_text = ax.text2D(0.05, 0.08, "", transform=fig.transFigure,
                     color='lime', fontsize=8, ha='left', va='bottom')
fact_text = ax.text2D(0.05, 0.14, "", transform=fig.transFigure,
                       color='white', fontsize=8, ha='left', va='bottom')
progress_bar = ax.text2D(0.5, 0.02, "", transform=fig.transFigure,
                          color='cyan', fontsize=9, ha='center')

# ============================================================
# SCENES DATA - CHIP DESIGN
# ============================================================
scenes = [
    {"title": "Why Chip-Scale Resonator?",
     "text": "2018: Macroscopic copper cavity → lab bench sized | Your goal: mm-scale chip",
     "eq": "Replace cm-scale 3D cavity with mm-scale 2D planar resonator",
     "fact": "Integration | Mass production | Miniaturization",
     "color": "cyan"},
    
    {"title": "λ/2 Resonator Condition",
     "text": "L = n·λ/2 | λ = c/(√ε_eff·ν) | For sapphire: L ≈ 16.5 mm → folded (hairpin)",
     "eq": "L = (c)/(2√ε_eff·ν) ≈ 16.5 mm at 2.87 GHz",
     "fact": "Then folded to reduce footprint",
     "color": "lime"},
    
    {"title": "Magnetic Field Antinode - THE SWEET SPOT",
     "text": "E-field antinodes at ends | H-field antinode at center | Diamond at center!",
     "eq": "NV couples to B₁ (magnetic dipole) | g ∝ B_vac¹",
     "fact": "Place diamond at magnetic field maximum",
     "color": "orange"},
    
    {"title": "Sapphire vs FR4 - MATERIAL WAR",
     "text": "FR4: εᵣ=4.4, tanδ=0.02, Q~100 | Sapphire: εᵣ=10, tanδ=4e-5, Q~10,000+",
     "eq": "FR4: κ huge → C << 1 | Sapphire: κ tiny → C > 1 possible",
     "fact": "FR4 = 500× worse loss tangent!",
     "color": "red"},
    
    {"title": "Coupling Factor β = κ_ext/κ_int",
     "text": "κ_ext = energy to feedline (useful) | κ_int = internal loss (waste)",
     "eq": "Critical coupling: β = 1 | Optimal at high pump: β ≈ 3.3",
     "fact": "Tune coupling gap in CST to achieve optimal β",
     "color": "magenta"},
    
    {"title": "CST Studio Workflow - Step by Step",
     "text": "1. Substrate | 2. Geometry | 3. Ports | 4. Eigenmode | 5. Q-factor",
     "eq": "6. H-field | 7. Mode volume | 8. Cooperativity | 9. Iterate",
     "fact": "Simulate 1000x → Fabricate once!",
     "color": "yellow"},
    
    {"title": "Mode Volume Minimization",
     "text": "V_m = ∫|B|²dV / max|B|² | g ∝ 1/√V_m",
     "eq": "Tight B₁ confinement → Higher g → Higher C",
     "fact": "Critical for reaching maser threshold",
     "color": "cyan"},
    
    {"title": "Your Design Strategy",
     "text": "Maximize Q/V_m | Sapphire substrate | Hairpin geometry | Diamond at H-max",
     "eq": "C = Ng²/κγ_⊥ > 1 | Verify with VNA before laser test",
     "fact": "Simulate → Fabricate → Measure → Iterate",
     "color": "white"},
]

# ============================================================
# ANIMATION FUNCTION
# ============================================================
FPS = 10
DURATION = 60
TOTAL_FRAMES = FPS * DURATION
frames_per_scene = TOTAL_FRAMES // len(scenes)

def update(frame):
    ax.clear()
    
    # Setup 3D view
    ax.set_xlim(-4, 4)
    ax.set_ylim(-4, 4)
    ax.set_zlim(0, 5)
    ax.set_xlabel('', color='white', fontsize=9)
    ax.set_ylabel('', color='white', fontsize=9)
    ax.set_zlabel('', color='white', fontsize=9)
    ax.tick_params(colors='white')
    ax.grid(True, alpha=0.1)
    ax.set_facecolor('black')
    ax.axis('off')
    
    # Current scene
    scene_idx = min(frame // frames_per_scene, len(scenes) - 1)
    scene = scenes[scene_idx]
    t = frame * 0.1
    progress = frame / TOTAL_FRAMES
    
    # Update texts
    title.set_text(scene['title'])
    title.set_color(scene['color'])
    subtitle.set_text(scene['text'])
    subtitle.set_color(scene['color'])
    eq_text.set_text(f"📐 {scene['eq']}")
    fact_text.set_text(f"💡 {scene['fact']}")
    
    # Progress bar
    bar_len = int(progress * 40)
    bar = "█" * bar_len + "░" * (40 - bar_len)
    progress_bar.set_text(f"[{bar}] {int(progress*100)}% | {DURATION - int(progress*DURATION)}s left")
    
    # ========== CREATIVE VISUALIZATION ==========
    
    # Draw chip substrate (rectangle base)
    xx = [-3.5, 3.5, 3.5, -3.5, -3.5]
    yy = [-2.5, -2.5, 2.5, 2.5, -2.5]
    zz = [0, 0, 0, 0, 0]
    ax.plot(xx, yy, zz, 'gray', linewidth=1, alpha=0.5)
    
    # Draw hairpin resonator (for resonator scenes)
    if scene_idx in [0, 1, 2, 4, 5, 6, 7]:
        # Hairpin shape
        hp_x = [-2.5, -2.5, -1.5, -0.5, 0.5, 1.5, 2.5, 2.5]
        hp_y = [-1.5, 1.5, 1.5, 1.5, 1.5, 1.5, 1.5, -1.5]
        hp_z = [0.2] * 8
        ax.plot(hp_x, hp_y, hp_z, 'gold', linewidth=3, alpha=0.8)
        
        # Feedline
        ax.plot([-3.5, -2.5], [0, 0], [0.2, 0.2], 'silver', linewidth=2)
        ax.plot([2.5, 3.5], [0, 0], [0.2, 0.2], 'silver', linewidth=2)
    
    # Magnetic field visualization (H-field at center) - FIXED: no fill_between
    if scene_idx == 2:
        # Use scatter points for glow effect instead of fill_between
        theta = np.linspace(0, 2*np.pi, 30)
        r_glow = 0.8 + 0.2 * np.sin(t * 5)
        x_glow = r_glow * np.cos(theta)
        y_glow = r_glow * np.sin(theta)
        z_glow = np.ones_like(theta) * 0.5
        ax.scatter(x_glow, y_glow, z_glow, c='cyan', alpha=0.3, s=50)
        ax.text(0, 0, 1.0, "DIAMOND HERE", color='cyan', fontsize=8, ha='center')
        ax.text(0, 0, 0.8, "H-field MAX", color='white', fontsize=7, ha='center')
    
    # Material comparison (Sapphire vs FR4) - two columns
    if scene_idx == 3:
        # FR4 side (left, red)
        ax.bar3d(-2.5, -1, 0, 0.8, 0.8, 1.5, color='red', alpha=0.7)
        ax.text(-2.1, -0.6, 1.8, "FR4", color='red', fontsize=9)
        ax.text(-2.1, -0.6, 1.4, "Q~100", color='white', fontsize=7)
        
        # Sapphire side (right, green)
        ax.bar3d(1.7, -1, 0, 0.8, 0.8, 4.0, color='lime', alpha=0.7)
        ax.text(2.1, -0.6, 4.3, "Sapphire", color='lime', fontsize=9)
        ax.text(2.1, -0.6, 3.8, "Q>10,000", color='white', fontsize=7)
        
        ax.text(0, -1.8, 4.5, "SAPPHIRE WINS: 2000x lower loss!", color='yellow', fontsize=9, ha='center')
    
    # Coupling β visualization
    if scene_idx == 4:
        # Two paths: κ_ext (useful) and κ_int (loss)
        ax.quiver(-1, 1.5, 0.5, 1, 0, 0, color='lime', arrow_length_ratio=0.2, linewidth=3)
        ax.text(0, 1.5, 1.0, "κ_ext → Signal Out", color='lime', fontsize=7)
        
        ax.quiver(-1, -1, 0.5, 1, 0, 0, color='red', arrow_length_ratio=0.2, linewidth=3)
        ax.text(0, -1, 1.0, "κ_int → Heat Loss", color='red', fontsize=7)
        
        beta_val = 0.5 + 0.5 * np.sin(t)
        ax.text(0, 0, 2.0, f"β = κ_ext/κ_int = {beta_val:.1f}", 
                color='magenta', fontsize=9, ha='center')
        ax.text(0, 0, 1.6, "Optimal: β ≈ 3.3 (high pump)", color='white', fontsize=7, ha='center')
    
    # CST Workflow - steps as floating labels
    if scene_idx == 5:
        steps = ["1.Substrate", "2.Geometry", "3.Ports", "4.Eigenmode", "5.Q", "6.H-field", "7.Vm", "8.C", "9.Iterate"]
        for i, step in enumerate(steps):
            x_pos = -3.5 + (i % 3) * 2.5
            y_pos = -2 + (i // 3) * 1.5
            ax.text(x_pos, y_pos, 1.0, step, color='cyan', fontsize=7, 
                   bbox=dict(boxstyle="round,pad=0.3", facecolor='black', alpha=0.7))
        ax.text(0, -2.5, 3.5, "SIMULATE 1000x → FABRICATE ONCE", color='yellow', fontsize=9, ha='center')
    
    # Mode volume minimization - shrinking box
    if scene_idx == 6:
        v_size = 1.5 - 0.8 * (1 - np.cos(t)) ** 2
        # Draw as wireframe box
        xx_box = [-v_size, v_size, v_size, -v_size, -v_size]
        yy_box = [-v_size, -v_size, v_size, v_size, -v_size]
        zz_box = [1.0, 1.0, 1.0, 1.0, 1.0]
        ax.plot(xx_box, yy_box, zz_box, 'lime', linewidth=2, alpha=0.8)
        # Add top face lines
        ax.plot(xx_box, yy_box, [1.5, 1.5, 1.5, 1.5, 1.5], 'lime', linewidth=1, alpha=0.5)
        ax.text(0, 0, 1.8, f"V_m = {v_size**2:.2f}", color='lime', fontsize=8, ha='center')
        ax.text(0, 0, 1.4, "g ∝ 1/√V_m → Smaller = Better!", color='white', fontsize=7, ha='center')
    
    # Final design strategy - trophy/milestone
    if scene_idx == 7:
        ax.text(0, 0, 4.0, "🎯 YOUR DESIGN GOAL", color='gold', fontsize=12, ha='center', fontweight='bold')
        ax.text(0, 0, 3.5, "Maximize Q/V_m | C = Ng²/κγ_⊥ > 1", color='white', fontsize=8, ha='center')
        ax.text(0, 0, 3.0, "Sapphire Substrate | Hairpin | H-field Antinode", color='cyan', fontsize=7, ha='center')
        
        # Small diamond crystal visualization
        diamond_verts = [[0, -0.5, 0.5], [0.5, 0, 0.5], [0, 0.5, 0.5], [-0.5, 0, 0.5],
                        [0, -0.5, 1.0], [0.5, 0, 1.0], [0, 0.5, 1.0], [-0.5, 0, 1.0]]
        for v in diamond_verts:
            ax.scatter([v[0]], [v[1]], [v[2]], c='cyan', s=30, alpha=0.8)
    
    # Rotating camera
    ax.view_init(elev=20, azim=frame * 0.6)
    
    return []

# ============================================================
# CREATE AND SAVE ANIMATION
# ============================================================
print("\n🎬 Generating 60-second Chip Design 3D animation...")
print(f"Total frames: {TOTAL_FRAMES} | FPS: {FPS} | Duration: {DURATION}s")

anim = FuncAnimation(fig, update, frames=TOTAL_FRAMES, interval=100, blit=False)

output_file = 'diamond_maser_chip_design_60s.mp4'
print(f"\n💾 Saving as {output_file}...")

# Try different writers
saved = False
try:
    anim.save(output_file, writer='ffmpeg', fps=FPS, dpi=120)
    print("✅ Video saved with ffmpeg")
    saved = True
except:
    pass

if not saved:
    try:
        # Use pillow but specify .gif first then convert (or just use writer)
        output_file = 'diamond_maser_chip_design_60s.gif'
        anim.save(output_file, writer='pillow', fps=FPS, dpi=120)
        print("✅ Video saved as GIF with pillow")
        saved = True
    except:
        pass

if not saved:
    try:
        from matplotlib.animation import FFMpegWriter
        writer = FFMpegWriter(fps=FPS, bitrate=1800)
        anim.save('diamond_maser_chip_design_60s.mp4', writer=writer)
        print("✅ Video saved with FFMpegWriter")
        saved = True
    except Exception as e:
        print(f"❌ All save methods failed: {e}")

# ============================================================
# DISPLAY AND SUMMARY
# ============================================================
if saved:
    print("\n" + "="*60)
    print("✅ CHIP-SCALE RESONATOR DESIGN 3D ANIMATION COMPLETE!")
    print("="*60)
    
    from IPython.display import Video as IPythonVideo
    try:
        display(IPythonVideo('diamond_maser_chip_design_60s.mp4', embed=True, width=900, height=600))
    except:
        display(IPythonVideo('diamond_maser_chip_design_60s.gif', embed=True, width=900, height=600))
    
    print("\n" + "="*60)
    print("📋 WHAT THIS VIDEO COVERS")
    print("="*60)
    print("""
    1. Why Chip-Scale? → Replace cm-scale 3D cavity with mm-scale 2D planar
    2. λ/2 Resonator → L = 16.5 mm at 2.87 GHz, folded hairpin geometry
    3. Magnetic Field Antinode → Diamond at H-field maximum (g ∝ B_vac¹)
    4. Sapphire vs FR4 → FR4: Q~100 (500× worse loss) → Sapphire: Q>10,000
    5. Coupling Factor β → κ_ext/κ_int, critical coupling β=1, optimal β≈3.3
    6. CST Workflow → 9-step iterative design: Simulate 1000x → Fabricate once
    7. Mode Volume Minimization → V_m smaller → g larger → C > 1
    8. Your Design Strategy → Maximize Q/V_m, verify with VNA before laser test
    """)
    print("="*60)
    print("🎯 THIS IS WHAT MAKES YOU DIFFERENT FROM A PURE PHYSICIST!")
    print("🎯 RUN IT NOW AND OWN YOUR CHIP DESIGN INTERVIEW!")
    print("="*60)
else:
    print("\n❌ Could not save video. Check ffmpeg installation:")
    print("   Run: !apt-get install ffmpeg -q")