# BÖLÜM 4: UYGULAMA

> **Tez Başlığı:** Yapay Zekâ Destekli Nükleer Veri Analizi — Tek-Tek Çekirdekler için Manyetik ve Kuadrupol Moment Tahmini
> **Araştırmacı:** Ahmet Kemal Acar
> **Durum:** Taslak v1.0 — 2026-05-21
> **Hedef sayfa:** 8–15
> **Atıf formatı:** SAÜ-modifiye IEEE
> **Kapsam:** Pipeline mimarisi (13 faz), donanım/yazılım yığını, TRUBA HPC üzerinde dağıtık eğitim, fazlar arası veri akışı sözleşmeleri.

---

**4. UYGULAMA**

Önceki bölümde tezin yöntemsel çerçevesi sunulmuş; veri kümesi üretimi, özellik mühendisliği, model eğitimi, ensemble ve istatistiksel test protokolü matematiksel düzeyde tanımlanmıştır. Söz konusu yöntemsel kararların somut bir hesaplama altyapısı üzerinde işletilmesi, küçük örneklem nükleer fizik problemlerinde tekrarlanabilirliğin ve şeffaflığın korunması açısından kritik öneme sahiptir. Mevcut bölüm, yöntemin tamamen kod, betik ve kaynak yönetimi seviyesinde nasıl gerçeklendiğini ele almakta; pipeline mimarisi, donanım yığını, TÜBİTAK ULAKBİM TRUBA HPC kümesi üzerindeki dağıtık yürütme stratejisi ve fazlar arası girdi/çıktı sözleşmeleri belirli detayda açıklanmaktadır.

Tasarım kararları üç prensibe dayanmaktadır. Birincisi modülerlik: 13 ayrı faz, birbirinden bağımsız komut satırı çağrılarıyla çalıştırılabilir; her faz kendi durum bilgisini `pfaz_status.json` üzerinden yönetir. İkincisi tekrarlanabilirlik: sabit tohum (seed=42), `config.json` üzerinden tek noktadan hiperparametre yönetimi ve `metadata.json` ile her veri kümesinin hash'i kayıt altına alınmıştır. Üçüncüsü ölçeklenebilirlik: aynı betikler hem yerel Windows 11 makinede hem de Slurm tabanlı HPC kümesinde değişiklik gerektirmeden çalıştırılabilmektedir.

---

## 4.1 Pipeline Mimarisi (PFAZ 0–13)

Tezin hesaplama omurgası, **13 numaralı faz** (PFAZ 0–13) üzerinde örgütlenmiş, ardışık fakat birbirini tetikleyen bir veri işleme hattı olarak tasarlanmıştır. PFAZ 11 (üretim/web servis) tez kapsamı dışında olduğundan kasıtlı olarak devre dışı bırakılmış; PFAZ 0 ise repo keşfi ve ortam doğrulaması içeren bir ön adım olarak tutulmuştur. Aktif hesaplama 12 fazdan oluşmaktadır.

[FIGURE:AM18-010|Şekil 4.1. PFAZ 01–13 pipeline mimarisi; renkler işlev gruplarını (veri, eğitim, değerlendirme, topluluk, istatistik+AutoML, rapor) işaretlemektedir. PFAZ 11 (üretim) tez kapsamı dışındadır.]

### 4.1.0 Faz Sorumlulukları — Sade Tanım Tablosu

Aşağıdaki çizelge her fazın sorumluluğunu **tek satırlık** sade tanımla özetlemekte; detay alt-bölümlerde verilmektedir.

