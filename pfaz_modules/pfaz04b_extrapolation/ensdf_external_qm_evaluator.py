# -*- coding: utf-8 -*-
"""
ensdf_external_qm_evaluator.py
===============================
ENSDF dis-seti QM ekstrapolasyon degerlendirmesi: iki stratum ayri raporlanir.

Egitim seti : data/aaa2.txt (nuc_v2 -- 267 odd-odd, QM olculmus Q!=0)
Dis test seti: docs/research/ensdf_moments.csv (extract_ensdf_moments.py ciktisi)

STRATUM (a) : odd-A, nuc_v2-disi, tum A (tip-eslemez, genis)   n~369
STRATUM (b) : odd-A, nuc_v2-disi, A>=150                        n~159

Feature sets: AZS=[A,Z,SPIN], AZNS=[A,Z,N,SPIN], AZSBMS=[A,Z,SPIN,bm_spin]
  bm_spin = I*(2*I-1)/((I+1)*(2*I+3))  -- QM icin spin baglantisi
Models      : RF, XGBoost, CatBoost (training_configs_20.json)
Scaling     : NoScaling (TEORIK feature YOK)

Cikti:
  <output_dir>/external_extrapolation/ensdf_external_qm_report.xlsx
  <output_dir>/external_extrapolation/ensdf_external_qm_summary.json

USAGE:
  python -m pfaz_modules.pfaz04b_extrapolation.ensdf_external_qm_evaluator
  python -m pfaz_modules.pfaz04b_extrapolation.ensdf_external_qm_evaluator --quick
  python -m pfaz_modules.pfaz04b_extrapolation.ensdf_external_qm_evaluator --output-dir /path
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

# ---------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("ensdf_external_qm_eval")

_THIS_FILE = Path(__file__).resolve()
PROJECT_ROOT = _THIS_FILE.parent.parent.parent

ENSDF_EXTERNAL_QM_EVALUATOR_AVAILABLE = True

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
# Feature engineering helpers
# ---------------------------------------------------------------------------

def _bm_spin(spin_series: pd.Series) -> pd.Series:
    """
    bm_spin = I*(2*I-1) / ((I+1)*(2*I+3))
    Baranger-Mottelson spin factor: relevant for electric quadrupole moments.
    inf/nan -> 0.
    """
    I = spin_series.astype(float)
    num = I * (2.0 * I - 1.0)
    den = (I + 1.0) * (2.0 * I + 3.0)
    res = num / den
    return res.replace([np.inf, -np.inf], np.nan).fillna(0.0)


FEATURE_SETS = {
    "AZS":    ["A", "Z", "SPIN"],
    "AZNS":   ["A", "Z", "N", "SPIN"],
    "AZSBMS": ["A", "Z", "SPIN", "bm_spin"],
}


def _build_features(df: pd.DataFrame, feature_set: str) -> np.ndarray:
    cols = FEATURE_SETS[feature_set]
    w = df.copy()
    if "bm_spin" in cols:
        w["bm_spin"] = _bm_spin(w["SPIN"])
    return w[cols].values.astype(float)


# ---------------------------------------------------------------------------
# Data loaders
# ---------------------------------------------------------------------------

def load_nucv2_qm_train(data_path: Path) -> pd.DataFrame:
    """
    Load nuc_v2 (aaa2.txt): all 267 odd-odd nuclei.
    Filters to Q!=0 and QM notna rows (TEORIK feature YOK).
    Returns DataFrame with columns: A, Z, N, SPIN, QM_target.
    """
    df = pd.read_csv(data_path, sep="\t", encoding="utf-8", on_bad_lines="skip")
    df.columns = [c.strip() for c in df.columns]

    qm_col = next(
        (c for c in df.columns if "QUADRUPOLE" in c.upper() and "MOMENT" in c.upper()),
        None,
    )
    if qm_col is None:
        raise KeyError(f"QM column not found. Cols: {list(df.columns)}")

    keep_cols = ["A", "Z", "N", "SPIN", qm_col]
    df = df[keep_cols].copy()
    df.rename(columns={qm_col: "QM_target"}, inplace=True)

    for col in ["A", "Z", "N", "SPIN", "QM_target"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    n_before = len(df)
    df = df[df["QM_target"].notna() & (df["QM_target"] != 0.0) & df["SPIN"].notna()]
    df = df.reset_index(drop=True)

    logger.info(
        f"[NUC_V2 QM] Train: {len(df)} rows (from {n_before}; Q==0 / nan removed). "
        f"A parity: even={(df['A'] % 2 == 0).sum()}, odd={(df['A'] % 2 == 1).sum()}"
    )
    return df


def load_ensdf_external_qm(ensdf_csv_path: Path, train_df: pd.DataFrame) -> dict:
    """
    Load ensdf_moments.csv, build two QM test strata.

    STRATUM (a): odd-A, nuc_v2-disi, all A    (types-across extrapolation)
    STRATUM (b): odd-A, nuc_v2-disi, A>=150   (heavy deformed region)

    Returns dict with keys: 'stratum_a', 'stratum_b', notes.
    """
    df = pd.read_csv(ensdf_csv_path, encoding="utf-8")
    logger.info(f"[ENSDF QM] Loaded {len(df)} rows from {ensdf_csv_path.name}")

    if "z" in df.columns and "Z" not in df.columns:
        df.rename(columns={"z": "Z"}, inplace=True)

    for col in ["A", "Z", "N", "SPIN", "QM"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Must have valid QM (not nan, not zero) and SPIN
    df = df[df["QM"].notna() & (df["QM"] != 0.0) & df["SPIN"].notna()].copy()
    logger.info(f"[ENSDF QM] After QM!=0 & SPIN notna filter: {len(df)}")

    # Exclude nuc_v2 overlap by (Z, A)
    train_keys = set(zip(train_df["Z"].astype(int), train_df["A"].astype(int)))
    mask_overlap = df.apply(lambda r: (int(r["Z"]), int(r["A"])) in train_keys, axis=1)
    df_ext = df[~mask_overlap].copy()
    logger.info(
        f"[ENSDF QM] After nuc_v2 overlap exclusion ({mask_overlap.sum()} removed): {len(df_ext)}"
    )

    df_ext = df_ext.rename(columns={"QM": "QM_target"})
    df_ext = df_ext[["A", "Z", "N", "SPIN", "QM_target", "nucleus_type"]].copy()

    # STRATUM (a): odd-A, all A
    sa = df_ext[df_ext["nucleus_type"] == "odd-A"].copy()
    logger.info(f"[STRATUM-A] odd-A nuc_v2-disi all A: n={len(sa)}")

    # STRATUM (b): odd-A, A>=150
    sb = df_ext[(df_ext["nucleus_type"] == "odd-A") & (df_ext["A"] >= 150)].copy()
    logger.info(f"[STRATUM-B] odd-A A>=150 nuc_v2-disi: n={len(sb)}")

    return {
        "stratum_a": sa.reset_index(drop=True),
        "stratum_b": sb.reset_index(drop=True),
    }


# ---------------------------------------------------------------------------
# Config loader (mirrors MM evaluator)
# ---------------------------------------------------------------------------

def load_top_configs(config_path: Path, quick: bool = False) -> dict:
    try:
        with open(config_path, encoding="utf-8") as f:
            raw = json.load(f)
        configs = raw.get("configs", raw) if isinstance(raw, dict) and "configs" in raw else raw
        if isinstance(configs, dict):
            configs = list(configs.values())
    except Exception as e:
        logger.warning(f"[CONFIG] Failed to load training_configs_20.json: {e}; using defaults")
        configs = []

    norm = {
        "RF": "RandomForest", "XGBoost": "XGBoost", "XGB": "XGBoost",
        "CatBoost": "CatBoost", "CB": "CatBoost", "RandomForest": "RandomForest",
    }
    grouped = {}
    for c in configs:
        mt_raw = c.get("model_type", "")
        mt = norm.get(mt_raw, mt_raw)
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
        logger.warning(f"[TRAINER] Cannot create {model_type}: {e}")
    return None


# ---------------------------------------------------------------------------
# Core evaluator
# ---------------------------------------------------------------------------

class ENSdfExternalQMEvaluator:
    """
    ENSDF dis-seti QM ekstrapolasyon degerlendirmesi.

    Egitim: nuc_v2 odd-odd, Q!=0 (n~192)
    Test:   ENSDF dis odd-A strata
      STRATUM-A : tum odd-A (n~369)
      STRATUM-B : odd-A A>=150 (n~159)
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
        config_path = (
            PROJECT_ROOT / "pfaz_modules" / "pfaz02_ai_training" / "training_configs_20.json"
        )

        if not data_path.exists():
            raise FileNotFoundError(f"nuc_v2.txt not found: {data_path}")
        if not ensdf_csv.exists():
            raise FileNotFoundError(
                f"ensdf_moments.csv not found: {ensdf_csv}\n"
                "Run scripts/extract_ensdf_moments.py first."
            )

        logger.info("[STEP 1] Loading nuc_v2 QM training data")
        train_df = load_nucv2_qm_train(data_path)

        logger.info("[STEP 2] Loading ENSDF external QM test strata")
        strata_data = load_ensdf_external_qm(ensdf_csv, train_df)
        stratum_a = strata_data["stratum_a"]
        stratum_b = strata_data["stratum_b"]

        logger.info("[STEP 3] Loading model configs")
        top_configs = load_top_configs(config_path, quick=self.quick)

        feature_sets = ["AZS"] if self.quick else list(FEATURE_SETS.keys())

        strata = {
            "stratum_a_odd_A_all": stratum_a,
            "stratum_b_odd_A_A150": stratum_b,
        }

        rows = []
        dummy_dir = self.results_dir / "_tmp_ensdf_qm_models"
        dummy_dir.mkdir(exist_ok=True)

        logger.info("[STEP 4] Training + evaluation")

        y_train = train_df["QM_target"].values.astype(float)
        n_train = len(train_df)

        for fs in feature_sets:
            X_train = _build_features(train_df, fs)
            n_val = max(1, int(0.2 * n_train))
            X_tr, X_val = X_train[:-n_val], X_train[-n_val:]
            y_tr, y_val = y_train[:-n_val], y_train[-n_val:]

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
                                logger.warning(f"  [{sname}] empty, skip")
                                continue
                            X_test = _build_features(sdf, fs)
                            y_test = sdf["QM_target"].values.astype(float)
                            y_pred = trainer.predict(X_test)

                            r2 = float(r2_score(y_test, y_pred))
                            rmse = float(np.sqrt(mean_squared_error(y_test, y_pred)))
                            mae = float(mean_absolute_error(y_test, y_pred))
                            n_test = len(sdf)

                            logger.info(
                                f"  [{sname}|{fs}|{model_type}] "
                                f"n_test={n_test} R2={r2:.4f} RMSE={rmse:.4f} MAE={mae:.4f}"
                            )
                            rows.append({
                                "stratum": sname,
                                "feature_set": fs,
                                "model_type": model_type,
                                "config_id": config_id,
                                "n_train": n_train,
                                "n_test": n_test,
                                "R2": r2,
                                "RMSE": rmse,
                                "MAE": mae,
                            })

                    except Exception as e:
                        logger.warning(f"  [{model_type}|{fs}|{config_id}] FAILED: {e}")
                        for sname in strata:
                            rows.append({
                                "stratum": sname,
                                "feature_set": fs,
                                "model_type": model_type,
                                "config_id": config_id,
                                "n_train": n_train,
                                "n_test": len(strata[sname]),
                                "R2": np.nan,
                                "RMSE": np.nan,
                                "MAE": np.nan,
                            })

        elapsed = time.time() - t0

        logger.info("[STEP 5] Writing reports")
        df_results = pd.DataFrame(rows)

        if not df_results.empty:
            summary = (
                df_results.groupby(["stratum", "feature_set", "model_type"])["R2"]
                .mean()
                .reset_index()
                .rename(columns={"R2": "mean_R2"})
                .sort_values(["stratum", "mean_R2"], ascending=[True, False])
            )
        else:
            summary = pd.DataFrame()

        xlsx_path = self.results_dir / "ensdf_external_qm_report.xlsx"
        try:
            with pd.ExcelWriter(xlsx_path, engine="openpyxl") as writer:
                df_results.to_excel(writer, sheet_name="Per_Model", index=False)
                if not summary.empty:
                    summary.to_excel(writer, sheet_name="Summary", index=False)
                info_rows = [
                    {"key": "target", "value": "QM"},
                    {"key": "n_train_nucv2_odd_odd_Qne0", "value": n_train},
                    {"key": "n_stratum_a_odd_A_all", "value": len(stratum_a)},
                    {"key": "n_stratum_b_odd_A_A150", "value": len(stratum_b)},
                    {"key": "training_type", "value": "odd-odd integer spin"},
                    {"key": "test_type", "value": "odd-A half-integer spin"},
                    {"key": "elapsed_sec", "value": round(elapsed, 2)},
                    {"key": "note_bm_spin", "value": "bm_spin=I*(2I-1)/((I+1)*(2I+3)) inline"},
                    {"key": "note_no_theory", "value": "NO Beta_2/SEMF/WS/Nilsson features"},
                ]
                pd.DataFrame(info_rows).to_excel(writer, sheet_name="Info", index=False)
            logger.info(f"[OUTPUT] Excel: {xlsx_path}")
        except Exception as e:
            logger.warning(f"[OUTPUT] Excel write failed: {e}")

        json_summary = {
            "target": "QM",
            "n_train": n_train,
            "n_stratum_a_odd_A_all": len(stratum_a),
            "n_stratum_b_odd_A_A150": len(stratum_b),
            "feature_sets_evaluated": feature_sets,
            "elapsed_sec": round(elapsed, 2),
            "per_model": rows,
            "summary": summary.to_dict(orient="records") if not summary.empty else [],
        }
        json_path = self.results_dir / "ensdf_external_qm_summary.json"
        try:
            with open(json_path, "w", encoding="utf-8") as f:
                json.dump(json_summary, f, indent=2, default=str)
            logger.info(f"[OUTPUT] JSON: {json_path}")
        except Exception as e:
            logger.warning(f"[OUTPUT] JSON write failed: {e}")

        self._print_table(df_results, n_train, stratum_a, stratum_b)
        return json_summary

    @staticmethod
    def _print_table(
        df: pd.DataFrame,
        n_train: int,
        stratum_a: pd.DataFrame,
        stratum_b: pd.DataFrame,
    ):
        print("\n" + "=" * 80)
        print("  ENSDF EXTERNAL QM EXTRAPOLATION RESULTS")
        print(f"  n_train (nuc_v2 odd-odd Q!=0): {n_train}")
        print(f"  STRATUM-A (odd-A all A nuc_v2-disi):   n={len(stratum_a)}")
        print(f"  STRATUM-B (odd-A A>=150 nuc_v2-disi):  n={len(stratum_b)}")
        print(f"  NOTE: odd-odd (int spin) -> odd-A (half-int spin) cross-type extrapolation")
        print("=" * 80)
        if df.empty:
            print("  [WARNING] No results.")
            return
        for stratum in df["stratum"].unique():
            sub = df[df["stratum"] == stratum]
            print(f"\n  --- {stratum} ---")
            print(
                f"  {'FS':<10} {'Model':<14} {'Config':<20} {'n_test':>7} "
                f"{'R2':>8} {'RMSE':>8} {'MAE':>8}"
            )
            print("  " + "-" * 76)
            for _, row in sub.iterrows():
                r2_s = f"{row['R2']:.4f}" if pd.notna(row["R2"]) else "  FAIL"
                rm_s = f"{row['RMSE']:.4f}" if pd.notna(row["RMSE"]) else "  FAIL"
                ma_s = f"{row['MAE']:.4f}" if pd.notna(row["MAE"]) else "  FAIL"
                print(
                    f"  {row['feature_set']:<10} {row['model_type']:<14} "
                    f"{str(row['config_id']):<20} {int(row['n_test']):>7} "
                    f"{r2_s:>8} {rm_s:>8} {ma_s:>8}"
                )
        print("=" * 80)
        # bm_spin effect summary
        if "AZSBMS" in df["feature_set"].values and "AZS" in df["feature_set"].values:
            azs_r2 = df[df["feature_set"] == "AZS"]["R2"].mean()
            bms_r2 = df[df["feature_set"] == "AZSBMS"]["R2"].mean()
            print(
                f"\n  bm_spin effect: AZS mean_R2={azs_r2:.4f}  AZSBMS mean_R2={bms_r2:.4f}"
                f"  delta={bms_r2 - azs_r2:+.4f}"
            )
        print("=" * 80)


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="ENSDF external QM extrapolation evaluator")
    parser.add_argument(
        "--output-dir", type=str, default=None,
        help="Output directory (default: config.json output_dir)",
    )
    parser.add_argument(
        "--quick", action="store_true",
        help="Quick mode: AZS only, 1 config per model",
    )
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

    evaluator = ENSdfExternalQMEvaluator(output_dir=output_dir, quick=args.quick)
    result = evaluator.run()
    return result


if __name__ == "__main__":
    main()
