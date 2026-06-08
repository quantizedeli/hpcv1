# EKLER

> **Bölüm:** 09 — Ekler (Appendix)
> **Ajan:** CW-9 (Chapter Writer 9)
> **Tarih:** 21.05.2026
> **Hedef veri kümesi:** 267 odd-odd çekirdek, manyetik moment (MM) ve kuadrupol moment (QM) öngörüleri

Bu bölüm tezin ana metnine sığmayan tamamlayıcı bilgileri dört ek altında toplar. EK A, kaynak kod deposunun dizin yapısını ve modül sorumluluklarını listeler. EK B, eğitilen modellerin hiperparametre detaylarını (RF, XGBoost, ANFIS 8 konfigürasyon ve AutoML/Optuna arama uzayı) verir. EK C, ana metinde yer almayan tamamlayıcı görselleştirmeleri içerir. EK D ise tez metninde geçen tüm sembol ve kısaltmaların alfabetik sözlüğünü sunar.

---

## EK A — Kaynak Kod Deposu Yapısı

### A.1 Genel Düzen

Bu tezin tüm kaynak kodları, veri işleme betikleri ve TRUBA HPC iş betikleri tek bir Python deposunda yer almaktadır. Depo `quantizedeli/hpcv1` (özel erişim, GitHub) adresinden temin edilebilir. Pipeline 13 fazdan oluşur ve `main.py` orkestratörü üzerinden tek bir komut zinciri ile çalıştırılır.

### A.2 Üst Düzey Dizin Ağacı

```
hpcv1/
├── main.py                            # Ana pipeline giriş noktası (2.176 satır)
├── config.json                        # Tüm fazların hiperparametreleri ve eşikleri
├── pfaz_status.json                   # Faz bazlı çalışma durumu (pending/completed/failed)
├── requirements.txt                   # Python paket bağımlılıkları
├── data/
│   └── aaa2.txt                       # 267 odd-odd çekirdek, 12 temel sütun
├── pfaz_modules/                      # 13 faz modülü (PFAZ01 .. PFAZ13)
│   ├── pfaz01_dataset_generation/
│   ├── pfaz02_ai_training/
│   │   ├── parallel_ai_trainer.py
│   │   ├── training_configs_20.json   # Sprint 15+ aktif konfigürasyonlar
│   │   └── training_configs_50.json   # Tarihsel referans (Sprint 11)
│   ├── pfaz03_anfis_training/
│   │   ├── anfis_parallel_trainer_v2.py
│   │   ├── anfis_config_manager.py
│   │   ├── anfis_robustness_tester.py
│   │   └── anfis_visualizer.py
│   ├── pfaz04_unknown_predictions/
│   ├── pfaz05_cross_model/
│   ├── pfaz06_final_reporting/
│   ├── pfaz07_ensemble/
│   ├── pfaz08_visualization/
│   ├── pfaz09_aaa2_monte_carlo/
│   ├── pfaz10_thesis_compilation/
│   ├── pfaz11_production/             # Tasarım gereği devre dışı (atlandı)
│   ├── pfaz12_advanced_analytics/
│   └── pfaz13_automl/
├── core_modules/                      # Paylaşılan yardımcılar
│   ├── constants.py                   # Fizik sabitleri, sihirli sayılar, eşikler
│   ├── anomaly_detector.py            # IQR + Isolation Forest
│   ├── feature_set_builder.py         # 24 özellik kümesi tanımı
│   └── progress_tracker.py
├── physics_modules/                   # Fizik tabanlı özellik mühendisliği
│   ├── semf_calculator.py             # Yarı-deneysel kütle formülü (SEMF)
│   ├── woods_saxon.py                 # Woods-Saxon potansiyeli (V_so dahil)
│   └── nilsson_model.py               # Nilsson deformasyon modeli
├── analysis_modules/                  # Yorumlanabilirlik ve sağlamlık
│   ├── model_interpretability.py      # SHAP entegrasyonu
│   ├── robustness_validation_manager.py
│   └── real_data_integration_manager.py
├── visualization_modules/             # Grafik yardımcıları
│   ├── visualization_integration.py
│   └── reports_visualization_integration.py
├── utils/                             # Sistem düzeyi araçlar
│   ├── warning_tracker.py             # Tekil uyarı toplayıcı
│   ├── checkpoint_manager.py          # Faz devam/kurtarma
│   ├── excel_standardizer.py          # PFAZ06 Excel biçimleyici
│   ├── gpu_manager.py
│   └── reproducibility_manager.py
├── scripts/                           # Geliştirici araçları
│   ├── health_check.py
│   ├── check_pfaz_completeness.py
│   ├── log_parser.py
│   └── agent_c_excel_inventory.py
├── tests/                             # pytest süiti
│   ├── test_smoke/                    # Hızlı sağlık kontrolleri
│   ├── test_units/                    # Birim testler
│   └── test_integration/              # Çoklu modül testleri
├── truba/                             # TRUBA HPC iş betikleri
│   ├── README.md
│   └── slurm_jobs/
│       ├── submit_all.sh              # Dört işi sıralı kuyruğa alır
│       ├── job1_pfaz01.sh             # Veri kümesi üretimi
│       ├── job2_pfaz02_03.sh          # AI + ANFIS eğitimi
│       ├── job3_pfaz04_05_07_09_12_13.sh  # Analitik fazlar
│       └── job4_pfaz06_08_10.sh       # Raporlama, görselleştirme, tez
├── outputs/                           # Tüm faz çıktıları (Git takip dışı)
│   ├── generated_datasets/
│   ├── trained_models/
│   ├── anfis_models/
│   ├── reports/
│   ├── visualizations/
│   └── thesis/
├── logs/                              # Döner günlük dosyaları (200 MB × 5)
└── docs/
    └── thesis-toolkit/                # Tez yazım araç seti ve sprint kayıtları
```

