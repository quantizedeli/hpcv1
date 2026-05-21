# THESIS WRITING GUIDE
## Tez Yazımı için Kapsamlı Rehber Kaynak

> **Araştırmacı:** Ahmet Kemal Acar
> **Tez Başlığı:** Yapay Zeka Destekli Nükleer Veri Analizi — MM/QM Tahmini
> **Oluşturma:** 2026-05-21
> **Branch:** `thesis-writing` (mevcut repoda, push yapılmamış)
> **Pipeline Durumu:** Sprint 17 sonu (BUG-1..131 kapatıldı, tüm fazlar üretti)

---

## İçindekiler

1. [Amaç ve Kapsam](#1-amaç-ve-kapsam)
2. [Çalışma Ortamı ve İş Akışı](#2-çalışma-ortamı-ve-iş-akışı)
3. [Output Kaynak Dizini](#3-output-kaynak-dizini)
4. [PFAZ → Tez Bölümü Eşleşme Matrisi](#4-pfaz--tez-bölümü-eşleşme-matrisi)
5. [Bölüm Bölüm Rehber](#5-bölüm-bölüm-rehber)
6. [Format Bazlı Erişim Tabloları](#6-format-bazlı-erişim-tabloları)
7. [Visualizations Kataloğu](#7-visualizations-kataloğu)
8. [Önemli Sayılar ve İddialar Referansı](#8-önemli-sayılar-ve-iddialar-referansı)
9. [Sprint 17 Sonrası Pipeline Durumu](#9-sprint-17-sonrası-pipeline-durumu)
10. [Önerilen Tez Yazım Sırası](#10-önerilen-tez-yazım-sırası)
11. [Açık Sorular ve Riskler](#11-açık-sorular-ve-riskler)
12. [Referans Belge İndeksi](#12-referans-belge-indeksi)
13. [Fiziksel Yorumlama ve Metodoloji Vurgusu](#13-fiziksel-yorumlama-ve-metodoloji-vurgusu)
14. [Claude ile Çalışma Şablonları](#14-claude-ile-çalışma-şablonları)

---

## 1. Amaç ve Kapsam

Bu doküman, tez yazımı sürecinde **tek başvuru noktası** olarak tasarlanmıştır. İçerdiği bilgiler:

- Hangi pipeline çıktısı tezin hangi bölümünde kullanılacağını gösterir
- Output kaynak dizinindeki dosyaları formatlarına ve içeriklerine göre kataloglar
- Sayısal iddiaların kaynak dosyasını izlenebilir kılar (her büyük rakamın provenance'ı)
- 13 PFAZ faz dokümanı ([phases/](../phases/)) ile tez bölümleri arasında köprü kurar

**Bu dokümanın yapmadığı:**
- Output dosyalarını repoya kopyalamaz — sadece konumlarını gösterir (~13 GB output dizini repoya alınmaz)
- Tez metnini yazmaz — yazılırken hangi veriye bakılacağını söyler
- Pipeline'ı yeniden çalıştırma talimatı vermez (Sprint 17 sonu pipeline kapanmıştır)

---

## 2. Çalışma Ortamı ve İş Akışı

### 2.1 Üç Konumlu Çalışma

```
┌────────────────────────────────────────────────────────────────┐
│ KAYNAK:  C:\Users\Hakan Yakut\Desktop\ahmet\hpcv1_outputs\    │
│          (~13 GB pipeline çıktısı — bu repoya KOPYALANMAZ)    │
└────────────────────────────────────────────────────────────────┘
                              │
                              │ referans yolu
                              ▼
┌────────────────────────────────────────────────────────────────┐
│ REPO:    C:\Users\Hakan Yakut\Desktop\ahmet\nucdatav2-truba\  │
│          branch: thesis-writing                                │
│          (kod + dokümantasyon + tez taslakları)               │
└────────────────────────────────────────────────────────────────┘
                              │
                              │ push (manuel, kullanıcı yapacak)
                              ▼
┌────────────────────────────────────────────────────────────────┐
│ CLAUDE DESKTOP: planlama / yüksek seviye yön                  │
│ CLAUDE CODE (LOKAL): kapsamlı implementasyon, dosya yazımı    │
└────────────────────────────────────────────────────────────────┘
```

### 2.2 Akış Sırası

| Aşama | Konum | İş |
|---|---|---|
| 1 | Lokal | Branch açıldı (`thesis-writing`), bu rehber yazıldı — **mevcut aşama** |
| 2 | Lokal | Kullanıcı rehberi inceler, onaylar |
| 3 | Lokal | Sprint17 değişiklikleri + rehber commit edilir (push henüz yapılmaz) |
| 4 | Lokal → uzak | Kullanıcı uzak repoya push eder |
| 5 | Claude Desktop | Repo klonlanır, bu rehber okunur, **yüksek seviye yazım planı** yapılır |
| 6 | Lokal | Plan repoya getirilir, **Claude Code** (bu ortam) implementasyona başlar |
| 7 | Lokal | Bölüm taslakları (`thesis/01-giris.md`, vs.) yazılır |
| 8 | Lokal | Danışman gözden geçirir, revizyon |
| 9 | Lokal | Markdown → Pandoc → PDF (veya LaTeX yolu) |

### 2.3 Tez Üretimi için İki Paralel Yapı

Mevcut repoda iki ayrı tez yazım yapısı var:

| Yapı | Konum | Üretim Şekli | Kullanım |
|---|---|---|---|
| **Markdown 10 bölüm** | [thesis/](../thesis/) (mevcut repo) | Manuel yazılacak (Claude Desktop + Code) | Ana yazım hattı |
| **LaTeX 6 chapter** | `hpcv1_outputs/thesis/chapters/*.tex` | PFAZ10 otomatik üretti (Sprint 17'de read=11/fallback=0) | Tablo/figür referansı, otomatik veri çıkarma |

**Karar:** Markdown'da yaz, LaTeX'ten sayısal/tablo içeriklerini al. Final çıktı Pandoc ile PDF'e dökülür.

---

## 3. Output Kaynak Dizini

### 3.1 Ana Konum

```
C:\Users\Hakan Yakut\Desktop\ahmet\hpcv1_outputs\
```

### 3.2 Üst Düzey Dizin Envanteri

| Dizin | Boyut | İçerik | Tezdeki Rolü |
|---|---:|---|---|
| `trained_models_OLD/` | 9.0 GB | Eski PKL model dosyaları | Yok (arşiv) |
| `logs/` | 645 MB | Pipeline ve TRUBA SLURM logları | Methodology citation |
| `archive/` | 406 MB | Eski sürüm arşivi | Yok |
| `trained_models/` | 381 MB | RF/XGBoost model PKL'leri, robustness | Bölüm 4 — best model traceability |
| `visualizations/` | 329 MB | **193 PNG + 68 HTML** (22 alt dizin) | Bölüm 5 + 6 figürleri |
| `anfis_models/` | 78 MB | ANFIS model PKL/MAT + metrik xlsx | Bölüm 4 — ANFIS sonuçları |
| `generated_datasets/` | 63 MB | PFAZ1 dataset CSV/XLSX/MAT (1472 alt-dizin) | Bölüm 3 — veri tablosu örnekleri |
| `generated_datasets_OLD/` | 63 MB | Eski dataset versiyonu | Yok |
| `thesis/` | 25 MB | **LaTeX chapter1-6 + main.tex + execution_report** | PFAZ10 çıktısı — referans |
| `reports/` | 1.3 MB | **THESIS_COMPLETE_RESULTS.xlsx (25 sheet)** + LaTeX rapor + sensitivity | **TEZIN ANA TABLO KAYNAĞI** |
| `advanced_analytics/` | 1.3 MB | PFAZ12: bootstrap, paired test, statistical, nuclear patterns | Bölüm 5 — istatistik kanıtlar |
| `unknown_predictions/` | 1.1 MB | PFAZ4: 3 xlsx (Unknown_Nuclei, AAA2_vs_Pred, Generalization) | Bölüm 5 — bilinmeyen tahmin |
| `aaa2_results/` | 388 KB | PFAZ9: AAA2_Complete_MM/QM.xlsx + Monte Carlo | Bölüm 5 — belirsizlik |
| `automl_results/` | 351 KB | PFAZ13: improvement_report + summary/log | Bölüm 5 — AutoML iyileşmesi |
| `ensemble_results/` | 85 KB | PFAZ7: ensemble_report, comprehensive_report.json | Bölüm 5 — ensemble |
| `cross_model_analysis/` | 13 KB | PFAZ5: MASTER_CROSS_MODEL_REPORT.xlsx | Bölüm 5 — çapraz değerlendirme |
| `submit_scripts/` | 16 KB | TRUBA .sh scripts + .out/.err | Methodology — HPC kullanımı |
| `production/` | 0 | (boş — PFAZ11 disabled) | Yok |

### 3.3 Toplam Format Envanteri

| Format | Sayı | Tezdeki Rolü |
|---|---:|---|
| `.json` | 98,081 | Per-config metadata (her trained model için), comprehensive_report, summary'ler |
| `.csv` | 15,368 | Train/val/test splits, robustness metrics |
| `.xlsx` | 13,805 | **Ana veri tabloları** — tezde doğrudan referans |
| `.pkl` | 7,557 | Eğitilmiş model dosyaları (model traceability) |
| `.mat` | 1,156 | ANFIS MATLAB workspace |
| `.png` | 719 (125 viz) | Figürler |
| `.npz` | 578 | Numpy array kayıtları (predictions, residuals) |
| `.html` | 68 | İnteraktif Plotly grafikleri |
| `.log` | 27 | Pipeline logları |
| `.out`/`.err` | 14+14 | TRUBA SLURM job çıktıları |
| `.tex` | 9 | LaTeX chapter taslakları (PFAZ10) |
| `.bib` | 1 | Bibliography |
| `.bat` | 1 | LaTeX compile script |

---

## 4. PFAZ → Tez Bölümü Eşleşme Matrisi

Her satır: bir PFAZ'ın hangi bölümlere temel veri sağladığını gösterir.

| PFAZ | Modül | Tez Bölümü | Birincil Kullanım | Ana Çıktı |
|---|---|---|---|---|
| 0 | Repo Keşfi | Bölüm 1 (Giriş) | Proje motivasyonu | `phases/../faz-0-repo-kesfi.md` |
| 1 | Veri Kümesi Üretimi | **Bölüm 3 (Yöntem)** | Feature engineering, dataset stratejisi | `generated_datasets/<dataset>/metadata.json` |
| 2 | AI Eğitimi | **Bölüm 3 + 5** | RF/XGB metodolojisi + sonuç | `trained_models/<ds>/<model>/metrics_*.json` |
| 3 | ANFIS Eğitimi | **Bölüm 3 + 5** | ANFIS kuramı + sonuç | `anfis_models/anfis_training_results.xlsx` |
| 4 | Bilinmeyen Çekirdek | **Bölüm 5 + 6** | Generalization, bilinmeyen tahmin | `unknown_predictions/Unknown_Nuclei_Results.xlsx` |
| 5 | Çapraz Model | Bölüm 5 | Model karşılaştırma | `cross_model_analysis/MASTER_CROSS_MODEL_REPORT.xlsx` |
| 6 | Final Raporlama | **Bölüm 5** | **ANA TABLO** — 25-sheet xlsx + LaTeX rapor | `reports/THESIS_COMPLETE_RESULTS.xlsx` |
| 7 | Ensemble | **Bölüm 5 + 6** | Voting/stacking sonuçları | `ensemble_results/ensemble_summary.json`, `evaluation/comprehensive_report.json` |
| 8 | Visualization | **Bölüm 5 + 6 (figürler)** | 193 PNG + 68 HTML | `visualizations/<22 alt-dizin>/` |
| 9 | Monte Carlo (AAA2) | Bölüm 5 + 6 | Belirsizlik / 95% CI | `aaa2_results/AAA2_Complete_MM.xlsx`, `AAA2_Complete_QM.xlsx` |
| 10 | Tez Derleme | (referans) | Otomatik LaTeX taslakları | `thesis/chapters/chapter[1-6]_*.tex` |
| 11 | Production | — | **Atlandı (kasıtlı)** | — |
| 12 | İleri Analitik | **Bölüm 5 + 6** | Bootstrap, paired test, ANOVA, nuclear patterns | `advanced_analytics/*/[xlsx]` |
| 13 | AutoML | **Bölüm 5 + 6** | Optuna ile iyileşme | `automl_results/automl_improvement_report.xlsx` |

### 4.1 Bölüm Bazlı Geri Eşleşme

| Tez Bölümü | Birincil PFAZ'lar | İkincil PFAZ'lar |
|---|---|---|
| 1. Giriş | — (literatür ağırlıklı) | Faz 0 (proje keşfi) |
| 2. Kuramsal Çerçeve | — (literatür / fizik teorisi) | Faz 1 (feature engineering teorisi) |
| 3. Yöntem | 1, 2, 3 | 4, 5, 12 (metodoloji açısı) |
| 4. Uygulama | (repo config) | 1 (config.json), submit_scripts |
| 5. Bulgular | **6, 7, 4, 9, 12, 13** | 2, 3, 5 |
| 6. Tartışma | **7, 12, 13** | 4, 8 |
| 7. Sonuç | (synthesis) | Tüm fazlar |
| 8. Kaynakça | — | (manuel BibTeX) |
| 9. Ekler | (hyperparameter tabloları, ek figürler) | 6, 8 |

---

## 5. Bölüm Bölüm Rehber

### 5.1 Bölüm 1 — Giriş

**Markdown taslağı:** [thesis/01-giris.md](../thesis/01-giris.md) (henüz oluşturulmadı, hedef 8-12 sayfa)
**LaTeX karşılığı:** `hpcv1_outputs/thesis/chapters/chapter1_giris.tex` (PFAZ10 üretti)

**İçerik bileşenleri:**
- 1.1 Nükleer Momentlerin Önemi (literatür)
- 1.2 Mevcut Yöntemlerin Sınırları (literatür)
- 1.3 Yapay Zeka Yaklaşımının Motivasyonu (literatür + proje motivasyonu)
- 1.4 Tezin Özgün Katkısı (5 katkı maddesi — [tez-yazim-not-defteri.md](../thesis/tez-yazim-not-defteri.md) altında)
- 1.5 Çalışmanın Organizasyonu (bölüm-bölüm özet)

**Veri kaynağı:**
- Sayısal iddia minimum (genel motivasyon ağırlıklı)
- Tez katkıları zaten yazıldı: `thesis/tez-yazim-not-defteri.md` § Tez Katkıları
- Pipeline ölçeği (267 çekirdek, 44 feature, 1472 dataset) → `hpcv1_outputs/generated_datasets/` dizin sayımı

**Eksikler:**
- Literatür ağırlıklı — Bölüm 2 ile çakışmamalı
- "Niçin RF + XGBoost?" cevabı Sprint 15 kararını yansıtmalı (bkz. [docs/thesis-toolkit/sprints/sprint-15-truba-kriz-ve-iyilestirme.md](../docs/thesis-toolkit/sprints/sprint-15-truba-kriz-ve-iyilestirme.md))

---

### 5.2 Bölüm 2 — Kuramsal Çerçeve

**Markdown taslağı:** [thesis/02-kuramsal-cerceve.md](../thesis/02-kuramsal-cerceve.md) (henüz)
**Mevcut başlangıç:** [thesis/bolum-02-literatur-incelemesi.md](../thesis/bolum-02-literatur-incelemesi.md) — kullanıcı tarafından yazılmaya başlandı
**LaTeX karşılığı:** `hpcv1_outputs/thesis/chapters/chapter2_literatur.tex`

**İçerik bileşenleri** (tez-yazim-not-defteri'nden):
- 2.1 Nükleer Moment Tanımları (MM, QM)
- 2.2 Kabuk Modeli ve Sihirli Sayılar
- 2.3 Bethe-Weizsäcker (SEMF) Kütle Formülü
- 2.4 Schmidt Momentleri
- 2.5 Nilsson Modeli
- 2.6 Woods-Saxon Potansiyeli
- 2.7 ML Kuramsal Temelleri (RF, XGBoost, ANFIS)

**Veri kaynağı:**
- Tamamen literatür ağırlıklı — output dosyalarına ihtiyaç yok
- Feature engineering kararlarının fiziksel motivasyonu için: `pfaz01_dataset_generation/feature_engineering.py` (kod referansı)
- 44 feature'ın isim listesi → `reports/THESIS_COMPLETE_RESULTS.xlsx` sheet "Feature_Abbreviations"

**Eksikler:**
- Mevcut [bolum-02-literatur-incelemesi.md](../thesis/bolum-02-literatur-incelemesi.md) tamamlanmalı
- BibTeX kaynakları toplanmalı (hedef ~50-80 referans)

---

### 5.3 Bölüm 3 — Yöntem

**Markdown taslağı:** [thesis/03-yontem.md](../thesis/03-yontem.md) (henüz)
**LaTeX karşılığı:** `hpcv1_outputs/thesis/chapters/chapter3_metodoloji.tex`

**İçerik bileşenleri:**
- 3.1 Veri Kaynağı ([aaa2.txt](../aaa2.txt) — 267 çekirdek)
- 3.2 Feature Engineering (44 feature, 9 feature set)
- 3.3 Dataset Strateji (S70/S80 split, 150/ALL boyutu, vanilla/NoAnomaly, NoScaling)
- 3.4 Model Mimarileri (RF, XGBoost, ANFIS varyantları)
- 3.5 Hiperparametre Stratejisi (20 config — Sprint 15'ten itibaren)
- 3.6 Çapraz Validasyon (5-fold)
- 3.7 Robustness Testi (noise sensitivity)
- 3.8 Ensemble Stratejisi (voting + 5 stacking meta)
- 3.9 AutoML (Optuna TPE + MedianPruner)
- 3.10 İstatistiksel Test Protokolü (paired t, Wilcoxon, Friedman, bootstrap)

**Veri kaynağı:**

| Konu | Dosya | Sheet/Bölüm |
|---|---|---|
| Dataset envanteri | [hpcv1_outputs/generated_datasets/](file:///C:/Users/Hakan%20Yakut/Desktop/ahmet/hpcv1_outputs/generated_datasets/) | her dataset'in `metadata.json` |
| Feature setleri | `reports/THESIS_COMPLETE_RESULTS.xlsx` | Sheet "Feature_Abbreviations", "Best_FeatureSet_Per_Target" |
| Config envanteri | [training_configs_20.json](../training_configs_20.json) | (proje root'unda) |
| Robustness metodolojisi | `trained_models/robustness_summary.xlsx` | — |
| ANFIS config | [config.json](../config.json) § pfaz03 | — |

**PFAZ dokümanları:**
- [phases/faz-01-veri-kumesi-uretimi.md](../phases/faz-01-veri-kumesi-uretimi.md) — feature engineering detayı
- [phases/faz-02-yapay-zeka-egitimi.md](../phases/faz-02-yapay-zeka-egitimi.md) — AI training detayı
- [phases/faz-03-anfis-egitimi.md](../phases/faz-03-anfis-egitimi.md) — ANFIS detayı

**Eksikler:**
- Hyperparameter aralıkları tablosu (Bölüm 9 — Ekler'e gönderilebilir)
- Dataset stratejisi diyagramı (manuel çizim veya Mermaid)

---

### 5.4 Bölüm 4 — Uygulama ve Deneysel Kurulum

**Markdown taslağı:** [thesis/04-uygulama.md](../thesis/04-uygulama.md) (henüz)
**LaTeX karşılığı:** `hpcv1_outputs/thesis/chapters/chapter4_sonuclar.tex` (NOT: LaTeX'te chapter4 sonuç adıyla; Markdown 04 uygulama)

**İçerik bileşenleri:**
- 4.1 Yazılım Mimarisi (13 PFAZ pipeline)
- 4.2 Pipeline Orchestration (`main.py` + `pfaz_status.json`)
- 4.3 HPC Ortamı (TRUBA — Slurm)
- 4.4 Konfigürasyon Yönetimi (config.json + central paths)
- 4.5 Hata Yönetimi (warning_tracker, fallback patterns)
- 4.6 Yeniden Üretilebilirlik (seed yönetimi, dataset hash)

**Veri kaynağı:**

| Konu | Dosya |
|---|---|
| Pipeline orchestration | [main.py](../main.py) (kod referansı) |
| Faz analiz dokümanları | [phases/README.md](../phases/README.md) ve 13 faz dokümanı |
| TRUBA scripts | [hpcv1_outputs/submit_scripts/](file:///C:/Users/Hakan%20Yakut/Desktop/ahmet/hpcv1_outputs/submit_scripts/) (.sh, .out, .err) |
| Config | [config.json](../config.json) |
| BUG geçmişi | [docs/thesis-toolkit/pipeline-hatalari.md](../docs/thesis-toolkit/pipeline-hatalari.md) |

**Eksikler:**
- Pipeline akış diyagramı (Mermaid — phases/README.md'de zaten var)
- TRUBA timing özetleri (logs/ dizininden)

---

### 5.5 Bölüm 5 — Bulgular

**Markdown taslağı:** [thesis/05-bulgular.md](../thesis/05-bulgular.md) (henüz)
**LaTeX karşılığı:** `hpcv1_outputs/thesis/chapters/chapter4_sonuclar.tex`
**Hedef:** 15-25 sayfa — tezin en uzun bölümü
**Önem:** Tezin **niceliksel kanıt** bölümü — her cümle bir output dosyasına bağlanmalı

**İçerik bileşenleri (önerilen):**

| Alt-bölüm | Ana Soru | Veri Kaynağı | Figür/Tablo |
|---|---|---|---|
| 5.1 AI Model Performansı (RF + XGBoost) | Hangi model en iyi? | `THESIS_COMPLETE_RESULTS.xlsx` → "All_AI_Models", "Best_Models_Per_Target" | scatter PNG'leri |
| 5.2 ANFIS Performansı | Bulanık sistem ML'e yakın mı? | `THESIS_COMPLETE_RESULTS.xlsx` → "All_ANFIS_Models", "AI_vs_ANFIS_Comparison" | comparisons PNG |
| 5.3 Feature Set Etkisi | B2E + Spin neden kritik? | `THESIS_COMPLETE_RESULTS.xlsx` → "Best_FeatureSet_Per_Target" | heatmaps PNG |
| 5.4 Veri Boyutu Etkisi | 150 vs ALL — overfit var mı? | `THESIS_COMPLETE_RESULTS.xlsx` → "AI_Dataset_Summary" | training_metrics PNG |
| 5.5 Anomali Çıkartmanın Etkisi | NoAnomaly tezi düşürür mü? | `THESIS_COMPLETE_RESULTS.xlsx` → "Anomaly_vs_NoAnomaly", "Anomaly_Explained" | anomaly PNG/HTML |
| 5.6 Robustness Testleri | Gürültüye ne kadar dayanır? | `trained_models/robustness_summary.xlsx`, `THESIS_COMPLETE_RESULTS.xlsx` → "Robustness_CV" | robustness PNG |
| 5.7 Çapraz Model Değerlendirmesi | Modeller birbiriyle uyumlu mu? | `cross_model_analysis/MASTER_CROSS_MODEL_REPORT.xlsx` | scatter PNG |
| 5.8 Bilinmeyen Çekirdek Tahminleri | Generalizasyon kanıtı | `unknown_predictions/Unknown_Nuclei_Results.xlsx`, `Generalization_Analysis.xlsx` | predictions PNG |
| 5.9 Ensemble Sonuçları | Ensemble bireysel modeli yener mi? | `ensemble_results/ensemble_summary.json`, `evaluation/comprehensive_report.json`, `ensemble_report_20260521_043151.xlsx` | mm_qm PNG |
| 5.10 Monte Carlo Belirsizlik | 95% CI ne genişlikte? | `aaa2_results/AAA2_Complete_MM.xlsx`, `_QM.xlsx`, `monte_carlo_analysis/` | distributions PNG |
| 5.11 İstatistiksel Anlamlılık | Farklar tesadüfi mi? | `advanced_analytics/statistical_tests/pfaz12_statistical_tests.xlsx`, `bootstrap_ci/bootstrap_ci_results.xlsx`, `ai_vs_anfis/paired_test_results.xlsx` | — |
| 5.12 Nükleer Pattern Analizi | Sihirli sayı kapanmaları görülüyor mu? | `advanced_analytics/nuclear_patterns/nuclear_pattern_analysis_20260521_044544.xlsx` (en son), `THESIS_COMPLETE_RESULTS.xlsx` → "IsoChain_SuddenChanges", "IsoChain_Detail" | isotope_chains PNG |
| 5.13 AutoML İyileşmeleri | Optuna ile ne kadar iyileşme? | `automl_results/automl_improvement_report.xlsx`, `automl_summary.json`, `THESIS_COMPLETE_RESULTS.xlsx` → "AutoML_Trial_Details" | optimization PNG |
| 5.14 SHAP Yorumlanabilirlik | Hangi feature en etkili? | `visualizations/shap_analysis/MM_XGB_030/`, `QM_RF_012/` | shap PNG/HTML |

**Önemli not (Sprint 15 paradigma değişimi):**
> Sprint 15 öncesi tez çerçevesi "R²>0.96 yüksek doğruluk" iddiasıydı. Sprint 15 verileri bunu **çürüttü**. Yeni çerçeve: "Feature seçimi belirleyici + küçük veri sınırları" — R² max ~0.92 gözlemlenen, R²>0.85 alt bölge literatür kıyasında rekabetçi.

(Detay: [docs/thesis-toolkit/tez-yazim-not-defteri.md](../docs/thesis-toolkit/tez-yazim-not-defteri.md) Sprint 15 eki)

---

### 5.6 Bölüm 6 — Tartışma

**Markdown taslağı:** [thesis/06-tartisma.md](../thesis/06-tartisma.md) (henüz)
**LaTeX karşılığı:** `hpcv1_outputs/thesis/chapters/chapter5_tartisma.tex`

**İçerik bileşenleri:**
- 6.1 Bulguların Fiziksel Yorumu
- 6.2 Sihirli Sayı Bölgelerinde Modellerin Davranışı
- 6.3 Anomali Çıkartmanın Şaşırtıcı Etkisi (Sprint 15 bulgusu — 13× fark)
- 6.4 Feature Önem Sıralaması (SHAP üzerinden)
- 6.5 Ensemble vs Tekil Model Çatışması (ne zaman ensemble yenilir?)
- 6.6 ANFIS Yerleşkesi (klasik ML'e kıyasla)
- 6.7 AutoML Sınırlamaları
- 6.8 Bilinmeyen Çekirdek Tahminlerinin Güvenilirliği
- 6.9 Literatür Kıyaslaması

**Veri kaynağı:** Bölüm 5'tekilerin aynısı, ama yorum vurgulu. Ek olarak:
- `advanced_analytics/band_analysis/` — proton/neutron band analizi
- `advanced_analytics/nuclear_patterns/` — sihirli sayı pattern

**Bağlam dosyaları:**
- [docs/thesis-toolkit/claude-hatalarim-ve-dersler.md](../docs/thesis-toolkit/claude-hatalarim-ve-dersler.md) — KURAL 34-48 (Sprint 15-17 dersleri)
- [docs/thesis-toolkit/pipeline-hatalari.md](../docs/thesis-toolkit/pipeline-hatalari.md) — BUG-1..131

---

### 5.7 Bölüm 7 — Sonuç ve Öneriler

**Markdown taslağı:** [thesis/07-sonuc.md](../thesis/07-sonuc.md) (henüz)
**LaTeX karşılığı:** `hpcv1_outputs/thesis/chapters/chapter6_sonuc.tex`

**İçerik bileşenleri:**
- 7.1 Tezin Cevapladığı Sorular
- 7.2 Beklenen ve Beklenmeyen Bulgular
- 7.3 Çalışmanın Sınırları
- 7.4 Gelecek Çalışma Önerileri (BNN/PINN/DNN — Sprint 15'te çıkartıldı; gelecekte deneye değer)
- 7.5 Pratik Uygulamalar (deneye yön verme)

**Eksikler:**
- Synthesis — tüm bölümlerin entegre özeti

---

### 5.8 Bölüm 8 — Kaynakça

**Markdown taslağı:** [thesis/08-kaynakca.md](../thesis/08-kaynakca.md) (henüz)
**Mevcut bib:** `hpcv1_outputs/thesis/main.bib` (PFAZ10 üretti — boş veya başlangıç)

**İhtiyaç:** ~50-80 referans, manuel toplama gerekir. Anahtar konular:
- Nuclear shell model (Mayer, Jensen)
- Bethe-Weizsäcker mass formula
- Schmidt moments
- Random Forest (Breiman)
- XGBoost (Chen, Guestrin)
- ANFIS (Jang)
- SHAP (Lundberg, Lee)
- Optuna (Akiba et al.)
- ML for nuclear physics (Utama, Niu, vb.)

---

### 5.9 Bölüm 9 — Ekler

**Markdown taslağı:** [thesis/09-ekler.md](../thesis/09-ekler.md) (henüz)

**İçerik:**
- Ek A: Tam Hyperparameter Tabloları
- Ek B: Tüm Feature Setleri (9 set) ve Kısaltmalar
- Ek C: Pipeline Komut Referansı
- Ek D: Ek Figürler (Bölüm 5'e sığmayanlar)
- Ek E: TRUBA SLURM Script Örnekleri
- Ek F: Repository Yapısı

**Veri kaynağı:**
- Feature kısaltmalar: `THESIS_COMPLETE_RESULTS.xlsx` → sheet "Feature_Abbreviations"
- Config: [config.json](../config.json), [training_configs_20.json](../training_configs_20.json)
- Submit scripts: `hpcv1_outputs/submit_scripts/`
- Repo overview: [README.md](../README.md), [CLAUDE.md](../CLAUDE.md), [phases/README.md](../phases/README.md)

---

## 6. Format Bazlı Erişim Tabloları

### 6.1 XLSX — Ana Veri Tabloları (13,805 dosya)

**Tez için kritik 15 XLSX:**

| # | Yol | İçerik | Tezdeki Yer |
|---|---|---|---|
| 1 | `reports/THESIS_COMPLETE_RESULTS.xlsx` | **25 sheet — ANA TABLO** | Bölüm 5 (heryerde) |
| 2 | `reports/sensitivity_analysis/sensitivity_analysis.xlsx` | Hyperparameter sensitivity | Bölüm 5.3, 5.13 |
| 3 | `unknown_predictions/Unknown_Nuclei_Results.xlsx` | Bilinmeyen çekirdek MM/QM tahmini | Bölüm 5.8 |
| 4 | `unknown_predictions/AAA2_Original_vs_Predictions.xlsx` | AAA2 reuse karşılaştırma | Bölüm 5.8 |
| 5 | `unknown_predictions/generalization_analysis/Generalization_Analysis.xlsx` | Generalization metrikleri | Bölüm 5.8 |
| 6 | `ensemble_results/ensemble_report_20260521_043151.xlsx` | Son ensemble run | Bölüm 5.9 |
| 7 | `aaa2_results/AAA2_Complete_MM.xlsx` | Tüm 267 çekirdek için MM tahmin + CI | Bölüm 5.10 |
| 8 | `aaa2_results/AAA2_Complete_QM.xlsx` | Tüm 267 çekirdek için QM tahmin + CI | Bölüm 5.10 |
| 9 | `advanced_analytics/statistical_tests/pfaz12_statistical_tests.xlsx` | ANOVA, paired t, Friedman | Bölüm 5.11 |
| 10 | `advanced_analytics/bootstrap_ci/bootstrap_ci_results.xlsx` | Bootstrap CI (n=5000) | Bölüm 5.11 |
| 11 | `advanced_analytics/ai_vs_anfis/paired_test_results.xlsx` | AI vs ANFIS paired test | Bölüm 5.2, 5.11 |
| 12 | `advanced_analytics/nuclear_patterns/nuclear_pattern_analysis_20260521_044544.xlsx` | (en son) Sihirli sayı patterns | Bölüm 5.12 |
| 13 | `automl_results/automl_improvement_report.xlsx` | AutoML öncesi/sonrası | Bölüm 5.13 |
| 14 | `cross_model_analysis/MASTER_CROSS_MODEL_REPORT.xlsx` | Çapraz model | Bölüm 5.7 |
| 15 | `trained_models/robustness_summary.xlsx` | Robustness (20 model) | Bölüm 5.6 |

### 6.2 THESIS_COMPLETE_RESULTS.xlsx — 25 Sheet Detayı

| # | Sheet Adı | İçerik | Tez Bölümü |
|---|---|---|---|
| 1 | Overview | Pipeline genel özet | Bölüm 4, 5 başlangıç |
| 2 | All_AI_Models | Tüm AI (RF + XGB) sonuçları | Bölüm 5.1 |
| 3 | RF_Models | Random Forest detay | Bölüm 5.1 |
| 4 | XGBoost_Models | XGBoost detay | Bölüm 5.1 |
| 5 | AI_Dataset_Summary | Dataset bazlı AI özet | Bölüm 5.4 |
| 6 | All_ANFIS_Models | Tüm ANFIS sonuçları | Bölüm 5.2 |
| 7 | ANFIS_Dataset_Summary | Dataset bazlı ANFIS özet | Bölüm 5.2 |
| 8 | ANFIS_Config_Comparison | 8 ANFIS config karşılaştırma | Bölüm 5.2 |
| 9 | AI_vs_ANFIS_Comparison | AI vs ANFIS yan yana | Bölüm 5.2 |
| 10 | Best_Models_Per_Target | MM/QM için en iyi model | Bölüm 5.1 |
| 11 | Best_FeatureSet_Per_Target | Hedef başına en iyi feature seti | Bölüm 5.3 |
| 12 | Anomaly_vs_NoAnomaly | Anomali çıkartma karşılaştırma | Bölüm 5.5 |
| 13 | Anomaly_Explained | Anomali açıklama | Bölüm 5.5 |
| 14 | Target_Statistics | MM/QM hedef istatistikleri | Bölüm 3.1 |
| 15 | Robustness_CV | Robustness CV sonuçları | Bölüm 5.6 |
| 16 | CrossModel_Summary | Çapraz model özet | Bölüm 5.7 |
| 17 | Unknown_Predictions | Bilinmeyen tahmin özet | Bölüm 5.8 |
| 18 | Overall_Statistics | Tüm modellerin istatistiği | Bölüm 5 özet |
| 19 | IsoChain_SuddenChanges | İzotop zinciri ani değişimler | Bölüm 5.12, 6.2 |
| 20 | IsoChain_Detail | İzotop zinciri detayı | Bölüm 5.12 |
| 21 | MC_Robustness_Summary | Monte Carlo robustness | Bölüm 5.10 |
| 22 | Robustness_CV_Summary | Robustness CV özet | Bölüm 5.6 |
| 23 | AutoML_Trial_Details | Optuna trial detayları | Bölüm 5.13 |
| 24 | Band_Analizi | Proton/neutron band | Bölüm 5.12, 6.2 |
| 25 | Feature_Abbreviations | Feature kısaltmaları | Bölüm 3.2, Ek B |

### 6.3 JSON — Özet ve Konfigürasyon

**Tez için kritik JSON'lar:**

| Yol | İçerik | Kullanım |
|---|---|---|
| `reports/final_summary.json` | Pipeline geneli özet | Bölüm 5 giriş paragrafı |
| `ensemble_results/ensemble_summary.json` | Ensemble özet | Bölüm 5.9 |
| `ensemble_results/evaluation/comprehensive_report.json` | PFAZ10'a beslenen ensemble raporu | Bölüm 5.9 |
| `automl_results/automl_summary.json` | AutoML özet | Bölüm 5.13 |
| `automl_results/automl_retraining_log.json` | AutoML training log | Bölüm 5.13, 6.7 |
| `reports/bootstrap_ci/ai_val_r2_bootstrap_ci.json` | AI bootstrap CI | Bölüm 5.11 |
| `reports/bootstrap_ci/anfis_val_r2_bootstrap_ci.json` | ANFIS bootstrap CI | Bölüm 5.11 |
| `anfis_models/anfis_training_summary.json` | ANFIS training özet | Bölüm 5.2 |
| `anfis_models/kernel_usage_report.json` | ANFIS kernel kullanımı | Bölüm 5.2 |
| `thesis/execution_report.json` | PFAZ10 derleme raporu (read=11/fallback=0) | Bölüm 4.5 |

**Notlar:**
- 98,081 JSON'un büyük çoğunluğu `trained_models/<dataset>/<model>/<config>/metrics_*.json` ve `anfis_models/.../completed.json` — bireysel config metadata
- Tez bunlardan doğrudan alıntılamaz, ana xlsx'lere aktarılmış halini kullanır

### 6.4 CSV — Veri Bölünmeleri ve Robustness Detayı

| Yol | İçerik | Kullanım |
|---|---|---|
| `aaa2_results/aaa2_enriched_with_theory.csv` | 267 çekirdek + teorik moment | Ek A veya doğrulama |
| `anfis_models/training_datasets/<ds>/{train,val,test}.csv` | Dataset bölünmeleri | Bölüm 3.3 örnek |
| `trained_models/robustness/<model>/noise_sensitivity.csv` | Per-model robustness | Bölüm 5.6 ham veri |
| `anfis_models/anfis_visualizations/target_comparison_summary.csv` | ANFIS hedef karşılaştırma | Bölüm 5.2 |

### 6.5 TEX — LaTeX Taslakları (9 dosya)

| Yol | İçerik | Kullanım |
|---|---|---|
| `hpcv1_outputs/thesis/main.tex` | LaTeX kök dosyası | LaTeX yolu kullanılırsa |
| `hpcv1_outputs/thesis/chapters/00_abstract.tex` | TR/EN özet | Bölüm 0 referansı |
| `hpcv1_outputs/thesis/chapters/chapter1_giris.tex` | Giriş taslağı | Bölüm 1 başlangıç |
| `hpcv1_outputs/thesis/chapters/chapter2_literatur.tex` | Literatür taslağı | Bölüm 2 başlangıç |
| `hpcv1_outputs/thesis/chapters/chapter3_metodoloji.tex` | Metodoloji | Bölüm 3 |
| `hpcv1_outputs/thesis/chapters/chapter4_sonuclar.tex` | Sonuçlar (LaTeX) | Bölüm 5 |
| `hpcv1_outputs/thesis/chapters/chapter5_tartisma.tex` | Tartışma | Bölüm 6 |
| `hpcv1_outputs/thesis/chapters/chapter6_sonuc.tex` | Sonuç | Bölüm 7 |
| `hpcv1_outputs/reports/thesis_report.tex` | Rapor LaTeX | Ek (PFAZ6 üretti) |

**Kullanım stratejisi:** LaTeX dosyalarındaki **tablo + sayısal alıntıları** Markdown'a aktarken referans olarak kullan. Anlatı ve yorum kısımlarını Markdown'da sıfırdan yaz (LaTeX şablonu otomatik üretilmiş, akıcılığı düşük olabilir).

### 6.6 PKL — Model Dosyaları (7,557)

**Doğrudan tezde kullanılmaz** — model traceability için referans:
- Model performansını yeniden üretmek için: `trained_models/<dataset>/<model>/<config>/model_*.pkl`
- Tez sadece `metrics_*.json`'lardan üretilmiş özet xlsx'leri kullanır

### 6.7 MAT — ANFIS MATLAB Workspace (1,156)

`anfis_models/<dataset>/CFG_SubClust_*/*_fis.mat` — MATLAB Fuzzy Inference System exports.
- Tez metinde **MATLAB karşılığının olduğu** referans verilir
- Sayısal sonuçlar zaten ana xlsx'lere yansımış

### 6.8 NPZ — NumPy Array Kayıtları (578)

`*/predictions/*.npz` — model tahminlerinin ham array hali.
- Tez metinde gösterilmez
- Visualizations'ı oluşturmak için kullanıldı

### 6.9 LOG / OUT / ERR — Çalıştırma Logları

| Yol | İçerik | Kullanım |
|---|---|---|
| `logs/main_20260521_*.log` | Sprint 17 ana log | Bölüm 4.5, 6.7 (BUG referansları) |
| `hpcv1_outputs/submit_scripts/*.out` | TRUBA SLURM stdout | Ek E |
| `hpcv1_outputs/submit_scripts/*.err` | TRUBA SLURM stderr | Ek E |

### 6.10 BIB / BAT

| Yol | İçerik |
|---|---|
| `hpcv1_outputs/thesis/main.bib` | LaTeX bibliography (manuel doldurulacak) |
| `hpcv1_outputs/thesis/compile.bat` | LaTeX pdflatex+bibtex çağrısı |

---

## 7. Visualizations Kataloğu

`hpcv1_outputs/visualizations/` — 22 alt dizin, 125 PNG + 68 HTML

### 7.1 Alt Dizin Bazlı Envanter

| Dizin | PNG | HTML | İçerik | Tez Bölümü |
|---|---:|---:|---|---|
| `scatter/` | 9 | 2 | Predicted vs Actual scatter plots | **Bölüm 5.1** |
| `predictions/` | 6 | 6 | MM/QM prediction grafikleri | **Bölüm 5.8, 5.10** |
| `heatmaps/` | 9 | 3 | Korelasyon ve performans heatmap | **Bölüm 5.3** |
| `mm_qm/` | 1 | 1 | MM-QM çift hedef ilişkisi | Bölüm 5.9 |
| `master_report/` | 6 | 0 | Pipeline özet figürleri | Bölüm 5 giriş |
| `master_report_complete/` | (var) | (var) | Genişletilmiş master report | Bölüm 5 giriş |
| `comparisons/` | 16 | 9 | Model karşılaştırma figürleri | **Bölüm 5.1, 5.2** |
| `distributions/` | 10 | 0 | Hedef ve residual dağılımları | **Bölüm 5.10** |
| `training_metrics/` | 6 | 2 | Training curves | **Bölüm 5.4** |
| `model_comparison/` | 1 | 0 | Üst düzey model karşılaştırma | Bölüm 5.1 |
| `model_comparison_dashboard/` | (var) | (var) | Dashboard tarzı | Bölüm 5 |
| `shap/` | 4 | 4 | SHAP feature importance | **Bölüm 5.14** |
| `shap_analysis/MM_XGB_030/` | 6 | 1 | MM için en iyi XGB modelin SHAP'i | **Bölüm 5.14** |
| `shap_analysis/QM_RF_012/` | 6 | 1 | QM için en iyi RF modelin SHAP'i | **Bölüm 5.14** |
| `features/` | 8 | 8 | Feature istatistikleri ve ilişkileri | Bölüm 3.2 |
| `anomaly/` | 12 | 12 | Anomali tespit görselleri | **Bölüm 5.5** |
| `anomaly_visualizations/` | 2 | 0 | Ek anomali figürleri | Bölüm 5.5 |
| `anfis/` | 6 | 6 | ANFIS özel figürleri (membership func.) | **Bölüm 5.2** |
| `optimization/` | 4 | 0 | Optuna trial trajectories | **Bölüm 5.13** |
| `performance/` | 4 | 0 | Performance metric'leri | Bölüm 5 özet |
| `robustness/` | (var) | 0 | Noise sensitivity | **Bölüm 5.6** |
| `3d_plots/` | 12 | 6 | 3D yüzey / scatter | Bölüm 5 estetik |
| `isotope_chains/` | (var) | 0 | İzotop zincirleri | **Bölüm 5.12, 6.2** |
| `interactive/` | 0 | 7 | Sırf HTML interaktif | Ek D / dijital ek |
| `interactive_html/` | (var) | (var) | Ek interaktif | Ek D |
| `summary/` | 1 | 0 | Tek özet figür | Bölüm 5 giriş |
| `log_analytics/` | 2 | 0 | Log analiz figürleri | Bölüm 4 |
| `reports/sensitivity_analysis/tornado_diagram.png` | — | — | Tornado diagram (sensitivity) | **Bölüm 5.3** |

### 7.2 Önerilen Tez Figürleri (Top 25)

Tez genelinde yaklaşık 20-30 figür yeterli. Önerilen seçim:

| # | Figür | Kaynak |
|---|---|---|
| 1 | Pipeline akış diyagramı | `phases/README.md` Mermaid (yeniden çiz) |
| 2 | Dataset üretim stratejisi | Manuel diyagram |
| 3 | Feature engineering kategorileri | Manuel veya `features/` |
| 4 | MM hedefi dağılım | `distributions/MM_*.png` |
| 5 | QM hedefi dağılım | `distributions/QM_*.png` |
| 6 | Anomali tespiti örneği | `anomaly/*.png` (en açıklayıcı 1 tane) |
| 7 | RF vs XGBoost scatter (MM) | `scatter/MM_*.png` |
| 8 | RF vs XGBoost scatter (QM) | `scatter/QM_*.png` |
| 9 | ANFIS vs AI karşılaştırma | `comparisons/anfis_vs_ai_*.png` |
| 10 | Feature set heatmap | `heatmaps/feature_set_*.png` |
| 11 | Veri boyutu vs performans | `training_metrics/*.png` |
| 12 | Anomali çıkartma etkisi | `anomaly/anomaly_vs_noanomaly_*.png` |
| 13 | Robustness — noise sensitivity | `robustness/*.png` |
| 14 | Bilinmeyen çekirdek tahmini (örnek) | `predictions/unknown_*.png` |
| 15 | Ensemble vs bireysel | `mm_qm/ensemble_*.png` |
| 16 | Monte Carlo CI bandı (MM) | `distributions/aaa2_mm_ci.png` veya manuel |
| 17 | Monte Carlo CI bandı (QM) | (aynı, QM) |
| 18 | Tornado diagram (sensitivity) | `reports/sensitivity_analysis/tornado_diagram.png` |
| 19 | Sihirli sayı pattern | `isotope_chains/*.png` |
| 20 | İzotop zinciri ani değişim | `isotope_chains/sudden_*.png` |
| 21 | AutoML iyileşme | `optimization/*.png` |
| 22 | SHAP top-10 (MM) | `shap_analysis/MM_XGB_030/shap_summary_*.png` |
| 23 | SHAP top-10 (QM) | `shap_analysis/QM_RF_012/shap_summary_*.png` |
| 24 | 3D yüzey (örnek görsel) | `3d_plots/*.png` |
| 25 | Master report özeti | `master_report/master_summary.png` |

**HTML kullanımı:** Dijital ek (CD/web) için 5-10 interaktif HTML seçilebilir — özellikle `interactive/`, `mm_qm/`, `shap_analysis/`.

---

## 8. Önemli Sayılar ve İddialar Referansı

Her büyük sayının kaynağı — tez yazılırken bu tablo doğrulama için kullanılır.

### 8.1 Pipeline Ölçeği

| Sayı | İddia | Kaynak |
|---|---|---|
| 267 | Çekirdek sayısı (aaa2.txt) | [aaa2.txt](../aaa2.txt) |
| 44 | Feature sayısı | `THESIS_COMPLETE_RESULTS.xlsx` → "Feature_Abbreviations" |
| 9 | Feature seti sayısı (Sprint 15+) | `phases/faz-01-veri-kumesi-uretimi.md`, [config.json](../config.json) |
| 1472 | Üretilen dataset alt-dizin sayısı | `generated_datasets/` ls |
| 36 | Aktif dataset (Sprint 15 kapsam) | Sprint 15 doc, [CLAUDE.md](../CLAUDE.md) |
| 20 | Config sayısı (Sprint 15+) | [training_configs_20.json](../training_configs_20.json) |
| 2 | Aktif model türü (RF + XGBoost) | [config.json](../config.json) → pfaz02.model_types |
| 8 | ANFIS config sayısı | `THESIS_COMPLETE_RESULTS.xlsx` → "ANFIS_Config_Comparison" |
| 13 | PFAZ sayısı (11 atlandı, fiili 12) | [main.py](../main.py) PIPELINE_EXECUTION_ORDER |

### 8.2 Performans Sayıları

| Sayı | İddia | Kaynak |
|---|---|---|
| R²=0.8886 | QM ensemble en iyi (stacking_gbm_meta) | `ensemble_results/evaluation/comprehensive_report.json` |
| ~0.92 | Gözlemlenen R² max (Sprint 15 paradigma) | `THESIS_COMPLETE_RESULTS.xlsx` → "Best_Models_Per_Target" |
| 728 / 55 | Vanilla vs NoAnomaly R²>0.8 model sayısı | Sprint 15 audit, [SPRINT15_AUDIT_REPORT.md](../docs/thesis-toolkit/SPRINT15_AUDIT_REPORT.md) |
| 13× | Anomali çıkartmanın model sayısına etkisi (728/55) | Sprint 15 audit |
| 942 | PFAZ4 model-dataset kombinasyonu | Sprint 17 rapor, [CLAUDE.md](../CLAUDE.md) §Sprint17 |
| p=0.0015 | PFAZ12 ANOVA anlamlılık | `advanced_analytics/statistical_tests/pfaz12_statistical_tests.xlsx` |
| 62/49 | AutoML AI: optimize edilen / iyileşen | `automl_results/automl_improvement_report.xlsx` |
| 16/8 | AutoML ANFIS: optimize edilen / iyileşen | `automl_results/automl_improvement_report.xlsx` |
| 11/0 | PFAZ10 chapter read/fallback (Sprint 17 sonu) | `hpcv1_outputs/thesis/execution_report.json` |
| 7/4 | PFAZ10 chapter read/fallback (Sprint 16 sonu — eski) | tez-yazim-not-defteri.md |
| n=5000 | Bootstrap iterasyon sayısı | [config.json](../config.json) § pfaz12 |
| 5-fold | Cross-validation | [config.json](../config.json) § pfaz02 |
| 70/15/15 | S70 split oranı | [config.json](../config.json) |
| 80/10/10 | S80 split oranı | [config.json](../config.json) |
| 95% | Confidence interval | PFAZ4, PFAZ9 standartları |

### 8.3 Sprint 15 Kritik Bulgular (Niceliksel)

10 ana bulgu — tüm detay: [docs/thesis-toolkit/tez-yazim-not-defteri.md](../docs/thesis-toolkit/tez-yazim-not-defteri.md) Sprint 15 eki.

| # | Bulgu | Sayı |
|---|---|---|
| 1 | B2E içeren feature setleri test_R²>0.3 | (xlsx) |
| 2 | Spin (S) içeren feature setleri test_R²>0.3 | (xlsx) |
| 3 | B2E + Spin yokken test_R²<0 (negatif) | (xlsx) |
| 4 | Vanilla anomaly-not-removed: 728 model R²>0.8 | (xlsx) |
| 5 | NoAnomaly: sadece 55 model R²>0.8 | (xlsx) |
| 6 | XGBoost > RF (genel olarak QM'de) | (xlsx) |
| 7 | RF > XGBoost (genel olarak MM'de) | (xlsx) |
| 8 | S70 vs S80 anlamlı fark yok (ANOVA) | `statistical_tests/` |
| 9 | NoScaling baseline'i tutuyor (MM/QM için scaling şart değil) | (xlsx) |
| 10 | ANFIS XGB'den düşük ama yorumlanabilir | "AI_vs_ANFIS_Comparison" sheet |

---

## 9. Sprint 17 Sonrası Pipeline Durumu

### 9.1 Sprint Geçmişi Özeti

| Sprint | Tarih | Konu | Sonuç |
|---|---|---|---|
| 1-14 | 2026-05-08'e kadar | Pipeline geliştirme (41 BUG, çoğu kapatıldı) | — |
| 15 | 2026-05-20 | TRUBA kriz, kapsam küçültme (36 dataset / 20 config / RF+XGB) | Tez paradigma değişimi |
| 16 | 2026-05-20 | BUG-109/110, son temizlik, TRUBA submit hazırlığı | Kapatıldı |
| 17 | 2026-05-21 | Lokal entegrasyon — PFAZ4/7/12/13 + headerless CSV | **Kapatıldı (mevcut nokta)** |

### 9.2 Sprint 17 Yapılan İşler

- PFAZ4: 942 model-dataset kombinasyonu (önceki: 0)
- PFAZ7: QM ensemble stacking_gbm_meta R²=0.8886 (önceki: hesaplayamıyordu)
- PFAZ12: ANOVA p=0.0015, bootstrap CI + paired test + robustness aggregate
- PFAZ13: AI=62 model, ANFIS=16 model optimize
- PFAZ10: read=11/fallback=0 (önceki: 7/4)

**BUG-118..131** kapatıldı (detay: [docs/thesis-toolkit/pipeline-hatalari.md](../docs/thesis-toolkit/pipeline-hatalari.md)).

### 9.3 Yeniden Çalıştırma Gerekmez

Sprint 17 fixleri **lokalde TRUBA çıktıları üzerinde** uygulandı.
- PFAZ1/2/3 → orijinal TRUBA çıktıları (değişmedi)
- PFAZ4/7/8/10/12/13 → Sprint 17'de yeniden üretildi
- Tez için tüm veri mevcut ve gerçek

TRUBA'da yeniden çalıştırma sadece şu durumda:
- PFAZ1 feature set/scaling değişirse
- PFAZ2/3 hyperparameter aralığı değişirse

### 9.4 Mevcut Uncommitted Değişiklikler (Sprint 17 son hâli)

```
M CLAUDE.md
M PIPELINE_STATUS_REPORT.md
M config.json
M docs/thesis-toolkit/TRUBA_SUBMIT_CHECKLIST.md
M docs/thesis-toolkit/claude-hatalarim-ve-dersler.md
M docs/thesis-toolkit/pipeline-hatalari.md
M docs/thesis-toolkit/tez-yazim-not-defteri.md
M main.py
M pfaz_modules/pfaz04_unknown_predictions/generalization_analyzer.py
M pfaz_modules/pfaz04_unknown_predictions/unknown_nuclei_predictor.py
M pfaz_modules/pfaz07_ensemble/pfaz7_complete_ensemble_pipeline.py
M pfaz_modules/pfaz08_visualization/visualization_master_system.py
M pfaz_modules/pfaz10_thesis_compilation/pfaz10_data_reader.py
M pfaz_modules/pfaz12_advanced_analytics/bootstrap_confidence_intervals.py
M pfaz_modules/pfaz13_automl/automl_retraining_loop.py
M pfaz_modules/pfaz13_automl/automl_visualizer.py
M pfaz_status.json
?? phases/                            # 13 PFAZ analiz dokümanı (288 KB)
?? thesis/                            # Tez yazım altyapısı (superpowers + bölüm 02 + notebook)
```

Branch `thesis-writing` üzerinde — push henüz yapılmadı.

---

## 10. Önerilen Tez Yazım Sırası

### 10.1 Adım Adım Akış

| # | Adım | Konum | Tahmini Süre |
|---|---|---|---|
| 1 | **Bu rehberi onayla** | Lokal — kullanıcı incelemesi | 30 dk |
| 2 | Sprint17 + yeni dosyalar commit | Lokal Claude Code | 10 dk |
| 3 | Push to remote | Lokal manuel | 5 dk |
| 4 | **Claude Desktop ile yüksek seviye plan** | Claude Desktop | 1-2 saat |
| 5 | Plan repoya getirilir, lokalde implementasyon başlar | Claude Code | — |
| 6 | Bölüm 2 (Kuramsal Çerçeve) tamamla | Claude Code | 1-2 gün |
| 7 | Bölüm 3 (Yöntem) yaz | Claude Code | 1-2 gün |
| 8 | Bölüm 4 (Uygulama) yaz | Claude Code | 1 gün |
| 9 | **Bölüm 5 (Bulgular) yaz — ana iş** | Claude Code | 3-5 gün |
| 10 | Bölüm 6 (Tartışma) yaz | Claude Code | 2-3 gün |
| 11 | Bölüm 1 (Giriş) yaz (en son) | Claude Code | 1 gün |
| 12 | Bölüm 7 (Sonuç) yaz | Claude Code | 1 gün |
| 13 | Bölüm 8 (Kaynakça) topla — BibTeX | Claude Code + manuel | 2-3 gün |
| 14 | Ek bölümler (9) | Claude Code | 1 gün |
| 15 | Figür seçimi ve çağırma | Claude Code | 1 gün |
| 16 | Pandoc → PDF | Lokal | 0.5 gün |
| 17 | Danışman revizyonu | — | (danışman süresine bağlı) |
| 18 | Final revizyon | Claude Code | 2-3 gün |
| 19 | PDF teslim | — | — |

**Toplam aktif iş tahmin:** ~3 hafta (danışman revizyonu hariç).

### 10.2 Önerilen Bölüm Yazma Sırası

**Tipik tez yazım sırası "anti-sequential":**

1. Bölüm 5 (Bulgular) — çünkü en somut veri var
2. Bölüm 3 (Yöntem) — Bulgulardan ne yapıldığı netleşir
3. Bölüm 4 (Uygulama) — Yöntemi uyguladık kısmı
4. Bölüm 6 (Tartışma) — Bulguların yorumu
5. Bölüm 2 (Kuramsal Çerçeve) — Tartışmayı destekleyen teori
6. Bölüm 7 (Sonuç) — Tüm bölümlerin sentezi
7. Bölüm 1 (Giriş) — En son yazılır (her şey net olunca)
8. Bölüm 8 (Kaynakça) — Yazma süresince paralel
9. Bölüm 9 (Ekler) — En sonda toplanır

### 10.3 Her Bölüm İçin Standart Süreç

```
1. Rehbere bak ([Section 5.X])
2. PFAZ eşleşmesini incele ([Section 4])
3. Veri kaynaklarını aç ([Section 6.X])
4. Bulguları doğrula ([Section 8])
5. Markdown taslağı yaz (thesis/0X-*.md)
6. Figürleri seç ([Section 7])
7. Sayısal iddiaları çift kontrol et
8. Danışman'a göndermeden önce gözden geçir
```

---

## 11. Açık Sorular ve Riskler

### 11.1 Bilinen Riskler

| Risk | Etki | Hafifletme |
|---|---|---|
| 13 GB output dizinine bağımlılık (taşınması zor) | Veri kaybında felaket | Önce kritik xlsx/png arşivlemesi (~30 MB) ayrı yedek |
| Sprint 15 paradigma değişimi (~0.96 → ~0.92) literatür kıyaslamasını zorlaştırıyor | Tartışma bölümünde dikkatli ifade gerekir | "Rekabetçi" / "literatür kıyasında alt-üst-orta-üst" gibi göreceli ifadeler |
| BNN/PINN/DNN çıkartıldı — neden? gerekçe gerekir | Hakem itirazı | Bölüm 7 § Gelecek Çalışma'da net açıklama (TRUBA timeout krizi) |
| `THESIS_COMPLETE_RESULTS.xlsx`'in 25 sheet'i — bazı eski dokümanlarda 18 yazıyor | Hatalı sayı kullanımı | **Bu rehber 25 yazıyor — doğru sayı bu** |
| LaTeX taslakları (`chapter*.tex`) PFAZ10 üretti — kalitesi sınırlı | Doğrudan kullanırsan akıcılık zayıf | Sadece **tablo + sayı** alıntıla, anlatıyı sıfırdan yaz |
| 718 PNG var ama tezde ~25 yeter — fazla figür danışman kafasını karıştırır | Bölüm 5 dağılır | Top 25 önerisini takip et ([Section 7.2]) |

### 11.2 Açık Sorular (Kullanıcıya Sorulacak)

- [ ] Tez teslim hedef tarihi nedir? (Süre planlamada belirleyici)
- [ ] Danışman tercih ettiği şablon var mı? (TÜBİTAK, üniversite, free)
- [ ] Türkçe + İngilizce özet mi sadece Türkçe mi?
- [ ] PDF çıktısı: Pandoc-from-Markdown mı, LaTeX yolu mu?
- [ ] Tezde MATLAB ANFIS sonuçlarını ne kadar ön plana çıkarmak istiyorsun (ANFIS klasik ML'e kıyasla geri kalıyor)?
- [ ] Sprint 15 öncesi BNN/PINN/DNN denemelerini Ek olarak göstermek ister misin?

### 11.3 Olası Genişlemeler (Tez Sonrası)

- BNN/PINN/DNN'yi gelecekte deney (Sprint 15'te zaman/kaynak yüzünden iptal)
- Daha yeni izotop veritabanı (AAA2 → AAA3 veya ENSDF)
- Daha geniş feature seti (mevcut 44 → 80+)
- Web demo (PFAZ11 — şu an disabled)

---

## 12. Referans Belge İndeksi

### 12.1 Repo İçi Mevcut Dokümanlar

**Tez yazım altyapısı (thesis/):**
- [thesis/README.md](../thesis/README.md) — 10 bölümlü Markdown tez taslağı yapısı
- [thesis/tez-yazim-not-defteri.md](../thesis/tez-yazim-not-defteri.md) — Detaylı bölüm planı ve katkı listesi
- [thesis/bolum-02-literatur-incelemesi.md](../thesis/bolum-02-literatur-incelemesi.md) — Bölüm 2 başlangıç draft
- [thesis/superpowers/plans/2026-05-07-academic-writing-pro.md](../thesis/superpowers/plans/2026-05-07-academic-writing-pro.md) — Academic writing plan
- [thesis/superpowers/specs/2026-05-05-academic-shield-design.md](../thesis/superpowers/specs/2026-05-05-academic-shield-design.md) — Academic shield spec
- [thesis/superpowers/specs/2026-05-07-academic-writing-pro-design.md](../thesis/superpowers/specs/2026-05-07-academic-writing-pro-design.md) — Academic writing spec

**Faz analiz dokümanları (phases/):**
- [phases/README.md](../phases/README.md) — 13 faz envanteri + dependency graph
- [phases/faz-01-veri-kumesi-uretimi.md](../phases/faz-01-veri-kumesi-uretimi.md) — PFAZ1 analiz
- [phases/faz-02-yapay-zeka-egitimi.md](../phases/faz-02-yapay-zeka-egitimi.md) — PFAZ2 analiz
- [phases/faz-03-anfis-egitimi.md](../phases/faz-03-anfis-egitimi.md) — PFAZ3 analiz
- [phases/faz-04-bilinmeyen-cekirdek.md](../phases/faz-04-bilinmeyen-cekirdek.md) — PFAZ4 analiz
- [phases/faz-05-capraz-model.md](../phases/faz-05-capraz-model.md) — PFAZ5 analiz
- [phases/faz-06-final-raporlama.md](../phases/faz-06-final-raporlama.md) — PFAZ6 analiz
- [phases/faz-07-topluluk-modeller.md](../phases/faz-07-topluluk-modeller.md) — PFAZ7 analiz
- [phases/faz-08-gorsellestirme.md](../phases/faz-08-gorsellestirme.md) — PFAZ8 analiz
- [phases/faz-09-monte-carlo.md](../phases/faz-09-monte-carlo.md) — PFAZ9 analiz
- [phases/faz-10-tez-derleme.md](../phases/faz-10-tez-derleme.md) — PFAZ10 analiz
- [phases/faz-12-ileri-analitik.md](../phases/faz-12-ileri-analitik.md) — PFAZ12 analiz
- [phases/faz-13-automl.md](../phases/faz-13-automl.md) — PFAZ13 analiz

**Sprint dokümantasyonu (docs/thesis-toolkit/):**
- [docs/thesis-toolkit/tez-yazim-not-defteri.md](../docs/thesis-toolkit/tez-yazim-not-defteri.md) — Sprint 15 bulguları, paradigma değişimi
- [docs/thesis-toolkit/pipeline-hatalari.md](../docs/thesis-toolkit/pipeline-hatalari.md) — BUG-1..131 kapsamlı liste
- [docs/thesis-toolkit/claude-hatalarim-ve-dersler.md](../docs/thesis-toolkit/claude-hatalarim-ve-dersler.md) — KURAL 1..48
- [docs/thesis-toolkit/TRUBA_SUBMIT_CHECKLIST.md](../docs/thesis-toolkit/TRUBA_SUBMIT_CHECKLIST.md) — TRUBA hazırlık (Sprint 17 sonu artık geçersiz; lokal işlem)
- [docs/thesis-toolkit/SPRINT15_AUDIT_REPORT.md](../docs/thesis-toolkit/SPRINT15_AUDIT_REPORT.md) — Sprint 15 audit

**Repo geneli:**
- [CLAUDE.md](../CLAUDE.md) — Claude için ana proje rehberi (Sprint 15-17 özetli)
- [README.md](../README.md) — Genel proje README
- [PFAZ_DEVELOPMENT_NOTES.md](../PFAZ_DEVELOPMENT_NOTES.md) — Per-phase development log
- [PIPELINE_STATUS_REPORT.md](../PIPELINE_STATUS_REPORT.md) — Pipeline runtime status (last: 2026-05-21)
- [VISUALIZATIONS_INDEX.md](../VISUALIZATIONS_INDEX.md) — Visualization katalog (eski, bu rehber daha günceldir)
- [QA_WIRING_REPORT.md](../QA_WIRING_REPORT.md) — Modül wiring durumu
- [QA_PROJECT_STATUS_REPORT.md](../QA_PROJECT_STATUS_REPORT.md) — QA özet
- [HPC_DEPLOYMENT_CHECKLIST.md](../HPC_DEPLOYMENT_CHECKLIST.md) — TRUBA deploy
- [CODING_RULES.md](../CODING_RULES.md) — Kod kuralları
- [V10_QA_BUG_REPORT.md](../V10_QA_BUG_REPORT.md) — Eski QA raporu

**Pipeline çıktısı içinden (hpcv1_outputs):**
- `hpcv1_outputs/thesis/main.tex` — PFAZ10 LaTeX kök
- `hpcv1_outputs/thesis/chapters/chapter1-6_*.tex` — LaTeX bölümler
- `hpcv1_outputs/thesis/execution_report.json` — PFAZ10 derleme raporu

### 12.2 Dış Kaynak Önerileri (Bölüm 8 — Kaynakça için başlangıç)

Bölüm 2 (Kuramsal Çerçeve) ve Bölüm 6 (Tartışma) için **minimum 50-80 referans** hedeflenmeli:

- Nuclear shell model: Mayer (1948-1950), Jensen (1949), Bohr & Mottelson
- SEMF: von Weizsäcker (1935), Bethe-Bacher
- Schmidt: Schmidt (1937)
- Nilsson: Nilsson (1955)
- Woods-Saxon: Woods & Saxon (1954)
- ENSDF / NNDC veritabanları
- RF: Breiman (2001)
- XGBoost: Chen & Guestrin (2016)
- ANFIS: Jang (1993)
- SHAP: Lundberg & Lee (2017)
- Optuna: Akiba et al. (2019)
- ML for nuclear: Utama et al. (2016), Niu et al. (2018, 2019), Neufcourt et al. (2020), Yüksel et al.
- ML interpretability genel: Molnar (Interpretable ML book), Doshi-Velez & Kim
- Bootstrap: Efron (1979)

---

## 13. Fiziksel Yorumlama ve Metodoloji Vurgusu

> Bu bölüm, tezin **mühendislik raporu** olmaktan çıkıp **fizik tezi** olarak okunmasını sağlayan vurguları toplar.
> Hedef: Her ML/istatistik bulgusunun arkasındaki fiziksel anlamı görünür kılmak, metodolojinin akademik standardını yükseltmek.

### 13.1 Bir Nükleer Fizikçi Gözünden Sonuçlar — Yorumlama Çerçevesi

ML sonuçları (R², MAE, scatter) **fiziksel anlama dönüştürülmeden** sadece sayı olarak kalır. Her bulgu için sorulması gereken sorular:

| ML Bulgusu | Fiziksel Yorumlama Sorusu |
|---|---|
| Model R²=0.89 (MM) | Hangi nükleon konfigürasyonları için ne kadar belirsizlik kalıyor? Hangi izotop zincirinde model en başarısız? |
| Feature importance: B2E ≫ diğerleri | β² deformasyonu MM/QM'i nasıl belirler? Kollektif model perspektifinden açıklanabilir mi? |
| Feature importance: Spin (S) çok yüksek | Schmidt çizgilerine ne kadar yakın? Spin-only tahmin tek başına yeter mi? |
| Anomali çıkartınca R² düşüyor (13×) | "Anomali" olarak işaretlenenler aslında **fiziksel olarak özel** çekirdekler (sihirli sayı, kabuk kapanması)? |
| RF QM'de zayıf, XGBoost güçlü | RF'nin QM'in non-linearity'sini yakalamada limiti? QM deformasyon-bağımlı, XGBoost gradient boosting bunda avantajlı |
| ANFIS klasik ML'den geri | Bulanık üyelik fonksiyonları nükleer veri dağılımına yeterli mi? Membership function tipinin (Gauss/Bell/Tri/Trap) etkisi var mı? |
| MM tahmini QM'den daha kolay | Schmidt formülünün MM için zaten iyi bir taban olması? QM'in iç deformasyonla daha karmaşık eşleşmesi? |
| Ensemble bireysel modelden iyi | Hangi izotop bölgelerinde ensemble fark yaratır? Belirsiz bölgede (sihirli sayı yakını) belki? |
| Sihirli sayı (Z/N=2,8,20,28,50,82,126) yakınında ani değişim | Kabuk kapanma süreksizliği — model bunu yakalıyor mu, yoksa yumuşatıyor mu? |
| ANOVA p<0.05 (modeller arası anlamlı fark) | Fark yalnızca istatistiksel mi, **fiziksel olarak** anlamlı mı (örn. 0.05 R² fark fizikte göz ardı edilir)? |
| Monte Carlo CI bandı geniş | Tahmin belirsizliği fiziksel veri eksikliğinden mi, model kapasitesinden mi? |

### 13.2 Grafik Yorumlama Rehberi

Tez bölüm 5/6'da kullanılacak her grafik tipi için **"ne demek istiyor"** notu:

#### Scatter plots (`visualizations/scatter/`)
- **45° çizgisinden sapma**: bias var mı, hangi yönde sapma (üst/alt MM tahmininde)?
- **Çekirdek (yoğunluk) dağılımı**: çok çekirdek küçük R² bölgesinde mi (orta ağırlık nükleon), yoksa uçlarda mı?
- **Outlier'lar**: çekirdek isim verilebiliyorsa, hangi izotoplar? (Genelde sihirli sayı yakını veya egzotik çekirdek)

#### Heatmap (feature/correlation)
- **Renk skalası diyagonali güçlü** → feature'lar bağımsız
- **Off-diagonal ısı** → feature collinearity (model interpretability'ye zarar)
- **Feature gruplamaları** → fiziksel olarak ilişkili setler? (örn. B2E + B2N + B2P — deformasyon ailesi)

#### Distributions (target, residual)
- **Residual normal dağılır mı?** (KS testi yoksa görsel inspect) — varsayım kontrolü
- **Bimodalite** → iki farklı populasyon var (örn. küresel vs deforme çekirdek)
- **Heavy tail** → bazı çekirdekler model için sistemik zor

#### Isotope chains
- **Düzgün eğri** → kollektif model bekleneni veriyor
- **Sudden change** → kabuk kapanma noktası
- **Model fit eğrisi düzleşiyor** → model ani değişimi kaçırıyor (smoothing artifact)

#### SHAP plots
- **Top feature B2E** → β² deformasyonu MM/QM için en bilgilendirici
- **Pozitif/negatif SHAP simetrisi** → feature etkisi linear veya non-linear?
- **Interaction values** → A × Z, A × N gibi etkileşimler ne kadar önemli?

#### 3D plots
- Genelde estetik amaçlı, **dikkatli**: 3 boyut göz aldatır. Sadece A-Z-target üçlüsünde anlamlı.

### 13.3 Sihirli Sayı Bölgeleri — Beklenen Davranış

Nükleer fizikte kritik test: model sihirli sayı süreksizliklerini ne kadar yakalıyor?

| Sihirli Sayı | Z veya N | Beklenti |
|---|---|---|
| 2 | He bölgesi | Model genelde az veri (~5 çekirdek) — overfit/underfit kararı zor |
| 8 | O bölgesi | Schmidt limiti yakını — MM tahmini güçlü olmalı |
| 20 | Ca bölgesi | İlk büyük test alanı, MM ve QM ikisi de |
| 28 | Ni bölgesi | İkili sihirli sayı (N+Z) bölgeleri özel |
| 50 | Sn bölgesi | Çok izotop var → istatistiksel olarak güçlü test |
| 82 | Pb bölgesi | Ağır nüfus, deformasyon-küresel geçişi |
| 126 | (sadece N için) | Veri çok az ama önemli (Pb-208 yakını) |

**Tez yazımında:** Her sihirli sayı için bir alt-grafik, hangi modelin ne hata yaptığı tablo halinde. Veri kaynağı: `THESIS_COMPLETE_RESULTS.xlsx` → "IsoChain_SuddenChanges" + "IsoChain_Detail" sheets ve `visualizations/isotope_chains/`.

### 13.4 Metodoloji Yazımında Akademik Standart

Tez Bölüm 3 (Yöntem) — sıradan bir doktora savunmasında **en çok eleştirilen** bölüm. Vurgu noktaları:

#### 13.4.1 Veri Seçim Gerekçesi
- AAA2 neden? (Stone Atlas, ENSDF kıyası)
- Hangi çekirdekler dışarıda kaldı, neden? (Kararsız, çok kısa yarı-ömürlü, vb.)
- 267 sayısı nasıl indirgendi, hangi filtreler uygulandı?

#### 13.4.2 Feature Engineering Justifikasyonu
Her feature'ın **fiziksel motivasyonu** açıklanmalı, sadece "ML'e iyi geldi" değil:
- B2E (β² deformasyonu) → kollektif model'den
- Spin (S) → Schmidt çizgileri için kritik
- A, Z, N → temel kuantum sayıları
- Even-odd flags → eşleşme enerjisi
- Distance from magic numbers → kabuk modeli yakınlığı

#### 13.4.3 Model Seçimi Gerekçesi (Sprint 15 kararı önemli)
**Eski:** RF, GBM, XGBoost, DNN, BNN, PINN
**Yeni (Sprint 15+):** Sadece RF + XGBoost

Tezde bu kısaltma **savunulmalı**:
- BNN/PINN/DNN neden çıkarıldı? (TRUBA timeout krizi, 24+ saat → 2 saat hedefi)
- Bu karar bilimsel mi yoksa pragmatik mi? (Pragmatik — açıkça söyle)
- Düşürülen modellerin gelecek çalışma için potansiyeli (Bölüm 7'ye taşı)

#### 13.4.4 Yeniden Üretilebilirlik
Akademik tez için **olmazsa olmaz**:
- Seed yönetimi (her PFAZ için sabit seed → config.json'da görülmeli)
- Dataset hash (bir başkası aynı dataset'i mi kullanıyor?)
- Pipeline sürümlemesi (git commit hash referansı)
- TRUBA + lokal makinaların yarattığı küçük floating-point farklılıklar (eğer varsa belirt)

#### 13.4.5 İstatistiksel Test Seçimi
PFAZ12 zaten dört test yapıyor (paired t, Wilcoxon, Friedman, bootstrap). Tezde:
- Paired t neden? (paired = aynı dataset üzerinde iki model)
- Wilcoxon neden? (normal dağılım varsayımı kırılırsa)
- Friedman neden? (çoklu model karşılaştırması)
- Bootstrap CI neden? (parametrik olmayan güven aralığı)
- Multiple testing correction var mı? (Yoksa açıkla — örnek: Bonferroni neden yapılmadı)

#### 13.4.6 Modelin Sınırları
Akademik dürüstlük göstergesi:
- 267 çekirdek → derin öğrenme için **küçük** veri
- Test seti %15-30 → mutlak sayı çok az (~40 çekirdek)
- Anomali "tanımı" subjektif (IQR=3.0 eşiği)
- Feature'ların bazıları teorik (Nilsson hesabı) → teorik hatadan etkilenebilir
- AAA2'nin kendisi de güncellenmiş veri içerebilir (yayım tarihi)

### 13.5 Yaygın Yorum Tuzakları

Tez yazılırken kaçınılması gereken yaygın hatalar:

| Tuzak | Hatalı İfade | Doğru İfade |
|---|---|---|
| R² fetişi | "Modelimiz R²=0.89 ile literatür liderini geçti" | "R²=0.89, literatür kıyasında rekabetçi; ancak QM için %X bölgede sistematik sapma var" |
| Anlamlılık vs etki büyüklüğü | "p<0.001 olduğu için fark anlamlı" | "p<0.001 istatistiksel anlamlı; etki büyüklüğü (Cohen's d=X) fiziksel olarak Y mertebede" |
| Aşırı genelleme | "Model tüm bilinmeyen çekirdekleri tahmin edebilir" | "Eğitim setine benzer fiziksel rejimdeki çekirdekler için tahmin verilebilir" |
| Anomali = hata | "Anomali çıkarılınca model iyileşir" | "Anomali çıkartmak veri çeşitliliğini azaltır; bizim verimizde bu R²'yi düşürür — anomaliler fiziksel olarak özel çekirdekler içeriyor olabilir" |
| ML'i fizikten kopuk anlatma | "RF en iyi modeldir" | "RF, MM için en iyi performansı verdi; QM için XGBoost önde — bu fark QM'in deformasyon-bağımlı non-linearity'sinden kaynaklanıyor olabilir" |
| Veri sızıntısı belirsizliği | "Test setinde R²=0.95" | "Test seti eğitim sırasında **hiç görülmedi** (5-fold CV içinde nested olarak ayrıldı); train-val-test ayrımı dataset_generation aşamasında yapıldı" |
| Cross-validation kafa karışıklığı | "5-fold CV ile R²=0.85 elde ettik" | "5-fold CV ile **train-val** üzerinde R²=0.85 (mean ± std); independent test setinde R²=0.82" |

---

## 14. Claude ile Çalışma Şablonları

> Bu bölüm, tez yazım sürecinde Claude'a (Code veya Desktop) verilebilecek prompt şablonlarını içerir.
> Amaç: tutarlı, izlenebilir, yüksek kaliteli çıktı.

### 14.1 Bölüm Yazma Promptu (Genel)

```
Tez Bölüm X yazımı için yardım istiyorum.

Bağlam:
- Bu rehber: thesis/THESIS_WRITING_GUIDE.md § Bölüm X.X
- Output kaynağı: hpcv1_outputs/[yol]
- Eldeki taslak: thesis/0X-XXX.md (var/yok)
- PFAZ analizi: phases/faz-XX-XXX.md
- Sayı doğrulama: § Bölüm 8 ([alt bölüm])

İstek: 
1. Önce ilgili xlsx/json'ları oku, sayısal iddiaları doğrula
2. § Bölüm 13'teki fiziksel yorumlama çerçevesini kullan
3. § Bölüm 13.5'teki tuzaklardan kaçın
4. Markdown'da yaz, thesis/0X-XXX.md'ye kaydet
5. Yazdıktan sonra: hangi sayıların hangi dosyadan geldiğini bir özet olarak rapor et
```

### 14.2 Grafik Yorumlama Promptu

```
hpcv1_outputs/visualizations/[kategori]/[dosya].png grafiğini yorumla.

Sen bir nükleer fizikçi gözünden bakıyorsun. § Bölüm 13.2'deki yorumlama 
çerçevesini takip et. Cevap formatı:

1. Grafik ne gösteriyor (1 cümle)
2. Fiziksel olarak ne anlama geliyor (2-3 cümle)
3. Hangi çekirdek/rejim'de ilginç (1-2 örnek)
4. Tez metninde nasıl çağrılmalı (1 paragraf önerisi)
5. Olası eleştiriler / sınırlar (1-2 madde)
```

### 14.3 Metodoloji Yazma Promptu

```
Bölüm 3 (Yöntem) için § X.Y alt-bölümünü yaz.

Standart: § Bölüm 13.4 akademik standartlar.

Akış:
- Fiziksel motivasyon (neden)
- Matematiksel/algoritmik tanım (ne)
- Bu çalışmadaki spesifik seçimler (nasıl)
- Sınırlar ve varsayımlar (açıkça)
- Yeniden üretilebilirlik referansı (config.json/git)

Doğrudan "biz şunu yaptık" yerine, gerekçeli akademik dil kullan.
```

### 14.4 Sayı Doğrulama Promptu

```
Tez taslağında geçen X sayısının kaynağını doğrula.

Adımlar:
1. § Bölüm 8 İddialar Referansı tablosunu kontrol et
2. Belirtilen kaynak dosyayı (xlsx/json) aç ve sayıyı oku
3. Eşleşiyor mu? Eşleşmiyorsa hangi sayı doğru?
4. Sayının üretim metodolojisi nedir? (ör. 5-fold CV mean veya holdout test mi)
5. Tez metninde nasıl ifade edilmeli (rounding, ± kısmı dahil)?
```

### 14.5 Tartışma Bölümü Promptu

```
Tez Bölüm 6 (Tartışma) § X.Y için yardım.

Bulgu: [Bölüm 5'ten alıntı, sayı + kaynak]

İstek:
1. § Bölüm 13.1 yorumlama çerçevesini kullan
2. § Bölüm 13.3 sihirli sayı beklentilerini kontrol et
3. Literatür kıyaslaması ekle (varsa)
4. § Bölüm 13.5 tuzaklarından kaç
5. "Niye böyle çıktı" sorusuna 2-3 fiziksel hipotez sun

Bilimsel dürüstlük ön planda — kesin ifadelerden kaçın, "olabilir / 
muhtemel / önerir" gibi nüanslı dil kullan.
```

### 14.6 Literatür Karşılaştırma Promptu

```
Bulgumuzu literatürle karşılaştır:

Bizim sayımız: X (kaynak: § Bölüm 8 alt-bölüm)
Konu: [örn. MM tahmininde model R²]

İstek:
1. Web search ile literatürdeki en yakın 3 çalışmayı bul
2. Onların hangi metodolojiyi kullandığını özetle
3. Bizim çalışmamızla farkları/benzerlikleri tablola
4. "Rekabetçi", "üstte", "altta" yerine **niceliksel** dil kullan
5. Hangi durumlarda bizim önde, hangi durumlarda geride olduğumuzu açıkça yaz
```

### 14.7 Şekil ve Tablo Çağırma Promptu

```
Bölüm X.Y için figürleri ve tabloları seç.

Mevcut rehber: § Bölüm 7.2 (Top 25 figür önerisi)
Eldeki bütçe: Bu alt-bölüm için maks N figür, M tablo

İstek:
1. § Bölüm 7'deki kataloglu figürlerden en uygun olanları seç
2. Her figür için 1 cümle altyazı yaz
3. Yer alacağı sıraya karar ver
4. Tablo: hangi xlsx sheet'ten (§ Bölüm 6.2) hangi sütunlar gerekli?
5. Pandoc/LaTeX'e uygun Markdown formatında çağır (![Caption](path))
```

---

## SON NOTLAR

> **Bu rehberin canlı tutulması:**
> Tez yazılırken sayısal iddialar değiştiğinde, yeni dosyalar bulunduğunda veya bölüm yapısı değiştiğinde bu doküman güncellenir. **Tek doğruluk kaynağı** budur; eskimiş sayılar başka dokümanlarda (örn. CLAUDE.md'de "18-sheet") düzeltilmelidir.

> **Versiyon:** v1.1 — 2026-05-21 (thesis-writing branch açılışı + fiziksel yorum/Claude şablonları eklendi)
> **Sonraki güncelleme tetikleyicisi:** Bölüm 5 ilk drafti tamamlandığında