| Faz | İşlev Grubu | Tek Satır Tanım |
|:---:|:---|:---|
| **PFAZ 01** | Veri Üretimi | aaa2.txt → 1.472 dataset alt dizini (boyut × senaryo × özellik seti × ölçekleme × örneklem) |
| **PFAZ 02** | AI Eğitimi | 880 RF/XGBoost modeli, 5-katlı CV, çift R² filtresi |
| **PFAZ 03** | ANFIS Eğitimi | 578 ANFIS modeli, 8 konfigürasyon (Grid/SubClust × Trimf/Gauss/Bell/Trap), LSE+L-BFGS-B hibrit |
| **PFAZ 04** | Bilinmeyen Tahmini | 942 model-dataset kombinasyonunda holdout test seti tahminleri ve genelleme analizi |
| **PFAZ 05** | Çapraz Model | AI vs ANFIS karşılaştırması, Good/Medium/Poor sınıflandırma |
| **PFAZ 06** | Final Rapor | 25-sheet THESIS_COMPLETE_RESULTS.xlsx, kombine özet |
| **PFAZ 07** | Topluluk | 4 voting + 4 stacking yöntemi, ensemble metalearner (QM=0,8886; MM=−3,18 keşif) |
| **PFAZ 08** | Görselleştirme | 193 PNG + 68 HTML, 26 alt-dizin, DPI 300 |
| **PFAZ 09** | Monte Carlo | K=1.000 örneklem, top-25 model konsensüs tahmini |
| **PFAZ 10** | Tez Derleme | Markdown bölümleri → DOCX (SAÜ Word şablonu) |
| **PFAZ 12** | İstatistiksel Analiz | ANOVA, Wilcoxon, Bootstrap CI (n=10.000), nuclear_pattern_analyzer |
| **PFAZ 13** | AutoML | Optuna TPE + MedianPruner, 62 AI + 16 ANFIS retraining; multiseed 3 tohum |
| ~~PFAZ 11~~ | ~~Üretim/Docker~~ | Kasıtlı devre dışı (KURAL-AUTO) |

### 4.1.1 Yürütme Sırası ve Bağımlılıklar

Pipeline'ın yürütme sırası **sayısal sıralamayla aynı değildir**. Veri akışı bağımlılıkları nedeniyle gerçek yürütme şu sırayı izlemektedir:

```
PFAZ 1 -> PFAZ 2 -> PFAZ 3 -> PFAZ 4 -> PFAZ 5 -> PFAZ 7
       -> PFAZ 9 -> PFAZ 12 -> PFAZ 13 -> PFAZ 6 -> PFAZ 8 -> PFAZ 10
```

Sıralamanın gerekçesi şu şekilde özetlenebilir: PFAZ 6 (kapsamlı raporlama) tüm analitik fazların çıktılarını tüketen bir agregasyon adımıdır; bu sebeple kendisi PFAZ 12 ve PFAZ 13'ten sonra çalıştırılmalıdır. PFAZ 8 (görselleştirme) iki geçişli bir tasarıma sahiptir: ilk geçişte PFAZ 6 çıktılarını işler, ikinci geçişte ise PFAZ 9/12/13'ten gelen tamamlayıcı sonuçları görselleştirir. PFAZ 10 (LaTeX derleme), son adım olarak hem PFAZ 6 hem PFAZ 8 çıktılarını okur.

Aşağıdaki çizelge fazların ana sorumluluğunu, girdi/çıktı sözleşmelerini ve TRUBA üzerindeki tipik yürütme süresini özetlemektedir.

| Faz | Modül | Birincil Sınıf | Girdi | Çıktı | Süre (orfoz) |
|---|---|---|---|---|---|
| PFAZ 1 | `pfaz01_dataset_generation/` | `DatasetGenerationPipelineV2` | `data/aaa2.txt` | 1472 alt-veri kümesi (CSV/XLSX/MAT) | 5 dk |
| PFAZ 2 | `pfaz02_ai_training/` | `ParallelAITrainer` | PFAZ 1 datasets | RF + XGBoost PKL modelleri | ~1 saat |
| PFAZ 3 | `pfaz03_anfis_training/` | `ANFISParallelTrainerV2` | PFAZ 1 datasets | 8 ANFIS varyantı modelleri | ~30 dk |
| PFAZ 4 | `pfaz04_unknown_predictions/` | `UnknownNucleiPredictor` | PFAZ 2/3 modelleri | 942 model-veri kümesi tahmini | ~15 dk |
| PFAZ 5 | `pfaz05_cross_model/` | `CrossModelEvaluator` | PFAZ 2/3 modelleri | `MASTER_CROSS_MODEL_REPORT.xlsx` | ~10 dk |
| PFAZ 6 | `pfaz06_final_reporting/` | `ComprehensiveExcelReporter` | PFAZ 2/3/4/5/7/9/12/13 | 25-sheet Excel + LaTeX rapor | ~20 dk |
| PFAZ 7 | `pfaz07_ensemble/` | `EnsemblePipeline` | PFAZ 2 top-N modeller | 4 voting + 4 stacking ensemble | ~25 dk |
| PFAZ 8 | `pfaz08_visualization/` | `VisualizationSystem` | PFAZ 6/9/12/13 | 193 PNG + 68 HTML | ~30 dk |
| PFAZ 9 | `pfaz09_aaa2_monte_carlo/` | `MonteCarloSimulationSystem` | Top-50 modeller × 267 çekirdek | `AAA2_Complete_*.xlsx` + 95 % CI | ~40 dk |
| PFAZ 10 | `pfaz10_thesis_compilation/` | `MasterThesisIntegration` | Tüm faz çıktıları | LaTeX 6 chapter + 4 ek | ~15 dk |
| PFAZ 11 | — | — | — | **Devre dışı (kasıtlı)** | — |
| PFAZ 12 | `pfaz12_advanced_analytics/` | `StatisticalTestingSuite` | PFAZ 2/3 metrikleri | Bootstrap CI, paired-t, ANOVA | ~20 dk |
| PFAZ 13 | `pfaz13_automl/` | `AutoMLRetrainingLoop` | Düşük R² modeller | Optuna optimize sonuçları | ~45 dk |