### A.3 Modül Sorumlulukları

**PFAZ01 — Veri Kümesi Üretimi.** `aaa2.txt` dosyasını okur, SEMF, Woods-Saxon, Nilsson ve kabuk modeli özelliklerini üretir, IQR ve Isolation Forest tabanlı anomali tespiti uygular, SHAP tabanlı özellik seçimi yapar ve 36 veri kümesi varyantı çıktısı verir (Sprint 15 sonrası daralma; orijinal kapsam 848 idi).

**PFAZ02 — AI Eğitimi.** `parallel_ai_trainer.py` `ThreadPoolExecutor` üzerinden Random Forest ve XGBoost ailelerini 20 konfigürasyon × 36 veri kümesi düzleminde eğitir. 5-katlı çapraz doğrulama uygulanır; DUAL FILTER kuralı (cv_R² ≥ 0,0 ve gap < 0,6) zayıf modelleri eler. Sabit tohum 42.

**PFAZ03 — ANFIS Eğitimi.** Sekiz ANFIS konfigürasyonu (5 Grid + 3 SubClust) hibrit LSE + L-BFGS-B öğrenmesiyle eğitilir. MATLAB Engine isteğe bağlıdır; eksikse Python yedek uygulaması çalışır.

**PFAZ04 — Bilinmeyen Çekirdek Tahmini.** Eğitim kümesinin dışında kalan çekirdekler için ilk 25 model konsensüsü ile tahmin üretir; %95 güven aralığı raporlanır. Sprint 17 sonu 942 model-veri kümesi kombinasyonu üretmiştir.

**PFAZ05 — Çapraz Model Değerlendirme.** Kayıtlı PKL modelleri test kümesi üzerinde tekrar değerlendirir; Good (R²>0,90) / Medium / Fair sınıflarına ayırır.

**PFAZ06 — Nihai Raporlama.** 25 sayfalık Excel rapor ve LaTeX taslağı üretir; PFAZ07, PFAZ09, PFAZ12 ve PFAZ13 çıktılarını okur.

**PFAZ07 — Topluluk Modeller.** Dört voting (Simple, WeightedR2, WeightedRMSE, WeightedInvError) ve dört stacking (Ridge, Lasso, RF, GBM) yöntemini uygular. Sprint 17 sonunda QM hedefinde `stacking_gbm_meta` modeli R²=0,8886 doğrulama performansı sağlamıştır.

**PFAZ08 — Görselleştirme.** İki geçişli çalışır: önce PFAZ06 sonrası standart grafikler, ardından PFAZ09/12/13 sonrası ek görseller. 300 DPI PNG ve Plotly HTML çıktıları üretir.

**PFAZ09 — Monte Carlo Belirsizliği.** Bootstrap (n=100), gürültü enjeksiyonu (σ_k ∈ {0,01; 0,02; 0,05; 0,10; 0,20}), MC Dropout ve özellik bırakma (p_drop ∈ {0,1; 0,2; 0,3}) yöntemlerini kombine ederek model arası belirsizliği ölçer.

**PFAZ10 — Tez Derlemesi.** Altı bölüm ve dört ek için LaTeX iskeleti üretir; PDF derlemesi `compile.bat` üzerinden isteğe bağlıdır.

**PFAZ11 — Üretim.** Web arayüzü, REST API ve Docker bileşenleri tasarım gereği devre dışı bırakılmıştır (`config.json` içinde `"enabled": false`).

**PFAZ12 — İleri Analitik.** Eşleştirilmiş t-testi, Wilcoxon, Friedman, Bootstrap (n=5000), Sobol/Morris duyarlılık analizi ve sihirli sayı bölgesi örüntü analizi yürütür. Sprint 17 sonu RF ile XGBoost arasında ANOVA p=0,0015 anlamlı fark bulunmuştur.

**PFAZ13 — AutoML.** Düşük R²'li modeller için Optuna TPE örnekleyici ve MedianPruner kullanarak yeniden eğitim döngüsü işletir. Sprint 17 sonunda 62 AI modelden 49'u ve 16 ANFIS yapılandırmasından 8'i iyileşmiştir.

### A.4 Veri Kümesi Adlandırma Sözleşmesi

```
{TARGET}_{SIZE}_{SCENARIO}_{FEAT_SET}_{SCALING}_{SAMPLING}[_NoAnomaly].{ext}
```

| Bölüm | Olası değerler |
|-------|----------------|
| TARGET | MM, QM, Beta_2, MM_QM |
| SIZE | 75, 100, 150, 200, ALL (197 = Sprint 15+) |
| SCENARIO | S70 (70/15/15), S80 (80/10/10) |
| FEAT_SET | 24 kısaltma (Basic, Standard, AZSMC, Physics, ...) |
| SCALING | NoScaling, Standard, Robust, MinMax |
| SAMPLING | Random, Stratified |
| NoAnomaly | Opsiyonel ek (yalnızca 150/ALL boyutlarında) |

Örnek: `MM_150_S70_AZSMC_NoScaling_Random_NoAnomaly.csv`

### A.5 Yürütme Akışı

Pipeline 1-13 sıralı değil, bağımlılık grafına göre işler:

