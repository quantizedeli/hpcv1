#!/usr/bin/env python
"""
FAZ-LOKAL-DENEME -- kucuk-capli yerel test (Kemal direktifi 2026-06-04).

ASIL SORU: Onerilen iyilestirmeler GERCEKTEN ise yariyor mu?
  A) Duzeltilmis veri (nuc_v2) vs orijinal (aaa2)
  B) Stratified mass-region split vs random split

Tasarim (Kemal kararlari):
  - Feature setleri: ODAKLI ~5-6 set (MM=AZS turevleri, QM=N-I-beta2 turevleri + limitli yeni kombo)
  - Robustluk: 3 tohum x 5-fold CV
  - Modeller: RF + XGBoost + GBM (sklearn GradientBoosting)
  - Honest metrik: train+val birlesiminde 5-fold CV, AYRI test seti (test asla CV'ye girmez)
  - Uctuk metrik: cv_R2 (5-fold mean), test_R2, gap=|cv-test|, tohumlar arasi std

Bu script PFAZ kodunu DEGISTIRMEZ. Sadece okur + standalone egitir. Egitim onayi: Kemal.
Cikti: outputs_lokal_deneme/lokal_deneme_sonuc.csv + ozet stdout.
"""
from __future__ import annotations
import sys
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.model_selection import KFold, cross_val_score
from sklearn.metrics import r2_score
from xgboost import XGBRegressor

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "outputs_lokal_deneme"
OUT.mkdir(exist_ok=True)

BASE_COLS = ["NUCLEUS", "A", "Z", "N", "SPIN", "PARITY", "P-factor",
             "Beta_2", "MM", "QM", "Nn", "Np"]
MAGIC = {2, 8, 20, 28, 50, 82, 126}