### 4.1.2 Orkestrasyon Katmanı

Pipeline'ın orkestrasyonu `main.py` (yaklaşık 2176 satır) içinde gerçeklenmektedir. Komut satırı arayüzü dört temel modu destekler:

```bash
python main.py --pfaz N --mode run      # Sıfırdan çalıştır
python main.py --pfaz N --mode resume   # Checkpoint'ten devam et
python main.py --pfaz N --mode update   # Üzerine yaz, yeniden çalıştır
python main.py --pfaz N --mode pass     # Atla, mevcut çıktıyı kullan
python main.py --run-all                # Tüm fazları sırayla çalıştır
python main.py --predict "Z=26 N=30 A=56"  # Tek çekirdek tahmini
```

Her fazın yürütme durumu (`pending`, `running`, `completed`, `failed`, `skipped`) `pfaz_status.json` dosyasında izlenir. Söz konusu yapı, uzun süreli HPC işlerinin kısmen tamamlandığı senaryolarda manuel yeniden başlatma için kritik öneme sahiptir; bir fazı yeniden çalıştırmaya zorlamak için ilgili durum girdisi `pending` olarak güncellenir.

### 4.1.3 Hata Yönetimi ve Uyarı Birikimi

`utils/warning_tracker.py` modülünde tanımlı tekil sınıf (`get_tracker()`), pipeline boyunca üretilen tüm uyarı/hata olaylarını birikimli olarak `outputs/pipeline_warnings.json` dosyasına yazar. Her opsiyonel modül çağrısı `try/except Exception` bloğuyla sarılmış, hata durumunda yürütme akışı kesilmeden devam etmesi sağlanmıştır. Söz konusu yaklaşım Sprint 17 sonrası özellikle önem kazanmıştır; PFAZ 4/7/12/13 üzerinde toplam 14 BUG (BUG-118 ile BUG-131) bu mekanizma üzerinden tespit edilip kapatılmıştır.

`_AVAILABLE` bayrak deseni de mimarinin önemli bir parçasıdır: her fazın `__init__.py` dosyası ana sınıfı `try/except` bloğunda içe aktarır ve `MODULE_NAME_AVAILABLE` türünde bir bool değişken dışa açar; çağıran modüller bu bayrağı kontrol etmeden ilgili sınıfı kullanmamaktadır. Söz konusu desen, opsiyonel bağımlılıkların (örneğin MATLAB engine, GPU desteği) bulunmadığı sistemlerde pipeline'ın bozulmasını engellemektedir.

---

## 4.2 Donanım ve Yazılım Yığını

### 4.2.1 Geliştirme Ortamı

Yerel geliştirme, Windows 11 Pro işletim sistemi üzerinde gerçekleştirilmiştir. Çekirdek araç yığını şu bileşenlerden oluşmaktadır:

