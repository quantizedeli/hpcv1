"""
PFAZ2 Multi-Seed AI Training Runner
====================================

5 farkli seed ile PFAZ2 ParallelAITrainer calistirip sonuclari toplar.
Bouthillier & Varoquaux (2021, MLSys) varyans analizine uygun.

Sprint -- nuclear-data-revision (2026-06-07). Mevcut tek-seed PFAZ2 koduyla
geriye uyumlu: seed=None varsayilani mevcut davranisi bozmaz.

Cikti yapisi:
    output_base/
    +-- seed_42/
    |   +-- trained_models/
    |       +-- <dataset>/<model_type>/<config>/
    |           +-- model_*.pkl
    |           +-- metrics_*.json   (random_seed alani iceriyor)
    +-- seed_7/...
    +-- seed_123/...
    +-- seed_456/...
    +-- seed_789/...
    +-- multiseed_summary.json   (5 seed ortalama + std + CI95)
    +-- multiseed_report.xlsx    (Raw_Per_Seed + Aggregated_Stats sheet)

Kullanim:
    # CLI:
    python -m pfaz_modules.pfaz02_ai_training.multiseed_pfaz2_runner <output_base> \\
        --datasets-dir hpcv1_outputs/generated_datasets \\
        --training-config-path training_configs_20.json

    # Python API:
    from pfaz_modules.pfaz02_ai_training.multiseed_pfaz2_runner import MultiSeedPFAZ2Runner
    runner = MultiSeedPFAZ2Runner(
        base_output_dir=Path('hpcv1_outputs_multiseed'),
        seeds=[42, 7, 123, 456, 789],
    )
    runner.run_all_seeds(
        datasets_dir=Path('hpcv1_outputs/generated_datasets'),
        training_config_path=Path('training_configs_20.json'),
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

# --- PFAZ2 trainer import (geriye uyumlu) ------------------------------------
try:
    from pfaz_modules.pfaz02_ai_training.parallel_ai_trainer import ParallelAITrainer
    _TRAINER_AVAILABLE = True
except ImportError:
    ParallelAITrainer = None
    _TRAINER_AVAILABLE = False


class MultiSeedPFAZ2Runner:
    """5 seed ile PFAZ2 AI egitimi calistirip varyans analizi yapan kosucu.

    Parameters
    ----------
    base_output_dir : Path
        Multi-seed cikti koku (orn. hpcv1_outputs_multiseed/).
    seeds : List[int], optional
        Seed listesi. Varsayilan [42, 7, 123, 456, 789].
    allowed_model_types : List[str], optional
        config.json whitelist; None -> trainer kendi filtreler.
    allowed_feature_sets : List[str], optional
        Dataset filtreleme.
    allowed_scalings : List[str], optional
        Scaling whitelist.
    allowed_scenarios : List[str], optional
        Scenario whitelist (S70/S80).
    allowed_anomaly_modes : List[str], optional
        Anomaly whitelist (vanilla/NoAnomaly).
    n_configs : int, optional
        Her seed icin config sayisi. Varsayilan 20.
    use_parallel : bool, optional
        None -> trainer kendi karar verir / env var PARALLEL_TRAINING.
    """

    DEFAULT_SEEDS: List[int] = [42, 7, 123, 456, 789]

    def __init__(
        self,
        base_output_dir: Path,
        seeds: Optional[List[int]] = None,
        allowed_model_types: Optional[List[str]] = None,
        allowed_feature_sets: Optional[List[str]] = None,
        allowed_scalings: Optional[List[str]] = None,
        allowed_scenarios: Optional[List[str]] = None,
        allowed_anomaly_modes: Optional[List[str]] = None,
        n_configs: int = 20,
        use_parallel: Optional[bool] = None,
    ):
        self.base_output_dir = Path(base_output_dir)
        self.base_output_dir.mkdir(parents=True, exist_ok=True)

        self.seeds = list(seeds) if seeds else list(self.DEFAULT_SEEDS)
        self.allowed_model_types = allowed_model_types
        self.allowed_feature_sets = allowed_feature_sets
        self.allowed_scalings = allowed_scalings
        self.allowed_scenarios = allowed_scenarios
        self.allowed_anomaly_modes = allowed_anomaly_modes
        self.n_configs = int(n_configs)
        self.use_parallel = use_parallel

        # Sonuc bellegi: {seed -> summary dict}
        self.seed_results: Dict[int, Dict[str, Any]] = {}

        logger.info(
            f"[MultiSeedPFAZ2] Initialized: seeds={self.seeds}, "
            f"n_configs={self.n_configs}, output={self.base_output_dir}"
        )

    # -------------------------------------------------------------------------
    # Per-seed kosum
    # -------------------------------------------------------------------------

    def run_single_seed(
        self,
        seed: int,
        datasets_dir: Path,
        training_config_path: Optional[Path] = None,
        gpu_enabled: bool = False,
    ) -> Dict[str, Any]:
        """Tek bir seed icin ParallelAITrainer calistirir.

        Her seed icin ayri bir output alt-dizini kullanilir:
            base_output_dir/seed_<seed>/trained_models/
        """
        if not _TRAINER_AVAILABLE or ParallelAITrainer is None:
            raise RuntimeError(
                "[MultiSeedPFAZ2] ParallelAITrainer import edilemedi. "
                "pfaz_modules.pfaz02_ai_training paketini kontrol edin."
            )

        seed_output_dir = self.base_output_dir / f"seed_{seed}" / "trained_models"
        seed_output_dir.mkdir(parents=True, exist_ok=True)

        logger.info("\n" + "=" * 60)
        logger.info(f"  [MultiSeedPFAZ2] Seed {seed} ile PFAZ2 basliyor")
        logger.info(f"  Output  : {seed_output_dir}")
        logger.info(f"  Basladi : {datetime.now().isoformat()}")
        logger.info("=" * 60 + "\n")

        # numpy global seed -- feature engineering ve random ops icin
        np.random.seed(seed)

        try:
            trainer = ParallelAITrainer(
                datasets_dir=str(datasets_dir),
                output_dir=str(seed_output_dir),
                training_config_path=str(training_config_path) if training_config_path else None,
                gpu_enabled=gpu_enabled,
                use_parallel_training=self.use_parallel,
                allowed_model_types=self.allowed_model_types,
                allowed_feature_sets=self.allowed_feature_sets,
                allowed_scalings=self.allowed_scalings,
                allowed_scenarios=self.allowed_scenarios,
                allowed_anomaly_modes=self.allowed_anomaly_modes,
            )
            run_result = trainer.train_all_models_parallel(
                n_configs=self.n_configs,
                use_parallel=self.use_parallel,
                seed=seed,
            )
        except Exception as exc:
            logger.error(
                f"[MultiSeedPFAZ2] Seed {seed} ParallelAITrainer basarisiz: {exc}",
                exc_info=True,
            )
            raise

        seed_summary: Dict[str, Any] = {
            'seed': seed,
            'completed_at': datetime.now().isoformat(),
            'output_dir': str(seed_output_dir),
            'results': run_result,
        }

        # Per-seed ozet dosyasi
        try:
            summary_path = self.base_output_dir / f"seed_{seed}" / "multiseed_seed_summary.json"
            with open(summary_path, 'w', encoding='utf-8') as f:
                json.dump(seed_summary, f, indent=2, default=str)
        except Exception as exc:
            logger.warning(f"[MultiSeedPFAZ2] seed_{seed} summary yazilamadi: {exc}")

        return seed_summary

    # -------------------------------------------------------------------------
    # Tum seed'ler (sequential)
    # -------------------------------------------------------------------------

    def run_all_seeds(
        self,
        datasets_dir: Path,
        training_config_path: Optional[Path] = None,
        gpu_enabled: bool = False,
    ) -> None:
        """5 seed sequential calistirir. Bir seed coker ise diger seed'ler devam eder."""
        datasets_dir = Path(datasets_dir)

        for seed in self.seeds:
            try:
                self.seed_results[seed] = self.run_single_seed(
                    seed=seed,
                    datasets_dir=datasets_dir,
                    training_config_path=training_config_path,
                    gpu_enabled=gpu_enabled,
                )
            except Exception as exc:
                logger.error(
                    f"[MultiSeedPFAZ2] Seed {seed} basarisiz: {exc}", exc_info=True
                )
                self.seed_results[seed] = {'seed': seed, 'error': str(exc)}
                # Devam et -- diger seed'lere gec

        # Tum seed'ler bittikten sonra aggregate
        self.aggregate_results()

    # -------------------------------------------------------------------------
    # Aggregate: mean + std + CI95
    # -------------------------------------------------------------------------

    def aggregate_results(self) -> Optional[Path]:
        """Tum seed sonuclarini birlestirir, ortalama + std + CI95 hesaplar.

        seed_*/trained_models/**/metrics_*.json dosyalarini glob eder.
        Her (dataset, model_type, config_id) icin seed'ler arasi test_r2
        (yoksa val r2) toplar.

        Returns
        -------
        Path | None
            multiseed_report.xlsx yolu (basarili ise), yoksa None.
        """
        agg_rows: List[Dict[str, Any]] = []

        for seed in self.seeds:
            seed_models_dir = self.base_output_dir / f"seed_{seed}" / "trained_models"
            if not seed_models_dir.exists():
                logger.warning(
                    f"[MultiSeedPFAZ2] seed_{seed}/trained_models bulunamadi, atlaniyor."
                )
                continue

            metrics_files = list(seed_models_dir.rglob("metrics_*.json"))
            logger.info(
                f"[MultiSeedPFAZ2] seed_{seed}: {len(metrics_files)} metrics dosyasi bulundu."
            )

            for mf in metrics_files:
                try:
                    with open(mf, encoding='utf-8') as f:
                        m = json.load(f)
                except Exception as exc:
                    logger.warning(f"[MultiSeedPFAZ2] {mf} okunamadi: {exc}")
                    continue

                # Dosya yolundan dataset/model_type/config_id cikar
                # Yol: seed_<s>/trained_models/<dataset>/<model_type>/<config_id>/metrics_<cfg>.json
                parts = mf.relative_to(seed_models_dir).parts
                dataset_name = parts[0] if len(parts) > 0 else 'unknown'
                model_type = parts[1] if len(parts) > 1 else 'unknown'
                config_id = parts[2] if len(parts) > 2 else 'unknown'

                # R2 degerlerini al (test > val > None)
                test_r2 = m.get('test', {}).get('r2', None)
                val_r2 = m.get('val', {}).get('r2', m.get('val', {}).get('r2_avg', None))
                train_r2 = m.get('train', {}).get('r2', None)
                random_seed = m.get('random_seed', seed)

                agg_rows.append({
                    'seed': seed,
                    'dataset': dataset_name,
                    'model_type': model_type,
                    'config_id': config_id,
                    'test_r2': test_r2,
                    'val_r2': val_r2,
                    'train_r2': train_r2,
                    'random_seed': random_seed,
                    'metrics_path': str(mf),
                })

        if not agg_rows:
            logger.warning(
                "[MultiSeedPFAZ2] Hicbir seed sonucu birlestirilemedi. "
                "Once run_all_seeds() calistirin veya seed dizinlerini kontrol edin."
            )
            self._save_empty_multiseed_summary()
            return None

        df = pd.DataFrame(agg_rows)

        # Birincil metrik: test_r2; yoksa val_r2
        df['primary_r2'] = df['test_r2'].where(df['test_r2'].notna(), df['val_r2'])

        # Per (dataset, model_type, config_id): mean + std + min + max + count
        stats = (
            df.groupby(['dataset', 'model_type', 'config_id'])['primary_r2']
              .agg(['mean', 'std', 'min', 'max', 'count'])
              .reset_index()
              .rename(columns={
                  'mean': 'mean_r2',
                  'std': 'std_r2',
                  'min': 'min_r2',
                  'max': 'max_r2',
                  'count': 'n_seeds',
              })
        )

        # %95 guven araligi (n>=2 ise; t-dagilimi)
        try:
            from scipy import stats as sp_stats

            def _ci(row: pd.Series, side: str) -> float:
                n = int(row['n_seeds'])
                mean_val = float(row['mean_r2']) if pd.notna(row['mean_r2']) else np.nan
                std_val = float(row['std_r2']) if pd.notna(row['std_r2']) else 0.0
                if n < 2 or not np.isfinite(std_val) or std_val == 0:
                    return np.nan
                tcrit = sp_stats.t.ppf(0.975, n - 1)
                half = tcrit * std_val / np.sqrt(n)
                return mean_val - half if side == 'lower' else mean_val + half

            stats['ci95_lower'] = stats.apply(lambda r: _ci(r, 'lower'), axis=1)
            stats['ci95_upper'] = stats.apply(lambda r: _ci(r, 'upper'), axis=1)
        except ImportError:
            logger.warning("[MultiSeedPFAZ2] scipy bulunamadi -- CI95 hesabi atlandi.")
            stats['ci95_lower'] = np.nan
            stats['ci95_upper'] = np.nan

        # --- JSON ozet ---
        summary_path = self.base_output_dir / 'multiseed_summary.json'
        try:
            with open(summary_path, 'w', encoding='utf-8') as f:
                json.dump(
                    {
                        'seeds': self.seeds,
                        'n_configs': self.n_configs,
                        'completed_at': datetime.now().isoformat(),
                        'stats': stats.replace({np.nan: None}).to_dict('records'),
                        'raw_n_rows': len(df),
                    },
                    f,
                    indent=2,
                    default=str,
                )
            logger.info(f"[MultiSeedPFAZ2] JSON ozet: {summary_path}")
        except Exception as exc:
            logger.warning(f"[MultiSeedPFAZ2] JSON ozet yazilamadi: {exc}")

        # --- Excel rapor ---
        excel_path = self.base_output_dir / 'multiseed_report.xlsx'
        try:
            with pd.ExcelWriter(excel_path, engine='openpyxl') as writer:
                df.to_excel(writer, sheet_name='Raw_Per_Seed', index=False)
                stats.to_excel(writer, sheet_name='Aggregated_Stats', index=False)
            logger.info(f"[MultiSeedPFAZ2] Excel rapor: {excel_path}")
        except Exception as exc:
            logger.warning(f"[MultiSeedPFAZ2] Excel rapor yazilamadi: {exc}")
            return None

        logger.info("\n" + "=" * 60)
        logger.info("  [MultiSeedPFAZ2] Multi-seed analizi tamamlandi")
        logger.info(f"  Ozet  : {summary_path}")
        logger.info(f"  Excel : {excel_path}")
        logger.info("=" * 60 + "\n")

        try:
            top = stats.nlargest(10, 'mean_r2')[
                ['dataset', 'model_type', 'config_id', 'mean_r2', 'std_r2', 'n_seeds']
            ]
            logger.info("[MultiSeedPFAZ2] Top-10 config (mean_r2):\n" + top.to_string(index=False))
        except Exception:
            pass

        return excel_path

    def _save_empty_multiseed_summary(self) -> None:
        """Hicbir seed sonucu yoksa bos summary dosyasi yaz."""
        summary_path = self.base_output_dir / 'multiseed_summary.json'
        try:
            with open(summary_path, 'w', encoding='utf-8') as f:
                json.dump(
                    {
                        'seeds': self.seeds,
                        'completed_at': datetime.now().isoformat(),
                        'stats': [],
                        'raw_n_rows': 0,
                        'note': 'Hicbir seed sonucu birlestirilemedi.',
                    },
                    f,
                    indent=2,
                )
        except Exception as exc:
            logger.warning(f"[MultiSeedPFAZ2] Bos summary yazilamadi: {exc}")


