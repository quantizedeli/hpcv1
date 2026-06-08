"""
anfis_fair_comparison.py
ANFIS modelleri icin adil MF x method karsilastirmasi.
EGITIM YOK, DATASET URETIMI YOK -- sadece okuma + analiz.
KURAL: Emoji/Unicode yok (Windows konsol). pathlib.Path kullan.
"""
import pandas as pd
from pathlib import Path

# --- Yollar ---
REPO_ROOT = Path(__file__).resolve().parent.parent
CSV_IN = REPO_ROOT / "docs/thesis-toolkit/nuclear-agent/anfis-gercek-envanteri.csv"
OUT_DIR = REPO_ROOT / "docs/thesis-toolkit/nuclear-agent"
PIVOT_CSV = OUT_DIR / "anfis-mf-method-pivot.csv"
SONUC_MD = OUT_DIR / "anfis-fair-comparison-SONUC.md"

print(f"[OK] Girdi: {CSV_IN}")
df = pd.read_csv(CSV_IN)
print(f"[OK] Satirlar: {len(df)}, Kolonlar: {list(df.columns)}")

# Saglama: beklenen kolonlar
required = {"dataset","target","mf","method","n_inputs","n_rules","feats",
            "train","val","test","source","gap3"}
assert required.issubset(df.columns), f"[HATA] Eksik kolon: {required - set(df.columns)}"

# Kati-tutarli flag
df["strict"] = (df["gap3"] < 0.15) & (df["test"] > 0.5)

# ===========================================================
# MADDE 1: MF x method pivot, hedef bazinda
# ===========================================================
rows = []
for target in ["MM", "QM"]:
    sub = df[df["target"] == target]
    for mf in ["gaussian", "bell"]:
        for method in ["grid", "subclust"]:
            cell = sub[(sub["mf"] == mf) & (sub["method"] == method)]
            n = len(cell)
            if n == 0:
                rows.append(dict(target=target, mf=mf, method=method,
                                 n_model=0, test_median=None, test_max=None, test_min=None,
                                 gap3_median=None, strict_count=0))
                continue
            rows.append(dict(
                target=target, mf=mf, method=method,
                n_model=n,
                test_median=round(cell["test"].median(), 4),
                test_max=round(cell["test"].max(), 4),
                test_min=round(cell["test"].min(), 4),
                gap3_median=round(cell["gap3"].median(), 4),
                strict_count=int(cell["strict"].sum()),
            ))

pivot_df = pd.DataFrame(rows)
pivot_df.to_csv(PIVOT_CSV, index=False)
print(f"[OK] Pivot CSV yazildi: {PIVOT_CSV}")

# ===========================================================
# MADDE 2: bell vs gaussian ADIL eslestirme
# ===========================================================
def paired_mf(df_sub, target_label):
    """Ayni (dataset x method) icinde hem bell hem gaussian varsa cift say."""
    pairs = []
    grp = df_sub.groupby(["dataset", "method"])
    for (ds, meth), g in grp:
        g_gauss = g[g["mf"] == "gaussian"]
        g_bell = g[g["mf"] == "bell"]
        if len(g_gauss) == 0 or len(g_bell) == 0:
            continue
        # Birden fazla satir olabilir (farkli n_rules); her kombinasyonu cift say
        for _, rg in g_gauss.iterrows():
            for _, rb in g_bell.iterrows():
                delta_test = rg["test"] - rb["test"]  # gaussian - bell
                delta_gap3 = rg["gap3"] - rb["gap3"]
                pairs.append(dict(
                    target=target_label, dataset=ds, method=meth,
                    gauss_test=rg["test"], bell_test=rb["test"],
                    delta_test=delta_test,
                    gauss_gap3=rg["gap3"], bell_gap3=rb["gap3"],
                    delta_gap3=delta_gap3,
                ))
    return pd.DataFrame(pairs)

mf_pairs_all = []
mf_summary = {}
for target in ["MM", "QM"]:
    sub = df[df["target"] == target]
    pairs = paired_mf(sub, target)
    mf_pairs_all.append(pairs)
    if len(pairs) == 0:
        mf_summary[target] = {"n_pairs": 0}
        continue
    gauss_wins = int((pairs["delta_test"] > 0.02).sum())
    bell_wins = int((pairs["delta_test"] < -0.02).sum())
    tie = int((pairs["delta_test"].abs() <= 0.02).sum())
    mf_summary[target] = {
        "n_pairs": len(pairs),
        "gauss_wins": gauss_wins,
        "bell_wins": bell_wins,
        "tie": tie,
        "avg_delta_test": round(pairs["delta_test"].mean(), 4),
        "avg_delta_gap3": round(pairs["delta_gap3"].mean(), 4),
    }
    print(f"[MF-PAIR][{target}] n_cift={len(pairs)}, gaussian_kazandi={gauss_wins}, "
          f"bell_kazandi={bell_wins}, berabere={tie}, "
          f"ort_delta_test={mf_summary[target]['avg_delta_test']:.4f}")

