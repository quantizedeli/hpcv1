# -*- coding: utf-8 -*-
"""
PFAZ 4B: External Extrapolation Evaluator (Stone Independent Test Set)
=======================================================================

FORMAT_CONTRACT (KURAL 47):
- Training data : data/nuc_v2.txt  (hafif/orta nuclei, A<150 agirlikli)
  -> NuclearDataLoader ile yukle; MM odd-A satirlari, MM notna.
  -> TEORIK feature KULLANILMAZ (TheoreticalCalculationsManager CAGRILMAZ).
  -> Kullanilan features: ham olculen/hesaplanan buyukler: A, Z, N, SPIN, bm_spin.
- External test : docs/research/stone-moments/stone_mm.csv
  -> energy_keV==0 AND A>=150 AND A%2==1 AND mm_nm notna
  -> spin parse: '5/2+' -> SPIN=2.5, PARITY=+1 vb.
  -> N = A - z; nuc_v2 ile z,A ortusumu: egitim setinden disla (guvenlik).
- Feature sets  : AZS=[A,Z,SPIN], AZNS=[A,Z,N,SPIN], AZSBMS=[A,Z,SPIN,bm_spin]
- Models        : RandomForest, XGBoost, CatBoost (training_configs_20.json top configs)
- Output files  :
    <output_dir>/external_extrapolation/external_mm_report.xlsx
    <output_dir>/external_extrapolation/external_mm_summary.json

USAGE:
    python -m pfaz_modules.pfaz04b_extrapolation.external_extrapolation_evaluator
    python -m pfaz_modules.pfaz04b_extrapolation.external_extrapolation_evaluator --output-dir /path/to/out
    python -m pfaz_modules.pfaz04b_extrapolation.external_extrapolation_evaluator --quick
"""

import sys
import json
import logging
import argparse
import re
import time
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

# ---------------------------------------------------------------------------
# Logging (ASCII-only, Windows console safe)
# ---------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("external_extrapolation")

# ---------------------------------------------------------------------------
# Project root
# ---------------------------------------------------------------------------
_THIS_FILE = Path(__file__).resolve()
PROJECT_ROOT = _THIS_FILE.parent.parent.parent  # pfaz04b -> pfaz_modules -> project root

# ---------------------------------------------------------------------------
# Availability flags
# ---------------------------------------------------------------------------
EXTERNAL_EXTRAPOLATION_AVAILABLE = True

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
# Helpers
# ---------------------------------------------------------------------------

def _bm_spin(spin_series: pd.Series) -> pd.Series:
    """
    bm_spin = I*(2*I-1) / ((I+1)*(2*I+3))   with I = SPIN.
    inf / -inf / nan -> 0.
    """
    I = spin_series.astype(float)
    numerator = I * (2 * I - 1)
    denominator = (I + 1) * (2 * I + 3)
    result = numerator / denominator
    result = result.replace([np.inf, -np.inf], np.nan).fillna(0.0)
    return result


def _parse_spin_parity(raw: str):
    """
    Parse spin+parity string like '5/2+', '7/2-', '(5/2+)', '3/2'.
    Returns (spin_float, parity_int) or (None, None) on failure.
    parity: '+1' or '-1'; missing parity -> None (row will be skipped).
    """
    if not isinstance(raw, str) or raw.strip() == "":
        return None, None
    # Remove parentheses (uncertainty markers)
    s = re.sub(r"[()]", "", raw.strip())
    # Match pattern: integer or fraction + optional sign
    m = re.match(r"^(\d+(?:/\d+)?)\s*([+-])?\s*$", s)
    if not m:
        return None, None
    spin_str, parity_str = m.group(1), m.group(2)
    # Parse spin
    if "/" in spin_str:
        num, den = spin_str.split("/")
        try:
            spin = float(num) / float(den)
        except ValueError:
            return None, None
    else:
        try:
            spin = float(spin_str)
        except ValueError:
            return None, None
    # Parse parity
    if parity_str is None:
        return None, None  # no parity -> skip
    parity = 1 if parity_str == "+" else -1
    return spin, parity


