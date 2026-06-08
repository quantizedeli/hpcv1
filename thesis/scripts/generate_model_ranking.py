"""
generate_model_ranking.py
=========================

AGENT-RANK çıktısı: AI + ANFIS modellerini kompozit performans skoru ile sırala.

Kompozit skor:
    performance = 0.35*Val_R2 + 0.45*Test_R2 + 0.20*CV_R2_Mean
    gap         = Val_R2 - Test_R2
    penalty     = max(0, (gap - 0.5)) * 0.5     # max -0.25
    bonus       = 0.05 if CV_R2_Std < 0.1 else 0
    composite   = performance - penalty + bonus

Kaynak : hpcv1_outputs/reports/THESIS_COMPLETE_RESULTS.xlsx
Çıktı  : docs/thesis-toolkit/MODEL-RANKING-COMPOSITE.xlsx (9 sheet)

Idempotent: tekrar çalıştırılınca aynı sonucu üretir, overwrite eder.
"""

from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
PROJECT_ROOT = Path(r"c:/Users/Hakan Yakut/Desktop/ahmet/nucdatav2-truba")
SRC_XLSX = Path(
    r"C:/Users/Hakan Yakut/Desktop/ahmet/hpcv1_outputs/reports/THESIS_COMPLETE_RESULTS.xlsx"
)
OUT_XLSX = PROJECT_ROOT / "docs" / "thesis-toolkit" / "MODEL-RANKING-COMPOSITE.xlsx"

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def _pick(df: pd.DataFrame, *candidates: str) -> str | None:
    """Return first column from candidates that exists in df (case-insensitive)."""
    lower = {c.lower(): c for c in df.columns}
    for cand in candidates:
        if cand in df.columns:
            return cand
        if cand.lower() in lower:
            return lower[cand.lower()]
    return None


def _ensure(df: pd.DataFrame, col_map: dict[str, str | None]) -> pd.DataFrame:
    """Add missing canonical columns as NaN; rename detected ones to canonical."""
    out = df.copy()
    for canonical, found in col_map.items():
        if found is None:
            out[canonical] = np.nan
        elif found != canonical:
            out[canonical] = out[found]
    return out


def compute_composite(df: pd.DataFrame) -> pd.DataFrame:
    val = df["Val_R2"].astype(float)
    tst = df["Test_R2"].astype(float)
    cvm = df["CV_R2_Mean"].astype(float).fillna(0.0)
    cvs = df["CV_R2_Std"].astype(float)

    perf = 0.35 * val + 0.45 * tst + 0.20 * cvm
    gap = val - tst
    penalty = np.where(gap > 0.5, (gap - 0.5) * 0.5, 0.0)
    bonus = np.where(cvs.fillna(1.0) < 0.1, 0.05, 0.0)
    composite = perf - penalty + bonus

    out = df.copy()
    out["Gap_Val_Test"] = gap
    out["Performance_Score"] = perf
    out["Penalty"] = penalty
    out["Stability_Bonus"] = bonus
    out["Composite_Score"] = composite
    return out


def load_ai(xlsx: Path) -> pd.DataFrame:
    df = pd.read_excel(xlsx, sheet_name="All_AI_Models")
    col_map = {
        "Dataset": _pick(df, "Dataset", "Dataset_Name"),
        "Target": _pick(df, "Target"),
        "Size": _pick(df, "Size"),
        "Scenario": _pick(df, "Scenario"),
        "Feature_Set": _pick(df, "Feature_Set", "FeatureSet"),
        "N_Inputs": _pick(df, "N_Inputs", "NInputs", "N_Features"),
        "Model_Type": _pick(df, "Model_Type", "ModelType"),
        "Config_ID": _pick(df, "Config_ID", "ConfigID", "Config"),
        "NoAnomaly": _pick(df, "NoAnomaly", "No_Anomaly"),
        "Train_R2": _pick(df, "Train_R2", "Train_R²"),
        "Val_R2": _pick(df, "Val_R2", "Val_R²"),
        "Test_R2": _pick(df, "Test_R2", "Test_R²"),
        "CV_R2_Mean": _pick(df, "CV_R2_Mean", "CV_R²_Mean"),
        "CV_R2_Std": _pick(df, "CV_R2_Std", "CV_R²_Std"),
        "Train_RMSE": _pick(df, "Train_RMSE"),
        "Val_RMSE": _pick(df, "Val_RMSE"),
        "Test_RMSE": _pick(df, "Test_RMSE"),
        "Train_MAE": _pick(df, "Train_MAE"),
        "Val_MAE": _pick(df, "Val_MAE"),
        "Test_MAE": _pick(df, "Test_MAE"),
        "Training_Time_s": _pick(df, "Training_Time_s", "TrainingTime_s", "Training_Time"),
    }
    return _ensure(df, col_map)


