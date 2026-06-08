# Sprint 18-mini AutoML Multiseed -- Calistirma Kilavuzu

> **Amac:** PFAZ13 AutoML'i 3 seed (42, 123, 456) ile sequential calistirip
> Bouthillier ve ark. (2021, MLSys) varyans analizi uygun tek-nokta gozlem
> sorununu cozmek.
>
> **Snapshot etkisi:** YOK -- yan dizinde calisir, mevcut snapshot dokunulmaz.
> **Hedef cikti:** `multiseed_summary.json` + `multiseed_report.xlsx`.

---

## 1. Karar Matrisi: Lokal vs TRUBA

Once **TRUBA orfoz** durumunu kontrol et:

```bash
ssh ahmacar@172.16.6.11
sinfo -p orfoz -o "%P %a %l %D %t %N"
squeue -p orfoz | wc -l
squeue -u ahmacar
df -h /arf/scratch/ | head
```

| orfoz Durumu | Karar | Tahmini Sure |
|---|---|---|
| `idle` + kuyruk <5 + weka OK | **TRUBA basla** | ~4-6 saat |
| `mix` + kuyruk <10 + weka OK | **TRUBA basla** (kisa bekleme) | ~5-8 saat |
| `alloc` veya kuyruk 10+ | **Lokal basla** | ~2-5 saat |
| `drain` veya weka sorunu | **Lokal mecburen** | ~2-5 saat |

---

## 2. Lokal Calistirma (Windows, PowerShell)

### 2.1 Tek komut -- tum 3 seed sequential

```powershell
cd C:\Users\Hakan` Yakut\Desktop\ahmet\nucdatav2-truba

python main.py `
    --pfaz 13 `
    --multiseed `
    --multiseed-output "C:\Users\Hakan Yakut\Desktop\ahmet\hpcv1_outputs_multiseed" `
    --multiseed-dataset-dir "C:\Users\Hakan Yakut\Desktop\ahmet\nucdatav2-truba\hpcv1_outputs\generated_datasets" `
    --multiseed-models-dir "C:\Users\Hakan Yakut\Desktop\ahmet\nucdatav2-truba\hpcv1_outputs\trained_models"
```

Ozel seed listesi vermek istersen:

```powershell
python main.py --pfaz 13 --multiseed --multiseed-seeds 42 123 456 7 ...
```

### 2.2 Sadece aggregate (kosum bitti, raporu yeniden uret)

```powershell
python -m pfaz_modules.pfaz13_automl.multiseed_runner `
    "C:\Users\Hakan Yakut\Desktop\ahmet\hpcv1_outputs_multiseed" `
    --aggregate-only
```

### 2.3 Tahmini Sure (lokal, 8-12 cekirdek)

- AI (RF/XGB/LGB/CB/SVR) AutoML x 100+ aday x 3 seed: ~80-150 dk
- ANFIS x 8 config x 16 trial x 3 seed: ~45-90 dk
- Aggregate + Excel: ~1 dk

**Toplam: 2-4 saat**

### 2.4 RAM Onerisi

`Get-WmiObject Win32_OperatingSystem | Select-Object FreePhysicalMemory, TotalVisibleMemorySize`
ile bos RAM > 4 GB oldugunu dogrula. Yetmezse `config.json` icinde
`pfaz02.n_jobs` veya `pfaz13.n_workers` parametresini dusur.

---

## 3. TRUBA Calistirma (Slurm)

### 3.1 Slurm Script

Bu sprintte slurm script'i yazilmadi -- mevcut `truba/slurm_jobs/`
altinda PFAZ13 icin var olan Slurm icine `--multiseed` flag'i eklemek
yeterli.

Ornek satir:

```bash
python main.py --pfaz 13 --multiseed \
    --multiseed-output /arf/scratch/ahmacar/hpcv1_outputs_multiseed \
    --multiseed-dataset-dir /arf/scratch/ahmacar/hpcv1_outputs/generated_datasets \
    --multiseed-models-dir /arf/scratch/ahmacar/hpcv1_outputs/trained_models
```

