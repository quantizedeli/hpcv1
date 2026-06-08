"""
PFAZ13 Multi-Seed AutoML Runner
================================

3 farkli seed ile AutoML calistirip sonuclari toplar.
Bouthillier & Varoquaux (2021, MLSys) varyans analizine uygun.

Sprint 18-mini (2026-05-22). Mevcut tek-seed PFAZ13 koduyla geriye uyumlu:
default seed=42 sayesinde varolan davranis bozulmaz.

Cikti yapisi:
    output_dir/
    +-- seed_42/
    |   +-- automl_summary.json
    |   +-- automl_retraining_log.json
    |   +-- automl_improvement_report.xlsx
    |   +-- automl_trials_details.xlsx
    +-- seed_123/...
    +-- seed_456/...
    +-- multiseed_summary.json  (3 seed'in ortalama + std + CI95)
    +-- multiseed_report.xlsx   (karsilastirma + guven araligi)

Kullanim:
    # CLI:
    python -m pfaz_modules.pfaz13_automl.multiseed_runner <output_base>

    # Python API:
    from pfaz_modules.pfaz13_automl.multiseed_runner import MultiSeedAutoMLRunner
    runner = MultiSeedAutoMLRunner(
        base_output_dir=Path('hpcv1_outputs_multiseed'),
        seeds=[42, 123, 456],
    )
    runner.run_all_seeds(
        dataset_dir=Path('hpcv1_outputs/generated_datasets'),
        models_dir=Path('hpcv1_outputs/trained_models'),
    )
"""

from __future__ import annotations

import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

import numpy as np
import pandas as pd

logger = logging.getLogger(__name__)


# --- Mevcut AutoML modullerini import et (geriye uyumlu) -------------------
try:
    from pfaz_modules.pfaz13_automl.automl_retraining_loop import AutoMLRetrainingLoop
    _RETRAIN_AVAILABLE = True
except ImportError:
    AutoMLRetrainingLoop = None
    _RETRAIN_AVAILABLE = False