def load_anfis(xlsx: Path) -> pd.DataFrame:
    df = pd.read_excel(xlsx, sheet_name="All_ANFIS_Models")
    col_map = {
        "Dataset": _pick(df, "Dataset", "Dataset_Name"),
        "Target": _pick(df, "Target"),
        "Size": _pick(df, "Size"),
        "Scenario": _pick(df, "Scenario"),
        "Feature_Set": _pick(df, "Feature_Set", "FeatureSet"),
        "N_Inputs": _pick(df, "N_Inputs", "NInputs"),
        "MF_Type": _pick(df, "MF_Type", "MFType", "MembershipFunction"),
        "Method": _pick(df, "Method", "ClusteringMethod"),
        "N_MFs": _pick(df, "N_MFs", "NMFs", "Num_MFs"),
        "Config_ID": _pick(df, "Config_ID", "ConfigID", "Config"),
        "NoAnomaly": _pick(df, "NoAnomaly", "No_Anomaly"),
        "Train_R2": _pick(df, "Train_R2"),
        "Val_R2": _pick(df, "Val_R2"),
        "Test_R2": _pick(df, "Test_R2"),
        "CV_R2_Mean": _pick(df, "CV_R2_Mean"),
        "CV_R2_Std": _pick(df, "CV_R2_Std"),
        "Train_RMSE": _pick(df, "Train_RMSE"),
        "Val_RMSE": _pick(df, "Val_RMSE"),
        "Test_RMSE": _pick(df, "Test_RMSE"),
        "Train_MAE": _pick(df, "Train_MAE"),
        "Val_MAE": _pick(df, "Val_MAE"),
        "Test_MAE": _pick(df, "Test_MAE"),
        "Training_Time_s": _pick(df, "Training_Time_s", "TrainingTime_s"),
    }
    return _ensure(df, col_map)


AI_COLS = [
    "Rank", "Target", "Model_Type", "Config_ID", "Feature_Set", "Scenario",
    "NoAnomaly", "Dataset", "Size", "N_Inputs",
    "Val_R2", "Test_R2", "CV_R2_Mean", "CV_R2_Std", "Gap_Val_Test",
    "Train_RMSE", "Val_RMSE", "Test_RMSE",
    "Train_MAE", "Val_MAE", "Test_MAE",
    "Performance_Score", "Penalty", "Stability_Bonus", "Composite_Score",
    "Training_Time_s",
]

ANFIS_COLS = [
    "Rank", "Target", "MF_Type", "Method", "N_MFs", "Config_ID",
    "Feature_Set", "Scenario", "NoAnomaly", "Dataset", "Size", "N_Inputs",
    "Val_R2", "Test_R2", "CV_R2_Mean", "CV_R2_Std", "Gap_Val_Test",
    "Train_RMSE", "Val_RMSE", "Test_RMSE",
    "Train_MAE", "Val_MAE", "Test_MAE",
    "Performance_Score", "Penalty", "Stability_Bonus", "Composite_Score",
    "Training_Time_s",
]


def _rank_and_select(df: pd.DataFrame, cols: list[str]) -> pd.DataFrame:
    df = df.sort_values("Composite_Score", ascending=False).reset_index(drop=True)
    df["Rank"] = np.arange(1, len(df) + 1)
    keep = [c for c in cols if c in df.columns]
    return df[keep]


