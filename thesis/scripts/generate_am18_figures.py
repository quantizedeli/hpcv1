"""
AM18-* Multiseed + AutoML Visualizer
====================================
Sprint 18 Stage 1 — AGENT-5 yerine ana shell uretimi.
Cikti: C:/Users/Hakan Yakut/Desktop/ahmet/hpcv1_outputs_multiseed/figures/
"""

import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from matplotlib.patches import FancyArrowPatch
from matplotlib.path import Path as MplPath

# Turkish-friendly defaults
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.labelsize": 12,
    "axes.titlesize": 14,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

MULTI = Path("C:/Users/Hakan Yakut/Desktop/ahmet/hpcv1_outputs_multiseed")
LIVE = Path("C:/Users/Hakan Yakut/Desktop/ahmet/hpcv1_outputs")
OUT = MULTI / "figures"
OUT.mkdir(parents=True, exist_ok=True)


def tr_comma(x, _=None):
    return f"{x:.3f}".replace(".", ",")


def load_multiseed():
    xlsx = MULTI / "multiseed_report.xlsx"
    return {
        "agg": pd.read_excel(xlsx, sheet_name="Aggregated_Stats", engine="openpyxl"),
        "snap": pd.read_excel(xlsx, sheet_name="Snapshot_vs_Multiseed", engine="openpyxl"),
        "raw": pd.read_excel(xlsx, sheet_name="Raw_Per_Seed", engine="openpyxl"),
    }


def load_automl():
    log_path = LIVE / "automl_results" / "automl_retraining_log.json"
    if not log_path.exists():
        print(f"WARN: {log_path} not found")
        return None
    with open(log_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    ai = data.get("ai_records", [])
    anfis = data.get("anfis_records", [])
    for r in ai:
        r["kind"] = "AI"
        # original_model = "rf"|"xgb"|"lgb" — normalize to 'model' col
        r["model"] = r.get("original_model", r.get("best_model", "unknown"))
    for r in anfis:
        r["kind"] = "ANFIS"
        r["model"] = "ANFIS"
    return pd.DataFrame(ai + anfis)


def fig_001_forest(agg, out):
    df = agg.copy()
    df["label"] = df["target"] + " — " + df["kind"] + " " + df["model"].str.upper()
    df = df.sort_values(["target", "model"]).reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(10, 6))
    colors = {"MM": "#2E86AB", "QM": "#F18F01"}
    y = np.arange(len(df))
    for i, row in df.iterrows():
        if pd.notna(row["ci95_lower"]) and pd.notna(row["ci95_upper"]):
            err_low = row["mean_after_r2"] - row["ci95_lower"]
            err_high = row["ci95_upper"] - row["mean_after_r2"]
            ax.errorbar(row["mean_after_r2"], i, xerr=[[err_low], [err_high]],
                        fmt="o", color=colors.get(row["target"], "gray"),
                        markersize=10, capsize=5, lw=2)
        else:
            ax.plot(row["mean_after_r2"], i, "o", color=colors.get(row["target"], "gray"),
                    markersize=10)
    ax.set_yticks(y)
    ax.set_yticklabels(df["label"])
    ax.axvline(0, color="gray", ls="--", lw=0.8, alpha=0.5)
    ax.set_xlabel("Doğrulama R² (CI₉₅ bantları ile)")
    ax.set_title("Multiseed AutoML Sonuçları — 3 Tohum Ortalaması ± CI₉₅", pad=15)
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(tr_comma))
    ax.grid(axis="x", alpha=0.3)
    plt.tight_layout()
    out_path = out / "AM18-001-multiseed-forest.png"
    plt.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close()
    return out_path