**SBATCH ayarlari (oneri):**
- `--time=08:00:00` (3 seed x 2-2.5 saat + buffer)
- `--cpus-per-task=112`
- `--constraint=weka`
- `--chdir=/arf/scratch/ahmacar` (BUG-100 fix)

### 3.2 Submit

```bash
ssh ahmacar@172.16.6.11
cd /arf/home/ahmacar/hpcv1
git pull origin thesis-writing-local
sbatch truba/slurm_jobs/job_automl_multiseed.sh   # KEMAL SLURM'U ELLE YAZACAK
squeue -u ahmacar
```

---

## 4. Cikti Dosyalari

```
hpcv1_outputs_multiseed/
+-- seed_42/
|   +-- automl_summary.json
|   +-- automl_retraining_log.json
|   +-- automl_improvement_report.xlsx
|   +-- automl_trials_details.xlsx
|   +-- multiseed_seed_summary.json
+-- seed_123/...
+-- seed_456/...
+-- multiseed_summary.json   <- 3 seed mean+std+CI95 JSON
+-- multiseed_report.xlsx    <- 3 sheet: Raw_Per_Seed, Aggregated_Stats, Snapshot_vs_Multiseed
```

`multiseed_report.xlsx` sheet'leri:

1. **Raw_Per_Seed** -- her seed icin her dataset/model kombinasyonunun ham R^2 degeri
2. **Aggregated_Stats** -- `(target, kind, model)` baziyla mean/std/min/max/CI95/improvement_rate
3. **Snapshot_vs_Multiseed** -- mevcut snapshot (tek-seed 42) ile karsilastirma

---

## 5. Tezde Kullanim

Bolum 5 (Bulgular) ve Bolum 6 (Tartisma) icinde `multiseed_report.xlsx`'in
`Aggregated_Stats` sheet'i tablo olarak alinacak. Ornek metin sablonu
`docs/thesis-toolkit/sprints/sprint-18-mini-automl-multiseed.md` Bolum 7'de.

---

## 6. Geriye Uyumluluk Notu

Sprint 18-mini patch'i **tek-seed kosumu KIRMAZ:**

- `AutoMLOptimizer(..., seed=42)` default -- eski cagrilar aynen calisir.
- `AutoMLRetrainingLoop(..., seed=42)` default.
- `AutoMLANFISOptimizer(..., seed=42)` default.
- `main.py --pfaz 13` (multiseed flag'i olmadan) eski yolu kullanir.

**Eski snapshot'taki dosyalar:** Yeniden uretilmez; sadece yan dizinde yeni
sonuclar olusur.

---

## 7. Sorun Giderme

| Hata | Sebep | Cozum |
|---|---|---|
| `ImportError: optuna` | optuna kurulu degil | `pip install optuna` |
| `seed_X/automl_retraining_log.json bulunamadi` | O seed coktu | `seed_X_run.log` incele; aggregate yine de calisir |
| `scipy bulunamadi -- CI95 atlandi` | scipy kurulu degil | `pip install scipy` (rapor yine olusur ama CI95 bos) |
| `openpyxl yok` | Excel yazilamiyor | `pip install openpyxl` |
| TRUBA'da `seed` parametresi reddediliyor | Eski kod (patch cekilmedi) | TRUBA tarafinda `git pull` cek, sonra resubmit |

---

## 8. Basari Kriteri

- [ ] 3 seed'in en az 2'si tamamlandi
- [ ] `multiseed_summary.json` uretildi
- [ ] `multiseed_report.xlsx` uretildi (3 sheet)
- [ ] `Aggregated_Stats` sheet'inde `mean_after_r2`, `std_after_r2`, `ci95_lower/upper` dolu
- [ ] Mevcut snapshot **dokunulmadi**

---

*v1.0 | 2026-05-22 | Sprint 18-mini AutoML Multiseed Run Guide*
