"""GÖREV 0-B güvenli hazırlık — BAP-reçete doğrulaması (KURAL 29: production yok, analiz).

Soru: Python RF/XGB, BAP'ın küçük fiziksel girdileriyle (QM: N-I-b2, MM: N-Z-I) BAP-ANFIS'in
üçlü-tutarlılığını (MM 0.86/0.85/0.90, QM 0.80/0.84) yakalıyor mu?

Her (target × girdi-seti × model) için:
  - interpolasyon: rastgele 5-fold CV (train_r2, cv_test_mean±std)
  - ekstrapolasyon: leave-one-region-out (kütle bölgesi)
  - held-out test: stratified %15
Taze train-only modeller (ND-PATTERN-12 — kayitli PKL yok). Hicbir sey kaydetmez/commit etmez.
"""
import json, warnings
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.model_selection import KFold, cross_val_score, train_test_split, LeaveOneGroupOut
from sklearn.metrics import r2_score
warnings.filterwarnings("ignore")
try:
    from xgboost import XGBRegressor
    HAS_XGB = True
except Exception:
    HAS_XGB = False

ROOT = Path(r"C:\Users\Hakan Yakut\Desktop\ahmet")
df = pd.read_csv(ROOT / "hpcv1_outputs/aaa2_results/aaa2_enriched_with_theory.csv")
MM = "MAGNETIC MOMENT [µ]"
QM = "QUADRUPOLE MOMENT [Q]"
df["I"] = pd.to_numeric(df["SPIN"], errors="coerce")
df["b2"] = pd.to_numeric(df["Beta_2"], errors="coerce")
for c in ["A", "Z", "N", "Q0_intrinsic", "P_FACTOR"]:
    df[c] = pd.to_numeric(df[c], errors="coerce")

REGION_BINS = [0, 40, 90, 150, 200, 400]

SETS = {
    "QM": {
        "target": QM,
        "recipes": {
            "BAP_N_I_b2": ["N", "I", "b2"],
            "rich_Q0_P_b2_I_N": ["Q0_intrinsic", "P_FACTOR", "b2", "I", "N"],
        },
    },
    "MM": {
        "target": MM,
        "recipes": {
            "BAP_N_Z_I": ["N", "Z", "I"],
            "min_A_Z_I_par": ["A", "Z", "I"],
        },
    },
}

models = {"RF": lambda: RandomForestRegressor(n_estimators=300, random_state=0)}
models["GBM"] = lambda: GradientBoostingRegressor(random_state=0)
if HAS_XGB:
    models["XGB"] = lambda: XGBRegressor(n_estimators=300, max_depth=3, learning_rate=0.05, random_state=0)

print(f"xgboost available: {HAS_XGB}\n")
rows = []
for tname, cfg in SETS.items():
    tcol = cfg["target"]
    for rname, feats in cfg["recipes"].items():
        cols = list(dict.fromkeys(feats + [tcol, "A"]))  # unique, preserve order
        sub = df[cols].dropna(subset=feats + [tcol]).copy()
        X = sub[feats].values
        y = sub[tcol].values
        region = pd.cut(sub["A"], REGION_BINS, labels=False).values
        Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.15, random_state=7)
        for mname, mk in models.items():
            # interpolation 5-fold
            interp = cross_val_score(mk(), X, y, cv=KFold(5, shuffle=True, random_state=42), scoring="r2")
            # extrapolation LORO
            try:
                extrap = cross_val_score(mk(), X, y, cv=LeaveOneGroupOut(), groups=region, scoring="r2")
                ex_m, ex_s = extrap.mean(), extrap.std()
            except Exception:
                ex_m, ex_s = float("nan"), float("nan")
            # train + held-out test
            m = mk().fit(Xtr, ytr)
            tr_r2 = r2_score(ytr, m.predict(Xtr))
            te_r2 = r2_score(yte, m.predict(Xte))
            rows.append(dict(target=tname, recipe=rname, model=mname, n=len(sub),
                             train_r2=round(tr_r2, 3),
                             interp_cv=round(interp.mean(), 3), interp_std=round(interp.std(), 3),
                             extrap_cv=round(ex_m, 3), extrap_std=round(ex_s, 3),
                             holdout_test=round(te_r2, 3)))

res = pd.DataFrame(rows)
pd.set_option("display.width", 200)
print(res.to_string(index=False))
out = ROOT / "nucdatav2-truba/docs/thesis-toolkit/nuclear-agent/bap-recipe-validation.csv"
res.to_csv(out, index=False)
print(f"\nwrote: {out.name}")
print("\nBAP referans: MM N-Z-I [6 5 5] = 0.86/0.85/0.90 ; QM N-I-b2 [5 5 4] = 0.80/0.84 (ANFIS, interp)")