# ===========================================================
# MADDE 3: grid vs subclust ADIL eslestirme
# ===========================================================
def paired_method(df_sub, target_label):
    """Ayni (dataset x mf) icinde hem grid hem subclust varsa cift say."""
    pairs = []
    grp = df_sub.groupby(["dataset", "mf"])
    for (ds, mf), g in grp:
        g_grid = g[g["method"] == "grid"]
        g_sub = g[g["method"] == "subclust"]
        if len(g_grid) == 0 or len(g_sub) == 0:
            continue
        for _, rg in g_grid.iterrows():
            for _, rs in g_sub.iterrows():
                delta_test = rg["test"] - rs["test"]  # grid - subclust
                delta_gap3 = rg["gap3"] - rs["gap3"]
                pairs.append(dict(
                    target=target_label, dataset=ds, mf=mf,
                    grid_test=rg["test"], sub_test=rs["test"],
                    delta_test=delta_test,
                    grid_gap3=rg["gap3"], sub_gap3=rs["gap3"],
                    delta_gap3=delta_gap3,
                ))
    return pd.DataFrame(pairs)

meth_pairs_all = []
meth_summary = {}
for target in ["MM", "QM"]:
    sub = df[df["target"] == target]
    pairs = paired_method(sub, target)
    meth_pairs_all.append(pairs)
    if len(pairs) == 0:
        meth_summary[target] = {"n_pairs": 0}
        continue
    grid_wins = int((pairs["delta_test"] > 0.02).sum())
    sub_wins = int((pairs["delta_test"] < -0.02).sum())
    tie = int((pairs["delta_test"].abs() <= 0.02).sum())
    meth_summary[target] = {
        "n_pairs": len(pairs),
        "grid_wins": grid_wins,
        "sub_wins": sub_wins,
        "tie": tie,
        "avg_delta_test": round(pairs["delta_test"].mean(), 4),
        "avg_delta_gap3": round(pairs["delta_gap3"].mean(), 4),
    }
    print(f"[METHOD-PAIR][{target}] n_cift={len(pairs)}, grid_kazandi={grid_wins}, "
          f"subclust_kazandi={sub_wins}, berabere={tie}, "
          f"ort_delta_test={meth_summary[target]['avg_delta_test']:.4f}")

# ===========================================================
# MADDE 4: En iyi config'ler, hedef bazinda
# ===========================================================
top_cols = ["dataset","feats","mf","method","n_rules","train","val","test","gap3"]

best = {}
for target in ["MM", "QM"]:
    sub = df[df["target"] == target].copy()
    # 4a: kati-tutarli
    strict_sub = sub[sub["strict"]].sort_values("test", ascending=False)
    top10_strict = strict_sub[top_cols].head(10)
    # 4b: test>0.5 (esnek gap)
    flex_sub = sub[sub["test"] > 0.5].sort_values("test", ascending=False)
    top10_flex = flex_sub[top_cols].head(10)
    best[target] = {"strict": top10_strict, "flex": top10_flex}
    print(f"[BEST][{target}] strict_count_total={len(strict_sub)}, "
          f"flex_count_total={len(flex_sub)}")
    if len(top10_strict) > 0:
        top3 = top10_strict.head(3)
        for i, (_, row) in enumerate(top3.iterrows()):
            print(f"  [{target}] top{i+1}_strict: mf={row['mf']}, method={row['method']}, "
                  f"n_rules={row['n_rules']}, test={row['test']:.4f}, gap3={row['gap3']:.4f}, "
                  f"feats={row['feats'][:40]}")

# ===========================================================
# MARKDOWN RAPOR
# ===========================================================
lines = []
lines.append("# ANFIS MF x Method Adil Karsilastirma Raporu")
lines.append("")
lines.append("**Kaynak:** anfis-gercek-envanteri.csv")
lines.append(f"**Toplam model:** {len(df)}")
lines.append(f"**MM:** {len(df[df['target']=='MM'])}, **QM:** {len(df[df['target']=='QM'])}")
lines.append("")

# --- Madde 1 ---
lines.append("## 1. MF x Method Pivot (hedef bazinda)")
lines.append("")
lines.append("| target | mf | method | n_model | test_medyan | test_maks | test_min | gap3_medyan | kati_tutarli |")
lines.append("|--------|-----|--------|---------|------------|----------|---------|------------|-------------|")
for _, r in pivot_df.iterrows():
    lines.append(f"| {r['target']} | {r['mf']} | {r['method']} | {r['n_model']} | "
                 f"{r['test_median']} | {r['test_max']} | {r['test_min']} | "
                 f"{r['gap3_median']} | {r['strict_count']} |")