def load(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path, sep="\t")
    df.columns = BASE_COLS  # rename MAGNETIC/QUADRUPOLE -> MM/QM
    for c in ["A", "Z", "N", "SPIN", "PARITY", "P-factor", "Beta_2", "MM", "QM", "Nn", "Np"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    # turetilmis feature'lar (12 taban sutundan; fizik pipeline'i GEREKMEZ)
    df["magic_n"] = df["N"].isin(MAGIC).astype(int)
    df["magic_p"] = df["Z"].isin(MAGIC).astype(int)
    df["odd_odd"] = ((df["Z"] % 2) * (df["N"] % 2)).astype(int)
    I = df["SPIN"]
    # Bohr-Mottelson tek-parcacik spin faktoru I(2I-1)/((I+1)(2I+3))
    df["bm_spin"] = (I * (2 * I - 1) / ((I + 1) * (2 * I + 3))).replace([np.inf, -np.inf], 0).fillna(0)
    return df


# Odakli feature setleri (kanit: MM=AZS en iyi; QM=N-I-beta2 tutarli/BAP)
FEATURE_SETS = {
    "MM": {
        "AZS":            ["A", "Z", "SPIN"],                          # kanit: en iyi minimal
        "AZNS":           ["A", "Z", "N", "SPIN"],
        "AZS_magic":      ["A", "Z", "SPIN", "magic_n", "magic_p"],
        "AZS_Pfac":       ["A", "Z", "SPIN", "P-factor"],
        "AZS_oddBM":      ["A", "Z", "SPIN", "odd_odd", "bm_spin"],    # limitli yeni kombo
    },
    "QM": {
        "NIB":            ["N", "SPIN", "Beta_2"],                     # BAP recetesi
        "ZNIB":           ["Z", "N", "SPIN", "Beta_2"],
        "NIB_Pfac":       ["N", "SPIN", "Beta_2", "P-factor"],
        "NIB_BM":         ["N", "SPIN", "Beta_2", "bm_spin"],         # limitli yeni kombo
        "NIB_oddmagic":   ["N", "SPIN", "Beta_2", "odd_odd", "magic_n"],
    },
}

SEEDS = [42, 7, 123]


def mass_region(A: float) -> int:
    if A < 70:
        return 0
    if A < 150:
        return 1
    return 2


def stratified_test_idx(df: pd.DataFrame, frac: float, seed: int) -> np.ndarray:
    """Her kutle bolgesinden frac kadar test sec (stratified)."""
    rng = np.random.RandomState(seed)
    test = []
    reg = df["A"].apply(mass_region)
    for r in [0, 1, 2]:
        idx = df.index[reg == r].to_numpy().copy()
        rng.shuffle(idx)
        k = max(1, int(round(len(idx) * frac)))
        test.extend(idx[:k])
    return np.array(sorted(test))


def random_test_idx(df: pd.DataFrame, frac: float, seed: int) -> np.ndarray:
    rng = np.random.RandomState(seed)
    idx = df.index.to_numpy().copy()
    rng.shuffle(idx)
    k = int(round(len(idx) * frac))
    return np.array(sorted(idx[:k]))


def make_models(seed: int) -> dict:
    return {
        "RF":  RandomForestRegressor(n_estimators=300, random_state=seed, n_jobs=-1),
        "XGB": XGBRegressor(n_estimators=300, max_depth=4, learning_rate=0.05,
                            subsample=0.9, colsample_bytree=0.9, random_state=seed,
                            n_jobs=-1, verbosity=0),
        "GBM": GradientBoostingRegressor(n_estimators=300, max_depth=3,
                                         learning_rate=0.05, random_state=seed),
    }


def evaluate(df: pd.DataFrame, target: str, feats: list, split: str,
             seed: int, model_name: str) -> dict | None:
    sub = df.dropna(subset=feats + [target]).copy()
    if len(sub) < 40:
        return None
    sub = sub.reset_index(drop=True)
    test_frac = 0.15
    if split == "stratified":
        test_idx = stratified_test_idx(sub, test_frac, seed)
    else:
        test_idx = random_test_idx(sub, test_frac, seed)
    mask = np.zeros(len(sub), dtype=bool)
    mask[test_idx] = True
    X = sub[feats].to_numpy(dtype=float)
    y = sub[target].to_numpy(dtype=float)
    X_tr, y_tr = X[~mask], y[~mask]
    X_te, y_te = X[mask], y[mask]
    model = make_models(seed)[model_name]
    kf = KFold(n_splits=5, shuffle=True, random_state=seed)
    cv = cross_val_score(model, X_tr, y_tr, cv=kf, scoring="r2", n_jobs=1)
    model.fit(X_tr, y_tr)
    test_r2 = r2_score(y_te, model.predict(X_te))
    cv_r2 = float(np.mean(cv))
    return {"n_train": len(X_tr), "n_test": len(X_te),
            "cv_r2": cv_r2, "test_r2": float(test_r2),
            "gap": abs(cv_r2 - float(test_r2))}


def main():
    datasets = {"aaa2": ROOT / "data" / "aaa2.txt",
                "nuc_v2": ROOT / "data" / "nuc_v2.txt"}
    rows = []
    for dname, dpath in datasets.items():
        df = load(dpath)
        for target in ["MM", "QM"]:
            for fs_name, feats in FEATURE_SETS[target].items():
                for split in ["random", "stratified"]:
                    for model_name in ["RF", "XGB", "GBM"]:
                        per_seed = []
                        for seed in SEEDS:
                            r = evaluate(df, target, feats, split, seed, model_name)
                            if r:
                                per_seed.append(r)
                        if not per_seed:
                            continue
                        cv = np.array([p["cv_r2"] for p in per_seed])
                        te = np.array([p["test_r2"] for p in per_seed])
                        gp = np.array([p["gap"] for p in per_seed])
                        rows.append({
                            "data": dname, "target": target, "feature_set": fs_name,
                            "split": split, "model": model_name,
                            "n_train": per_seed[0]["n_train"], "n_test": per_seed[0]["n_test"],
                            "cv_r2_mean": round(cv.mean(), 4), "cv_r2_std": round(cv.std(), 4),
                            "test_r2_mean": round(te.mean(), 4), "test_r2_std": round(te.std(), 4),
                            "gap_mean": round(gp.mean(), 4),
                        })
                        print(f"[{dname:6s}] {target} {fs_name:12s} {split:10s} {model_name:3s} "
                              f"cv={cv.mean():.3f}+-{cv.std():.3f} test={te.mean():.3f}+-{te.std():.3f} "
                              f"gap={gp.mean():.3f}")
    res = pd.DataFrame(rows)
    out_csv = OUT / "lokal_deneme_sonuc.csv"
    res.to_csv(out_csv, index=False)
    print(f"\n[OK] {len(res)} satir -> {out_csv}")

    # --- A/B ozet: oneriler ise yariyor mu? ---
    print("\n=== A/B OZET (en iyi model/FS uzerinden, hedef bazli) ===")
    for target in ["MM", "QM"]:
        t = res[res.target == target]
        print(f"\n-- {target} --")
        # A: nuc_v2 vs aaa2 (ayni split=stratified, en iyi test_r2)
        for split in ["random", "stratified"]:
            best = (t[t.split == split].sort_values("test_r2_mean", ascending=False)
                    .groupby("data").head(1).set_index("data"))
            if {"aaa2", "nuc_v2"}.issubset(best.index):
                d = best.loc["nuc_v2", "test_r2_mean"] - best.loc["aaa2", "test_r2_mean"]
                print(f"  [VERI/{split:10s}] aaa2 best test={best.loc['aaa2','test_r2_mean']:.3f} "
                      f"({best.loc['aaa2','feature_set']}/{best.loc['aaa2','model']}) | "
                      f"nuc_v2 best test={best.loc['nuc_v2','test_r2_mean']:.3f} "
                      f"({best.loc['nuc_v2','feature_set']}/{best.loc['nuc_v2','model']}) | "
                      f"delta(nuc_v2-aaa2)={d:+.3f}")
        # B: stratified vs random (nuc_v2 uzerinde, gap'e bak)
        for data in ["nuc_v2"]:
            sub = t[t.data == data]
            for split in ["random", "stratified"]:
                ss = sub[sub.split == split]
                if len(ss):
                    print(f"  [SPLIT/{data}/{split:10s}] mean_gap={ss.gap_mean.mean():.3f} "
                          f"best_test={ss.test_r2_mean.max():.3f}")


if __name__ == "__main__":
    main()