def fig_002_snapshot_vs_multiseed(snap, out):
    df = snap.copy()
    df["label"] = df["target"] + " — " + df["model"].str.upper()
    df = df.sort_values(["target", "model"]).reset_index(drop=True)
    x = np.arange(len(df))
    width = 0.35
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.bar(x - width/2, df["snapshot_r2_seed42"], width,
           label="Snapshot (Tohum=42)", color="#A23B72", alpha=0.85)
    err = df["multiseed_std"].fillna(0)
    ax.bar(x + width/2, df["multiseed_mean"], width, yerr=err,
           label="Multiseed Ortalama ± Std",
           color="#2E86AB", alpha=0.85, capsize=4)
    ax.axhline(0, color="black", lw=0.6)
    ax.set_xticks(x)
    ax.set_xticklabels(df["label"], rotation=15)
    ax.set_ylabel("Doğrulama R²")
    ax.set_title("Snapshot Tek-Tohum vs Multiseed (3 Tohum) — Sistematik İyimser Sapma", pad=15)
    ax.legend(loc="lower left")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(tr_comma))
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    out_path = out / "AM18-002-snapshot-vs-multiseed.png"
    plt.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close()
    return out_path


def fig_003_qm_xgb_variance(raw, out):
    sub = raw[(raw["target"] == "QM") & (raw["model"] == "xgb")].copy()
    if sub.empty:
        print("WARN: no QM XGB data for fig 003")
        return None
    fig, ax = plt.subplots(figsize=(9, 6))
    seeds = sorted(sub["seed"].unique())
    for i, s in enumerate(seeds):
        vals = sub[sub["seed"] == s]["after_val_r2"].values
        jitter = np.random.RandomState(42).normal(0, 0.08, len(vals))
        ax.scatter(np.full(len(vals), i) + jitter, vals, alpha=0.55, s=45,
                   color="#F18F01", edgecolor="black", lw=0.4)
    mean_per_seed = sub.groupby("seed")["after_val_r2"].mean()
    overall_mean = sub["after_val_r2"].mean()
    overall_std = sub["after_val_r2"].std()
    ax.axhline(overall_mean, color="#A23B72", lw=2, label=f"Ortalama = {tr_comma(overall_mean)}")
    ax.axhspan(overall_mean - overall_std, overall_mean + overall_std, alpha=0.18,
               color="#A23B72", label=f"±Std = {tr_comma(overall_std)}")
    ax.axhline(0, color="gray", ls="--", lw=0.8)
    ax.set_xticks(range(len(seeds)))
    ax.set_xticklabels([f"Tohum {s}" for s in seeds])
    ax.set_ylabel("Doğrulama R² (AutoML sonrası)")
    ax.set_title("QM XGBoost Tohum Bağımlılığı — Ekstrem Varyans", pad=15)
    ax.legend(loc="upper right")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(tr_comma))
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    out_path = out / "AM18-003-qm-xgb-seed-variance.png"
    plt.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close()
    return out_path