def build_distribution(ai: pd.DataFrame, anfis: pd.DataFrame) -> pd.DataFrame:
    combined = pd.concat([ai["Composite_Score"], anfis["Composite_Score"]], ignore_index=True)
    bins = [-np.inf, 0, 0.3, 0.5, 0.6, 0.7, 0.8, 0.9, np.inf]
    labels = ["<0", "0–0.3", "0.3–0.5", "0.5–0.6", "0.6–0.7", "0.7–0.8", "0.8–0.9", ">=0.9"]
    hist = pd.cut(combined, bins=bins, labels=labels).value_counts().reindex(labels).fillna(0).astype(int)

    summary = pd.DataFrame({
        "Metric": [
            "N_total", "Mean", "Median", "Std", "Min", "Max",
            "Q1", "Q3", "IQR",
            "N_composite>0.7", "N_composite>0.5", "N_composite<0",
            "AI_N", "ANFIS_N",
        ],
        "Value": [
            len(combined),
            combined.mean(), combined.median(), combined.std(),
            combined.min(), combined.max(),
            combined.quantile(0.25), combined.quantile(0.75),
            combined.quantile(0.75) - combined.quantile(0.25),
            int((combined > 0.7).sum()),
            int((combined > 0.5).sum()),
            int((combined < 0).sum()),
            len(ai), len(anfis),
        ],
    })
    hist_df = pd.DataFrame({"Bin": labels, "Count": hist.values})
    # Concatenate vertically with a separator label column
    sep = pd.DataFrame({"Metric": ["---HIST_BELOW---"], "Value": [np.nan]})
    return pd.concat([summary, sep, hist_df.rename(columns={"Bin": "Metric", "Count": "Value"})],
                     ignore_index=True)


def methodology_notes() -> pd.DataFrame:
    rows = [
        ("Formula",
         "composite = 0.35*Val_R2 + 0.45*Test_R2 + 0.20*CV_R2_Mean - penalty + bonus"),
        ("Penalty",
         "max(0, (Val_R2 - Test_R2) - 0.5) * 0.5  (yüksek val-test farkı = aşırı uyum)"),
        ("Bonus",
         "+0.05 if CV_R2_Std < 0.1 (CV kararlılığı için ödül)"),
        ("Ağırlık gerekçesi (Test 0.45)",
         "Görülmemiş veri performansı tezsel genelleme için en kritik metrik."),
        ("Ağırlık gerekçesi (Val 0.35)",
         "Erken durdurma / hiperparametre seçimi sinyali; orta önem."),
        ("Ağırlık gerekçesi (CV 0.20)",
         "5-fold CV ortalaması küçük veri (267 çekirdek) için kararlılık göstergesi."),
        ("Filtreleme",
         "Val_R2 veya Test_R2 NaN olan satırlar düşürüldü; duplicate (Dataset+Target+Model_Type+Config_ID) ilk satır tutuldu."),
        ("Tez atıfı",
         "§3 Metodoloji veya §5 Model Karşılaştırması: 'Modeller, val/test/CV bileşenlerinin ağırlıklı toplamından elde edilen kompozit skor ile sıralandı (denklem X). Generalization gap > 0.5 olan modeller cezalandırıldı, CV std < 0.1 olanlar ödüllendirildi.'"),
    ]
    return pd.DataFrame(rows, columns=["Konu", "Açıklama"])