class MultiSeedAutoMLRunner:
    """3 seed ile PFAZ13 AutoML calistirip varyans analizi yapan kosucu.

    Parameters
    ----------
    base_output_dir : Path
        Multi-seed cikti koku (orn. hpcv1_outputs_multiseed/).
    seeds : List[int], optional
        Liste seed'ler. Varsayilan [42, 123, 456].
    n_trials : int, optional
        Her seed icin Optuna trial sayisi. Varsayilan 30.
    n_per_category : int, optional
        Her R^2 kategorisinden (poor/medium/good/excellent) alinan aday sayisi.
        Varsayilan 25.
    model_types : List[str], optional
        Optimize edilecek model tipleri. Varsayilan None -> rf+xgb+lgb+cb+svr.
    snapshot_summary_path : Path, optional
        Mevcut tek-seed snapshot'in automl_summary.json yolu (karsilastirma sheet'i icin).
    """

    # Varsayilan seed listesi -- Bouthillier 2021 onerisi: en az 3 seed
    DEFAULT_SEEDS = [42, 123, 456]

    # MultiOutputSettings -- AI modelleri ile uyumlu
    DEFAULT_MODEL_TYPES = ['rf', 'xgb', 'lgb', 'cb', 'svr']

    def __init__(
        self,
        base_output_dir: Path,
        seeds: Optional[List[int]] = None,
        n_trials: int = 30,
        n_per_category: int = 25,
        model_types: Optional[List[str]] = None,
        snapshot_summary_path: Optional[Path] = None,
    ):
        self.base_output_dir = Path(base_output_dir)
        self.base_output_dir.mkdir(parents=True, exist_ok=True)

        self.seeds = list(seeds) if seeds else list(self.DEFAULT_SEEDS)
        self.n_trials = int(n_trials)
        self.n_per_category = int(n_per_category)
        self.model_types = list(model_types) if model_types else list(self.DEFAULT_MODEL_TYPES)
        self.snapshot_summary_path = (
            Path(snapshot_summary_path) if snapshot_summary_path else None
        )

        # Sonuc bellegi
        self.seed_results: Dict[int, Dict[str, Any]] = {}

        logger.info(
            f"[MultiSeed] Initialized: seeds={self.seeds}, n_trials={self.n_trials}, "
            f"output={self.base_output_dir}"
        )

    # ---------------------------------------------------------------------
    # Per-seed kosum
    # ---------------------------------------------------------------------

    def run_single_seed(
        self,
        seed: int,
        dataset_dir: Path,
        models_dir: Path,
        anfis_models_dir: Optional[Path] = None,
        aaa2_txt_path: Optional[str] = None,
        gpu_enabled: bool = False,
    ) -> Dict[str, Any]:
        """Tek bir seed icin AutoMLRetrainingLoop calistirir.

        Mevcut AutoMLRetrainingLoop ve AutoMLOptimizer'a `seed=<seed>`
        parametresi geciliyor; TPESampler, RF/XGB/LGB/CB random_state ve
        numpy global seed bu degere set ediliyor.
        """
        if not _RETRAIN_AVAILABLE or AutoMLRetrainingLoop is None:
            raise RuntimeError(
                "[MultiSeed] AutoMLRetrainingLoop import edilemedi. "
                "Once 'pip install optuna' kontrol edin."
            )

        output_dir = self.base_output_dir / f"seed_{seed}"
        output_dir.mkdir(parents=True, exist_ok=True)

        logger.info("\n" + "=" * 60)
        logger.info(f"  Seed {seed} ile AutoML basliyor")
        logger.info(f"  Output  : {output_dir}")
        logger.info(f"  Basladi : {datetime.now().isoformat()}")
        logger.info("=" * 60 + "\n")

        # numpy global seed -- feature engineer ve diger yerlerde de etkili
        np.random.seed(seed)

        try:
            loop = AutoMLRetrainingLoop(
                models_dir=str(models_dir),
                datasets_dir=str(dataset_dir),
                output_dir=str(output_dir),
                n_trials=self.n_trials,
                model_types=self.model_types,
                n_per_category=self.n_per_category,
                aaa2_txt_path=aaa2_txt_path,
                anfis_models_dir=str(anfis_models_dir) if anfis_models_dir else None,
                gpu_enabled=gpu_enabled,
                seed=seed,  # YENI parametre (Sprint 18-mini)
            )
            run_result = loop.run()
        except TypeError as te:
            # Geriye uyumluluk: eger seed parametresi henuz patch edilmemisse
            # kosumu seed olmadan basla ama uyari ver.
            logger.warning(
                f"[MultiSeed] AutoMLRetrainingLoop seed= parametresini henuz "
                f"desteklemiyor olabilir ({te}). Seed sadece np.random.seed ile uygulanacak."
            )
            loop = AutoMLRetrainingLoop(
                models_dir=str(models_dir),
                datasets_dir=str(dataset_dir),
                output_dir=str(output_dir),
                n_trials=self.n_trials,
                model_types=self.model_types,
                n_per_category=self.n_per_category,
                aaa2_txt_path=aaa2_txt_path,
                anfis_models_dir=str(anfis_models_dir) if anfis_models_dir else None,
                gpu_enabled=gpu_enabled,
            )
            run_result = loop.run()

        seed_summary = {
            'seed': seed,
            'completed_at': datetime.now().isoformat(),
            'output_dir': str(output_dir),
            'results': run_result,
        }

        # Per-seed summary dosyasi
        try:
            with open(output_dir / 'multiseed_seed_summary.json', 'w', encoding='utf-8') as f:
                json.dump(seed_summary, f, indent=2, default=str)
        except Exception as e:
            logger.warning(f"[MultiSeed] seed_{seed} summary yazilamadi: {e}")

        return seed_summary

    # ---------------------------------------------------------------------
    # Tum seed'ler (sequential)
    # ---------------------------------------------------------------------

    def run_all_seeds(
        self,
        dataset_dir: Path,
        models_dir: Path,
        anfis_models_dir: Optional[Path] = None,
        aaa2_txt_path: Optional[str] = None,
        gpu_enabled: bool = False,
    ) -> None:
        """3 seed sequential calistirir. Bir seed coker ise diger seed'ler devam eder."""
        dataset_dir = Path(dataset_dir)
        models_dir = Path(models_dir)

        for seed in self.seeds:
            try:
                self.seed_results[seed] = self.run_single_seed(
                    seed=seed,
                    dataset_dir=dataset_dir,
                    models_dir=models_dir,
                    anfis_models_dir=anfis_models_dir,
                    aaa2_txt_path=aaa2_txt_path,
                    gpu_enabled=gpu_enabled,
                )
            except Exception as e:
                logger.error(f"[MultiSeed] Seed {seed} basarisiz: {e}", exc_info=True)
                self.seed_results[seed] = {'seed': seed, 'error': str(e)}
                # Devam et -- diger seed'lere gec

        # Tum seed'ler bittikten sonra aggregate
        self.aggregate_results()

    # ---------------------------------------------------------------------
    # Aggregate: mean + std + CI95
    # ---------------------------------------------------------------------

    def aggregate_results(self) -> Optional[Path]:
        """3 seed sonuclarini birlestirir, ortalama + std + CI95 hesaplar.

        Returns
        -------
        Path | None
            multiseed_report.xlsx yolu (basarili ise) yoksa None.
        """
        agg_rows: List[Dict[str, Any]] = []

        for seed in self.seeds:
            seed_dir = self.base_output_dir / f"seed_{seed}"
            log_path = seed_dir / 'automl_retraining_log.json'
            if not log_path.exists():
                logger.warning(f"[MultiSeed] seed_{seed}/automl_retraining_log.json bulunamadi.")
                continue

            try:
                with open(log_path, encoding='utf-8') as f:
                    log_data = json.load(f)
            except Exception as e:
                logger.warning(f"[MultiSeed] seed_{seed} log okunamadi: {e}")
                continue

            # AI records
            ai_records = log_data.get('ai_records', []) if isinstance(log_data, dict) else []
            for rec in ai_records:
                agg_rows.append({
                    'seed': seed,
                    'target': rec.get('target', ''),
                    'dataset': rec.get('dataset', ''),
                    'category': rec.get('category', ''),
                    'model': rec.get('best_model', rec.get('original_model', '')),
                    'before_val_r2': rec.get('before_val_r2'),
                    'after_val_r2': rec.get('after_val_r2'),
                    'after_test_r2': rec.get('after_test_r2'),
                    'improvement': rec.get('improvement'),
                    'improved': rec.get('improved'),
                    'kind': 'AI',
                })

            # ANFIS records
            anfis_records = log_data.get('anfis_records', []) if isinstance(log_data, dict) else []
            for rec in anfis_records:
                agg_rows.append({
                    'seed': seed,
                    'target': rec.get('target', ''),
                    'dataset': rec.get('dataset', ''),
                    'category': rec.get('category', ''),
                    'model': 'ANFIS',
                    'before_val_r2': rec.get('before_val_r2'),
                    'after_val_r2': rec.get('after_val_r2'),
                    'after_test_r2': rec.get('after_test_r2'),
                    'improvement': rec.get('improvement'),
                    'improved': rec.get('improved'),
                    'kind': 'ANFIS',
                })

        if not agg_rows:
            logger.warning("[MultiSeed] Hicbir seed sonucu birlestirilemedi.")
            self._save_empty_multiseed_summary()
            return None

        df = pd.DataFrame(agg_rows)

        # Per (target, kind, model): mean + std + min + max + n_seeds + improvement_rate
        stats = (
            df.groupby(['target', 'kind', 'model'])['after_val_r2']
              .agg(['mean', 'std', 'min', 'max', 'count'])
              .reset_index()
              .rename(columns={
                  'mean': 'mean_after_r2',
                  'std': 'std_after_r2',
                  'min': 'min_after_r2',
                  'max': 'max_after_r2',
                  'count': 'n_rows',
              })
        )

        # Iyilesme orani (improvement > 0.001 oranindaki kayit yuzdesi)
        imp_rate = (
            df.assign(_imp=df['improvement'].fillna(0) > 0.001)
              .groupby(['target', 'kind', 'model'])['_imp']
              .mean()
              .reset_index()
              .rename(columns={'_imp': 'improvement_rate'})
        )
        stats = stats.merge(imp_rate, on=['target', 'kind', 'model'], how='left')

        # %95 guven araligi (n>=2 ise; t-dagilimi)
        try:
            from scipy import stats as sp_stats
            def _ci(row, side: str) -> float:
                n = int(row['n_rows'])
                mean = float(row['mean_after_r2']) if pd.notna(row['mean_after_r2']) else np.nan
                std = float(row['std_after_r2']) if pd.notna(row['std_after_r2']) else 0.0
                if n < 2 or not np.isfinite(std) or std == 0:
                    return np.nan
                tcrit = sp_stats.t.ppf(0.975, n - 1)
                half = tcrit * std / np.sqrt(n)
                return mean - half if side == 'lower' else mean + half

            stats['ci95_lower'] = stats.apply(lambda r: _ci(r, 'lower'), axis=1)
            stats['ci95_upper'] = stats.apply(lambda r: _ci(r, 'upper'), axis=1)
        except ImportError:
            logger.warning("[MultiSeed] scipy bulunamadi -- CI95 hesabi atlandi.")
            stats['ci95_lower'] = np.nan
            stats['ci95_upper'] = np.nan

        # --- JSON ozet ---
        summary_path = self.base_output_dir / 'multiseed_summary.json'
        try:
            with open(summary_path, 'w', encoding='utf-8') as f:
                json.dump({
                    'seeds': self.seeds,
                    'n_trials': self.n_trials,
                    'completed_at': datetime.now().isoformat(),
                    'stats': stats.replace({np.nan: None}).to_dict('records'),
                    'raw_n_rows': len(df),
                }, f, indent=2, default=str)
            logger.info(f"[MultiSeed] JSON ozet: {summary_path}")
        except Exception as e:
            logger.warning(f"[MultiSeed] JSON ozet yazilamadi: {e}")

        # --- Excel rapor ---
        excel_path = self.base_output_dir / 'multiseed_report.xlsx'
        try:
            with pd.ExcelWriter(excel_path, engine='openpyxl') as writer:
                df.to_excel(writer, sheet_name='Raw_Per_Seed', index=False)
                stats.to_excel(writer, sheet_name='Aggregated_Stats', index=False)

                comparison = self._make_snapshot_comparison(stats)
                if comparison is not None and len(comparison):
                    comparison.to_excel(writer, sheet_name='Snapshot_vs_Multiseed', index=False)

            logger.info(f"[MultiSeed] Excel rapor: {excel_path}")
        except Exception as e:
            logger.warning(f"[MultiSeed] Excel rapor yazilamadi: {e}")
            return None

        logger.info("\n" + "=" * 60)
        logger.info("  Multi-seed analizi tamamlandi")
        logger.info(f"  Ozet  : {summary_path}")
        logger.info(f"  Excel : {excel_path}")
        logger.info("=" * 60 + "\n")
        try:
            logger.info("\n" + stats.to_string(index=False))
        except Exception:
            pass

        return excel_path

    def _save_empty_multiseed_summary(self) -> None:
        """Hicbir seed sonucu yoksa bos summary dosyasi yaz."""
        summary_path = self.base_output_dir / 'multiseed_summary.json'
        try:
            with open(summary_path, 'w', encoding='utf-8') as f:
                json.dump({
                    'seeds': self.seeds,
                    'completed_at': datetime.now().isoformat(),
                    'stats': [],
                    'raw_n_rows': 0,
                    'note': 'Hicbir seed sonucu birlestirilemedi.',
                }, f, indent=2)
        except Exception as e:
            logger.warning(f"[MultiSeed] Bos summary yazilamadi: {e}")

    # ---------------------------------------------------------------------
    # Snapshot (tek-seed) vs Multi-seed karsilastirmasi
    # ---------------------------------------------------------------------

    def _make_snapshot_comparison(self, stats: pd.DataFrame) -> Optional[pd.DataFrame]:
        """Mevcut snapshot tek-seed (seed=42) vs yeni multiseed karsilastirmasi.

        snapshot_summary_path verilmemisse veya bulunmazsa bos donulur.
        """
        snap_path = self.snapshot_summary_path
        if snap_path is None:
            # Heuristik: thesis/_data_snapshot/<latest>/automl_summary.json
            candidate = Path('thesis') / '_data_snapshot'
            if candidate.exists():
                sub = sorted([d for d in candidate.iterdir() if d.is_dir()])
                if sub:
                    snap_path = sub[-1] / 'automl_summary.json'

        if snap_path is None or not Path(snap_path).exists():
            logger.info("[MultiSeed] Snapshot karsilastirmasi atlandi (snapshot bulunamadi).")
            return None

        try:
            with open(snap_path, encoding='utf-8') as f:
                snap = json.load(f)
        except Exception as e:
            logger.warning(f"[MultiSeed] Snapshot okunamadi: {e}")
            return None

        rows: List[Dict[str, Any]] = []
        targets = list(snap.keys()) if isinstance(snap, dict) else []
        for target in targets:
            entry = snap.get(target, {})
            if not isinstance(entry, dict):
                continue
            # Snapshot formati esnek -- modeller ust seviyede de olabilir
            for model_type, info in entry.items():
                if not isinstance(info, dict):
                    continue
                snap_r2 = info.get('best_r2') or info.get('after_val_r2')
                if snap_r2 is None:
                    continue
                match = stats[(stats['target'] == target) & (stats['model'] == model_type)]
                if len(match) == 0:
                    continue
                m_row = match.iloc[0]
                rows.append({
                    'target': target,
                    'model': model_type,
                    'snapshot_r2_seed42': float(snap_r2),
                    'multiseed_mean': float(m_row['mean_after_r2']) if pd.notna(m_row['mean_after_r2']) else None,
                    'multiseed_std': float(m_row['std_after_r2']) if pd.notna(m_row['std_after_r2']) else None,
                    'ci95_lower': float(m_row['ci95_lower']) if pd.notna(m_row['ci95_lower']) else None,
                    'ci95_upper': float(m_row['ci95_upper']) if pd.notna(m_row['ci95_upper']) else None,
                    'n_seeds': int(m_row['n_rows']),
                })

        return pd.DataFrame(rows) if rows else None