def fig_before_after_scatter(automl_df, target, out, idx):
    sub = automl_df[automl_df["target"].str.upper() == target].copy()
    sub = sub[sub["kind"] == "AI"]  # focus on AI for before/after scatter
    if sub.empty:
        print(f"WARN: no {target} data in automl")
        return None
    # Determine before/after columns
    before_col = next((c for c in ["before_val_r2", "before_r2", "val_r2_before"]
                       if c in sub.columns), None)
    after_col = next((c for c in ["after_val_r2", "after_r2", "val_r2_after"]
                      if c in sub.columns), None)
    if before_col is None or after_col is None:
        print(f"WARN: cannot find before/after columns. Have: {list(sub.columns)[:10]}")
        return None
    sub["category"] = pd.cut(sub[before_col], bins=[-np.inf, 0.70, 0.90, 0.95, np.inf],
                              labels=["Poor", "Medium", "Good", "Excellent"])
    cat_colors = {"Poor": "#E63946", "Medium": "#F4A261", "Good": "#2A9D8F", "Excellent": "#264653"}
    model_markers = {"rf": "o", "xgb": "s", "lgb": "^", "RF": "o", "XGB": "s", "LGB": "^"}
    model_col = next((c for c in ["model", "model_type"] if c in sub.columns), "model")

    fig, ax = plt.subplots(figsize=(8, 8))
    for cat, color in cat_colors.items():
        cat_sub = sub[sub["category"] == cat]
        for m, marker in model_markers.items():
            mask = cat_sub[model_col].astype(str).str.lower() == m.lower()
            if mask.any():
                ax.scatter(cat_sub.loc[mask, before_col], cat_sub.loc[mask, after_col],
                           color=color, marker=marker, s=60, alpha=0.7,
                           edgecolor="black", lw=0.4)
    # legend
    handles = []
    for cat, color in cat_colors.items():
        handles.append(plt.scatter([], [], color=color, s=80, label=cat))
    for m, marker in [("rf", "o"), ("xgb", "s"), ("lgb", "^")]:
        handles.append(plt.scatter([], [], color="gray", marker=marker, s=60, label=m.upper()))
    ax.legend(handles=handles, loc="lower right", ncol=2, fontsize=9)
    lim_low = min(sub[before_col].min(), sub[after_col].min()) - 0.1
    lim_high = max(sub[before_col].max(), sub[after_col].max()) + 0.1
    ax.plot([lim_low, lim_high], [lim_low, lim_high], "--", color="gray", lw=1, alpha=0.6)
    ax.set_xlim(lim_low, lim_high)
    ax.set_ylim(lim_low, lim_high)
    ax.set_xlabel("AutoML Öncesi Doğrulama R²")
    ax.set_ylabel("AutoML Sonrası Doğrulama R²")
    ax.set_title(f"{target} AutoML — Before/After R² (n={len(sub)})", pad=15)
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(tr_comma))
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(tr_comma))
    ax.grid(alpha=0.3)
    plt.tight_layout()
    out_path = out / f"AM18-{idx:03d}-automl-{target.lower()}-before-after.png"
    plt.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close()
    return out_path


def fig_006_top20_improvement(automl_df, out):
    sub = automl_df.copy()
    before_col = next((c for c in ["before_val_r2", "before_r2", "val_r2_before"]
                       if c in sub.columns), None)
    after_col = next((c for c in ["after_val_r2", "after_r2", "val_r2_after"]
                      if c in sub.columns), None)
    if before_col is None or after_col is None:
        return None
    sub["delta"] = sub[after_col] - sub[before_col]
    top20 = sub.nlargest(20, "delta").reset_index(drop=True)
    dataset_col = next((c for c in ["dataset", "dataset_name", "Dataset"] if c in sub.columns), None)
    model_col = next((c for c in ["model", "model_type"] if c in sub.columns), "model")
    top20["label"] = (top20[dataset_col].astype(str).str.slice(0, 35) +
                       " — " + top20[model_col].astype(str).str.upper())
    target_col = "target" if "target" in top20.columns else None
    colors = top20[target_col].map({"MM": "#2E86AB", "QM": "#F18F01"}).fillna("gray") if target_col else "gray"

    fig, ax = plt.subplots(figsize=(11, 9))
    y = np.arange(len(top20))[::-1]
    ax.barh(y, top20["delta"], color=colors, edgecolor="black", lw=0.4)
    ax.set_yticks(y)
    ax.set_yticklabels(top20["label"], fontsize=8)
    ax.set_xlabel("Δ R² (AutoML sonrası − öncesi)")
    ax.set_title("AutoML Top-20 İyileşme — Δ R²", pad=15)
    ax.axvline(0, color="black", lw=0.6)
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(tr_comma))
    ax.grid(axis="x", alpha=0.3)
    # Legend
    if target_col:
        from matplotlib.patches import Patch
        ax.legend(handles=[Patch(color="#2E86AB", label="MM"),
                            Patch(color="#F18F01", label="QM")], loc="lower right")
    plt.tight_layout()
    out_path = out / "AM18-006-automl-top20-improvement.png"
    plt.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close()
    return out_path