def main() -> None:
    print(f"[INFO] Reading {SRC_XLSX}")
    ai_raw = load_ai(SRC_XLSX)
    anfis_raw = load_anfis(SRC_XLSX)
    print(f"[INFO] AI rows={len(ai_raw)}  ANFIS rows={len(anfis_raw)}")

    # Drop rows missing core metrics
    ai_raw = ai_raw.dropna(subset=["Val_R2", "Test_R2"])
    anfis_raw = anfis_raw.dropna(subset=["Val_R2", "Test_R2"])

    # Drop duplicates
    ai_raw = ai_raw.drop_duplicates(
        subset=[c for c in ["Dataset", "Target", "Model_Type", "Config_ID"] if c in ai_raw.columns],
        keep="first",
    )
    anfis_raw = anfis_raw.drop_duplicates(
        subset=[c for c in ["Dataset", "Target", "MF_Type", "Method", "Config_ID"] if c in anfis_raw.columns],
        keep="first",
    )

    ai = compute_composite(ai_raw)
    anfis = compute_composite(anfis_raw)

    ai_ranked = _rank_and_select(ai, AI_COLS)
    anfis_ranked = _rank_and_select(anfis, ANFIS_COLS)

    top30_ai = ai_ranked.head(30).copy()
    top30_anfis = anfis_ranked.head(30).copy()

    # Combined top50: 25 AI + 25 ANFIS, merged then re-ranked
    ai25 = ai_ranked.head(25).copy()
    ai25["Family"] = "AI"
    ai25["Identifier"] = ai25["Model_Type"].astype(str) + "/" + ai25["Config_ID"].astype(str)
    an25 = anfis_ranked.head(25).copy()
    an25["Family"] = "ANFIS"
    an25["Identifier"] = (an25["MF_Type"].astype(str) + "/" + an25["Method"].astype(str)
                          + "/N=" + an25["N_MFs"].astype(str))
    common_cols = [
        "Family", "Identifier", "Target", "Feature_Set", "Scenario", "NoAnomaly",
        "Dataset", "Val_R2", "Test_R2", "CV_R2_Mean", "CV_R2_Std",
        "Gap_Val_Test", "Performance_Score", "Penalty", "Stability_Bonus",
        "Composite_Score",
    ]
    combined = pd.concat(
        [ai25[[c for c in common_cols if c in ai25.columns]],
         an25[[c for c in common_cols if c in an25.columns]]],
        ignore_index=True,
    ).sort_values("Composite_Score", ascending=False).reset_index(drop=True)
    combined.insert(0, "Rank", np.arange(1, len(combined) + 1))

    mm_top20 = ai_ranked[ai_ranked["Target"].astype(str).str.upper() == "MM"].head(20)
    qm_top20 = ai_ranked[ai_ranked["Target"].astype(str).str.upper() == "QM"].head(20)

    dist = build_distribution(ai, anfis)
    notes = methodology_notes()

    OUT_XLSX.parent.mkdir(parents=True, exist_ok=True)
    print(f"[INFO] Writing {OUT_XLSX}")
    with pd.ExcelWriter(OUT_XLSX, engine="openpyxl") as w:
        ai_ranked.to_excel(w, sheet_name="AI_Ranked_All", index=False)
        anfis_ranked.to_excel(w, sheet_name="ANFIS_Ranked_All", index=False)
        top30_ai.to_excel(w, sheet_name="Top30_AI", index=False)
        top30_anfis.to_excel(w, sheet_name="Top30_ANFIS", index=False)
        combined.to_excel(w, sheet_name="Combined_Top50", index=False)
        mm_top20.to_excel(w, sheet_name="Per_Target_MM_Top20", index=False)
        qm_top20.to_excel(w, sheet_name="Per_Target_QM_Top20", index=False)
        dist.to_excel(w, sheet_name="Composite_Score_Distribution", index=False)
        notes.to_excel(w, sheet_name="Methodology_Notes", index=False)

    # ---- Console verify ----
    print("\n[VERIFY] Summary")
    cs_all = pd.concat([ai["Composite_Score"], anfis["Composite_Score"]])
    print(f"  AI rows kept   : {len(ai_ranked)}")
    print(f"  ANFIS rows kept: {len(anfis_ranked)}")
    print(f"  Composite mean : {cs_all.mean():.4f}")
    print(f"  Composite med  : {cs_all.median():.4f}")
    print(f"  Composite std  : {cs_all.std():.4f}")
    print(f"  Composite max  : {cs_all.max():.4f}")
    print(f"  Composite min  : {cs_all.min():.4f}")
    print(f"  N composite>0.7: {int((cs_all > 0.7).sum())}")
    print("\n[VERIFY] AI Top-3")
    print(top30_ai[["Target", "Model_Type", "Feature_Set", "Composite_Score"]].head(3).to_string(index=False))
    print("\n[VERIFY] ANFIS Top-3")
    print(top30_anfis[["Target", "MF_Type", "Method", "N_MFs", "Composite_Score"]].head(3).to_string(index=False))
    print(f"\n[DONE] Output: {OUT_XLSX}")


if __name__ == "__main__":
    main()