```
1 → 2 → 3 → 4 → 5 → 7 → 9 → 12 → 13 → 6 → 8 → 10
```

PFAZ11 atlanır. TRUBA üzerinde işler dört Slurm betiğine bölünür ve `submit_all.sh` ile sıralı kuyruğa eklenir; toplam tahmini süre yaklaşık 2 saattir (Sprint 15+).

---

## EK B — Hiperparametre Detayları

### B.1 Random Forest Konfigürasyonları (11 adet)

`pfaz_modules/pfaz02_ai_training/training_configs_20.json` dosyasındaki gerçek değerler aşağıda listelenmiştir. Tüm Random Forest konfigürasyonlarında `min_samples_split` parametresi açıkça belirtilmiş, `random_state` ise PFAZ02 düzeyinde 42 olarak sabitlenmiştir.

| Config ID | Model | n_estimators | max_depth | min_samples_split | Notlar |
|-----------|-------|--------------|-----------|-------------------|--------|
| RF_001 | Random Forest | 50 | 5 | 2 | Sığ orman; düşük varyans |
| RF_004 | Random Forest | 50 | yok (None) | 2 | Sınırsız derinlik, düşük ağaç sayısı |
| RF_005 | Random Forest | 100 | 5 | 2 | Standart sığ ayar |
| RF_008 | Random Forest | 100 | yok (None) | 2 | Sınırsız derinlik referansı |
| RF_009 | Random Forest | 200 | 5 | 2 | Yüksek ağaç sayısı, sığ |
| RF_010 | Random Forest | 200 | 10 | 2 | Orta derinlik |
| RF_012 | Random Forest | 200 | yok (None) | 2 | Tam derinlik, top-performans |
| RF_013 | Random Forest | 100 | 10 | 5 | Düzenlilenmiş split kuralı |
| RF_015 | Random Forest | 200 | 15 | 5 | Derin orman, düzenli split |
| RF_017 | Random Forest | 150 | 8 | 3 | Orta düzey |
| RF_019 | Random Forest | 300 | 10 | 2 | En geniş orman |

### B.2 XGBoost Konfigürasyonları (9 adet)

XGBoost konfigürasyonlarında `learning_rate`, `n_estimators` ve `max_depth` üç parametresi taranmıştır. Diğer parametreler XGBoost varsayılan değerlerinde tutulmuştur.

| Config ID | Model | n_estimators | learning_rate | max_depth | Notlar |
|-----------|-------|--------------|---------------|-----------|--------|
| XGB_021 | XGBoost | 50 | 0,1 | 3 | Hızlı, sığ |
| XGB_022 | XGBoost | 50 | 0,1 | 6 | Sığ orman, orta derinlik |
| XGB_024 | XGBoost | 50 | 0,3 | 6 | Yüksek öğrenme oranı |
| XGB_025 | XGBoost | 100 | 0,1 | 3 | Standart referans |
| XGB_026 | XGBoost | 100 | 0,1 | 6 | Sprint 15+ tepe ayar |
| XGB_028 | XGBoost | 100 | 0,3 | 6 | Agresif öğrenme |
| XGB_029 | XGBoost | 200 | 0,05 | 5 | Yavaş, derin |
| XGB_030 | XGBoost | 200 | 0,1 | 5 | Tez ana XGBoost ayarı (MM_XGB_030) |
| XGB_033 | XGBoost | 150 | 0,2 | 6 | Yüksek hız + derinlik |

Toplam konfigürasyon sayısı: **20** (11 RF + 9 XGBoost). Sprint 15 öncesi 50 olan konfigürasyon havuzu, TRUBA Job-5779758 (15.05.2026) kalite haritasına bakılarak ilk 20'ye indirilmiştir. Top-20 ortalaması 0,226, genel havuz ortalaması 0,221'dir; aradaki fark 0,005 mertebesindedir ve istatistiksel olarak anlamsızdır (KURAL 40, KURAL 38).

### B.3 ANFIS Konfigürasyonları (8 adet)

`anfis_config_manager.py` modülünde sabitlenen sekiz ANFIS yapılandırması üyelik fonksiyonu tipi (MF) ve kümeleme yöntemi (Grid / Subtractive Clustering) eksenlerinde tanımlıdır. Tüm konfigürasyonlarda 100 dönem (epoch) hibrit öğrenme uygulanır (LSE konsekuent parametreler için, L-BFGS-B premise parametreler için).

| ID | Konfigürasyon adı | Yöntem | MF sayısı | MF tipi | Notlar |
|----|-------------------|--------|-----------|---------|--------|
| 1 | Grid_2MF_Gauss | Grid Partition | 2 | gaussmf | Gauss üyelik, en basit yapı |
| 2 | Grid_2MF_Bell | Grid Partition | 2 | gbellmf | Genelleştirilmiş çan |
| 3 | Grid_2MF_Tri | Grid Partition | 2 | trimf | Üçgen üyelik |
| 4 | Grid_2MF_Trap | Grid Partition | 2 | trapmf | Yamuk üyelik |
| 5 | Grid_3MF_Gauss | Grid Partition | 3 | gaussmf | Artırılmış granülarite |
| 6 | SubClust_R03 | Subtractive Clustering | uyarlamalı | gaussmf | radii=0,3 (yüksek küme sayısı) |
| 7 | SubClust_R05 | Subtractive Clustering | uyarlamalı | gaussmf | radii=0,5 (denge) |
| 8 | SubClust_R07 | Subtractive Clustering | uyarlamalı | gaussmf | radii=0,7 (geniş kümeler) |

