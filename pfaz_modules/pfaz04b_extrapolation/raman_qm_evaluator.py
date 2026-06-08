# -*- coding: utf-8 -*-
"""
raman_qm_evaluator.py
======================
Raman 2001 deformasyon feature'i (beta2_raman) ile dis QM testi.

Arka plan:
  - raman_deformation.csv: even-even Z=58-96, A=140-250, Table I'den cikarildi.
  - beta2_raman(Z,N): bir (Z,N) cekirdek icin en yakin even-even komsuların
    Raman beta2 mesafe-agirlikli ortalamasi.
  - Yeni feature set: AZSB2R  = [A, Z, SPIN, beta2_raman]
                      AZSBMSB2R = [A, Z, SPIN, bm_spin, beta2_raman]
  - Dis QM testini ham setler + yeni setler ile karsilastirir.

USAGE:
  python -m pfaz_modules.pfaz04b_extrapolation.raman_qm_evaluator
  python -m pfaz_modules.pfaz04b_extrapolation.raman_qm_evaluator --quick
  python -m pfaz_modules.pfaz04b_extrapolation.raman_qm_evaluator --output-dir /path

Cikti:
  <output_dir>/external_extrapolation/raman_qm_report.xlsx
"""

import sys
import json
import logging
import argparse
import time
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("raman_qm_eval")

_THIS_FILE = Path(__file__).resolve()
PROJECT_ROOT = _THIS_FILE.parent.parent.parent

RAMAN_QM_EVALUATOR_AVAILABLE = True

# ---------------------------------------------------------------------------
# Trainer imports (optional)
# ---------------------------------------------------------------------------
try:
    from pfaz_modules.pfaz02_ai_training.parallel_ai_trainer import (
        RandomForestTrainer,
        XGBoostTrainer,
        CatBoostTrainer,
        XGBOOST_AVAILABLE,
        CATBOOST_AVAILABLE,
    )
    TRAINERS_AVAILABLE = True
except Exception as _e:
    TRAINERS_AVAILABLE = False
    RandomForestTrainer = XGBoostTrainer = CatBoostTrainer = None
    XGBOOST_AVAILABLE = CATBOOST_AVAILABLE = False
    logger.warning(f"[IMPORT] Trainer import failed: {_e}")


# ---------------------------------------------------------------------------
# Raman beta2 lookup and neighbor interpolation
# ---------------------------------------------------------------------------

class RamanBeta2Lookup:
    """
    Provides beta2_raman for any (Z, N) via distance-weighted
    interpolation from Raman 2001 even-even neighbors.

    Only even-even nuclei are in the Raman table; for odd-A / odd-odd
    nuclei we use the nearest even-even neighbors in Z and N space.
    """

    def __init__(self, csv_path: Path):
        df = pd.read_csv(csv_path)
        # Keep only rows with valid beta2
        df = df[df["beta2"].notna()].copy()
        # Store as numpy arrays for fast lookup
        self._Z = df["Z"].values.astype(int)
        self._N = df["N"].values.astype(int)
        self._beta2 = df["beta2"].values.astype(float)
        logger.info(
            f"[Raman] Loaded {len(df)} even-even nuclei with beta2 "
            f"(Z={self._Z.min()}-{self._Z.max()})"
        )

    def get_beta2(self, Z: int, N: int, max_dz: int = 4, max_dn: int = 4) -> float:
        """
        Distance-weighted beta2 from nearby even-even neighbors.
        Only even-even (Zt, Nt) candidates within |dZ|<=max_dz, |dN|<=max_dn.
        Weights: w = 1 / (dZ^2 + dN^2).  Returns NaN if no neighbors found.
        """
        # Find the nearest even Z values to Z (could be Z itself if even, or Z+/-1 if odd)
        # Then enumerate even neighbors within the window
        Z_start = Z if Z % 2 == 0 else Z - 1  # nearest lower even Z
        N_start = N if N % 2 == 0 else N - 1  # nearest lower even N

        Z_targets = []
        N_targets = []
        for Zt in range(Z_start - max_dz, Z_start + max_dz + 1, 2):
            if Zt < 2:
                continue
            for Nt in range(N_start - max_dn, N_start + max_dn + 1, 2):
                if Nt < 2:
                    continue
                Z_targets.append(Zt)
                N_targets.append(Nt)

        weights = []
        values = []
        for Zt, Nt in zip(Z_targets, N_targets):
            mask = (self._Z == Zt) & (self._N == Nt)
            if mask.any():
                b2 = float(self._beta2[mask][0])
                dz = abs(Zt - Z)
                dn = abs(Nt - N)
                dist2 = dz * dz + dn * dn
                w = 1.0 / max(dist2, 0.01)  # 0.01 guard: avoid div-by-zero at dist=0
                weights.append(w)
                values.append(b2)

        if not weights:
            return float("nan")
        weights = np.array(weights)
        values = np.array(values)
        return float(np.sum(weights * values) / np.sum(weights))