- **Python 3.11+** sanal ortam tabanlı (`venv`)
- **VS Code** ve **Claude Code** editor entegrasyonu
- **Git** sürüm kontrolü, ana dal `master`, geliştirme dalı `thesis-writing-local`
- **PowerShell 7** otomasyon kabuğu

Minimum donanım gereksinimleri RAM olarak 16 GB, disk olarak 50 GB serbest alan biçiminde belirlenmiştir. GPU (CUDA 11.0+, en az 8 GB VRAM) opsiyoneldir; tez kapsamındaki RF + XGBoost paradigması CPU üzerinde yeterli performansla çalışmaktadır. Önceki Sprint 1–14 paradigmasında DNN/BNN/PINN modelleri için GPU faydalı olmuş, ancak Sprint 15 ile aktif model havuzu RF + XGBoost'a daraltıldığından GPU bağımlılığı ortadan kalkmıştır.

### 4.2.2 Bilimsel Hesaplama Kütüphaneleri

`requirements.txt` üzerinden yönetilen Python paket yığını dört kategori altında toplanabilir.

**Temel sayısal hesaplama:** NumPy (≥1.24), pandas (≥2.0), SciPy (≥1.10). Pandas 2.x'in PyArrow tabanlı backend'i parquet/feather I/O performansı için zorunlu kılınmıştır.

**Makine öğrenmesi:** scikit-learn (≥1.3), XGBoost (≥2.0), LightGBM (≥4.0), CatBoost (≥1.2). Sprint 15 sonrasında yalnızca scikit-learn ve XGBoost aktif kullanımdadır; LightGBM/CatBoost geriye dönük uyumluluk için yığında tutulmaktadır.

**İstatistik ve yorumlanabilirlik:** statsmodels (≥0.14), pingouin (≥0.5.3), SHAP (≥0.43). PFAZ 12 (paired-t, Wilcoxon, Friedman, ANOVA testleri) `statsmodels` ve `pingouin` üzerine inşa edilmiş; PFAZ 8 görselleştirmelerinde SHAP feature importance grafikleri üretilmiştir.

**Hiperparametre optimizasyonu:** Optuna (≥3.3) — TPE sampler ve MedianPruner kombinasyonu PFAZ 13 AutoML modülünün çekirdeğini oluşturmaktadır.

**Raporlama ve görselleştirme:** matplotlib (≥3.7), seaborn (≥0.12), plotly (≥5.17), openpyxl (≥3.1), xlsxwriter (≥3.1). PFAZ 6 çıktısı olan 25-sheet `THESIS_COMPLETE_RESULTS.xlsx`, `openpyxl` ile yazılmaktadır.

### 4.2.3 ANFIS ve MATLAB Entegrasyonu

PFAZ 3 (ANFIS eğitimi) iki yürütme yoluna sahiptir. Birincil yol, saf Python implementasyonudur: Takagi-Sugeno ANFIS yapısı, hibrit öğrenme (LSE consequent + L-BFGS-B premise) ve KMeans tabanlı SubClust başlangıçlandırması Python tarafında gerçeklenmiştir. İkincil yol, opsiyonel `matlab.engine` paketi yüklü olduğunda devreye giren MATLAB Fuzzy Logic Toolbox tabanlı eğitimdir. Mevcut sonuçlar saf Python yolundan elde edilmiş olup MATLAB karşılığı doğrulama amaçlı korunmuştur.

---

## 4.3 TRUBA HPC Üzerinde Dağıtık Eğitim

### 4.3.1 Sistem Özeti

TÜBİTAK ULAKBİM tarafından işletilen TRUBA (Türk Ulusal e-Bilim e-Altyapısı), tezin ölçeklendirme katmanını oluşturmaktadır. Eğitim aşamasında **orfoz** bölmesi kullanılmıştır; söz konusu bölme düğüm başına 110 fiziksel CPU ve 256 GB RAM sunmakta, en fazla 3 günlük iş gönderimine izin vermektedir. Dosya sistemi olarak Weka kullanılmış, scratch dizini `/arf/scratch/ahmacar/hpcv1_outputs/` altında konumlandırılmıştır.

Slurm iş çizelgeleyici (sürüm 22.05) iş gönderimini yönetir. Modül yığını `module load apps/truba-ai/cpu-2024.0` komutu ile yüklenmektedir.