SubClust başlangıç parametreleri MATLAB `genfis2` yerine KMeans tabanlı bir Python uygulaması ile üretilmiştir. Eğitim dönemleri tüm konfigürasyonlarda **100** olarak sabittir.

### B.4 PFAZ13 AutoML — Optuna Arama Uzayı

PFAZ13 modülü düşük doğrulama R²'sine sahip modeller için yeniden eğitim döngüsü işletir. Örnekleyici **TPESampler** (Tree-structured Parzen Estimator, seed=42), budayıcı **MedianPruner** (n_startup_trials=5, n_warmup_steps=3) olarak yapılandırılmıştır. Varsayılan deneme sayısı `n_trials=30`; kategori başına en fazla `n_per_category=25` veri kümesi seçilir. Sınıflandırma eşikleri: Poor R²<0,70, Medium 0,70≤R²<0,90, Good R²≥0,90.

**Random Forest arama uzayı:**

| Parametre | Aralık | Dağılım |
|-----------|--------|---------|
| n_estimators | [50, 500] | int |
| max_depth | [3, 30] | int |
| min_samples_split | [2, 20] | int |
| min_samples_leaf | [1, 10] | int |
| max_features | {sqrt, log2, None} | categorical |

**XGBoost arama uzayı:**

| Parametre | Aralık | Dağılım |
|-----------|--------|---------|
| n_estimators | [50, 500] | int |
| max_depth | [3, 12] | int |
| learning_rate | [0,005; 0,3] | float (log) |
| subsample | [0,5; 1,0] | float |
| colsample_bytree | [0,5; 1,0] | float |
| reg_alpha | [0,0; 5,0] | float |
| reg_lambda | [0,0; 5,0] | float |

**LightGBM arama uzayı (PFAZ13 isteğe bağlı):**

| Parametre | Aralık | Dağılım |
|-----------|--------|---------|
| n_estimators | [50, 500] | int |
| num_leaves | [20, 200] | int |
| learning_rate | [0,005; 0,3] | float (log) |
| subsample | [0,5; 1,0] | float |
| colsample_bytree | [0,5; 1,0] | float |
| reg_alpha | [0,0; 5,0] | float |
| reg_lambda | [0,0; 5,0] | float |
| min_child_samples | [5, 50] | int |

**Gradient Boosting Machine arama uzayı:**

| Parametre | Aralık | Dağılım |
|-----------|--------|---------|
| n_estimators | [50, 500] | int |
| max_depth | [3, 12] | int |
| learning_rate | [0,005; 0,3] | float (log) |
| subsample | [0,5; 1,0] | float |

**CatBoost arama uzayı:**

| Parametre | Aralık | Dağılım |
|-----------|--------|---------|
| iterations | [50, 500] | int |
| depth | [3, 10] | int |
| learning_rate | [0,005; 0,3] | float (log) |
| l2_leaf_reg | [0,5; 10,0] | float |

**SVR arama uzayı:**

| Parametre | Aralık | Dağılım |
|-----------|--------|---------|
| C | [0,01; 100,0] | float (log) |
| epsilon | [10⁻⁴; 1,0] | float (log) |
| kernel | {rbf, linear} | categorical |
| gamma | {scale, auto} | categorical |

**DNN arama uzayı:**

| Parametre | Aralık | Dağılım |
|-----------|--------|---------|
| n_layers | [2, 4] | int |
| units_i (her katman) | [32, 256] | int |
| dropout | [0,0; 0,4] | float |
| learning_rate | [10⁻⁵; 10⁻²] | float (log) |
| batch_size | {16, 32, 64, 128} | categorical |

DNN bu tezin aktif pipeline'ında devre dışıdır (BUG-104, KURAL 38); arama uzayı yalnızca PFAZ13 isteğe bağlı keşif modu için tanımlıdır. Sprint 15+ ana hat eğitimi yalnızca Random Forest ve XGBoost üzerinden yürütülmüştür.

### B.5 Diğer Pipeline Eşikleri

| Parametre | Değer | Konum |
|-----------|-------|-------|
| R²_MIN_SAVE_THRESHOLD | 0,5 | PFAZ02, PFAZ03 |
| DUAL FILTER cv_R² eşiği | ≥ 0,0 | parallel_ai_trainer.py |
| DUAL FILTER gap eşiği | < 0,6 | parallel_ai_trainer.py (Sprint 8) |
| DNN diverjans eşiği | val_R² < −2,0 | (DNN devre dışı) |
| DNN_MIN_SAMPLES | 80 (PFAZ02), 200 (yeni iş yaratma) | parallel_ai_trainer.py |
| CV kat sayısı | 5 | PFAZ02 |
| Sabit tohum | 42 | parallel_ai_trainer.py:1363 |
| IQR eşiği (NoAnomaly) | 3,0 | core_modules/anomaly_detector.py |
| Isolation Forest contamination | 0,08 | core_modules/anomaly_detector.py |
| MC bootstrap n_boot | 1.000 (önerilen) | PFAZ09 |
| MC noise seviyeleri σ_k | {0,01; 0,02; 0,05; 0,10; 0,20} | PFAZ09 |
| Bootstrap CI örnek sayısı | 5.000 | PFAZ12 |
| Optuna n_trials | 30 (varsayılan) | PFAZ13 |
| MedianPruner n_startup_trials | 5 | PFAZ13 |
| MedianPruner n_warmup_steps | 3 | PFAZ13 |