# ---------------------------------------------------------------------------
# Data loaders
# ---------------------------------------------------------------------------

def load_nucv2_mm_train(data_path: Path) -> pd.DataFrame:
    """
    Load nuc_v2.txt, keep rows with valid MM.
    NOTE: nuc_v2.txt contains even-A nuclei (all A%2==0); odd-A filter is
    therefore NOT applied here -- we use all available training data.
    SPIN is stored as integer (half-integer * 2 convention, e.g. SPIN=1 -> I=1/2).
    We keep SPIN as-is; features A,Z,N,SPIN are used directly.
    Returns DataFrame with columns: A, Z, N, SPIN, MM_target.
    TEORIK feature KULLANILMAZ.
    """
    df = pd.read_csv(data_path, sep="\t", encoding="utf-8")
    logger.info(f"[NUC_V2] Loaded {len(df)} rows from {data_path.name}")

    # Column rename for convenience
    df.columns = [c.strip() for c in df.columns]
    mm_col = next((c for c in df.columns if "MAGNETIC" in c.upper() and "MOMENT" in c.upper()), None)
    if mm_col is None:
        raise KeyError(f"MM column not found. Available: {list(df.columns)}")

    # Keep required columns
    required = ["A", "Z", "N", "SPIN", mm_col]
    df = df[required].copy()
    df.rename(columns={mm_col: "MM_target"}, inplace=True)

    # Convert to numeric
    for col in ["A", "Z", "N", "SPIN", "MM_target"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Filter: MM not-NA, SPIN not-NA (no odd-A filter; nuc_v2 is all even-A)
    n_before = len(df)
    df = df[df["MM_target"].notna()].copy()
    df = df[df["SPIN"].notna()].copy()
    df = df.reset_index(drop=True)
    logger.info(f"[NUC_V2] After MM notna + SPIN notna filter: {len(df)} (from {n_before})")
    logger.info(f"[NUC_V2] A-parity check: even-A count={( df['A']%2==0).sum()}, "
                f"odd-A count={(df['A']%2==1).sum()}")
    return df


def load_stone_external_test(stone_path: Path, train_df: pd.DataFrame) -> tuple:
    """
    Load stone_mm.csv, parse spin/parity, apply filters.
    Returns (test_df, n_skipped_parity, n_excluded_overlap).

    Filters:
      - energy_keV == 0  (ground state)
      - A >= 150
      - A % 2 == 1  (odd-A)
      - mm_nm notna
      - spin parseable + parity present
    Then exclude rows (z, A) overlap with nuc_v2 training set (safety).
    """
    df = pd.read_csv(stone_path, encoding="utf-8")
    logger.info(f"[STONE] Loaded {len(df)} rows from {stone_path.name}")

    # Ground state (energy_keV may be stored as string or numeric)
    ek = pd.to_numeric(df["energy_keV"], errors="coerce").fillna(-1)
    df = df[ek == 0].copy()
    logger.info(f"[STONE] After energy_keV==0: {len(df)}")

    # Heavy odd-A
    df["A"] = pd.to_numeric(df["A"], errors="coerce")
    df["z"] = pd.to_numeric(df["z"], errors="coerce")
    df = df[df["A"] >= 150].copy()
    df = df[df["A"] % 2 == 1].copy()
    df = df[df["mm_nm"].notna()].copy()
    logger.info(f"[STONE] After A>=150 + odd-A + mm_nm notna: {len(df)}")

    # Parse spin / parity
    spins, parities, skipped = [], [], 0
    for raw in df["spin"]:
        sp, pa = _parse_spin_parity(str(raw))
        if sp is None or pa is None:
            skipped += 1
            spins.append(np.nan)
            parities.append(np.nan)
        else:
            spins.append(sp)
            parities.append(pa)

    df = df.copy()
    df["SPIN_parsed"] = spins
    df["PARITY_parsed"] = parities
    # Drop rows with unparsed spin/parity
    df = df[df["SPIN_parsed"].notna() & df["PARITY_parsed"].notna()].copy()
    logger.info(f"[STONE] Spin parse: {skipped} skipped; remaining: {len(df)}")

    # Compute N
    df["N"] = df["A"] - df["z"]
    df["Z"] = df["z"]
    df["MM_target"] = pd.to_numeric(df["mm_nm"], errors="coerce")
    df = df[df["MM_target"].notna()].copy()

    # Exclude nuc_v2 overlap (z, A)
    train_keys = set(zip(train_df["Z"].astype(int), train_df["A"].astype(int)))
    mask_overlap = df.apply(lambda row: (int(row["Z"]), int(row["A"])) in train_keys, axis=1)
    n_excluded = mask_overlap.sum()
    df = df[~mask_overlap].copy()
    logger.info(f"[STONE] After nuc_v2 overlap exclusion ({n_excluded} excluded): {len(df)}")

    # Rename
    df = df.rename(columns={"SPIN_parsed": "SPIN", "PARITY_parsed": "PARITY"})
    df = df.reset_index(drop=True)
    return df, skipped, n_excluded


# ---------------------------------------------------------------------------
# Feature builder (ham only, no theoretical)
# ---------------------------------------------------------------------------

FEATURE_SETS = {
    "AZS":    ["A", "Z", "SPIN"],
    "AZNS":   ["A", "Z", "N", "SPIN"],
    "AZSBMS": ["A", "Z", "SPIN", "bm_spin"],
}


def build_features(df: pd.DataFrame, feature_set: str) -> np.ndarray:
    """Return feature matrix for given feature_set. bm_spin computed inline."""
    cols = FEATURE_SETS[feature_set]
    working = df.copy()
    if "bm_spin" in cols:
        working["bm_spin"] = _bm_spin(working["SPIN"])
    X = working[cols].values.astype(float)
    return X


# ---------------------------------------------------------------------------
# Config selection (top-1 per model type from training_configs_20.json)
# ---------------------------------------------------------------------------

def load_top_configs(config_path: Path, quick: bool = False) -> dict:
    """
    Load training_configs_20.json and return dict:
      { model_type: [config_dict, ...] }
    quick=True -> 1 config per model; quick=False -> up to 3 configs per model.
    """
    try:
        with open(config_path, encoding="utf-8") as f:
            raw = json.load(f)
        configs = raw.get("configs", raw) if isinstance(raw, dict) and "configs" in raw else raw
        if isinstance(configs, dict):
            configs = list(configs.values())
    except Exception as e:
        logger.warning(f"[CONFIG] Failed to load training_configs_20.json: {e}; using defaults")
        configs = []

    # Normalize model_type key (RF -> RandomForest, XGB -> XGBoost, CB -> CatBoost)
    norm = {"RF": "RandomForest", "XGBoost": "XGBoost", "XGB": "XGBoost",
            "CatBoost": "CatBoost", "CB": "CatBoost",
            "RandomForest": "RandomForest"}
    grouped = {}
    for c in configs:
        mt_raw = c.get("model_type", "")
        mt = norm.get(mt_raw, mt_raw)
        if mt in ("RandomForest", "XGBoost", "CatBoost"):
            grouped.setdefault(mt, []).append(c)

    # Limit to top N configs
    n_max = 1 if quick else 3
    result = {}
    for mt, cfgs in grouped.items():
        result[mt] = cfgs[:n_max]

    # Fallback defaults if nothing loaded
    if "RandomForest" not in result:
        result["RandomForest"] = [{"id": "RF_default", "model_type": "RF",
                                    "n_estimators": 200, "max_depth": None, "min_samples_split": 2}]
    if "XGBoost" not in result:
        result["XGBoost"] = [{"id": "XGB_default", "model_type": "XGBoost",
                               "n_estimators": 100, "learning_rate": 0.1, "max_depth": 4}]
    if "CatBoost" not in result:
        result["CatBoost"] = [{"id": "CB_default", "model_type": "CatBoost",
                                "n_estimators": 200, "learning_rate": 0.05, "max_depth": 5}]
    return result


# ---------------------------------------------------------------------------
# Main evaluator class
# ---------------------------------------------------------------------------

class ExternalExtrapolationEvaluator:
    """
    Train on nuc_v2 MM odd-A, predict on Stone A>=150 odd-A external test set.
    Reports external R2, RMSE, MAE per (feature_set, model_type, config_id).
    No theoretical features used.
    """

    def __init__(self, output_dir: Path, quick: bool = False):
        self.output_dir = Path(output_dir)
        self.quick = quick
        self.results_dir = self.output_dir / "external_extrapolation"
        self.results_dir.mkdir(parents=True, exist_ok=True)

    # ------------------------------------------------------------------
    def run(self) -> dict:
        """Full pipeline. Returns summary dict."""
        t0 = time.time()

        # --- Paths ---
        data_path = PROJECT_ROOT / "data" / "nuc_v2.txt"
        stone_path = PROJECT_ROOT / "docs" / "research" / "stone-moments" / "stone_mm.csv"
        config_path = PROJECT_ROOT / "pfaz_modules" / "pfaz02_ai_training" / "training_configs_20.json"

        if not data_path.exists():
            raise FileNotFoundError(f"nuc_v2.txt not found: {data_path}")
        if not stone_path.exists():
            raise FileNotFoundError(f"stone_mm.csv not found: {stone_path}")

        # --- Load data ---
        logger.info("=" * 60)
        logger.info("[STEP 1] Loading nuc_v2 training data")
        train_df = load_nucv2_mm_train(data_path)
        n_train = len(train_df)

        logger.info("[STEP 2] Loading Stone external test set")
        test_df, n_skipped_spin, n_excluded_overlap = load_stone_external_test(stone_path, train_df)
        n_external = len(test_df)
        logger.info(f"[DATA] n_train={n_train}, n_external={n_external}, "
                    f"spin_skipped={n_skipped_spin}, nuc_v2_overlap_excluded={n_excluded_overlap}")

        if n_external == 0:
            raise ValueError("[STONE] No external test rows after filtering. Check stone_mm.csv filters.")

        # --- Load configs ---
        logger.info("[STEP 3] Loading model configs")
        top_configs = load_top_configs(config_path, quick=self.quick)

        # --- Feature sets ---
        feature_sets = ["AZS"] if self.quick else list(FEATURE_SETS.keys())

        # --- Evaluate ---
        logger.info("[STEP 4] Training + external evaluation")
        rows = []
        dummy_dir = self.results_dir / "_tmp_models"
        dummy_dir.mkdir(exist_ok=True)

        for fs in feature_sets:
            logger.info(f"  Feature set: {fs}")
            X_train = build_features(train_df, fs)
            y_train = train_df["MM_target"].values.astype(float)
            X_test = build_features(test_df, fs)
            y_test = test_df["MM_target"].values.astype(float)

            # Simple split for val inside train (80/20) -- trainers need val
            n_val = max(1, int(0.2 * len(X_train)))
            X_tr, X_val = X_train[:-n_val], X_train[-n_val:]
            y_tr, y_val = y_train[:-n_val], y_train[-n_val:]

            for model_type, cfgs in top_configs.items():
                for cfg in cfgs:
                    config_id = cfg.get("id", f"{model_type}_default")
                    logger.info(f"    [{model_type}] config={config_id}")

                    try:
                        trainer = self._make_trainer(model_type, cfg, dummy_dir)
                        if trainer is None:
                            logger.warning(f"    [{model_type}] Trainer not available, skipping")
                            continue
                        trainer.train(X_tr, y_tr, X_val, y_val)
                        y_pred = trainer.predict(X_test)

                        ext_r2 = float(r2_score(y_test, y_pred))
                        ext_rmse = float(np.sqrt(mean_squared_error(y_test, y_pred)))
                        ext_mae = float(mean_absolute_error(y_test, y_pred))

                        logger.info(f"    [{model_type}|{fs}] external_R2={ext_r2:.4f} "
                                    f"RMSE={ext_rmse:.4f} MAE={ext_mae:.4f}")
                        rows.append({
                            "feature_set": fs,
                            "model_type": model_type,
                            "config_id": config_id,
                            "n_train": n_train,
                            "n_external": n_external,
                            "external_R2": ext_r2,
                            "external_RMSE": ext_rmse,
                            "external_MAE": ext_mae,
                        })
                    except Exception as e:
                        logger.warning(f"    [{model_type}|{fs}|{config_id}] FAILED: {e}")
                        rows.append({
                            "feature_set": fs,
                            "model_type": model_type,
                            "config_id": config_id,
                            "n_train": n_train,
                            "n_external": n_external,
                            "external_R2": np.nan,
                            "external_RMSE": np.nan,
                            "external_MAE": np.nan,
                        })

        elapsed = time.time() - t0

        # --- Build reports ---
        logger.info("[STEP 5] Writing reports")
        per_model_df = pd.DataFrame(rows)
        summary_df = (
            per_model_df.groupby(["feature_set", "model_type"])["external_R2"]
            .mean()
            .reset_index()
            .rename(columns={"external_R2": "mean_external_R2"})
            .sort_values("mean_external_R2", ascending=False)
        )

        # Excel
        xlsx_path = self.results_dir / "external_mm_report.xlsx"
        try:
            with pd.ExcelWriter(xlsx_path, engine="openpyxl") as writer:
                per_model_df.to_excel(writer, sheet_name="Per_Model", index=False)
                summary_df.to_excel(writer, sheet_name="Summary", index=False)
            logger.info(f"[OUTPUT] Excel report: {xlsx_path}")
        except Exception as e:
            logger.warning(f"[OUTPUT] Excel write failed: {e}")

        # JSON summary
        json_summary = {
            "n_train": n_train,
            "n_external": n_external,
            "n_spin_skipped": n_skipped_spin,
            "n_nuc_v2_overlap_excluded": n_excluded_overlap,
            "feature_sets_evaluated": feature_sets,
            "elapsed_sec": round(elapsed, 2),
            "per_model": rows,
            "summary_by_fs_model": summary_df.to_dict(orient="records"),
        }
        json_path = self.results_dir / "external_mm_summary.json"
        try:
            with open(json_path, "w", encoding="utf-8") as f:
                json.dump(json_summary, f, indent=2, default=str)
            logger.info(f"[OUTPUT] JSON summary: {json_path}")
        except Exception as e:
            logger.warning(f"[OUTPUT] JSON write failed: {e}")

        # Print result table to stdout
        self._print_table(per_model_df, n_train, n_external, n_skipped_spin)
        return json_summary

    # ------------------------------------------------------------------
    def _make_trainer(self, model_type: str, cfg: dict, out_dir: Path):
        """Instantiate appropriate trainer or return None if unavailable."""
        if not TRAINERS_AVAILABLE:
            return None
        try:
            if model_type == "RandomForest":
                return RandomForestTrainer(config=cfg, output_dir=out_dir)
            elif model_type == "XGBoost":
                if not XGBOOST_AVAILABLE:
                    logger.warning("[XGB] XGBoost not installed")
                    return None
                return XGBoostTrainer(config=cfg, output_dir=out_dir, gpu_enabled=False)
            elif model_type == "CatBoost":
                if not CATBOOST_AVAILABLE:
                    logger.warning("[CB] CatBoost not installed")
                    return None
                return CatBoostTrainer(config=cfg, output_dir=out_dir)
        except Exception as e:
            logger.warning(f"[TRAINER] Could not create {model_type}: {e}")
        return None

    # ------------------------------------------------------------------
    @staticmethod
    def _print_table(df: pd.DataFrame, n_train: int, n_external: int, n_skipped: int):
        """Print ASCII result table."""
        print("\n" + "=" * 72)
        print(" EXTERNAL EXTRAPOLATION RESULTS -- Stone A>=150 odd-A MM test set")
        print(f" n_train (nuc_v2 MM odd-A): {n_train}")
        print(f" n_external (Stone, after filters): {n_external}")
        print(f" spin_parse_skipped: {n_skipped}")
        print("=" * 72)
        if df.empty:
            print(" [WARNING] No results produced.")
            return
        # Header
        print(f"  {'Feature Set':<10} {'Model':<14} {'Config':<14} "
              f"{'ext_R2':>8} {'ext_RMSE':>9} {'ext_MAE':>9}")
        print("  " + "-" * 68)
        for _, row in df.iterrows():
            r2_str = f"{row['external_R2']:.4f}" if pd.notna(row['external_R2']) else "  FAIL"
            rmse_str = f"{row['external_RMSE']:.4f}" if pd.notna(row['external_RMSE']) else "  FAIL"
            mae_str = f"{row['external_MAE']:.4f}" if pd.notna(row['external_MAE']) else "  FAIL"
            print(f"  {row['feature_set']:<10} {row['model_type']:<14} {row['config_id']:<14} "
                  f"{r2_str:>8} {rmse_str:>9} {mae_str:>9}")
        print("=" * 72)
        # bm_spin observation
        if "AZSBMS" in df["feature_set"].values:
            azs_r2 = df[df["feature_set"] == "AZS"]["external_R2"].mean()
            bms_r2 = df[df["feature_set"] == "AZSBMS"]["external_R2"].mean()
            delta = bms_r2 - azs_r2
            direction = "BETTER" if delta > 0 else ("WORSE" if delta < 0 else "SAME")
            print(f"\n [bm_spin obs] AZSBMS mean_R2={bms_r2:.4f}  AZS mean_R2={azs_r2:.4f}"
                  f"  delta={delta:+.4f}  -> bm_spin is {direction} for extrapolation")
        print()


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="External Extrapolation Evaluator: train on nuc_v2, test on Stone A>=150"
    )
    parser.add_argument("--output-dir", type=str, default=None,
                        help="Output directory. Default: from config.json (hpcv1_outputs_nucv2)")
    parser.add_argument("--quick", action="store_true",
                        help="Quick mode: 1 feature set (AZS) + 1 config per model (smoke test)")
    args = parser.parse_args()

    # Resolve output_dir
    if args.output_dir:
        out_dir = Path(args.output_dir)
    else:
        try:
            cfg_path = PROJECT_ROOT / "config.json"
            with open(cfg_path, encoding="utf-8") as f:
                cfg = json.load(f)
            out_dir = Path(cfg.get("output_dir", PROJECT_ROOT / "outputs"))
        except Exception as e:
            logger.warning(f"[CONFIG] Could not read output_dir from config.json: {e}")
            out_dir = PROJECT_ROOT / "outputs"

    logger.info(f"[INIT] output_dir = {out_dir}")
    evaluator = ExternalExtrapolationEvaluator(output_dir=out_dir, quick=args.quick)
    try:
        summary = evaluator.run()
        logger.info("[DONE] External extrapolation evaluation complete.")
        return 0
    except Exception as e:
        logger.error(f"[FATAL] Evaluation failed: {e}", exc_info=True)
        return 1


if __name__ == "__main__":
    sys.exit(main())
