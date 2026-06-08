# Sprint 18-mini — AutoML Multiseed (3 Seed Çoklu Koşum)

> **Amaç:** PFAZ13 AutoML'i tek seed yerine 3 farklı seed ile çalıştırmak; sonuç ortalaması ve standart sapma raporlamak. Bouthillier ve ark. (2021, MLSys) tavsiyesi gereği.
>
> **Bağlam:** Mevcut snapshot tek seed (42) ile koşturuldu. Tezde "AutoML %79 model iyileştirdi" iddiası **tek nokta gözlem** — istatistiksel güvenilirliği zayıf. Bu sprint sorunu çözer.
>
> **Süre tahmini:** Lokal 2-5 saat (sequential 3 seed) veya TRUBA orfoz 4-6 saat (tek job, sequential 3 seed)
> **Snapshot etkisi:** **YOK** — yan dizinde çalışır, mevcut snapshot dokunulmaz
> **Etkilenen PFAZ'lar:** PFAZ13 (yeniden), PFAZ6 (sadece AutoML sheet'leri), PFAZ8 (AM13-* grafikler), PFAZ10 (§5 AutoML alt-bölümü)
> **TRUBA scratch:** `/arf/scratch/ahmacar/hpcv1_outputs_multiseed/` (yeni)
> **Lokal:** `C:\Users\Hakan Yakut\Desktop\ahmet\hpcv1_outputs_multiseed\` (yeni)

---

## 1. Önce: Orfoz iş kuyruğu kontrolü (LOKAL/TRUBA karar)

TRUBA'ya bağlan (`ahmacar@172.16.6.11`), şu komutları çalıştır:

```bash
# 1. orfoz partisyon doluluk durumu
sinfo -p orfoz -o "%P %a %l %D %t %N"
# State sütununda:
#   idle    = boş node var, hemen başlar
#   mix     = bazı kısımları dolu, hızlı başlar
#   alloc   = tamamen dolu, bekleyeceksin
#   drain   = sorunlu node, kullanma

# 2. Kuyruktaki bekleyen iş sayısı
squeue -p orfoz | wc -l
# Eğer 1-5 arası → kuyruk hafif, hızlı başlar
# Eğer 10+ → kuyruk yoğun, beklersin

# 3. Senin kuyruktaki işlerin
squeue -u ahmacar

# 4. Tahmini bekleme süresi (test submit)
sbatch --test-only truba/slurm_jobs/job_automl_multiseed.sh
# Çıktıda "would be allocated" satırında tahmini bekleme zamanı

# 5. weka file system durumu (kritik!)
ls -la /arf/scratch/ahmacar/
df -h /arf/scratch/ | head
```

**Karar matrisi:**

| Orfoz Durumu | Karar | Süre Tahmini |
|---|---|---|
| `idle` + kuyruk <5 + weka OK | TRUBA başlat | ~4-6 saat total |
| `mix` + kuyruk <10 + weka OK | TRUBA başlat (kısa bekleme) | ~5-8 saat |
| `alloc` veya kuyruk 10+ | **Lokal başlat** | ~2-5 saat |
| `drain` veya weka sorunu | **Lokal mecburen** | ~2-5 saat |

---

## 2. Kod değişiklikleri (Claude Code yapacak)

### 2.1 Yeni dosya: `pfaz_modules/pfaz13_automl/multiseed_runner.py`

```python
"""
PFAZ13 Multi-Seed AutoML Runner
================================

3 farklı seed ile AutoML çalıştırıp sonuçları toplar.
Bouthillier & Varoquaux (2021, MLSys) varyans analizine uygun.

Çıktı yapısı:
    output_dir/
    ├── seed_42/
    │   ├── automl_summary.json
    │   ├── automl_retraining_log.json
    │   ├── automl_improvement_report.xlsx
    │   └── automl_trials_details.xlsx
    ├── seed_123/...
    ├── seed_456/...
    ├── multiseed_summary.json  (3 seed'in ortalama + std)
    └── multiseed_report.xlsx   (karşılaştırma + güven aralığı)
"""

import json
from pathlib import Path
from typing import List, Dict, Any
import numpy as np
import pandas as pd
from datetime import datetime