EK B'de listelenen toplam hiperparametre satırı yaklaşık **75** (11 RF + 9 XGBoost + 8 ANFIS + 35 Optuna parametresi + 15 sistem eşiği).

---

## EK C — Ek Görselleştirmeler

Bu ekte ana metinde yer alan öncelik 1 şekiller dışında, tez bulgularını destekleyen öncelik 2 ve seçilmiş öncelik 3 düzeyindeki şekiller listelenmiştir. Tam liste için `docs/thesis-toolkit/figure-catalog-mapping.md` (S-010..S-100) referans alınmıştır.

### C.1 Karşılaştırma ve Sıralama Şekilleri

**Şekil C.1.** R² eşiği üzerindeki model başarı oranı (S-016).
Dosya: `hpcv1_outputs/visualizations/comparisons/r2_threshold_success_rate.png`
İçerik: Çeşitli R² eşik değerleri (0,5; 0,7; 0,85; 0,9) için modellerin geçme oranı.

**Şekil C.2.** Random Forest için hedef bazlı doğrulama R² (S-097).
Dosya: `hpcv1_outputs/visualizations/comparisons/rf_Val_R2_per_target.png`
İçerik: MM ve QM hedeflerinde RF ailesinin dağılımı; XGBoost ile yan yana karşılaştırma için kullanılır.

**Şekil C.3.** XGBoost için hedef bazlı doğrulama R² (S-098).
Dosya: `hpcv1_outputs/visualizations/comparisons/xgboost_Val_R2_per_target.png`
İçerik: XGBoost konfigürasyonlarının hedef bazlı kutu grafiği; XGB_030'un üst medyan konumu görülmektedir.

### C.2 ANFIS Tamamlayıcı Şekilleri

**Şekil C.4.** ANFIS kural sayısına karşı R² (S-024).
Dosya: `hpcv1_outputs/visualizations/scatter/anfis_nrules_vs_r2.png`
İçerik: Kural sayısı arttıkça R² artışı ve aşırı uyum riski arasındaki denge.

### C.3 Üç Boyutlu Görselleştirmeler

**Şekil C.5.** Doğrulama, test ve eğitim süresinin 3B görünümü (S-046).
Dosya: `hpcv1_outputs/visualizations/3d_plots/3d_val_test_traintime.png`
İçerik: Model performansı ve hesaplama maliyetinin birlikte gösterimi.

**Şekil C.6.** Hedef-model R² için 3B çubuk grafiği (S-047).
Dosya: `hpcv1_outputs/visualizations/3d_plots/3d_bar_target_model_r2.png`
İçerik: MM ve QM hedeflerinde RF ve XGBoost ailelerinin yan yana 3B karşılaştırması.

**Şekil C.7.** A, Z, N parametrelerinin β₂'ye göre 3B dağılımı (S-048).
Dosya: `hpcv1_outputs/visualizations/3d_plots/3d_AZN_by_beta2.png`
İçerik: Deformasyon parametresine göre çekirdek konumları.

### C.4 İzotop Zincirleri (Anormallik Analizi)

**Şekil C.8.** Z=47 (Ag) izotop zincirinde MM trendi (S-089).
Dosya: `hpcv1_outputs/visualizations/anomaly/isotope_chain_Z47_MM.png`

**Şekil C.9.** Z=69 (Tm) izotop zincirinde MM trendi (S-090).
Dosya: `hpcv1_outputs/visualizations/anomaly/isotope_chain_Z69_MM.png`

**Şekil C.10.** Z=55 (Cs) izotop zincirinde QM trendi (S-091).
Dosya: `hpcv1_outputs/visualizations/anomaly/isotope_chain_Z55_QM.png`

**Şekil C.11.** Z=87 (Fr) izotop zincirinde QM trendi (S-092).
Dosya: `hpcv1_outputs/visualizations/anomaly/isotope_chain_Z87_QM.png`

**Şekil C.12.** Z=69 (Tm) izotop zincirinde QM trendi (S-093).
Dosya: `hpcv1_outputs/visualizations/anomaly/isotope_chain_Z69_QM.png`

### C.5 Optimizasyon Şekilleri

**Şekil C.13.** İlk 20 konfigürasyon karşılaştırması (S-051).
Dosya: `hpcv1_outputs/visualizations/optimization/optimization_top20_configs.png`
İçerik: Sprint 15+ aktif 20 konfigürasyonun doğrulama R² sıralaması.

**Şekil C.14.** Hedef bazlı model tipi optimizasyon eğrisi (S-052).
Dosya: `hpcv1_outputs/visualizations/optimization/optimization_model_type_per_target.png`

### C.6 Veri Keşfi Tamamlayıcı Şekilleri

**Şekil C.15.** Spin ve parite dağılımı (S-036).
Dosya: `hpcv1_outputs/visualizations/distributions/spin_parity_distribution.png`
İçerik: 267 odd-odd çekirdeğin spin ve parite histogramı.

**Şekil C.16.** Kütle bölgesi özellik özetleri (S-037).
Dosya: `hpcv1_outputs/visualizations/distributions/mass_region_properties.png`

**Şekil C.17.** Segrè çizelgesi ve kütle bölgesi sınıflandırması (S-030).
Dosya: `hpcv1_outputs/visualizations/heatmaps/segre_chart_mass_regions.png`

**Şekil C.18.** Anomali yöntem uzlaşı özeti (S-086).
Dosya: `hpcv1_outputs/visualizations/anomaly_visualizations/method_agreement_summary.png`
İçerik: IQR ve Isolation Forest tespit yöntemlerinin örtüşme oranı.