### 4.3.2 Slurm İş Tasarımı

Pipeline dört ardışık Slurm işine bölünmüştür. İşler `--dependency=afterok` bağımlılık zinciri ile birbirine bağlanmış; bir önceki iş başarıyla tamamlanmadığında sonraki işler otomatik olarak iptal edilmektedir.

| Job | İçerik | Süre Limiti | CPU | Mail |
|---|---|---|---|---|
| Job 1 | PFAZ 1 (veri kümesi üretimi) | 6 saat | 112 | BEGIN/END/FAIL |
| Job 2 | PFAZ 2 + 3 (AI + ANFIS eğitimi) | 24 saat | 112 | BEGIN/END/FAIL |
| Job 3 | PFAZ 4/5/7/9/12/13 (analitik fazlar) | 18 saat | 112 | BEGIN/END/FAIL |
| Job 4 | PFAZ 6/8/10 (raporlama + görselleştirme + tez) | 10 saat | 112 | BEGIN/END/FAIL |

Slurm betiklerinin ortak başlık örneği aşağıdaki gibidir:

```bash
#SBATCH -p orfoz
#SBATCH -A ahmacar
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 112
#SBATCH -C weka
#SBATCH --time=1-00:00:00
#SBATCH --mail-type=BEGIN,END,FAIL
```

CPU sayısı (`-c 112`) seçimi, orfoz düğümünde 56 fiziksel çekirdek + hyper-threading toplamı olan 112 mantıksal çekirdeğin tam katı olacak şekilde ayarlanmış; KURAL 36 olarak proje notlarına işlenmiş bir tasarım kararıdır. Düşük çekirdek sayıları (örneğin `-c 28`) Slurm zamanlayıcı tarafından paylaşımlı düğüm modunda kuyruğa alınmakta, paylaşımlı I/O baskısı yüzünden eğitim süresi öngörülemez biçimde uzayabilmektedir. Dosya sistemi kısıtlaması `-C weka` ise PFAZ 1'in ürettiği yüz binlerce küçük dosyanın (her veri kümesi alt-dizininde train/val/test bölünmeleri + metadata) Weka üzerinde paralel I/O kapasitesinden faydalanmasını sağlamaktadır.

### 4.3.3 İş Gönderim Zinciri

Tüm pipeline'ın tek komutla başlatılması `submit_all.sh` betiği ile sağlanmaktadır. Söz konusu betik dört işi sırayla gönderir ve her birinin job ID'sini bir sonraki işin `afterok` bağımlılığına aktarır:

```bash
JID1=$(sbatch --parsable truba/slurm_jobs/job1_pfaz01.sh)
JID2=$(sbatch --parsable --dependency=afterok:$JID1 truba/slurm_jobs/job2_pfaz02_03.sh)
JID3=$(sbatch --parsable --dependency=afterok:$JID2 truba/slurm_jobs/job3_pfaz04_05_07_09_12_13.sh)
JID4=$(sbatch --parsable --dependency=afterok:$JID3 truba/slurm_jobs/job4_pfaz06_08_10.sh)
```

Söz konusu zincirleme yapı, gece çalıştırılan uzun pipeline'larda manuel müdahale ihtiyacını ortadan kaldırmakta; bir işin başarısız olması durumunda sonraki işler `DependencyNeverSatisfied` durumuyla otomatik iptal edilmektedir.

### 4.3.4 Resume Mekanizması

PFAZ 2 (AI eğitimi) işinin 1 günlük süre limitini aşması durumunda checkpoint tabanlı resume mekanizması devreye girer. Eğitim sırasında her tamamlanan `(dataset, model, config)` üçlüsü için `completed.json` dosyası oluşturulur; iş zaman aşımına uğrarsa aynı betik `--mode resume` parametresiyle tekrar gönderildiğinde mevcut tamamlanmış konfigürasyonlar atlanır ve yalnızca kalanlar eğitilir. Söz konusu mekanizma Sprint 15 öncesi 6 model × 50 config × 1472 dataset yapılandırmasında zorunlu bir gereksinimdi; Sprint 15 sonrası daraltılmış paradigmada (2 model × 20 config × 36 aktif dataset) eğitim tek seferde tamamlanmaktadır, ancak resume desteği geriye dönük uyumluluk için korunmuştur.