# ---------------------------------------------------------------------------
# Feature engineering
# ---------------------------------------------------------------------------

def _bm_spin(spin_series: pd.Series) -> pd.Series:
    I = spin_series.astype(float)
    num = I * (2.0 * I - 1.0)
    den = (I + 1.0) * (2.0 * I + 3.0)
    res = num / den
    return res.replace([np.inf, -np.inf], np.nan).fillna(0.0)


def add_beta2_raman(df: pd.DataFrame, lookup: RamanBeta2Lookup) -> pd.DataFrame:
    """Add 'beta2_raman' column to df using lookup for each (Z, N) row."""
    df = df.copy()
    df["beta2_raman"] = df.apply(
        lambda r: lookup.get_beta2(int(r["Z"]), int(r["N"])),
        axis=1,
    )
    return df


# Base feature sets (from existing evaluator)
BASE_FEATURE_SETS = {
    "AZS":    ["A", "Z", "SPIN"],
    "AZNS":   ["A", "Z", "N", "SPIN"],
    "AZSBMS": ["A", "Z", "SPIN", "bm_spin"],
}

# New feature sets with beta2_raman
RAMAN_FEATURE_SETS = {
    "AZSB2R":     ["A", "Z", "SPIN", "beta2_raman"],
    "AZSBMSB2R":  ["A", "Z", "SPIN", "bm_spin", "beta2_raman"],
}

ALL_FEATURE_SETS = {**BASE_FEATURE_SETS, **RAMAN_FEATURE_SETS}


def _build_features(df: pd.DataFrame, feature_set: str) -> tuple:
    """
    Returns (X, valid_mask) -- rows with NaN in any feature are dropped.
    valid_mask is a boolean array of shape (len(df),).
    """
    cols = ALL_FEATURE_SETS[feature_set]
    w = df.copy()
    if "bm_spin" in cols:
        w["bm_spin"] = _bm_spin(w["SPIN"])
    sub = w[cols].copy()
    valid = sub.notna().all(axis=1)
    return sub[valid].values.astype(float), valid.values


# ---------------------------------------------------------------------------
# Data loaders (reuse from ensdf_external_qm_evaluator logic)
# ---------------------------------------------------------------------------