lines.append("")
lines.append("*kati_tutarli: gap3<0.15 VE test>0.5*")
lines.append("")

# --- Madde 2 ---
lines.append("## 2. bell vs gaussian Adil Eslestirme (paired)")
lines.append("")
lines.append("Eslestirme kriteri: ayni (dataset x method) icinde hem bell hem gaussian modeli olan satirlar.")
lines.append("")
lines.append("| target | n_cift | gaussian_kazandi | bell_kazandi | berabere | ort_delta_test(G-B) | ort_delta_gap3(G-B) |")
lines.append("|--------|--------|-----------------|-------------|---------|---------------------|---------------------|")
for target in ["MM", "QM"]:
    s = mf_summary.get(target, {})
    if s.get("n_pairs", 0) == 0:
        lines.append(f"| {target} | 0 | - | - | - | - | - |")
    else:
        lines.append(f"| {target} | {s['n_pairs']} | {s['gauss_wins']} | {s['bell_wins']} | "
                     f"{s['tie']} | {s['avg_delta_test']} | {s['avg_delta_gap3']} |")
lines.append("")
lines.append("*delta pozitif => gaussian daha iyi; |delta|<=0.02 berabere sayildi*")
lines.append("")

# --- Madde 3 ---
lines.append("## 3. grid vs subclust Adil Eslestirme (paired)")
lines.append("")
lines.append("Eslestirme kriteri: ayni (dataset x mf) icinde hem grid hem subclust modeli olan satirlar.")
lines.append("")
lines.append("| target | n_cift | grid_kazandi | subclust_kazandi | berabere | ort_delta_test(Grid-Sub) | ort_delta_gap3(Grid-Sub) |")
lines.append("|--------|--------|-------------|-----------------|---------|--------------------------|--------------------------|")
for target in ["MM", "QM"]:
    s = meth_summary.get(target, {})
    if s.get("n_pairs", 0) == 0:
        lines.append(f"| {target} | 0 | - | - | - | - | - |")
    else:
        lines.append(f"| {target} | {s['n_pairs']} | {s['grid_wins']} | {s['sub_wins']} | "
                     f"{s['tie']} | {s['avg_delta_test']} | {s['avg_delta_gap3']} |")
lines.append("")
lines.append("*delta pozitif => grid daha iyi; |delta|<=0.02 berabere sayildi*")
lines.append("")

# --- Madde 4 ---
lines.append("## 4. En Iyi Konfigurasyonlar (hedef bazinda)")
lines.append("")

for target in ["MM", "QM"]:
    lines.append(f"### {target}")
    lines.append("")
    lines.append(f"#### 4a. Kati-tutarli (gap3<0.15 & test>0.5) -- top 10")
    lines.append("")
    strict_df = best[target]["strict"]
    if len(strict_df) == 0:
        lines.append("*Kati-tutarli model yok.*")
    else:
        lines.append("| dataset | feats | mf | method | n_rules | train | val | test | gap3 |")
        lines.append("|---------|-------|----|--------|---------|-------|-----|------|------|")
        for _, row in strict_df.iterrows():
            feats_short = row["feats"][:35] + "..." if len(str(row["feats"])) > 35 else row["feats"]
            lines.append(f"| {row['dataset'][:45]} | {feats_short} | {row['mf']} | {row['method']} | "
                         f"{row['n_rules']} | {row['train']:.4f} | {row['val']:.4f} | "
                         f"{row['test']:.4f} | {row['gap3']:.4f} |")
    lines.append("")

    lines.append(f"#### 4b. Yuksek-test (test>0.5, gap esnek) -- top 10")
    lines.append("")
    flex_df = best[target]["flex"]
    if len(flex_df) == 0:
        lines.append("*test>0.5 model yok.*")
    else:
        lines.append("| dataset | feats | mf | method | n_rules | train | val | test | gap3 |")
        lines.append("|---------|-------|----|--------|---------|-------|-----|------|------|")
        for _, row in flex_df.iterrows():
            feats_short = row["feats"][:35] + "..." if len(str(row["feats"])) > 35 else row["feats"]
            lines.append(f"| {row['dataset'][:45]} | {feats_short} | {row['mf']} | {row['method']} | "
                         f"{row['n_rules']} | {row['train']:.4f} | {row['val']:.4f} | "
                         f"{row['test']:.4f} | {row['gap3']:.4f} |")
    lines.append("")

lines.append("---")
lines.append("*Rapor otomatik uretildi: anfis_fair_comparison.py*")

with open(SONUC_MD, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print(f"[OK] Sonuc MD yazildi: {SONUC_MD}")
print("[DONE] Tum ciktilar uretildi.")