### C.7 SHAP Bağımlılık Şekilleri

**Şekil C.19.** MM XGB-030 modeli için SHAP bağımlılık grafiği (S-062).
Dosya: `hpcv1_outputs/visualizations/shap_analysis/MM_XGB_030/shap_dependence.png`

**Şekil C.20.** QM RF-012 modeli için SHAP bağımlılık grafiği (S-065).
Dosya: `hpcv1_outputs/visualizations/shap_analysis/QM_RF_012/shap_dependence.png`

### C.8 Özellik Sıralaması (Birleşik)

**Şekil C.21.** Tüm hedefler için birleşik özellik sıralaması (S-070).
Dosya: `hpcv1_outputs/visualizations/features/feature_ranking_all_targets_Val_R2.png`

### C.9 Eğitim Süresi ve Tanılama

**Şekil C.22.** Eğitim süresi analizi (S-038).
Dosya: `hpcv1_outputs/visualizations/distributions/training_time_analysis.png`

**Şekil C.23.** MM için ilk 50 model (S-056).
Dosya: `hpcv1_outputs/visualizations/training_metrics/top50_models_MM.png`

**Şekil C.24.** QM için ilk 50 model (S-057).
Dosya: `hpcv1_outputs/visualizations/training_metrics/top50_models_QM.png`

EK C'de listelenen toplam ek şekil sayısı: **24**. Etkileşimli HTML görseller (`hpcv1_outputs/visualizations/interactive/` altında 7 dosya) ana metne dahil edilmemiş; yalnızca dijital ek olarak depo üzerinden erişilebilir.

---

## EK D — Semboller ve Kısaltmalar Sözlüğü

Bu sözlük `docs/thesis-toolkit/07-GLOSSARY-SYMBOLS.md` master kaynağından derlenmiş ve tez metnine uyarlanmıştır. Üç bölüm altında düzenlenmiştir: D.1 Kısaltmalar, D.2 Matematiksel Semboller, D.3 Birimler.

### D.1 Kısaltmalar (Alfabetik)

| Kısaltma | Tam Ad (TR) | Tam Ad (EN) |
|----------|-------------|-------------|
| AAA2 | Tez ana veri dosyası (267 odd-odd çekirdek) | Primary thesis dataset |
| AI | Yapay Zeka | Artificial Intelligence |
| ANFIS | Adaptif Ağ-Tabanlı Bulanık Çıkarım Sistemi | Adaptive Network-Based Fuzzy Inference System |
| ANOVA | Varyans Analizi | Analysis of Variance |
| API | Uygulama Programlama Arayüzü | Application Programming Interface |
| AutoML | Otomatik Makine Öğrenmesi | Automated Machine Learning |
| BE | Bağlanma Enerjisi | Binding Energy |
| BF | Bayes Faktörü | Bayes Factor |
| BNN | Bayesyen Sinir Ağı | Bayesian Neural Network |
| BUG-N | Pipeline hata numarası | Pipeline bug ID |
| CER | Comprehensive Excel Reporter | Comprehensive Excel Reporter |
| CI | Güven Aralığı | Confidence Interval |
| CME | Cross Model Evaluator | Cross Model Evaluator |
| CMP | Cross Model Analysis Pipeline | Cross Model Analysis Pipeline |
| CSV | Virgülle Ayrılmış Değerler | Comma-Separated Values |
| CV | Çapraz Doğrulama | Cross-Validation |
| DA | Diversity Analyzer | Diversity Analyzer |
| DCG | Detailed Chapter Generator | Detailed Chapter Generator |
| DNN | Derin Sinir Ağı | Deep Neural Network |
| DPI | Nokta/inç (görsel çözünürlük) | Dots Per Inch |
| ECG | Excel Chart Generator | Excel Chart Generator |
| ENDF | Değerlendirilmiş Nükleer Veri Dosyası | Evaluated Nuclear Data File |
| ES | Excel Standardizer | Excel Standardizer |
| FCM | Bulanık C-Ortalamalar Kümeleme | Fuzzy C-Means Clustering |
| FRP | Final Reporting Pipeline | Final Reporting Pipeline |
| GBM | Gradyan Artırımı Makinesi | Gradient Boosting Machine |
| GPU | Grafik İşlem Birimi | Graphics Processing Unit |
| HPGe | Yüksek Saflıkta Germanyum | High-Purity Germanium |
| IF | Yalıtım Ormanı | Isolation Forest |
| IQR | Çeyrekler Arası Aralık | Interquartile Range |
| JSON | JavaScript Nesne Notasyonu | JavaScript Object Notation |
| KS | Kolmogorov-Smirnov testi | Kolmogorov-Smirnov test |
| LightGBM | Hafif Gradyan Artırımı Makinesi | Light Gradient Boosting Machine |
| LRG | LaTeX Report Generator | LaTeX Report Generator |
| MAE | Ortalama Mutlak Hata | Mean Absolute Error |
| MC | Monte Carlo | Monte Carlo |
| MCD | Monte Carlo Dropout | Monte Carlo Dropout |
| MCSS | Monte Carlo Simulation System | Monte Carlo Simulation System |
| MF | Üyelik Fonksiyonu (ANFIS) | Membership Function |
| ML | Makine Öğrenmesi | Machine Learning |
| MLP | Çok Katmanlı Algılayıcı | Multi-Layer Perceptron |
| MM | Manyetik Moment | Magnetic Moment |
| MSE | Ortalama Karesel Hata | Mean Squared Error |
| MTI | Master Thesis Integration | Master Thesis Integration |
| NPA | Nuclear Pattern Analyzer | Nuclear Pattern Analyzer |
| NBA | Nuclear Band Analyzer | Nuclear Band Analyzer |
| odd-odd | Tek-tek çekirdek (Z ve N tek, A çift) | Odd-odd nucleus |
| OOF | Kat-Dışı Tahminler | Out-of-Fold predictions |
| PFAZ | Proje Fazı | Project Phase |
| PINN | Fizik-Bilgili Sinir Ağı | Physics-Informed Neural Network |
| PKL | Python Pickle ikili formatı | Python Pickle binary format |
| QM | Kuadrupol Moment | Quadrupole Moment |
| R² | Determinasyon katsayısı | Coefficient of determination |
| RAM | Rastgele Erişimli Bellek | Random Access Memory |
| RF | Rastgele Orman | Random Forest |
| RMSE | Karekök Ortalama Karesel Hata | Root Mean Square Error |
| ROPE | Pratik Eşdeğerlik Bölgesi | Region of Practical Equivalence |
| S70 | 70/15/15 eğitim/doğrulama/test bölünmesi | 70/15/15 Train/Val/Test split |
| S80 | 80/10/10 eğitim/doğrulama/test bölünmesi | 80/10/10 Train/Val/Test split |
| SDI | Ani Değişim İndeksi | Sudden Change Index |
| SEMF | Yarı-Deneysel Kütle Formülü | Semi-Empirical Mass Formula |
| SHAP | Shapley Katkı Değeri | SHapley Additive exPlanations |
| Sprint N | Geliştirme döngüsü | Development cycle |
| STS | Statistical Testing Suite | Statistical Testing Suite |
| SubClust | Çıkarımsal Kümeleme | Subtractive Clustering |
| SVR | Destek Vektör Regresyonu | Support Vector Regression |
| TCG | Thesis Chart Generator | Thesis Chart Generator |
| TPE | Ağaç Yapılı Parzen Tahmincisi | Tree-structured Parzen Estimator |
| top-N | İlk N model konsensüs ortalaması | Top-N consensus average |
| TRUBA | Türk Ulusal Bilim e-Altyapısı | Turkish National Science e-Infrastructure |
| VQA | Visualization Quality Assurance | Visualization Quality Assurance |
| WS | Woods-Saxon Potansiyeli | Woods-Saxon Potential |
| XGBoost | Aşırı Gradyan Artırımı | Extreme Gradient Boosting |
| YZ | Yapay Zeka | Artificial Intelligence |