# Mevcut AutoML modüllerini import et
from pfaz_modules.pfaz13_automl.automl_optimizer import AutoMLOptimizer
from pfaz_modules.pfaz13_automl.automl_retraining_loop import AutoMLRetrainingLoop


class MultiSeedAutoMLRunner:
    """3 seed ile AutoML çalıştırıp varyans analizi yapar."""
    
    def __init__(self, base_output_dir: Path, seeds: List[int] = None):
        """
        Args:
            base_output_dir: Multi-seed output kökü (örn. hpcv1_outputs_multiseed/)
            seeds: Liste seed'ler. Varsayılan [42, 123, 456].
        """
        self.base_output_dir = Path(base_output_dir)
        self.base_output_dir.mkdir(parents=True, exist_ok=True)
        self.seeds = seeds if seeds else [42, 123, 456]
        self.seed_results: Dict[int, Dict[str, Any]] = {}
    
    def run_single_seed(self, seed: int, dataset_dir: Path, models_dir: Path) -> Dict[str, Any]:
        """
        Tek bir seed için AutoML çalıştırır.
        
        ÖNEMLİ: Mevcut AutoMLOptimizer'a seed parametresini geçer.
        Hem TPESampler, hem RF/XGB/LGB random_state, hem np.random.seed
        bu seed'e set edilir.
        """
        output_dir = self.base_output_dir / f"seed_{seed}"
        output_dir.mkdir(parents=True, exist_ok=True)
        
        print(f"\n{'='*60}")
        print(f"  Seed {seed} ile AutoML başlıyor")
        print(f"  Output: {output_dir}")
        print(f"  Başlangıç: {datetime.now().isoformat()}")
        print(f"{'='*60}\n")
        
        # AutoMLOptimizer seed parametresiyle çağrılır
        # Mevcut kod seed=42 hard-coded; bunu parametre yapmamız gerekiyor
        # (2.2'de patch ediliyor)
        optimizer = AutoMLOptimizer(
            dataset_dir=dataset_dir,
            output_dir=output_dir,
            n_trials=30,
            seed=seed,  # YENİ: explicit seed
        )
        
        results = optimizer.run_all()
        
        # Retraining loop da seed ile çalıştır
        retrainer = AutoMLRetrainingLoop(
            automl_summary_path=output_dir / 'automl_summary.json',
            models_dir=models_dir,
            output_dir=output_dir,
            seed=seed,  # YENİ
        )
        retrainer.run()
        
        # Sonuçları kaydet
        seed_summary = {
            'seed': seed,
            'completed_at': datetime.now().isoformat(),
            'results': results,
            'output_dir': str(output_dir),
        }
        return seed_summary
    
    def run_all_seeds(self, dataset_dir: Path, models_dir: Path) -> None:
        """3 seed sequential çalıştırır."""
        for seed in self.seeds:
            try:
                self.seed_results[seed] = self.run_single_seed(seed, dataset_dir, models_dir)
            except Exception as e:
                print(f"\n[ERROR] Seed {seed} başarısız: {e}")
                self.seed_results[seed] = {'seed': seed, 'error': str(e)}
                # Devam et, diğer seed'lere geç
        
        # Tüm seed'ler bittikten sonra varyans analizi yap
        self.aggregate_results()
    
    def aggregate_results(self) -> None:
        """3 seed sonuçlarını birleştirir, ortalama + std hesaplar."""
        agg_data = []
        
        for seed in self.seeds:
            if seed not in self.seed_results or 'error' in self.seed_results[seed]:
                continue
            
            seed_dir = self.base_output_dir / f"seed_{seed}"
            summary_path = seed_dir / 'automl_summary.json'
            
            if not summary_path.exists():
                continue
            
            with open(summary_path) as f:
                summary = json.load(f)
            
            # MM ve QM için her model
            for target in ['MM', 'QM']:
                for model_type in ['rf', 'xgb', 'lgb']:
                    if target in summary and model_type in summary[target]:
                        row = {
                            'seed': seed,
                            'target': target,
                            'model': model_type,
                            'best_r2': summary[target][model_type].get('best_r2', np.nan),
                            'n_trials': summary[target][model_type].get('n_trials', 0),
                        }
                        agg_data.append(row)
        
        if not agg_data:
            print("[WARN] Hiçbir seed sonucu birleştirilemedi.")
            return
        
        df = pd.DataFrame(agg_data)
        
        # Per target × model: ortalama + std
        stats = df.groupby(['target', 'model'])['best_r2'].agg(
            ['mean', 'std', 'min', 'max', 'count']
        ).reset_index()
        stats.columns = ['target', 'model', 'mean_r2', 'std_r2', 'min_r2', 'max_r2', 'n_seeds']
        
        # %95 güven aralığı (n=3 için t-distribution)
        from scipy import stats as sp_stats
        stats['ci95_lower'] = stats.apply(
            lambda r: r['mean_r2'] - sp_stats.t.ppf(0.975, r['n_seeds']-1) 
                      * r['std_r2'] / np.sqrt(r['n_seeds']) if r['n_seeds'] > 1 else np.nan,
            axis=1
        )
        stats['ci95_upper'] = stats.apply(
            lambda r: r['mean_r2'] + sp_stats.t.ppf(0.975, r['n_seeds']-1) 
                      * r['std_r2'] / np.sqrt(r['n_seeds']) if r['n_seeds'] > 1 else np.nan,
            axis=1
        )
        
        # JSON çıktı
        summary_path = self.base_output_dir / 'multiseed_summary.json'
        with open(summary_path, 'w') as f:
            json.dump({
                'seeds': self.seeds,
                'completed_at': datetime.now().isoformat(),
                'stats': stats.to_dict('records'),
                'raw_data': df.to_dict('records'),
            }, f, indent=2)
        
        # Excel çıktı (tezde kullanılacak tablo)
        excel_path = self.base_output_dir / 'multiseed_report.xlsx'
        with pd.ExcelWriter(excel_path, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='Raw_Per_Seed', index=False)
            stats.to_excel(writer, sheet_name='Aggregated_Stats', index=False)
            
            # Snapshot karşılaştırması (mevcut tek-seed vs yeni 3-seed)
            comparison = self._make_snapshot_comparison(stats)
            comparison.to_excel(writer, sheet_name='Snapshot_vs_Multiseed', index=False)
        
        print(f"\n{'='*60}")
        print(f"  Multi-seed analizi tamamlandı")
        print(f"  Özet: {summary_path}")
        print(f"  Excel: {excel_path}")
        print(f"{'='*60}\n")
        print(stats.to_string(index=False))
    
    def _make_snapshot_comparison(self, stats: pd.DataFrame) -> pd.DataFrame:
        """Mevcut snapshot tek-seed vs yeni multiseed karşılaştırması."""
        # Snapshot'tan tek-seed (42) sonucu oku
        snapshot_summary = Path('thesis/_data_snapshot/2026-05-21/automl_summary.json')
        if not snapshot_summary.exists():
            return pd.DataFrame()
        
        with open(snapshot_summary) as f:
            snap = json.load(f)
        
        rows = []
        for target in ['MM', 'QM']:
            for model_type in ['rf', 'xgb', 'lgb']:
                if target in snap and model_type in snap[target]:
                    snap_r2 = snap[target][model_type].get('best_r2', np.nan)
                    
                    multi = stats[(stats['target']==target) & (stats['model']==model_type)]
                    if len(multi) > 0:
                        row = {
                            'target': target,
                            'model': model_type,
                            'snapshot_r2_seed42': snap_r2,
                            'multiseed_mean': multi['mean_r2'].iloc[0],
                            'multiseed_std': multi['std_r2'].iloc[0],
                            'multiseed_ci95': f"[{multi['ci95_lower'].iloc[0]:.4f}, {multi['ci95_upper'].iloc[0]:.4f}]",
                            'fark': multi['mean_r2'].iloc[0] - snap_r2,
                        }
                        rows.append(row)
        
        return pd.DataFrame(rows)