def fig_007_category_transition(automl_df, out):
    sub = automl_df.copy()
    before_col = next((c for c in ["before_val_r2", "before_r2"] if c in sub.columns), None)
    after_col = next((c for c in ["after_val_r2", "after_r2"] if c in sub.columns), None)
    if before_col is None or after_col is None:
        return None
    bins = [-np.inf, 0.70, 0.90, 0.95, np.inf]
    labels = ["Poor", "Medium", "Good", "Excellent"]
    sub["cat_before"] = pd.cut(sub[before_col], bins=bins, labels=labels)
    sub["cat_after"] = pd.cut(sub[after_col], bins=bins, labels=labels)
    transition = sub.groupby(["cat_before", "cat_after"], observed=True).size().unstack(fill_value=0)
    transition = transition.reindex(index=labels, columns=labels, fill_value=0)

    fig, ax = plt.subplots(figsize=(10, 7))
    # Draw flows manually
    cat_colors = {"Poor": "#E63946", "Medium": "#F4A261", "Good": "#2A9D8F", "Excellent": "#264653"}
    n = len(labels)
    left_x = 0
    right_x = 4
    bar_width = 0.25
    spacing = 0.4
    left_y = np.linspace(0, n * (1 + spacing), n)
    right_y = np.linspace(0, n * (1 + spacing), n)
    # Left bars (cat_before total)
    left_totals = transition.sum(axis=1)
    right_totals = transition.sum(axis=0)
    max_total = max(left_totals.max(), right_totals.max())
    for i, lbl in enumerate(labels):
        h = left_totals[lbl] / max_total * 0.85
        ax.barh(left_y[i], -bar_width, height=h, left=left_x, color=cat_colors[lbl],
                align="center", edgecolor="black", lw=0.6)
        ax.text(left_x - bar_width - 0.05, left_y[i],
                f"{lbl}\n({int(left_totals[lbl])})",
                ha="right", va="center", fontsize=10, fontweight="bold")
    for i, lbl in enumerate(labels):
        h = right_totals[lbl] / max_total * 0.85
        ax.barh(right_y[i], bar_width, height=h, left=right_x, color=cat_colors[lbl],
                align="center", edgecolor="black", lw=0.6)
        ax.text(right_x + bar_width + 0.05, right_y[i],
                f"{lbl}\n({int(right_totals[lbl])})",
                ha="left", va="center", fontsize=10, fontweight="bold")
    # Flows
    for i, src in enumerate(labels):
        for j, dst in enumerate(labels):
            v = transition.loc[src, dst]
            if v <= 0:
                continue
            y_src = left_y[i]
            y_dst = right_y[j]
            color = cat_colors[dst]
            lw = max(0.5, v / max_total * 25)
            ax.plot([left_x, right_x], [y_src, y_dst], color=color, alpha=0.4, lw=lw)
            mid_x = (left_x + right_x) / 2
            ax.text(mid_x, (y_src + y_dst) / 2, f"{int(v)}", ha="center", va="center",
                    fontsize=8, alpha=0.85)
    ax.set_xlim(-1.2, 5.5)
    ax.set_ylim(-0.5, n * (1 + spacing) + 0.5)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.spines[["left", "bottom"]].set_visible(False)
    ax.text(left_x - bar_width, n * (1 + spacing) + 0.3, "Önce", ha="center",
            fontsize=12, fontweight="bold")
    ax.text(right_x + bar_width, n * (1 + spacing) + 0.3, "Sonra", ha="center",
            fontsize=12, fontweight="bold")
    ax.set_title("AutoML Kategori Geçişi (Poor/Medium/Good/Excellent)", pad=15)
    plt.tight_layout()
    out_path = out / "AM18-007-automl-category-transition.png"
    plt.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close()
    return out_path