def load_nucv2_qm_train(data_path: Path) -> pd.DataFrame:
    df = pd.read_csv(data_path, sep="\t", encoding="utf-8", on_bad_lines="skip")
    df.columns = [c.strip() for c in df.columns]
    qm_col = next(
        (c for c in df.columns if "QUADRUPOLE" in c.upper() and "MOMENT" in c.upper()), None
    )
    if qm_col is None:
        raise KeyError(f"QM column not found. Columns: {list(df.columns)}")
    df = df[["A", "Z", "N", "SPIN", qm_col]].copy()
    df.rename(columns={qm_col: "QM_target"}, inplace=True)
    for col in ["A", "Z", "N", "SPIN", "QM_target"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df[df["QM_target"].notna() & (df["QM_target"] != 0.0) & df["SPIN"].notna()]
    return df.reset_index(drop=True)


def load_ensdf_external_qm(ensdf_csv: Path, train_df: pd.DataFrame) -> dict:
    df = pd.read_csv(ensdf_csv, encoding="utf-8")
    if "z" in df.columns and "Z" not in df.columns:
        df.rename(columns={"z": "Z"}, inplace=True)
    for col in ["A", "Z", "N", "SPIN", "QM"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df[df["QM"].notna() & (df["QM"] != 0.0) & df["SPIN"].notna()].copy()
    train_keys = set(zip(train_df["Z"].astype(int), train_df["A"].astype(int)))
    mask_overlap = df.apply(lambda r: (int(r["Z"]), int(r["A"])) in train_keys, axis=1)
    df_ext = df[~mask_overlap].copy().rename(columns={"QM": "QM_target"})
    df_ext = df_ext[["A", "Z", "N", "SPIN", "QM_target", "nucleus_type"]].copy()
    sa = df_ext[df_ext["nucleus_type"] == "odd-A"].copy()
    sb = df_ext[(df_ext["nucleus_type"] == "odd-A") & (df_ext["A"] >= 150)].copy()
    logger.info(f"[ENSDF] stratum_a n={len(sa)}, stratum_b n={len(sb)}")
    return {
        "stratum_a": sa.reset_index(drop=True),
        "stratum_b": sb.reset_index(drop=True),
    }


# ---------------------------------------------------------------------------
# Config loader
# ---------------------------------------------------------------------------

def load_top_configs(config_path: Path, quick: bool = False) -> dict:
    try:
        with open(config_path, encoding="utf-8") as f:
            raw = json.load(f)
        configs = raw.get("configs", raw) if isinstance(raw, dict) and "configs" in raw else raw
        if isinstance(configs, dict):
            configs = list(configs.values())
    except Exception as e:
        logger.warning(f"[CONFIG] Failed: {e}; using defaults")
        configs = []

    norm = {
        "RF": "RandomForest", "XGBoost": "XGBoost", "XGB": "XGBoost",
        "CatBoost": "CatBoost", "CB": "CatBoost", "RandomForest": "RandomForest",
    }
    grouped = {}
    for c in configs:
        mt = norm.get(c.get("model_type", ""), c.get("model_type", ""))
        if mt in ("RandomForest", "XGBoost", "CatBoost"):
            grouped.setdefault(mt, []).append(c)

    n_max = 1 if quick else 2
    result = {mt: cfgs[:n_max] for mt, cfgs in grouped.items()}
    if "RandomForest" not in result:
        result["RandomForest"] = [{"id": "RF_default", "model_type": "RF",
                                   "n_estimators": 200, "max_depth": None}]
    if "XGBoost" not in result:
        result["XGBoost"] = [{"id": "XGB_default", "model_type": "XGBoost",
                              "n_estimators": 100, "learning_rate": 0.1, "max_depth": 4}]
    return result


# ---------------------------------------------------------------------------
# Trainer factory
# ---------------------------------------------------------------------------

def _make_trainer(model_type: str, cfg: dict, out_dir: Path):
    if not TRAINERS_AVAILABLE:
        return None
    try:
        if model_type == "RandomForest":
            return RandomForestTrainer(config=cfg, output_dir=out_dir)
        elif model_type == "XGBoost":
            if not XGBOOST_AVAILABLE:
                return None
            return XGBoostTrainer(config=cfg, output_dir=out_dir, gpu_enabled=False)
        elif model_type == "CatBoost":
            if not CATBOOST_AVAILABLE:
                return None
            return CatBoostTrainer(config=cfg, output_dir=out_dir)
    except Exception as e:
        logger.warning(f"[TRAINER] {model_type}: {e}")
    return None


# ---------------------------------------------------------------------------
# Core evaluator
# ---------------------------------------------------------------------------

class RamanQMEvaluator:
    """
    Dis QM testi: ham feature setler vs beta2_raman'li setler karsilastirmasi.
    """

    def __init__(self, output_dir: Path, quick: bool = False):
        self.output_dir = Path(output_dir)
        self.quick = quick
        self.results_dir = self.output_dir / "external_extrapolation"
        self.results_dir.mkdir(parents=True, exist_ok=True)

    def run(self) -> dict:
        t0 = time.time()

        data_path = PROJECT_ROOT / "data" / "nuc_v2.txt"
        ensdf_csv = PROJECT_ROOT / "docs" / "research" / "ensdf_moments.csv"
        raman_csv = PROJECT_ROOT / "docs" / "research" / "raman_deformation.csv"
        config_path = (
            PROJECT_ROOT / "pfaz_modules" / "pfaz02_ai_training" / "training_configs_20.json"
        )

        for p, name in [(data_path, "aaa2.txt"), (ensdf_csv, "ensdf_moments.csv"),
                        (raman_csv, "raman_deformation.csv")]:
            if not p.exists():
                raise FileNotFoundError(f"{name} not found: {p}")

        # -- Step 1: Load Raman lookup
        logger.info("[STEP 1] Loading Raman beta2 lookup")
        raman_lookup = RamanBeta2Lookup(raman_csv)

        # -- Step 2: Load training data
        logger.info("[STEP 2] Loading nuc_v2 QM training data")
        train_df = load_nucv2_qm_train(data_path)

        # Add beta2_raman to training set
        train_df = add_beta2_raman(train_df, raman_lookup)
        n_train_b2r = train_df["beta2_raman"].notna().sum()
        logger.info(
            f"  Train: {len(train_df)} rows, {n_train_b2r} with beta2_raman "
            f"({len(train_df) - n_train_b2r} NaN)"
        )

        # -- Step 3: Load ENSDF external test strata
        logger.info("[STEP 3] Loading ENSDF external QM test strata")
        strata_data = load_ensdf_external_qm(ensdf_csv, train_df)
        stratum_a = add_beta2_raman(strata_data["stratum_a"], raman_lookup)
        stratum_b = add_beta2_raman(strata_data["stratum_b"], raman_lookup)

        # Report coverage
        def _b2r_coverage(df, name):
            total = len(df)
            has = df["beta2_raman"].notna().sum()
            logger.info(f"  [{name}] beta2_raman coverage: {has}/{total} "
                        f"({100*has/total:.1f}% if total>0)")

        _b2r_coverage(stratum_a, "stratum_a")
        _b2r_coverage(stratum_b, "stratum_b")

        # -- Step 4: Load model configs
        logger.info("[STEP 4] Loading model configs")
        top_configs = load_top_configs(config_path, quick=self.quick)

        if self.quick:
            feature_sets_to_run = ["AZS", "AZSB2R"]
        else:
            feature_sets_to_run = list(ALL_FEATURE_SETS.keys())

        strata = {
            "stratum_a_odd_A_all":  stratum_a,
            "stratum_b_odd_A_A150": stratum_b,
        }

        rows = []
        dummy_dir = self.results_dir / "_tmp_raman_qm_models"
        dummy_dir.mkdir(exist_ok=True)

        logger.info("[STEP 5] Training + evaluation")
        y_train_all = train_df["QM_target"].values.astype(float)
        n_train = len(train_df)

        for fs in feature_sets_to_run:
            X_train_full, valid_train = _build_features(train_df, fs)
            y_train_fs = y_train_all[valid_train]
            n_tr_fs = len(y_train_fs)
            if n_tr_fs < 10:
                logger.warning(f"  [{fs}] Only {n_tr_fs} valid train rows, skip")
                continue

            n_val = max(1, int(0.2 * n_tr_fs))
            X_tr = X_train_full[:-n_val]
            y_tr = y_train_fs[:-n_val]
            X_val = X_train_full[-n_val:]
            y_val = y_train_fs[-n_val:]

            for model_type, cfgs in top_configs.items():
                for cfg in cfgs:
                    config_id = cfg.get("id", f"{model_type}_default")
                    try:
                        trainer = _make_trainer(model_type, cfg, dummy_dir)
                        if trainer is None:
                            logger.warning(f"  [{model_type}] not available, skip")
                            continue
                        trainer.train(X_tr, y_tr, X_val, y_val)

                        for sname, sdf in strata.items():
                            if len(sdf) == 0:
                                continue
                            X_test, valid_test = _build_features(sdf, fs)
                            y_test = sdf["QM_target"].values[valid_test].astype(float)
                            n_test_valid = len(y_test)
                            n_test_nan = (~valid_test).sum()

                            if n_test_valid < 2:
                                logger.warning(
                                    f"  [{sname}|{fs}] only {n_test_valid} valid test rows, skip"
                                )
                                continue

                            y_pred = trainer.predict(X_test)
                            r2 = float(r2_score(y_test, y_pred))
                            rmse = float(np.sqrt(mean_squared_error(y_test, y_pred)))
                            mae = float(mean_absolute_error(y_test, y_pred))

                            logger.info(
                                f"  [{sname}|{fs}|{model_type}] "
                                f"n_test={n_test_valid}(+{n_test_nan}NaN) "
                                f"R2={r2:.4f} RMSE={rmse:.4f} MAE={mae:.4f}"
                            )
                            rows.append({
                                "stratum":      sname,
                                "feature_set":  fs,
                                "is_raman_set": fs in RAMAN_FEATURE_SETS,
                                "model_type":   model_type,
                                "config_id":    config_id,
                                "n_train_used": n_tr_fs,
                                "n_test":       n_test_valid,
                                "n_test_nan":   n_test_nan,
                                "R2":    r2,
                                "RMSE":  rmse,
                                "MAE":   mae,
                            })

                    except Exception as e:
                        logger.warning(f"  [{model_type}|{fs}|{config_id}] FAILED: {e}")
                        for sname in strata:
                            rows.append({
                                "stratum":      sname,
                                "feature_set":  fs,
                                "is_raman_set": fs in RAMAN_FEATURE_SETS,
                                "model_type":   model_type,
                                "config_id":    config_id,
                                "n_train_used": n_tr_fs,
                                "n_test":       np.nan,
                                "n_test_nan":   np.nan,
                                "R2":   np.nan,
                                "RMSE": np.nan,
                                "MAE":  np.nan,
                            })

        elapsed = time.time() - t0

        # -- Step 6: Write reports
        logger.info("[STEP 6] Writing reports")
        df_results = pd.DataFrame(rows)

        if not df_results.empty:
            # Build summary: mean R2 by stratum+feature_set+model
            summary = (
                df_results.groupby(["stratum", "feature_set", "model_type"])["R2"]
                .mean()
                .reset_index()
                .rename(columns={"R2": "mean_R2"})
                .sort_values(["stratum", "mean_R2"], ascending=[True, False])
            )

            # Delta table: for each (stratum, model_type), compare ham vs raman feature sets
            delta_rows = []
            for stratum in df_results["stratum"].unique():
                sub = df_results[df_results["stratum"] == stratum]
                base_fs_list = [f for f in BASE_FEATURE_SETS if f in sub["feature_set"].values]
                for base_fs in base_fs_list:
                    # Corresponding raman set
                    raman_pair = {
                        "AZS": "AZSB2R",
                        "AZSBMS": "AZSBMSB2R",
                    }.get(base_fs)
                    if raman_pair and raman_pair in sub["feature_set"].values:
                        r2_base = sub[sub["feature_set"] == base_fs]["R2"].mean()
                        r2_raman = sub[sub["feature_set"] == raman_pair]["R2"].mean()
                        delta_rows.append({
                            "stratum": stratum,
                            "base_fs": base_fs,
                            "raman_fs": raman_pair,
                            "R2_base": r2_base,
                            "R2_raman": r2_raman,
                            "delta_R2": r2_raman - r2_base,
                            "improvement": "YES" if r2_raman > r2_base else "NO",
                        })
            df_delta = pd.DataFrame(delta_rows)
        else:
            summary = pd.DataFrame()
            df_delta = pd.DataFrame()

        # Coverage info
        def _coverage_dict(df, name):
            if len(df) == 0:
                return {"n_total": 0, "n_beta2_raman": 0, "pct": 0.0}
            n = df["beta2_raman"].notna().sum()
            return {"n_total": len(df), "n_beta2_raman": int(n),
                    "pct": round(100 * n / len(df), 1)}

        coverage = {
            "train":    _coverage_dict(train_df, "train"),
            "stratum_a": _coverage_dict(stratum_a, "stratum_a"),
            "stratum_b": _coverage_dict(stratum_b, "stratum_b"),
        }

        # Write Excel
        xlsx_path = self.results_dir / "raman_qm_report.xlsx"
        try:
            with pd.ExcelWriter(xlsx_path, engine="openpyxl") as writer:
                df_results.to_excel(writer, sheet_name="Per_Model", index=False)
                if not summary.empty:
                    summary.to_excel(writer, sheet_name="Summary", index=False)
                if not df_delta.empty:
                    df_delta.to_excel(writer, sheet_name="Delta_Ham_vs_Raman", index=False)

                # Coverage sheet
                cov_rows = []
                for split, d in coverage.items():
                    cov_rows.append({"split": split, **d})
                pd.DataFrame(cov_rows).to_excel(writer, sheet_name="Beta2_Coverage", index=False)

                # Info sheet
                info_rows = [
                    {"key": "target",              "value": "QM"},
                    {"key": "raman_csv",            "value": str(raman_csv)},
                    {"key": "n_raman_nuclei",       "value": len(raman_lookup._Z)},
                    {"key": "n_train_nucv2",        "value": n_train},
                    {"key": "n_train_with_beta2_raman", "value": n_train_b2r},
                    {"key": "n_stratum_a",          "value": len(stratum_a)},
                    {"key": "n_stratum_b",          "value": len(stratum_b)},
                    {"key": "interpolation",        "value": "distance-weighted (1/dist2) even-even neighbors"},
                    {"key": "elapsed_sec",          "value": round(elapsed, 2)},
                ]
                pd.DataFrame(info_rows).to_excel(writer, sheet_name="Info", index=False)

            logger.info(f"[OUTPUT] Excel: {xlsx_path}")
        except Exception as e:
            logger.warning(f"[OUTPUT] Excel write failed: {e}")

        self._print_table(df_results, df_delta, coverage, elapsed)

        return {
            "elapsed_sec": round(elapsed, 2),
            "n_train": n_train,
            "coverage": coverage,
            "n_rows_results": len(rows),
            "xlsx_path": str(xlsx_path),
        }

    @staticmethod
    def _print_table(df, df_delta, coverage, elapsed):
        print("\n" + "=" * 90)
        print("  RAMAN QM EVALUATOR -- ham vs beta2_raman feature sets")
        print(f"  elapsed: {elapsed:.1f}s")
        print()
        for split, d in coverage.items():
            print(f"  beta2_raman coverage [{split}]: "
                  f"{d['n_beta2_raman']}/{d['n_total']} ({d['pct']}%)")
        print("=" * 90)

        if df.empty:
            print("  [WARNING] No results.")
            return

        for stratum in df["stratum"].unique():
            sub = df[df["stratum"] == stratum]
            print(f"\n  --- {stratum} ---")
            print(f"  {'FS':<14} {'Raman?':>7} {'Model':<14} {'n_test':>7} "
                  f"{'n_nan':>6} {'R2':>8} {'RMSE':>8}")
            print("  " + "-" * 72)
            for _, row in sub.iterrows():
                r2_s = f"{row['R2']:.4f}" if pd.notna(row["R2"]) else "  FAIL"
                rm_s = f"{row['RMSE']:.4f}" if pd.notna(row["RMSE"]) else "  FAIL"
                raman_flag = "YES" if row["is_raman_set"] else "   "
                n_nan = int(row["n_test_nan"]) if pd.notna(row.get("n_test_nan", float("nan"))) else "-"
                n_test = int(row["n_test"]) if pd.notna(row.get("n_test", float("nan"))) else "-"
                print(f"  {row['feature_set']:<14} {raman_flag:>7} {row['model_type']:<14} "
                      f"{str(n_test):>7} {str(n_nan):>6} {r2_s:>8} {rm_s:>8}")

        if not df_delta.empty:
            print()
            print("  === DELTA: beta2_raman vs ham feature set ===")
            print(f"  {'Stratum':<30} {'Base':>10} {'Raman':>10} "
                  f"{'R2_base':>8} {'R2_raman':>9} {'delta':>8} {'Improve?':>9}")
            print("  " + "-" * 86)
            for _, r in df_delta.iterrows():
                print(f"  {r['stratum']:<30} {r['base_fs']:>10} {r['raman_fs']:>10} "
                      f"{r['R2_base']:>8.4f} {r['R2_raman']:>9.4f} "
                      f"{r['delta_R2']:>+8.4f} {r['improvement']:>9}")
        print("=" * 90)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="Raman QM evaluator: beta2_raman dis QM testi")
    parser.add_argument("--output-dir", type=str, default=None)
    parser.add_argument("--quick", action="store_true",
                        help="Quick mode: AZS+AZSB2R only, 1 config per model")
    args = parser.parse_args()

    if args.output_dir:
        output_dir = Path(args.output_dir)
    else:
        config_path = PROJECT_ROOT / "config.json"
        try:
            with open(config_path, encoding="utf-8") as f:
                cfg = json.load(f)
            out_raw = cfg.get("output_dir") or cfg.get("paths", {}).get("output_dir")
            output_dir = Path(out_raw) if out_raw else PROJECT_ROOT / "outputs"
        except Exception:
            output_dir = PROJECT_ROOT / "outputs"

    output_dir.mkdir(parents=True, exist_ok=True)
    logger.info(f"[CONFIG] output_dir: {output_dir}")

    evaluator = RamanQMEvaluator(output_dir=output_dir, quick=args.quick)
    result = evaluator.run()
    return result


if __name__ == "__main__":
    main()
