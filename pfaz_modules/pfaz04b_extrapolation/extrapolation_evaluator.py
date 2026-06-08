"""
PFAZ 4B: Extrapolation Evaluator
=================================

FORMAT_CONTRACT (KURAL 47):
- Input: data/nuc_v2.txt (raw) -> NuclearDataLoader -> TheoreticalCalculationsManager (feature producer).
- Split contract: inner = A < 150 (train + val), outer = A >= 150 (test holdout, NEVER seen during training).
  This is a SEPARATE evaluation, NOT a training dataset. Does NOT affect PFAZ1/2 random-split pipeline.
- Output consumer: none (standalone report). PFAZ8 may optionally read in the future.
- Output files:
    <output_dir>/extrapolation_results/extrapolation_report.xlsx
    <output_dir>/extrapolation_results/extrapolation_summary.json

PURPOSE:
Measure how well models trained EXCLUSIVELY on the inner mass region (A<150)
generalise to the outer heavy-mass region (A>=150) — true extrapolation test.
MM and QM are evaluated separately.

USAGE:
    python -m pfaz_modules.pfaz04b_extrapolation.extrapolation_evaluator [--output-dir ...] [--quick]

    --quick : Run only 1 feature set (AZSMC) + 1 config per model type (fast smoke test).
"""

import sys
import json
import logging
import argparse
import time
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.metrics import r2_score

# ---------------------------------------------------------------------------
# Project root on sys.path so sibling modules resolve correctly
# ---------------------------------------------------------------------------
_PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(_PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT))

# ---------------------------------------------------------------------------
# Logging — ASCII-only, no emoji (Windows console encoding)
# ---------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(name)s: %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)],
)
logger = logging.getLogger('pfaz04b.extrapolation')


# ---------------------------------------------------------------------------
# Optional imports with _AVAILABLE flags
# ---------------------------------------------------------------------------

try:
    from pfaz_modules.pfaz01_dataset_generation.data_loader import NuclearDataLoader
    DATA_LOADER_AVAILABLE = True
except Exception as _e:
    NuclearDataLoader = None
    DATA_LOADER_AVAILABLE = False
    logger.warning(f"[PFAZ4B] NuclearDataLoader not available: {_e}")

try:
    from physics_modules.theoretical_calculations_manager import TheoreticalCalculationsManager
    TCM_AVAILABLE = True
except Exception as _e:
    TheoreticalCalculationsManager = None
    TCM_AVAILABLE = False
    logger.warning(f"[PFAZ4B] TheoreticalCalculationsManager not available: {_e}")

try:
    from pfaz_modules.pfaz01_dataset_generation.feature_combination_manager import FeatureCombinationManager
    FCM_AVAILABLE = True
except Exception as _e:
    FeatureCombinationManager = None
    FCM_AVAILABLE = False
    logger.warning(f"[PFAZ4B] FeatureCombinationManager not available: {_e}")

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
    RandomForestTrainer = XGBoostTrainer = CatBoostTrainer = None
    XGBOOST_AVAILABLE = CATBOOST_AVAILABLE = False
    TRAINERS_AVAILABLE = False
    logger.warning(f"[PFAZ4B] Trainer classes not available: {_e}")

# Target column mapping: raw data column names after NuclearDataLoader
TARGET_COL_MAP = {
    'MM': 'MAGNETIC MOMENT [u]',   # resolved at runtime — see _resolve_target_col()
    'QM': 'QUADRUPOLE MOMENT [Q]',
}

# Actual column names in the DataFrame (may include unicode mu)
_TARGET_CANDIDATES = {
    'MM': ['MM', 'MAGNETIC MOMENT [u]', 'MAGNETIC MOMENT [µ]', 'MAGNETIC MOMENT [µ]'],
    'QM': ['Q', 'QM', 'QUADRUPOLE MOMENT [Q]'],
}


def _resolve_target_col(df: pd.DataFrame, target: str) -> Optional[str]:
    """Return actual column name in df for MM or QM target."""
    for candidate in _TARGET_CANDIDATES.get(target, [target]):
        if candidate in df.columns:
            return candidate
    return None