# -------------------------------------------------------------------------
# CLI
# -------------------------------------------------------------------------

def _build_arg_parser():
    import argparse

    p = argparse.ArgumentParser(
        description='PFAZ2 Multi-Seed AI Training Runner (nuclear-data-revision)'
    )
    p.add_argument(
        'output_base',
        type=str,
        help='Multi-seed cikti koku (orn. hpcv1_outputs_multiseed)',
    )
    p.add_argument(
        '--datasets-dir',
        type=str,
        default='hpcv1_outputs/generated_datasets',
        help='PFAZ1 cikti dizini (default: hpcv1_outputs/generated_datasets)',
    )
    p.add_argument(
        '--training-config-path',
        type=str,
        default=None,
        help='training_configs JSON yolu (opsiyonel)',
    )
    p.add_argument(
        '--seeds',
        type=int,
        nargs='+',
        default=[42, 7, 123, 456, 789],
        help='Seed listesi (default: 42 7 123 456 789)',
    )
    p.add_argument(
        '--n-configs',
        type=int,
        default=20,
        help='Her seed icin config sayisi (default: 20)',
    )
    p.add_argument(
        '--model-types',
        type=str,
        nargs='+',
        default=None,
        help='Izin verilen model tipleri (orn. RF XGBoost)',
    )
    p.add_argument(
        '--aggregate-only',
        action='store_true',
        help='Yeni kosum yapma, sadece mevcut seed_* dizinlerini agrege et',
    )
    p.add_argument(
        '--gpu',
        action='store_true',
        help='GPU egitimi etkinlestir',
    )
    return p


def main() -> None:  # pragma: no cover -- CLI entry
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    )
    parser = _build_arg_parser()
    args = parser.parse_args()

    runner = MultiSeedPFAZ2Runner(
        base_output_dir=Path(args.output_base),
        seeds=list(args.seeds),
        n_configs=args.n_configs,
        allowed_model_types=args.model_types,
    )

    if args.aggregate_only:
        runner.aggregate_results()
    else:
        runner.run_all_seeds(
            datasets_dir=Path(args.datasets_dir),
            training_config_path=Path(args.training_config_path) if args.training_config_path else None,
            gpu_enabled=args.gpu,
        )


if __name__ == '__main__':  # pragma: no cover
    main()