def fig_008_multiseed_improvement_histogram(raw, out):
    df = raw.copy()
    df["delta"] = df["after_val_r2"] - df["before_val_r2"]
    fig, ax = plt.subplots(figsize=(10, 6))
    bins = np.linspace(df["delta"].min(), df["delta"].max(), 40)
    for target, color in [("MM", "#2E86AB"), ("QM", "#F18F01")]:
        sub = df[df["target"] == target]["delta"]
        if not sub.empty:
            ax.hist(sub, bins=bins, alpha=0.6, label=f"{target} (n={len(sub)})", color=color,
                    edgecolor="black", lw=0.3)
    mean_v = df["delta"].mean()
    median_v = df["delta"].median()
    ax.axvline(mean_v, color="black", ls="--", lw=1.5, label=f"Ortalama = {tr_comma(mean_v)}")
    ax.axvline(median_v, color="black", ls=":", lw=1.5, label=f"Medyan = {tr_comma(median_v)}")
    ax.set_xlabel("Δ R² (AutoML sonrası − öncesi)")
    ax.set_ylabel("Kayıt Sayısı")
    ax.set_title(f"Multiseed AutoML İyileşme Dağılımı (Toplam n={len(df)})", pad=15)
    ax.legend()
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(tr_comma))
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    out_path = out / "AM18-008-multiseed-delta-histogram.png"
    plt.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close()
    return out_path


def fig_009_cv_heatmap(agg, out):
    df = agg.copy()
    df["cv_pct"] = (df["std_after_r2"] / df["mean_after_r2"].abs()) * 100
    df["model"] = df["model"].str.upper()
    pivot = df.pivot_table(index="target", columns=["kind", "model"], values="cv_pct")
    fig, ax = plt.subplots(figsize=(10, 4))
    data = pivot.values
    im = ax.imshow(data, cmap="RdYlGn_r", aspect="auto", vmin=0, vmax=300)
    ax.set_xticks(range(len(pivot.columns)))
    labels = [f"{k} {m}" for k, m in pivot.columns]
    ax.set_xticklabels(labels, rotation=30, ha="right")
    ax.set_yticks(range(len(pivot.index)))
    ax.set_yticklabels(pivot.index)
    # text annotations
    for i in range(data.shape[0]):
        for j in range(data.shape[1]):
            v = data[i, j]
            if not np.isnan(v):
                color = "white" if v > 100 else "black"
                ax.text(j, i, f"%{v:.0f}".replace(".", ","), ha="center", va="center",
                        color=color, fontsize=11)
    plt.colorbar(im, ax=ax, label="Varyasyon Katsayısı (CV %)")
    ax.set_title("Multiseed Kararlılık Haritası — CV % (düşük = kararlı)", pad=15)
    plt.tight_layout()
    out_path = out / "AM18-009-multiseed-cv-heatmap.png"
    plt.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close()
    return out_path


def main():
    print(f"Output dir: {OUT}")
    ms = load_multiseed()
    print(f"Loaded multiseed: agg={len(ms['agg'])}, snap={len(ms['snap'])}, raw={len(ms['raw'])}")
    automl = load_automl()
    if automl is not None:
        print(f"Loaded AutoML: {len(automl)} records, cols={list(automl.columns)[:8]}")

    figs = []
    figs.append(fig_001_forest(ms["agg"], OUT))
    figs.append(fig_002_snapshot_vs_multiseed(ms["snap"], OUT))
    figs.append(fig_003_qm_xgb_variance(ms["raw"], OUT))
    if automl is not None:
        figs.append(fig_before_after_scatter(automl, "MM", OUT, 4))
        figs.append(fig_before_after_scatter(automl, "QM", OUT, 5))
        figs.append(fig_006_top20_improvement(automl, OUT))
        figs.append(fig_007_category_transition(automl, OUT))
    figs.append(fig_008_multiseed_improvement_histogram(ms["raw"], OUT))
    figs.append(fig_009_cv_heatmap(ms["agg"], OUT))

    print("\n=== ÜRETİLEN PNG'LER ===")
    for f in figs:
        if f and f.exists():
            print(f"OK {f.name}: {f.stat().st_size/1024:.1f} KB")
        elif f:
            print(f"FAIL {f.name}")
        else:
            print("SKIP (data eksik)")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