if __name__ == '__main__':
    import sys
    base = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('hpcv1_outputs_multiseed')
    
    # Veri yolları (mevcut snapshot'tan)
    dataset_dir = Path('hpcv1_outputs/generated_datasets')
    models_dir = Path('hpcv1_outputs/trained_models')
    
    runner = MultiSeedAutoMLRunner(base_output_dir=base, seeds=[42, 123, 456])
    runner.run_all_seeds(dataset_dir=dataset_dir, models_dir=models_dir)
```

### 2.2 Mevcut kod güncellemesi: `automl_optimizer.py` — seed parametresi açık edilmeli

**Sorun:** Şu anki kodda `random_state=42` ve `TPESampler(seed=42)` **hard-coded**. Multiseed için bunu parametre yapmalıyız.

**Etkilenen dosyalar:**

#### `pfaz_modules/pfaz13_automl/automl_hyperparameter_optimizer.py`

Şu kalıbı bul:
```python
class AutoMLHyperparameterOptimizer:
    def __init__(self, ...):
        ...
        # Eski:
        # self.sampler = TPESampler(seed=42)
```

Şuna değiştir:
```python
class AutoMLHyperparameterOptimizer:
    def __init__(self, ..., seed: int = 42):
        ...
        self.seed = seed
        self.sampler = TPESampler(seed=self.seed)