### 4.3.5 Ortam Değişkenleri ve Paralelizm Sınırlamaları

Slurm betiklerinde NumPy/MKL/OpenBLAS kütüphanelerinin iç parallelizmi tek thread'e sabitlenmiştir:

```bash
export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1
export CUDA_VISIBLE_DEVICES=""
export HPC_MODE=1
```

Söz konusu seçim, Python tarafındaki `ThreadPoolExecutor` ile birlikte kullanıldığında **çift seviye paralelizm** çakışmasını önlemektedir. Eğitim, dış katmanda Python iş parçacıkları ile yürütülmekte; her iş parçacığı bir veri kümesi × konfigürasyon kombinasyonunu işlemekte ve iç katmanda BLAS düzeyinde paralelleştirme yapılmamaktadır. Aksi takdirde 112 CPU çekirdeği üzerinde çift seviye iş parçası birikimi gözlenmekte ve bağlam değiştirme yükü performansı düşürmektedir.

---

## 4.4 Veri Akışı ve Fazlar Arası Sözleşmeler

### 4.4.1 Genel Akış Şeması

Tüm pipeline'ın veri akışı tek bir kaynak dosyadan (`data/aaa2.txt`, 267 odd-odd çekirdek, 12 temel sütun) başlayarak 13 GB'lık çıktı koleksiyonuna kadar genişlemektedir.

```
data/aaa2.txt (267 cekirdek, 12 sutun)
   |
   v
PFAZ 1 -> generated_datasets/  (1472 alt-veri kumesi)
   |
   +--> PFAZ 2 -> trained_models/         (PKL + metrics_*.json)
   +--> PFAZ 3 -> anfis_models/           (PKL/MAT + metrikler)
                    |
                    v
                  PFAZ 4 -> unknown_predictions/
                  PFAZ 5 -> cross_model_analysis/
                  PFAZ 7 -> ensemble_results/
                  PFAZ 9 -> aaa2_results/
                  PFAZ 12 -> advanced_analytics/
                  PFAZ 13 -> automl_results/
                    |
                    v
                  PFAZ 6 -> reports/THESIS_COMPLETE_RESULTS.xlsx
                  PFAZ 8 -> visualizations/  (193 PNG + 68 HTML)
                  PFAZ 10 -> thesis/         (LaTeX 6 chapter + 4 ek)
```

### 4.4.2 Veri Kümesi Adlandırma Sözleşmesi

PFAZ 1 tarafından üretilen her veri kümesi alt-dizini, içeriğini açıkça belgeleyen bir adlandırma şemasını izler:

```
{TARGET}_{SIZE}_{SCENARIO}_{FEATURE_SET}_{SCALING}_{SAMPLING}[_NoAnomaly]
```

Örnek: `MM_150_S70_AZSMC_NoScaling_Random_NoAnomaly`. Bileşenlerin anlamı şu şekildedir:

- **TARGET:** MM, QM, Beta_2, MM_QM (tez kapsamında aktif olanlar MM ve QM)
- **SIZE:** 75, 100, 150, 200, ALL (267)
- **SCENARIO:** S70 (70/15/15 train/val/test) veya S80 (80/10/10)
- **FEATURE_SET:** 24 farklı kombinasyon (örneğin AZSMC = A + Z + Spin + Magic + Coupling)
- **SCALING:** NoScaling, Standard, MinMax (Robust kaldırıldı, QM hedefinde sistematik başarısızlık)
- **SAMPLING:** Random, Stratified
- **NoAnomaly:** IQR eşik 3.0 + IsolationForest contamination 0.08 ile temizlenmiş varyant

Sprint 15 paradigma değişimi sonrasında aktif tutulan 36 dataset varyantı, 9 feature seti × 1 senaryo (S80) × 1 anomaly modu (vanilla) × 1 scaling (NoScaling) × 2 boyut (150, ALL) × 2 sampling kombinasyonundan oluşmaktadır.

### 4.4.3 PFAZ 1 ↔ PFAZ 2/3 Sözleşmesi: Headerless CSV + metadata.json