# -------------------------------------------------------------------------
# CLI: python -m pfaz_modules.pfaz13_automl.multiseed_runner <output_base>
# -------------------------------------------------------------------------

def _build_arg_parser():
    import argparse
    p = argparse.ArgumentParser(
        description='PFAZ13 Multi-Seed AutoML Runner (Sprint 18-mini)'
    )
    p.add_argument('output_base', type=str,
                   help='Multi-seed cikti koku (orn. hpcv1_outputs_multiseed)')
    p.add_argument('--dataset-dir', type=str, default='hpcv1_outputs/generated_datasets',
                   help='PFAZ1 cikti dizini (default: hpcv1_outputs/generated_datasets)')
    p.add_argument('--models-dir', type=str, default='hpcv1_outputs/trained_models',
                   help='PFAZ2 cikti dizini (default: hpcv1_outputs/trained_models)')
    p.add_argument('--anfis-models-dir', type=str, default=None,
                   help='PFAZ3 cikti dizini (opsiyonel)')
    p.add_argument('--seeds', type=int, nargs='+', default=[42, 123, 456],
                   help='Seed listesi (default: 42 123 456)')
    p.add_argument('--n-trials', type=int, default=30,
                   help='Her seed icin trial sayisi (default: 30)')
    p.add_argument('--n-per-category', type=int, default=25,
                   help='Her kategoriden aday sayisi (default: 25)')
    p.add_argument('--aggregate-only', action='store_true',
                   help='Yeni kosum yapma, sadece mevcut seed_* dizinlerini agrege et')
    return p


def main():  # pragma: no cover -- CLI entry
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    )
    parser = _build_arg_parser()
    args = parser.parse_args()

    runner = MultiSeedAutoMLRunner(
        base_output_dir=Path(args.output_base),
        seeds=list(args.seeds),
        n_trials=args.n_trials,
        n_per_category=args.n_per_category,
    )

    if args.aggregate_only:
        runner.aggregate_results()
    else:
        runner.run_all_seeds(
            dataset_dir=Path(args.dataset_dir),
            models_dir=Path(args.models_dir),
            anfis_models_dir=Path(args.anfis_models_dir) if args.anfis_models_dir else None,
        )


if __name__ == '__main__':  # pragma: no cover
    main()