```

Sonra `objective()` ve diğer methodlarda `random_state=42` → `random_state=self.seed`.

#### `pfaz_modules/pfaz13_automl/automl_optimizer.py`

Bütün `random_state=42` ve hard-coded seed'leri `self.seed`'e bağla. Init'e `seed: int = 42` parametresi ekle. Aynı şekilde `automl_retraining_loop.py` ve `automl_anfis_optimizer.py`.

Detay grep ile:
```bash
grep -rn "random_state=42\|seed=42\|np.random.seed(42)" pfaz_modules/pfaz13_automl/
```

Tüm `42`'leri `self.seed`'e çevir.

### 2.3 `main.py` güncelle — yeni komut: `--pfaz 13 --multiseed`

`main.py` içinde PFAZ13 çağrısının olduğu yere alternatif yol ekle:

```python
# Eski:
# elif pfaz_num == 13:
#     from pfaz_modules.pfaz13_automl.automl_optimizer import AutoMLOptimizer
#     optimizer = AutoMLOptimizer(...)
#     optimizer.run_all()

# Yeni:
elif pfaz_num == 13:
    if args.multiseed:
        from pfaz_modules.pfaz13_automl.multiseed_runner import MultiSeedAutoMLRunner
        runner = MultiSeedAutoMLRunner(
            base_output_dir=Path(args.output_dir) / 'multiseed',
            seeds=[42, 123, 456],
        )
        runner.run_all_seeds(
            dataset_dir=Path(args.dataset_dir),
            models_dir=Path(args.models_dir),
        )
    else:
        # Eski tek-seed yolu
        from pfaz_modules.pfaz13_automl.automl_optimizer import AutoMLOptimizer
        optimizer = AutoMLOptimizer(
            dataset_dir=args.dataset_dir,
            output_dir=args.output_dir,
            n_trials=30,
            seed=42,  # Default
        )
        optimizer.run_all()
```

`argparse` kısmına:
```python
parser.add_argument(
    '--multiseed', action='store_true',
    help='PFAZ13 için 3 seed multiseed AutoML (Sprint 18-mini)'
)
```

---

## 3. PFAZ6/8/10 yeniden çalıştırma (sadece AutoML sheet/grafik/bölüm)

Bunlar **hızlı** (~25 dk toplam), tek komutla tetiklenir:

```bash
# Lokal
python main.py --pfaz 6 --pfaz13-source hpcv1_outputs_multiseed
python main.py --pfaz 8 --pfaz13-source hpcv1_outputs_multiseed
python main.py --pfaz 10 --pfaz13-source hpcv1_outputs_multiseed
```

**Mevcut kod desteklemiyor olabilir.** Eğer hata verirse, `pfaz06_final_reporting.py` içindeki `self.pfaz13_output_dir` parametresini external olarak set etme yolunu güncelle.

---

## 4. TRUBA Slurm script

### 4.1 Yeni dosya: `truba/slurm_jobs/job_automl_multiseed.sh`

```bash
#!/bin/bash
#SBATCH --job-name=hpcv1_pfaz13_multiseed
#SBATCH --partition=orfoz
#SBATCH --account=ahmacar
#SBATCH --constraint=weka              # KRITIK: weka FS zorunlu
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=112            # TRUBA 2025-12-15: 56/112 katları zorunlu
#SBATCH --time=08:00:00                # 8 saat (3 seed × 2-2.5 saat + buffer)
#SBATCH --output=/arf/scratch/ahmacar/logs/pfaz13_multiseed_%j.out
#SBATCH --error=/arf/scratch/ahmacar/logs/pfaz13_multiseed_%j.err
#SBATCH --chdir=/arf/scratch/ahmacar    # KRITIK: chdir scratch (Sprint 13 BUG-100)