Sprint 17 BUG-123 düzeltmesi ile birlikte standartlaştırılan kritik bir tasarım kararı, PFAZ 1 tarafından üretilen `train.csv`, `val.csv` ve `test.csv` dosyalarının **header satırı içermemesidir**. Sütun isimleri ve hedef sütun indeksi her veri kümesi alt-dizinindeki `metadata.json` dosyasında merkezi olarak saklanmaktadır. PFAZ 2 (AI eğitimi) ve PFAZ 3 (ANFIS eğitimi) modülleri CSV okumadan önce zorunlu olarak `metadata.json` üzerinden sütun şemasını yükler. KURAL 47 (yeni sprint 17 kuralı) söz konusu sözleşmeyi açıkça belgelemektedir: üretici-tüketici fazlar arasındaki dosya formatı sözleşmesi tek noktada (metadata.json) tanımlı tutulmalıdır.

`metadata.json` örnek içeriği:

```json
{
  "dataset_id": "MM_150_S70_AZSMC_NoScaling_Random",
  "target": "MM",
  "feature_columns": ["A", "Z", "N", "Spin", "magic_character", ...],
  "target_column_index": 16,
  "n_train": 105, "n_val": 22, "n_test": 23,
  "scaling_method": "NoScaling",
  "anomaly_removed": false,
  "data_hash": "sha256:..."
}
```

### 4.4.4 PFAZ 7 Ensemble Sözleşmesi: Dataset-içi Top-N

Ensemble fazı (PFAZ 7) için Sprint 17'de yapılan en önemli mimari düzeltme, **dataset-içi (within-dataset) top-N seçimi** olarak bilinen değişikliktir (BUG-127). Önceki tasarım tüm 942 model-dataset kombinasyonu arasından global top-N seçiyordu; bu yaklaşım pratik olarak en başarılı tek bir veri kümesinin (örneğin `MM_ALL_S80_AZSMCB2E_NoScaling_Random`) tüm ensemble havuzunu domine etmesine ve farklı dataset varyasyonlarının katkısının kaybolmasına yol açıyordu. Yeni tasarımda ensemble havuzu her dataset için ayrı ayrı oluşturulmakta, sonra dataset-bazlı en iyi ensemble sonuçları raporlanmaktadır.

Söz konusu değişiklik özellikle MM hedefi için belirleyici olmuştur; eski mimaride MM ensemble hesaplanamıyor, yeni mimaride MM için ensemble R² ölçülebilmekte fakat QM ensemble'a kıyasla zayıf kalmakta (MM ensemble R² = −3,18, QM ensemble stacking_gbm_meta R² = 0,8886). Bu sonuç tezin Bölüm 5 ve 6 tartışmasında ayrıca ele alınmaktadır.

### 4.4.5 PFAZ 10 Veri Okuma Sözleşmesi

LaTeX tez derleyicisi PFAZ 10, pipeline'ın tüm sayısal çıktılarını okuyup bölümlere dağıtan son adımdır. `MasterThesisIntegration` sınıfı 11 farklı veri kaynağından (PFAZ 1/2/3/4/5/6/7/8/9/12/13) sayısal değer çekmektedir. Sprint 17 sonrası ölçümlerde **read=11, fallback=0** sonucu elde edilmiştir; Sprint 16 sonu durumunda söz konusu oran 7/4 idi, yani 4 bölüm placeholder değerlerle yazılıyordu. Sprint 17'deki BUG-118…131 düzeltmeleri, fallback kullanımını sıfıra indirmiş ve tez metnindeki tüm sayısal iddiaların gerçek pipeline çıktılarına dayanmasını sağlamıştır.

### 4.4.6 Kalite Güvencesi Akışı

Pipeline boyunca üç katmanlı bir kalite güvencesi (QA) mekanizması işletilmektedir. Birinci katman model kabul filtresidir: PFAZ 2/3'te her eğitilen model için val_R² ≥ 0,5 ve |val_R² − cv_R²| < 0,6 koşulu aranır; söz konusu çift filtre KURAL 35 olarak belgelenmiş ve düşük dataset boyutlarında varyans şişmesini engellemektedir. İkinci katman robustness testidir: PFAZ 2 sonunda her kabul edilen model üzerinde gürültü duyarlılığı (Gaussian noise, σ = 0,05) ve outlier ekleme testleri yapılır, sonuçlar `robustness_summary.xlsx` dosyasında toplanır. Üçüncü katman istatistiksel anlamlılık testidir: PFAZ 12 paired-t, Wilcoxon ve Friedman testleri ile model farklarının tesadüfi olup olmadığını ölçer; bootstrap CI (n = 5000) ile R² metriklerinin %95 güvenilirlik aralıkları raporlanır. Sprint 17 ölçümlerinde RF ve XGBoost arasındaki performans farkı ANOVA ile p = 0,0015 anlamlılığına ulaşmıştır.