def _load_config(project_root: Path) -> Dict:
    """Load config.json from project root."""
    cfg_path = project_root / 'config.json'
    if not cfg_path.exists():
        logger.warning(f"[PFAZ4B] config.json not found at {cfg_path}")
        return {}
    with open(cfg_path, encoding='utf-8') as f:
        return json.load(f)


def _resolve_output_dir(cfg: Dict, project_root: Path) -> Path:
    """Resolve output_dir following BUG-133: absolute path used as-is; relative -> project outputs/."""
    raw = cfg.get('output_dir') or cfg.get('paths', {}).get('output_dir', '')
    if raw:
        p = Path(raw)
        if p.is_absolute():
            return p
        return project_root / p
    return project_root / 'outputs'


def _load_training_configs(cfg: Dict, project_root: Path) -> List[Dict]:
    """Load training configs from pfaz02_ai_training section of config.json."""
    pfaz02 = cfg.get('pfaz02_ai_training', {})
    cfg_filename = pfaz02.get('training_config_path', 'training_configs_50.json')
    cfg_path = project_root / 'pfaz_modules' / 'pfaz02_ai_training' / cfg_filename
    if not cfg_path.exists():
        logger.warning(f"[PFAZ4B] Training config not found: {cfg_path}, using empty list")
        return []
    with open(cfg_path, encoding='utf-8') as f:
        raw = json.load(f)
    if isinstance(raw, list):
        return raw
    if isinstance(raw, dict) and 'configs' in raw:
        return raw['configs']
    logger.warning(f"[PFAZ4B] Unexpected training_configs format in {cfg_path}")
    return []


def _build_trainer(model_type: str, config: Dict, tmp_dir: Path):
    """Instantiate trainer for the given model_type string (RF/XGBoost/CatBoost)."""
    mt = model_type.upper()
    if mt in ('RF', 'RANDOMFOREST'):
        return RandomForestTrainer(config=config, output_dir=tmp_dir)
    if mt in ('XGB', 'XGBOOST'):
        if not XGBOOST_AVAILABLE:
            raise ImportError("XGBoost not installed")
        return XGBoostTrainer(config=config, output_dir=tmp_dir, gpu_enabled=False)
    if mt in ('CB', 'CATBOOST'):
        if not CATBOOST_AVAILABLE:
            raise ImportError("CatBoost not installed")
        return CatBoostTrainer(config=config, output_dir=tmp_dir)
    raise ValueError(f"Unknown model_type: {model_type}")


# ---------------------------------------------------------------------------
# Main evaluator class
# ---------------------------------------------------------------------------