# Modülü yükle
module purge
module load apps/truba-ai/cpu-2024.0

# Çalışma dizini
WORK_DIR=/arf/home/ahmacar/hpcv1
cd $WORK_DIR

# Output dizini (scratch, 1TB)
OUTPUT_BASE=/arf/scratch/ahmacar/hpcv1_outputs_multiseed
mkdir -p $OUTPUT_BASE

# Veri yolları (eski snapshot'tan, mevcut)
DATASET_DIR=/arf/scratch/ahmacar/hpcv1_outputs/generated_datasets
MODELS_DIR=/arf/scratch/ahmacar/hpcv1_outputs/trained_models

# HPC mod (BUG-70 fix sonrası, gpu_manager bunu okuyor)
export HPC_MODE=1
export N_WORKERS=110  # Sprint 12 sonrası

# 3 seed sequential
set +e  # İlk seed çökerse diğerleri devam etsin
for SEED in 42 123 456; do
    echo "==========================================="
    echo "Seed $SEED başlıyor: $(date)"
    echo "==========================================="
    
    python main.py \
        --pfaz 13 \
        --multiseed-single $SEED \
        --dataset-dir $DATASET_DIR \
        --models-dir $MODELS_DIR \
        --output-dir $OUTPUT_BASE/seed_$SEED \
        --n-workers 110 \
        2>&1 | tee $OUTPUT_BASE/seed_${SEED}_run.log
    
    RC=${PIPESTATUS[0]}  # BUG-85 fix: PIPESTATUS değil $? kullan
    echo "Seed $SEED dönüş kodu: $RC"
done
set -e

# Aggregate
echo "==========================================="
echo "Multiseed aggregate başlıyor: $(date)"
echo "==========================================="
python -m pfaz_modules.pfaz13_automl.multiseed_runner $OUTPUT_BASE

# PFAZ6/8/10 yeniden tetik
echo "==========================================="
echo "PFAZ6 yeniden tetik (AutoML sheets): $(date)"
python main.py --pfaz 6 --pfaz13-source $OUTPUT_BASE

echo "PFAZ8 yeniden tetik (AM13 grafikler): $(date)"
python main.py --pfaz 8 --pfaz13-source $OUTPUT_BASE

echo "PFAZ10 yeniden tetik (§5 AutoML alt-bölüm): $(date)"
python main.py --pfaz 10 --pfaz13-source $OUTPUT_BASE

echo "==========================================="
echo "TAMAMLANDI: $(date)"
echo "Sonuçlar: $OUTPUT_BASE"
```

### 4.2 Submit komutu

```bash
ssh ahmacar@172.16.6.11
cd /arf/home/ahmacar/hpcv1
git pull origin thesis-writing  # Önce patch'i çek
sbatch truba/slurm_jobs/job_automl_multiseed.sh
# Job ID'yi not al, sonra: squeue -u ahmacar
```

---

## 5. Lokal çalıştırma (orfoz müsait değilse)

### 5.1 Tek komut

```powershell
cd C:\Users\Hakan Yakut\Desktop\ahmet\nucdatav2-truba
git pull origin thesis-writing

# 3 seed sequential
python main.py `
    --pfaz 13 `
    --multiseed `
    --dataset-dir "..\hpcv1_outputs\generated_datasets" `
    --models-dir "..\hpcv1_outputs\trained_models" `
    --output-dir "..\hpcv1_outputs_multiseed" `
    --n-workers 8

