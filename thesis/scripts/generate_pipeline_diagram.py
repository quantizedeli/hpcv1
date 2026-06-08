"""
PFAZ 1-13 Mimari Diyagrami - matplotlib ile box+arrow PNG
Cikti: hpcv1_outputs_multiseed/figures/AM18-010-pipeline-architecture.png
"""

import sys
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = Path("C:/Users/Hakan Yakut/Desktop/ahmet/hpcv1_outputs_multiseed/figures")
OUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
})

fig, ax = plt.subplots(figsize=(14, 10))

# Pipeline phases: (x, y, w, h, label_short, color, group)
phases = [
    # Veri katmani
    (0.5, 7.5, 2.5, 0.9, "PFAZ 01\nVeri Üretimi\n(1.472 dataset)", "#A8DADC", "Veri"),
    # Egitim katmani
    (4.0, 8.5, 2.5, 0.9, "PFAZ 02\nAI Eğitimi\n(RF, XGBoost)", "#457B9D", "Eğitim"),
    (4.0, 7.5, 2.5, 0.9, "PFAZ 03\nANFIS Eğitimi\n(8 konfigürasyon)", "#457B9D", "Eğitim"),
    # Degerlendirme
    (7.5, 8.5, 2.5, 0.9, "PFAZ 04\nBilinmeyen\n(942 kombinasyon)", "#1D3557", "Değerlendirme"),
    (7.5, 7.5, 2.5, 0.9, "PFAZ 05\nÇapraz Model\n(AI vs ANFIS)", "#1D3557", "Değerlendirme"),
    # Topluluk
    (11.0, 8.0, 2.5, 0.9, "PFAZ 07\nEnsemble\n(8 yöntem)", "#E63946", "Topluluk"),
    # MC
    (11.0, 6.5, 2.5, 0.9, "PFAZ 09\nMonte Carlo\n(K=1.000)", "#E63946", "Belirsizlik"),
    # Stat tests
    (11.0, 5.0, 2.5, 0.9, "PFAZ 12\nİstatistik\n(ANOVA, Bootstrap)", "#F4A261", "Analitik"),
    # AutoML
    (11.0, 3.5, 2.5, 0.9, "PFAZ 13\nAutoML\n(Optuna 78 model)", "#F4A261", "Analitik"),
    # Rapor + viz
    (7.5, 5.0, 2.5, 0.9, "PFAZ 06\nFinal Rapor\n(25-sheet Excel)", "#2A9D8F", "Çıktı"),
    (7.5, 3.5, 2.5, 0.9, "PFAZ 08\nGörselleştirme\n(193 PNG+HTML)", "#2A9D8F", "Çıktı"),
    # Tez derleme
    (4.0, 3.5, 2.5, 0.9, "PFAZ 10\nTez Derleme\n(MD → DOCX)", "#264653", "Sonuç"),
]

for x, y, w, h, label, color, _grp in phases:
    box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08",
                         facecolor=color, edgecolor="black", linewidth=1.0,
                         alpha=0.92)
    ax.add_patch(box)
    ax.text(x + w/2, y + h/2, label, ha="center", va="center",
            fontsize=9.2, fontweight="bold", color="white" if "#" in color and color in ("#1D3557", "#264653", "#457B9D", "#E63946") else "black")

# Veri ana kutusu
data_box = FancyBboxPatch((0.5, 5.5), 2.5, 1.3, boxstyle="round,pad=0.08",
                          facecolor="#F1FAEE", edgecolor="black", linewidth=1.2)
ax.add_patch(data_box)
ax.text(1.75, 6.15, "aaa2.txt\n267 odd-odd\nçekirdek\n(12 sütun → 75 özellik)",
        ha="center", va="center", fontsize=9.5, fontweight="bold")

# Arrows
arrows = [
    # Data flow
    ((1.75, 6.85), (1.75, 7.50)),       # data -> PFAZ01
    ((3.0, 7.95), (4.0, 8.95)),         # PFAZ01 -> PFAZ02
    ((3.0, 7.95), (4.0, 7.95)),         # PFAZ01 -> PFAZ03
    ((6.5, 8.95), (7.5, 8.95)),         # PFAZ02 -> PFAZ04
    ((6.5, 7.95), (7.5, 7.95)),         # PFAZ03 -> PFAZ05
    ((10.0, 8.95), (11.0, 8.45)),       # PFAZ04 -> PFAZ07
    ((10.0, 7.95), (11.0, 8.45)),       # PFAZ05 -> PFAZ07
    ((10.0, 8.45), (11.0, 6.95)),       # -> PFAZ09
    ((10.0, 7.95), (11.0, 5.45)),       # -> PFAZ12
    ((10.0, 7.95), (11.0, 3.95)),       # -> PFAZ13
    # Output side
    ((11.0, 8.45), (10.0, 5.45)),       # PFAZ07 -> PFAZ06
    ((11.0, 6.95), (10.0, 5.45)),       # PFAZ09 -> PFAZ06
    ((11.0, 5.45), (10.0, 5.45)),       # PFAZ12 -> PFAZ06
    ((11.0, 3.95), (10.0, 5.45)),       # PFAZ13 -> PFAZ06
    ((8.75, 5.0), (8.75, 4.4)),         # PFAZ06 -> PFAZ08
    ((7.5, 5.45), (6.5, 3.95)),         # PFAZ06 -> PFAZ10
]
for (x0, y0), (x1, y1) in arrows:
    arrow = FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="->", mutation_scale=12,
                             color="#333", lw=1.0, alpha=0.7)
    ax.add_patch(arrow)

# Disabled box: PFAZ 11
ax.text(13.5, 1.8, "PFAZ 11 (Üretim/Docker)\n— devre dışı (KURAL-AUTO) —",
        ha="right", va="bottom", fontsize=8.5, style="italic", color="gray")

# Legend - use Patch objects directly via handles
legend_items = [
    ("#A8DADC", "Veri Üretimi"),
    ("#457B9D", "Model Eğitimi"),
    ("#1D3557", "Değerlendirme"),
    ("#E63946", "Topluluk + Belirsizlik"),
    ("#F4A261", "İstatistik + AutoML"),
    ("#2A9D8F", "Rapor + Görselleştirme"),
    ("#264653", "Tez Derleme"),
]
handles = [mpatches.Rectangle((0, 0), 1, 1, color=color, label=lbl) for color, lbl in legend_items]
ax.legend(handles=handles, loc="lower left", fontsize=9, ncol=4, framealpha=0.9, bbox_to_anchor=(0.0, -0.05))

# Title
ax.text(7.0, 9.9, "PFAZ 01-13 Pipeline Mimarisi — Veri → Eğitim → Değerlendirme → Topluluk → Rapor",
        ha="center", va="center", fontsize=12, fontweight="bold")

ax.set_xlim(0, 15)
ax.set_ylim(1.5, 10.5)
ax.set_aspect("equal")
ax.axis("off")

out_path = OUT / "AM18-010-pipeline-architecture.png"
plt.savefig(out_path, dpi=300, bbox_inches="tight", facecolor="white")
plt.close()
print(f"OK {out_path.name}: {out_path.stat().st_size/1024:.1f} KB")