class ExtrapolationEvaluator:
    """
    Evaluate model generalisation to the heavy-mass region (A>=150).

    Inner region (A<150) is split into train/val (85/15).
    Outer region (A>=150) is the extrapolation holdout — NEVER seen during training.
    """

    # Feature sets from config pfaz02_ai_training.allowed_feature_sets
    DEFAULT_FEATURE_SETS = ['AZS', 'AZNS', 'AZSMC', 'ZB2EMCS', 'AZSB2E', 'AZSBMS', 'AZSMCBMS']
    TARGETS = ['MM', 'QM']
    INNER_A_THRESHOLD = 150  # A < 150 -> inner; A >= 150 -> outer

    def __init__(self, output_dir: Optional[Path] = None, project_root: Optional[Path] = None):
        self.project_root = project_root or _PROJECT_ROOT
        self.cfg = _load_config(self.project_root)

        if output_dir is not None:
            self.output_dir = Path(output_dir)
        else:
            self.output_dir = _resolve_output_dir(self.cfg, self.project_root)

        self.results_dir = self.output_dir / 'extrapolation_results'
        self.results_dir.mkdir(parents=True, exist_ok=True)
        logger.info(f"[PFAZ4B] Results dir: {self.results_dir}")

        # Allowed feature sets from config
        pfaz02 = self.cfg.get('pfaz02_ai_training', {})
        self.allowed_feature_sets = pfaz02.get('allowed_feature_sets', self.DEFAULT_FEATURE_SETS)
        self.allowed_models = pfaz02.get('models', ['RF', 'XGBoost', 'CatBoost'])

    # ------------------------------------------------------------------
    # Data loading + feature engineering
    # ------------------------------------------------------------------

    def _prepare_data(self) -> Optional[pd.DataFrame]:
        """Load nuc_v2.txt, clean, and add theoretical features."""
        if not DATA_LOADER_AVAILABLE:
            logger.error("[PFAZ4B] NuclearDataLoader not available — cannot prepare data")
            return None
        if not TCM_AVAILABLE:
            logger.error("[PFAZ4B] TheoreticalCalculationsManager not available — cannot prepare data")
            return None

        data_path = self.project_root / 'data' / 'nuc_v2.txt'
        if not data_path.exists():
            logger.error(f"[PFAZ4B] Data file not found: {data_path}")
            return None

        logger.info(f"[PFAZ4B] Loading data from {data_path}")
        tmp_dir = self.results_dir / '_loader_tmp'
        tmp_dir.mkdir(parents=True, exist_ok=True)

        try:
            loader = NuclearDataLoader(output_dir=str(tmp_dir))
            df = loader.load_data(str(data_path))
        except Exception as e:
            logger.error(f"[PFAZ4B] NuclearDataLoader failed: {e}")
            return None

        logger.info(f"[PFAZ4B] Loaded {len(df)} nuclei, {len(df.columns)} raw columns")

        try:
            tcm = TheoreticalCalculationsManager()
            df = tcm.calculate_all_theoretical_properties(df)
        except Exception as e:
            logger.warning(f"[PFAZ4B] TheoreticalCalculationsManager failed (continuing with raw features): {e}")

        logger.info(f"[PFAZ4B] Feature-enriched dataframe: {len(df.columns)} columns")
        return df

    # ------------------------------------------------------------------
    # Feature resolution
    # ------------------------------------------------------------------

    def _get_feature_cols(self, fs_name: str, df: pd.DataFrame, target_col: str) -> Optional[List[str]]:
        """Resolve feature set name to actual column list. Returns None if invalid."""
        if not FCM_AVAILABLE:
            logger.warning("[PFAZ4B] FeatureCombinationManager not available")
            return None
        try:
            fcm = FeatureCombinationManager()
            # Exclude target + NUCLEUS from available columns
            exclude = {target_col, 'NUCLEUS'}
            # Also exclude the other target so no leakage
            for other_tgt_col in [_resolve_target_col(df, t) for t in self.TARGETS]:
                if other_tgt_col:
                    exclude.add(other_tgt_col)
            available = [c for c in df.columns if c not in exclude]
            cols = fcm.get_feature_set(fs_name, available, list(exclude))
            return cols
        except Exception as e:
            logger.warning(f"[PFAZ4B] Feature set '{fs_name}' skipped: {e}")
            return None

    # ------------------------------------------------------------------
    # Single evaluation run
    # ------------------------------------------------------------------

    def _evaluate_one(
        self,
        df: pd.DataFrame,
        target: str,
        target_col: str,
        feature_cols: List[str],
        model_type: str,
        config: Dict,
    ) -> Optional[Dict]:
        """
        Train on inner (A<150) and evaluate on outer (A>=150).
        Returns dict with metrics or None on failure.
        """
        # Ensure target column is numeric (unicode minus may survive data_loader if col name differs)
        df = df.copy()
        df[target_col] = (
            df[target_col]
            .astype(str)
            .str.replace('−', '-', regex=False)
            .str.replace(',', '.', regex=False)
        )
        df[target_col] = pd.to_numeric(df[target_col], errors='coerce')

        # Drop rows with NaN target
        df_valid = df.dropna(subset=[target_col]).copy()

        # Region split
        inner_mask = df_valid['A'] < self.INNER_A_THRESHOLD
        outer_mask = ~inner_mask

        df_inner = df_valid[inner_mask]
        df_outer = df_valid[outer_mask]

        n_inner = len(df_inner)
        n_outer = len(df_outer)

        if n_outer < 2:
            logger.warning(
                f"[PFAZ4B] {target}/{config.get('id','?')}: outer n={n_outer} < 2 — skipping"
            )
            return None
        if n_inner < 10:
            logger.warning(
                f"[PFAZ4B] {target}/{config.get('id','?')}: inner n={n_inner} < 10 — skipping"
            )
            return None

        # Filter feature_cols to those actually present
        feat_cols_present = [c for c in feature_cols if c in df_valid.columns]
        if not feat_cols_present:
            logger.warning(f"[PFAZ4B] No feature columns present for {target}/{config.get('id','?')}")
            return None

        # Inner train/val split (85/15, deterministic)
        rng = np.random.RandomState(42)
        idx = rng.permutation(n_inner)
        val_size = max(1, int(n_inner * 0.15))
        val_idx = idx[:val_size]
        train_idx = idx[val_size:]

        df_train = df_inner.iloc[train_idx]
        df_val = df_inner.iloc[val_idx]

        # Imputer fit on train
        imputer = SimpleImputer(strategy='median')
        try:
            X_train = imputer.fit_transform(df_train[feat_cols_present].values.astype(np.float32))
            X_val   = imputer.transform(df_val[feat_cols_present].values.astype(np.float32))
            X_outer = imputer.transform(df_outer[feat_cols_present].values.astype(np.float32))
        except Exception as e:
            logger.warning(f"[PFAZ4B] Imputation failed: {e}")
            return None

        y_train = df_train[target_col].values.astype(np.float32)
        y_val   = df_val[target_col].values.astype(np.float32)
        y_outer = df_outer[target_col].values.astype(np.float32)

        # Build + train
        tmp_dir = self.results_dir / '_trainer_tmp'
        tmp_dir.mkdir(parents=True, exist_ok=True)
        try:
            trainer = _build_trainer(model_type, config, tmp_dir)
        except Exception as e:
            logger.warning(f"[PFAZ4B] Trainer build failed ({model_type}): {e}")
            return None

        t0 = time.time()
        try:
            trainer.train(X_train, y_train, X_val, y_val)
        except Exception as e:
            logger.warning(f"[PFAZ4B] Training failed ({model_type}/{config.get('id','?')}): {e}")
            return None
        elapsed = time.time() - t0

        # Inner-val R2
        try:
            y_val_pred = trainer.predict(X_val)
            inner_val_r2 = float(r2_score(y_val, y_val_pred.flatten()))
        except Exception as e:
            logger.warning(f"[PFAZ4B] Val predict failed: {e}")
            inner_val_r2 = float('nan')

        # Outer (extrapolation) R2
        try:
            y_outer_pred = trainer.predict(X_outer)
            extrap_r2 = float(r2_score(y_outer, y_outer_pred.flatten()))
        except Exception as e:
            logger.warning(f"[PFAZ4B] Outer predict failed: {e}")
            extrap_r2 = float('nan')

        n_train = len(X_train)
        n_val   = len(X_val)

        logger.info(
            f"[PFAZ4B] {target:2s} | {config.get('id','?'):8s} | {model_type:10s} | "
            f"n_train={n_train:3d} n_val={n_val:3d} n_outer={n_outer:3d} | "
            f"inner_val_r2={inner_val_r2:6.3f} | extrap_r2={extrap_r2:6.3f} | {elapsed:.1f}s"
        )

        return {
            'target': target,
            'feature_set': None,  # filled by caller
            'model_type': model_type,
            'config_id': config.get('id', '?'),
            'n_train': n_train,
            'n_val': n_val,
            'n_outer': n_outer,
            'inner_val_r2': inner_val_r2,
            'extrapolation_test_r2': extrap_r2,
        }

    # ------------------------------------------------------------------
    # Main run
    # ------------------------------------------------------------------

    def run(self, quick: bool = False) -> Dict:
        """
        Run full extrapolation evaluation.
        quick=True: only AZSMC feature set + 1 config per model.
        Returns summary dict.
        """
        logger.info("[PFAZ4B] === Extrapolation Evaluator START ===")
        logger.info(f"[PFAZ4B] quick={quick}")

        # 1. Data
        df = self._prepare_data()
        if df is None:
            logger.error("[PFAZ4B] Data preparation failed — aborting")
            return {'status': 'failed', 'reason': 'data preparation failed'}

        # 2. Training configs
        all_configs = _load_training_configs(self.cfg, self.project_root)
        if not all_configs:
            logger.error("[PFAZ4B] No training configs loaded — aborting")
            return {'status': 'failed', 'reason': 'no training configs'}

        # 3. Feature sets to evaluate
        fs_list = self.allowed_feature_sets if not quick else ['AZSMC']

        # 4. Models
        model_types = [m for m in self.allowed_models]  # copy

        # In quick mode: 1 config per model_type
        def _filter_configs(configs, model_type, quick_mode):
            mt = model_type.upper()
            matching = [
                c for c in configs
                if (c.get('model_type', '') or '').upper() in (mt, mt.replace('XGBOOST', 'XGBOOST'))
                   or (mt == 'RF' and (c.get('model_type', '') or '').upper() in ('RF', 'RANDOMFOREST'))
                   or (mt == 'XGBOOST' and (c.get('model_type', '') or '').upper() == 'XGBOOST')
                   or (mt == 'CATBOOST' and (c.get('model_type', '') or '').upper() == 'CATBOOST')
            ]
            if quick_mode and matching:
                return [matching[0]]
            return matching

        # 5. Loop
        all_rows = []

        for target in self.TARGETS:
            target_col = _resolve_target_col(df, target)
            if target_col is None:
                logger.warning(f"[PFAZ4B] Target column for '{target}' not found in DataFrame — skipping")
                continue

            n_with_target = df[target_col].notna().sum()
            n_inner = (df['A'] < self.INNER_A_THRESHOLD).sum()
            n_outer = (df['A'] >= self.INNER_A_THRESHOLD).sum()

            # How many have target in outer?
            df_valid = df.dropna(subset=[target_col])
            n_outer_valid = (df_valid['A'] >= self.INNER_A_THRESHOLD).sum()
            n_inner_valid = (df_valid['A'] < self.INNER_A_THRESHOLD).sum()

            logger.info(
                f"[PFAZ4B] Target={target} col='{target_col}' | "
                f"total_with_value={n_with_target} | "
                f"inner_valid={n_inner_valid} | outer_valid={n_outer_valid}"
            )
            if n_outer_valid < 10:
                logger.warning(
                    f"[PFAZ4B] WARNING: {target} outer valid n={n_outer_valid} < 10 — "
                    f"extrapolation statistics will be WEAK (low confidence)"
                )

            for fs_name in fs_list:
                feature_cols = self._get_feature_cols(fs_name, df, target_col)
                if feature_cols is None:
                    logger.info(f"[PFAZ4B] Skipping FS={fs_name} for {target} (no valid columns)")
                    continue

                # Check bm_spin presence for BMS-containing sets
                if 'BMS' in fs_name:
                    has_bms = 'bm_spin' in feature_cols
                    logger.info(
                        f"[PFAZ4B] FS={fs_name}: bm_spin in features = {has_bms} "
                        f"(cols: {feature_cols})"
                    )

                for model_type in model_types:
                    configs_for_model = _filter_configs(all_configs, model_type, quick)
                    if not configs_for_model:
                        logger.info(f"[PFAZ4B] No configs for model_type={model_type} — skipping")
                        continue

                    for cfg_entry in configs_for_model:
                        try:
                            row = self._evaluate_one(df, target, target_col, feature_cols, model_type, cfg_entry)
                            if row is not None:
                                row['feature_set'] = fs_name
                                all_rows.append(row)
                        except Exception as e:
                            logger.warning(
                                f"[PFAZ4B] Unexpected error ({target}/{fs_name}/{model_type}/"
                                f"{cfg_entry.get('id','?')}): {e}"
                            )

        if not all_rows:
            logger.error("[PFAZ4B] No results produced — check errors above")
            return {'status': 'failed', 'reason': 'no results'}

        # 6. Build DataFrames
        df_per_model = pd.DataFrame(all_rows)

        # Summary: per (target, model_type)
        summary_rows = []
        for (target, model_type), grp in df_per_model.groupby(['target', 'model_type']):
            r2_vals = grp['extrapolation_test_r2'].dropna()
            n_outer_vals = grp['n_outer'].dropna()
            summary_rows.append({
                'target': target,
                'model_type': model_type,
                'n_runs': len(grp),
                'n_outer_typical': int(n_outer_vals.median()) if len(n_outer_vals) > 0 else 0,
                'extrap_r2_mean': float(r2_vals.mean()) if len(r2_vals) > 0 else float('nan'),
                'extrap_r2_std': float(r2_vals.std()) if len(r2_vals) > 0 else float('nan'),
                'extrap_r2_max': float(r2_vals.max()) if len(r2_vals) > 0 else float('nan'),
            })
        df_summary = pd.DataFrame(summary_rows)

        # 7. Write Excel
        xlsx_path = self.results_dir / 'extrapolation_report.xlsx'
        try:
            with pd.ExcelWriter(str(xlsx_path), engine='openpyxl') as writer:
                df_per_model.to_excel(writer, sheet_name='Per_Model', index=False)
                df_summary.to_excel(writer, sheet_name='Summary', index=False)
            logger.info(f"[PFAZ4B] Excel report: {xlsx_path}")
        except Exception as e:
            logger.warning(f"[PFAZ4B] Excel write failed: {e}")

        # 8. Write JSON summary
        json_path = self.results_dir / 'extrapolation_summary.json'
        summary_dict = {
            'status': 'ok',
            'n_total_runs': len(all_rows),
            'targets': {},
        }
        for target in self.TARGETS:
            grp = df_per_model[df_per_model['target'] == target]
            if len(grp) == 0:
                summary_dict['targets'][target] = {'n_runs': 0}
                continue
            r2_vals = grp['extrapolation_test_r2'].dropna()
            n_outer_typical = int(grp['n_outer'].median()) if len(grp) > 0 else 0
            summary_dict['targets'][target] = {
                'n_runs': len(grp),
                'n_outer_typical': n_outer_typical,
                'extrap_r2_mean': float(r2_vals.mean()) if len(r2_vals) > 0 else None,
                'extrap_r2_std': float(r2_vals.std()) if len(r2_vals) > 0 else None,
                'extrap_r2_max': float(r2_vals.max()) if len(r2_vals) > 0 else None,
                'viability_note': (
                    'WEAK (n_outer < 10)' if n_outer_typical < 10
                    else 'OK' if n_outer_typical >= 20
                    else 'MARGINAL (10 <= n_outer < 20)'
                ),
            }
        try:
            with open(json_path, 'w', encoding='utf-8') as f:
                json.dump(summary_dict, f, indent=2)
            logger.info(f"[PFAZ4B] JSON summary: {json_path}")
        except Exception as e:
            logger.warning(f"[PFAZ4B] JSON write failed: {e}")

        # 9. Console summary table
        logger.info("\n[PFAZ4B] === EXTRAPOLATION SUMMARY ===")
        logger.info(f"{'Target':4s} {'Model':12s} {'n_outer':8s} {'R2_mean':9s} {'R2_max':9s}")
        logger.info("-" * 50)
        for _, row in df_summary.iterrows():
            logger.info(
                f"{row['target']:4s} {row['model_type']:12s} {row['n_outer_typical']:8d} "
                f"{row['extrap_r2_mean']:9.4f} {row['extrap_r2_max']:9.4f}"
            )
        logger.info("[PFAZ4B] === END ===\n")

        return summary_dict


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

def _main():
    parser = argparse.ArgumentParser(
        description='PFAZ 4B: Extrapolation Evaluator — train on A<150, test on A>=150'
    )
    parser.add_argument(
        '--output-dir',
        type=str,
        default=None,
        help='Override output directory (default: from config.json)',
    )
    parser.add_argument(
        '--quick',
        action='store_true',
        help='Quick smoke test: 1 feature set (AZSMC) + 1 config per model type',
    )
    args = parser.parse_args()

    evaluator = ExtrapolationEvaluator(
        output_dir=Path(args.output_dir) if args.output_dir else None,
        project_root=_PROJECT_ROOT,
    )
    result = evaluator.run(quick=args.quick)
    print("\n[PFAZ4B] Done. Summary:")
    print(json.dumps(result, indent=2))
    sys.exit(0 if result.get('status') == 'ok' else 1)


if __name__ == '__main__':
    _main()