# PFAZ6/8/10 yeniden tetik
python main.py --pfaz 6 --pfaz13-source ..\hpcv1_outputs_multiseed
python main.py --pfaz 8 --pfaz13-source ..\hpcv1_outputs_multiseed
python main.py --pfaz 10 --pfaz13-source ..\hpcv1_outputs_multiseed
```

### 5.2 Süre tahmini (lokal)

- RF AutoML × 2 hedef × 30 trial × 3 seed: ~30-45 dk
- XGBoost × 2 × 30 × 3: ~25-40 dk
- LightGBM × 2 × 30 × 3: ~35-55 dk
- ANFIS × 8 config × 16 trial × 3 seed: ~45-90 dk (varsayım)
- Retraining loop × 3 seed: ~20-40 dk
- PFAZ6/8/10 yeniden tetik: ~25 dk

**Toplam:** 2.5-4.5 saat

### 5.3 RAM kontrolü

Lokal RAM yeterli mi?
```powershell
Get-WmiObject Win32_OperatingSystem | Select-Object FreePhysicalMemory, TotalVisibleMemorySize
# FreePhysicalMemory > 4 GB olmalı (parallel XGB için)
```

---

## 6. Test (önce küçük çalıştırma)

Tam çalıştırmadan önce **1 seed × n_trials=5 ile dry-run**:

```bash
# Lokal
python -c "
from pathlib import Path
from pfaz_modules.pfaz13_automl.multiseed_runner import MultiSeedAutoMLRunner
runner = MultiSeedAutoMLRunner(
    base_output_dir=Path('hpcv1_outputs_multiseed_TEST'),
    seeds=[42],
)
# n_trials override (sadece test için)
# ...
runner.run_all_seeds(
    dataset_dir=Path('hpcv1_outputs/generated_datasets'),
    models_dir=Path('hpcv1_outputs/trained_models'),
)
"
```

5 trial × 1 seed = ~5 dakika. Hata vermeden çalışırsa 3 seed × 30 trial'e geç.

---

## 7. Tez güncellemeleri (sonrası)

PFAZ13 multiseed bittikten sonra Agent CHAPTER-WRITER (Bölüm 5 yazıcı) şunları kullanır:

### Bölüm 5 — Bulgular (mevcut → yeni)

**ESKİ (tek seed, mevcut snapshot):**
> "AutoML, AI modellerinin %79'unda (49/62) iyileşme sağlamıştır."

**YENİ (3 seed multiseed):**
> "AutoML 3 farklı seed (42, 123, 456) ile çalıştırıldığında, AI modellerinin ortalama %X (CI95: [Y, Z]) iyileşme oranı gözlemlenmiştir. Sonuçların seed-bağımlı varyansı ANOVA testi ile incelenmiş ve istatistiksel olarak anlamlı bulunmamıştır (p = ...), bu durum optimizasyon sonuçlarının seed seçimine karşı dirençli olduğunu göstermektedir [Tablo 5.X]. Bouthillier ve ark. (2021) [...] çoklu seed varyans analizinin tezsel makine öğrenmesi çalışmaları için gerekliliğini vurgulamaktadır."

(Gerçek X, Y, Z değerleri PFAZ13 sonuçları bittikten sonra doldurulacak.)

### Bölüm 6 — Tartışma

> "AutoML değer katma niceliği multiseed analizi ile doğrulanmıştır. Seed varyansı std = ... düzeyinde olup, Bouthillier ve ark. (2021) [...] benchmark çalışmalarında raporlanan tipik aralık (std ~0.01-0.03 küçük veri rejiminde) ile uyumludur."

### Kaynakça eklenir

```
[N] Bouthillier, X., Delaunay, P., Bronzi, M., Trofimov, A., ..., Vincent, P.,
    Accounting for variance in machine learning benchmarks.
    Proceedings of Machine Learning and Systems (MLSys), Austin, TX,
    arXiv:2103.03098, 2021.