### D.2 Matematiksel Semboller

| Sembol | Ad (TR) | Birim | Bağlam |
|--------|---------|-------|--------|
| A | Kütle numarası | boyutsuz | Çekirdek kimliği |
| Z | Proton sayısı (atom numarası) | boyutsuz | Çekirdek kimliği |
| N | Nötron sayısı | boyutsuz | Çekirdek kimliği |
| Nn | Valans nötron sayısı | boyutsuz | Kabuk modeli |
| Np | Valans proton sayısı | boyutsuz | Kabuk modeli |
| μ | Manyetik moment | μ_N | Hedef değişken |
| Q | Elektrik kuadrupol moment | barn | Hedef değişken |
| β₂ | Kuadrupol deformasyon parametresi | boyutsuz | Nilsson modeli |
| B(A,Z) | Bağlanma enerjisi | MeV | SEMF toplam (F-001) |
| R₀ | Nükleer yarıçap sabiti | fm | R = R₀·A^(1/3) |
| δ(A,Z) | SEMF eşlenme terimi | MeV | Pairing terimi |
| Δ | Eşlenme açığı | MeV | Pairing gap |
| χ_magic | Sihirli karakter skoru | boyutsuz | Kabuk modeli |
| g_l, g_s | Yörünge ve spin g-faktörü | boyutsuz | Schmidt momentleri |
| V₀ | Woods-Saxon potansiyel derinliği | MeV | V₀ = 51,0 MeV |
| V_so | WS spin-yörünge potansiyel derinliği | MeV | constants.py |
| r₀ | WS yarıçap parametresi | fm | r₀ = 1,25 fm |
| a_so | WS spin-yörünge difüzlük parametresi | fm | constants.py |
| ℏω₀ | Nilsson osilatör frekansı | MeV | ℏω₀ = 41,0 MeV |
| κ, μ_N̂ | Nilsson spin-yörünge ve l² katsayıları | boyutsuz | κ=0,05; μ=0,60 |
| Q₀ | Özsel (intrinsic) kuadrupol moment | fm² | F-013 |
| ℏc | İndirgenmiş Planck × ışık hızı | MeV·fm | 197,3269804 |
| R² | Determinasyon katsayısı | boyutsuz | Model performansı |
| w_i | i. modelin ensemble ağırlık katsayısı | boyutsuz [0,1] | PFAZ07 |
| p_i | i. modelin tahmin vektörü | hedef birimi | PFAZ07 |
| K_stack | Stacking OOF kat sayısı | boyutsuz (=5) | PFAZ07 |
| Diversity_Score | 1 − ortalama çıktı korelasyonu | boyutsuz [0,1] | PFAZ07 |
| σ_i | i. çekirdek için model arası standart sapma | μ_N veya barn | PFAZ09 |
| CV_i | i. çekirdek varyasyon katsayısı | boyutsuz | PFAZ09 |
| P_2,5; P_97,5 | %95 güven aralığı yüzdelik dilimleri | hedef birimi | PFAZ09 |
| n_boot | Bootstrap örnek sayısı | boyutsuz | PFAZ09 (=1.000 öneri) |
| p_drop | Özellik bırakma olasılığı | boyutsuz | PFAZ09 |
| σ_k | Gürültü seviyesi (oransal) | oran | PFAZ09 |
| d | Cohen'in d etki büyüklüğü | boyutsuz | PFAZ12 |
| η² | Eta-kare (ANOVA etki büyüklüğü) | boyutsuz [0,1] | PFAZ12 |
| δ_cliff | Cliff'in delta'sı | boyutsuz [−1,1] | PFAZ12 |
| S1, ST | Sobol birinci ve toplam duyarlılık indeksleri | boyutsuz [0,1] | PFAZ12 |
| BF | Bayes Faktörü | boyutsuz | PFAZ12 |
| improvement | after_R² − before_R² (AutoML kazancı) | R² birimi | PFAZ13 |
| n_trials | Optuna deneme sayısı | boyutsuz (=30) | PFAZ13 |
| SDI | Ani değişim indeksi = |Δμ| / σ_zincir | boyutsuz | PFAZ05 |
| S_agreement | Model uzlaşma puanı = 1/(1+σ_error) | boyutsuz (0,1] | PFAZ05 |