---

## 4.5 Bölüm Özeti

Mevcut bölüm tezin hesaplama altyapısını dört eksende sunmuştur. 13-fazlı pipeline mimarisi (§4.1) modülerlik, tekrarlanabilirlik ve ölçeklenebilirlik prensipleri üzerine inşa edilmiş; her fazın girdi/çıktı sözleşmeleri açıkça tanımlanmıştır. Donanım/yazılım yığını (§4.2) Windows 11 yerel ortamı ile Linux tabanlı TRUBA HPC kümesi arasında değişiklik gerektirmeyecek şekilde tasarlanmıştır. TRUBA üzerindeki dağıtık eğitim (§4.3) dört Slurm işine bölünmüş, `--dependency=afterok` zinciri ile manuel müdahale ihtiyacı ortadan kaldırılmıştır. Fazlar arası veri akışı (§4.4) header-less CSV + metadata.json sözleşmesi, dataset-içi ensemble seçimi ve PFAZ 10 read=11/fallback=0 metriği ile tezin sayısal iddialarının izlenebilirliği güvence altına alınmıştır.

Bir sonraki bölüm söz konusu altyapı üzerinde elde edilen sayısal bulguları (Bölüm 5) sistematik olarak sunmakta; modelin küçük örneklem rejimindeki performans sınırlarını, özellik mühendisliğinin belirleyici rolünü ve anomali çıkarmanın beklenmedik olumsuz etkisini ele almaktadır.

---

## Atıflar (SAÜ-modifiye IEEE — bu bölüm)

[a1] T. Akiba, S. Sano, T. Yanase, T. Ohta and M. Koyama, "Optuna: A Next-generation Hyperparameter Optimization Framework," in *Proc. 25th ACM SIGKDD Int. Conf. Knowl. Discov. Data Min.*, 2019, pp. 2623–2631.

[a2] L. Breiman, "Random forests," *Machine Learning*, vol. 45, no. 1, pp. 5–32, 2001.

[a3] T. Chen and C. Guestrin, "XGBoost: A scalable tree boosting system," in *Proc. 22nd ACM SIGKDD Int. Conf. Knowl. Discov. Data Min.*, 2016, pp. 785–794.

[a4] J.-S. R. Jang, "ANFIS: Adaptive-network-based fuzzy inference system," *IEEE Trans. Syst. Man Cybern.*, vol. 23, no. 3, pp. 665–685, 1993.

[a5] S. M. Lundberg and S.-I. Lee, "A unified approach to interpreting model predictions," in *Proc. Adv. Neural Inf. Process. Syst. (NeurIPS)*, vol. 30, 2017, pp. 4765–4774.

[a6] A. B. Yoo, M. A. Jette, and M. Grondona, "SLURM: Simple Linux Utility for Resource Management," in *Job Scheduling Strategies for Parallel Processing*, Lecture Notes in Computer Science, vol. 2862, Springer, 2003, pp. 44–60.

[a7] TÜBİTAK ULAKBİM, "TRUBA — Türk Ulusal e-Bilim e-Altyapısı Kullanım Kılavuzu," çevrim içi: https://docs.truba.gov.tr, erişim: 2026-05-21.

[a8] G. Van Rossum and F. L. Drake, *Python 3 Reference Manual*. Scotts Valley, CA: CreateSpace, 2009.

[a9] F. Pedregosa et al., "Scikit-learn: Machine learning in Python," *J. Mach. Learn. Res.*, vol. 12, pp. 2825–2830, 2011.

[a10] W. McKinney, "Data structures for statistical computing in Python," in *Proc. 9th Python in Science Conf.*, 2010, pp. 56–61.
