#!/usr/bin/env python
"""
FAZ-LOKAL nn/np ÖN-DENEME (Kemal kararı 2026-06-05).

SORU: Valans-nükleon feature'lari (Nn, Np) baseline'a EKLEYINCE
      MM/QM tahminini iyilestirir mi? (Gecmis 33k havuz zayif gosterdi;
      hizli lokal teyit.)

Tasarim: nuc_v2 × MM+QM × (baseline FS vs nn/np-eklenmis FS) × 2 split
         × 3 model (RF, XGB, CatBoost) × 3 tohum × 5-fold CV.
Az dataset (sadece baseline + nn/np varyanti), hizli karar.

Cikti: outputs_lokal_deneme/nnnp_probe_sonuc.csv + A/B ozet stdout.
Bu script PFAZ kodunu DEGISTIRMEZ.
"""
from __future__ import annotations
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import KFold, cross_val_score
from sklearn.metrics import r2_score
from xgboost import XGBRegressor
from catboost import CatBoostRegressor

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "outputs_lokal_deneme"
OUT.mkdir(exist_ok=True)
BASE_COLS = ["NUCLEUS", "A", "Z", "N", "SPIN", "PARITY", "P-factor",
             "Beta_2", "MM", "QM", "Nn", "Np"]
SEEDS = [42, 7, 123]


def load(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path, sep="\t")
    df.columns = BASE_COLS
    for c in BASE_COLS[1:]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    return df


# baseline (kanitli) vs nn/np-eklenmis (probe)
PROBE = {
    "MM": {
        "AZS_base":   ["A", "Z", "SPIN"],
        "AZS_nnnp":   ["A", "Z", "SPIN", "Nn", "Np"],
    },
    "QM": {
        "ZNIB_base":  ["Z", "N", "SPIN", "Beta_2"],
        "ZNIB_nnnp":  ["Z", "N", "SPIN", "Beta_2", "Nn", "Np"],
    },
}


def mass_region(A):
    return 0 if A < 70 else (1 if A < 150 else 2)


def test_idx(df, frac, seed, split):
    rng = np.random.RandomState(seed)
    if split == "stratified":
        reg = df["A"].apply(mass_region)
        out = []
        for r in [0, 1, 2]:
            idx = df.index[reg == r].to_numpy().copy()
            rng.shuffle(idx)
            out.extend(idx[:max(1, int(round(len(idx) * frac)))])
        return np.array(sorted(out))
    idx = df.index.to_numpy().copy()
    rng.shuffle(idx)
    return np.array(sorted(idx[:int(round(len(idx) * frac))]))


def models(seed):
    return {
        "RF":  RandomForestRegressor(n_estimators=300, random_state=seed, n_jobs=-1),
        "XGB": XGBRegressor(n_estimators=300, max_depth=4, learning_rate=0.05,
                            subsample=0.9, colsample_bytree=0.9, random_state=seed,
                            n_jobs=-1, verbosity=0),
        "CatBoost": CatBoostRegressor(iterations=300, depth=6, learning_rate=0.05,
                                      random_seed=seed, verbose=0, allow_writing_files=False),
    }


def evaluate(df, target, feats, split, seed, mname):
    sub = df.dropna(subset=feats + [target]).reset_index(drop=True)
    if len(sub) < 40:
        return None
    ti = test_idx(sub, 0.15, seed, split)
    mask = np.zeros(len(sub), dtype=bool); mask[ti] = True
    X = sub[feats].to_numpy(float); y = sub[target].to_numpy(float)
    m = models(seed)[mname]
    kf = KFold(n_splits=5, shuffle=True, random_state=seed)
    cv = cross_val_score(m, X[~mask], y[~mask], cv=kf, scoring="r2", n_jobs=1)
    m.fit(X[~mask], y[~mask])
    te = r2_score(y[mask], m.predict(X[mask]))
    return float(np.mean(cv)), float(te)


def main():
    df = load(ROOT / "data" / "nuc_v2.txt")
    rows = []
    for target in ["MM", "QM"]:
        for fs_name, feats in PROBE[target].items():
            for split in ["random", "stratified"]:
                for mname in ["RF", "XGB", "CatBoost"]:
                    res = [evaluate(df, target, feats, split, s, mname) for s in SEEDS]
                    res = [r for r in res if r]
                    if not res:
                        continue
                    cv = np.array([r[0] for r in res]); te = np.array([r[1] for r in res])
                    rows.append({"target": target, "fs": fs_name, "split": split, "model": mname,
                                 "cv_r2": round(cv.mean(), 4), "cv_std": round(cv.std(), 4),
                                 "test_r2": round(te.mean(), 4), "test_std": round(te.std(), 4)})
                    print(f"{target} {fs_name:11s} {split:10s} {mname:8s} "
                          f"cv={cv.mean():.3f} test={te.mean():.3f}+-{te.std():.3f}")
    res = pd.DataFrame(rows)
    res.to_csv(OUT / "nnnp_probe_sonuc.csv", index=False)
    print(f"\n[OK] {len(res)} satir -> {OUT/'nnnp_probe_sonuc.csv'}")

    print("\n=== nn/np A/B: baseline vs +Nn,Np (random split, en iyi model) ===")
    for target in ["MM", "QM"]:
        t = res[(res.target == target) & (res.split == "random")]
        base = t[t.fs.str.endswith("_base")]["test_r2"].max()
        nnnp = t[t.fs.str.endswith("_nnnp")]["test_r2"].max()
        verdict = "FAYDALI" if nnnp - base > 0.01 else ("ZARARSIZ" if nnnp - base > -0.01 else "DUSURUYOR")
        print(f"  {target}: baseline={base:.3f}  +nn/np={nnnp:.3f}  delta={nnnp-base:+.3f}  -> {verdict}")


if __name__ == "__main__":
    main()