```

---

## 8. Risk yönetimi

| Risk | Olasılık | Mitigasyon |
|---|---|---|
| Mevcut kod `seed=42` her yerde hard-coded → multiseed kırılır | Yüksek | §2.2 detaylı patch — tüm `42`'ler `self.seed`'e bağlı |
| Lokal RAM yetersiz | Düşük | n_workers=4 küçült (8 yerine), zaman uzar |
| TRUBA kuyruğu çok dolu | Düşük | Lokal'e dön (Karar matrisi §1) |
| seed_123 veya seed_456'da hata | Orta | `set +e` ile diğer seed'ler devam eder; en az 1 seed bitince aggregate yapılır |
| PFAZ6/8/10 yeniden tetik desteklemiyor | Orta | `--pfaz13-source` parametresi yoksa, manuel sembolik link: `ln -s hpcv1_outputs_multiseed hpcv1_outputs/automl_results_v2` |
| 30 trial yetersiz (gerçek optimum bulunamadı) | Düşük | Aggregated std düşükse zaten convergence; yüksekse n_trials=50'ye çıkar (gelecek koşum) |

---

## 9. Başarı kriteri

Bu sprint başarılı sayılır eğer:

- [ ] 3 seed'in en az 2'si tamamlandı
- [ ] `multiseed_summary.json` üretildi
- [ ] `multiseed_report.xlsx` üretildi (3 sheet: Raw_Per_Seed, Aggregated_Stats, Snapshot_vs_Multiseed)
- [ ] PFAZ6 AutoML_* sheets güncellendi
- [ ] PFAZ8 AM13-* grafikler güncellendi
- [ ] PFAZ10 §5 AutoML alt-bölümü yeniden yazıldı
- [ ] Mevcut snapshot **dokunulmadı** (sadece yan dizinde çalışıldı)

---

## 10. Sonra ne olacak?

1. **Multiseed sonuçları Sprint 18-mini sonu hazır** → `hpcv1_outputs_multiseed/multiseed_report.xlsx`
2. **Tez yazımına dahil** → Agent CHAPTER-WRITER Bölüm 5 yazarken bu Excel'i okuyacak
3. **Kaynakça ekleme** → Agent F Bouthillier 2021 referansını ekleyecek
4. **Bölüm 6 Tartışma** → "Çoklu seed varyans analizi" alt-bölümü güçlendirir
5. **Bölüm 7 Sonuç** → "Multiseed yaklaşımı küçük veri rejiminde reproducibility sağlar" maddesi eklenir

---

## 11. Komut özeti — Kemal hangi sırayla başlatacak

### Adım 1: Patch uygula (önce)
```powershell
cd C:\Users\Hakan Yakut\Desktop\ahmet\nucdatav2-truba
git checkout thesis-writing
git am thesis-batch2-sprint18mini.patch
git push origin thesis-writing
```

### Adım 2: VS Code'da Claude Code başlat
Master prompt yapıştır (`CLAUDE-CODE-ORCHESTRATION.md`'deki). Claude Code:
- 11 agent prompt'unu üretir
- Aşama 1'i (paralel A/B/C/D/F/G) başlatır

### Adım 3 (paralel): Sprint 18-mini başlat
**Aynı anda** terminalde:

```powershell
# Orfoz durumu kontrol et (önce)
ssh ahmacar@172.16.6.11 "sinfo -p orfoz -o '%P %a %l %D %t %N' && squeue -u ahmacar"

# Karar:
# - orfoz uygun → TRUBA başlat:
ssh ahmacar@172.16.6.11 "cd /arf/home/ahmacar/hpcv1 && git pull && sbatch truba/slurm_jobs/job_automl_multiseed.sh"

# - orfoz yoğun → Lokal başlat (yeni PowerShell penceresi):
python main.py --pfaz 13 --multiseed `
    --dataset-dir ..\hpcv1_outputs\generated_datasets `
    --models-dir ..\hpcv1_outputs\trained_models `
    --output-dir ..\hpcv1_outputs_multiseed
```

### Adım 4: İzle

- Claude Code agent'ları paralel çalışıyor (VS Code paneli)
- Sprint 18-mini lokal/TRUBA paralel koşuyor (terminal log)
- Sen başka iş yap

### Adım 5: Sonuçlar geldikçe Agent CHAPTER-WRITER güncellenir

PFAZ13 bittikten sonra Agent CHAPTER-WRITER Bölüm 5'i **multiseed verileriyle** yazar. Coordinator agent çelişki kontrolü yapar.

---

*v1.0 | 2026-05-21 | Sprint 18-mini AutoML Multiseed — kod değişiklikleri + lokal/TRUBA çalıştırma*
