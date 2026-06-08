"""
ANFIS Smoke Test - A0 adimi
Tek dataset + tek config ile ANFIS lokal egitim testi.
KURAL 29: commit yok. ND-PATTERN-7: runtime simulasyon.
"""

import sys
import json
import logging
from pathlib import Path

# Proje koku
ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s %(levelname)s %(message)s'
)
logger = logging.getLogger('anfis_smoke')

DS_PATH = Path('C:/Users/Hakan Yakut/Desktop/ahmet/hpcv1_outputs/generated_datasets/MM_ALL_S80_AZSNNNP_NoScaling_Stratified')
OUT_PATH = Path('C:/Users/Hakan Yakut/Desktop/ahmet/hpcv1_outputs/anfis_smoke_test_out')
OUT_PATH.mkdir(parents=True, exist_ok=True)

def main():
    logger.info("=== ANFIS Smoke Test A0 ===")
    logger.info(f"Dataset: {DS_PATH}")

    # 1. Import kontrolu
    try:
        from pfaz_modules.pfaz03_anfis_training import ANFISParallelTrainerV2
        logger.info("IMPORT: ANFISParallelTrainerV2 OK")
    except Exception as e:
        logger.error(f"IMPORT FAIL: {e}")
        sys.exit(1)

    # 2. Trainer instantiate
    trainer = ANFISParallelTrainerV2(
        datasets_dir=str(DS_PATH.parent),
        output_dir=str(OUT_PATH),
        n_workers=1,
        use_config_manager=False,
        use_adaptive_strategy=False,
        use_performance_analyzer=False,
        save_datasets=False,
    )

    # 3. load_dataset test - runtime simulasyon
    logger.info("--- load_dataset() test ---")
    try:
        result = trainer.load_dataset(DS_PATH)
        X_train, y_train, X_val, y_val, X_test, y_test, nucleus_names, feature_cols = result
        logger.info(f"LOAD OK: X_train.shape={X_train.shape}, y_train.shape={y_train.shape}")
        logger.info(f"X_val.shape={X_val.shape}, X_test.shape={X_test.shape}")
        logger.info(f"feature_cols={feature_cols}")
        logger.info(f"y_train sample (first 3): {y_train[:3].flatten()}")
    except Exception as e:
        logger.error(f"LOAD FAIL: {type(e).__name__}: {e}")
        import traceback; traceback.print_exc()
        sys.exit(2)

    # 4. Tek config ile egitim (gaussian subclust)
    logger.info("--- Training: gaussian subclust n_rules=8 ---")

    # ANFIS config
    config = {
        'config_id': 'CFG_SubClust_Gauss_8',
        'mf_type': 'gaussian',
        'method': 'subclust',
        'n_mfs': 8,
        'max_iter': 50,
        'learning_rate': 0.01,
        'lbfgs_max_iter': 100,
    }

    from pfaz_modules.pfaz03_anfis_training.anfis_parallel_trainer_v2 import ANFISTrainingJob
    job = ANFISTrainingJob(
        job_id='smoke_001',
        config=config,
        dataset_path=DS_PATH,
        dataset_name=DS_PATH.name,
        output_dir=OUT_PATH / DS_PATH.name / config['config_id'],
        training_mode='standard',
    )
    job.output_dir.mkdir(parents=True, exist_ok=True)

    try:
        result = trainer._train_single_job(job)
        logger.info(f"TRAINING RESULT: success={result.success}")
        if result.success:
            m = result.metrics
            train_r2 = m.get('train', {}).get('r2', float('nan'))
            val_r2   = m.get('val',   {}).get('r2', float('nan'))
            test_r2  = m.get('test',  {}).get('r2', float('nan'))
            gap = max(train_r2, val_r2, test_r2) - min(train_r2, val_r2, test_r2)
            logger.info(f"  train_r2={train_r2:.4f}  val_r2={val_r2:.4f}  test_r2={test_r2:.4f}  gap={gap:.4f}")
            logger.info("TRUBA referans: train=0.735 val=0.764 test=0.765 (gaussian subclust CFG_SubClust_8)")
        else:
            logger.error(f"TRAINING FAILED: {result.error_message}")
    except Exception as e:
        logger.error(f"_train_single_job EXCEPTION: {type(e).__name__}: {e}")
        import traceback; traceback.print_exc()
        sys.exit(3)

    logger.info("=== Smoke Test Tamamlandi ===")

if __name__ == '__main__':
    main()