### D.3 Birimler

| Birim | Sembol | Ölçtüğü |
|-------|--------|---------|
| Nükleer magneton | μ_N | Manyetik moment (1 μ_N ≈ 5,0508 × 10⁻²⁷ J/T) |
| Barn | b | Kuadrupol moment, tesir kesiti (1 b = 10⁻²⁴ cm²) |
| Megaelektronvolt | MeV | Çekirdek enerji ölçeği |
| Femtometre | fm | Nükleer uzunluk (1 fm = 10⁻¹⁵ m) |
| Atomik kütle birimi | u | Çekirdek kütlesi (1 u = 1,66054 × 10⁻²⁷ kg) |
| Yüzde | % | Oran |
| Adet | — | Sayım (model sayısı, çekirdek sayısı vb.) |
| Bayt | B | Veri büyüklüğü |
| Megabayt | MB | 10⁶ B |
| Gigabayt | GB | 10⁹ B |
| Saniye | s | Eğitim süresi |

### D.4 Sprint 17–18 Önemli Değerler (Referans)

Aşağıdaki sayısal değerler tez bulgularında en sık karşılaşılan referans noktalarıdır.

| Sembol | Tanım | Değer |
|--------|-------|-------|
| R²_QM,ens | QM ensemble Val_R² (stacking_gbm_meta) | 0,8886 |
| R²_MM,ens | MM ensemble Val_R² (keşif; BUG-127) | −3,1821 |
| p_ANOVA | RF vs XGBoost ANOVA p-değeri | 0,0015 |
| N_oddodd | Odd-odd çekirdek sayısı | 267 |
| N_datasets | PFAZ1 alt dizin sayısı | 1.472 |
| N_PFAZ4 | Model-veri kümesi kombinasyon sayısı | 942 |
| N_sheets_THESIS | THESIS_COMPLETE_RESULTS.xlsx sayfa sayısı | 25 |
| n_config | PFAZ02 konfigürasyon sayısı (Sprint 15+) | 20 |
| MM_XGB_val | MM XGBoost en iyi val R² (AZSNNNP S80) | 0,8379 |
| QM_RF_val | QM RF en iyi val R² (AZSB2E S80) | 0,9138 |
| MS_MM_XGB | Multiseed MM XGB mean ± std | 0,8077 ± 0,0434 |
| MS_QM_RF | Multiseed QM RF mean ± std | 0,8609 ± 0,0651 |
| MS_QM_XGB | Multiseed QM XGB mean ± std (kararsız) | −0,0789 ± 0,4006 |
| AutoML_AI | AutoML AI iyileşme oranı | 49/62 = %79,0 |
| AutoML_ANFIS | AutoML ANFIS iyileşme oranı | 8/16 = %50,0 |

### D.5 Yapay Zekâ Kullanım Beyanı (Önsöz Şablonu — Kemal Manuel Düzenleyecek)

Aşağıdaki üç-dört cümlelik beyan, SAÜ Tez Yazım Kılavuzu §K3 (yapay zekâ şeffaflığı) gereği önsöze yerleştirilecektir; örnek metin:

> "Söz konusu yüksek lisans tezinin yazım sürecinde, kaynak metnin Türkçe akademik diline kavuşturulması, sayısal sonuçların tutarlı raporlanması ve bölüm akışının iyileştirilmesi amacıyla Anthropic Claude (Opus 4.7) yapay zekâ asistanı kullanılmıştır. Tüm bilimsel iddialar, model eğitim sonuçları ve fiziksel yorumlar yazar tarafından doğrulanmış ve sorumlulukları tarafıma aittir. Yapay zekâ asistanı veri analizi ve model eğitimi süreçlerinde yer almamış; yalnızca yazım ve düzenleme amacıyla destek sağlanmıştır."

Beyan metni Hakan Yakut hocanın onayı ve SAÜ Fen Bilimleri Enstitüsü güncel rehberi doğrultusunda kısaltılabilir veya genişletilebilir.

---

*Ekler bölümü — CW-9 ajanı çıktısı | 21.05.2026 | EK A, B, C, D tamamlandı*
