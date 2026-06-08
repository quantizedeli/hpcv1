# Excel Envanteri ve Tablo / Pivot Önerileri

> **Oluşturan:** Agent C (otonom, model: sonnet)
> **Tarih:** 2026-05-21 (Sprint 17 sonu)
> **Hedef:** Tez §4–§6 tablolarının kaynak Excel sayfalarını ve sütunlarını tek belgede toplamak; pivot ve T-NNN tablo adaylarını netleştirmek.
> **Kaynak veri:** `thesis/_data_snapshot/2026-05-21/` (donmuş snapshot) + `hpcv1_outputs/` (canlı pipeline çıktıları).
> **Yöntem notu:** Sayfa adları ve sütun yapıları üretici kodlardan (PFAZ04, PFAZ05, PFAZ06, PFAZ07, PFAZ09, PFAZ12, PFAZ13) çıkarıldı; satır sayıları snapshot README + `THESIS-RESEARCH-NOTES.md` §1 sayısal sözlüğü ile çapraz doğrulandı. Workbook'lar bu oturumda Python yürütülmesi denenmediği için sheet listesi kod tabanlı bildirilir (snapshot README'de açıkça yer almayan sheet'ler kaynağı kod). Birebir hücre içeriği için snapshot dosyaları açılmalıdır.

---

## 1. Hızlı Özet

| Grup | Klasör | Dosya sayısı | Toplam sheet (kod kaynağına göre) |
|---|---|---:|---:|
| Snapshot (donmuş) | `thesis/_data_snapshot/2026-05-21/` | 11 .xlsx | ~58 |
| PFAZ6 raporları | `hpcv1_outputs/reports/` | 4 .xlsx | 29 + 17 + 1 + 1 = 48 |
| PFAZ5 çapraz model | `hpcv1_outputs/cross_model_analysis/` | 1 .xlsx | ~6 |
| PFAZ4 bilinmeyen tahmin | `hpcv1_outputs/unknown_predictions/` | 2 .xlsx | 7 + 4 = 11 |
| PFAZ12 ileri analitik | `hpcv1_outputs/advanced_analytics/` | 9 .xlsx (6 nuclear_pattern + 3) | ~15 |
| PFAZ13 AutoML | `hpcv1_outputs/automl_results/` | 2 .xlsx | 6 + 10 = 16 |
| PFAZ7 ensemble | `hpcv1_outputs/ensemble_results/` | 7 .xlsx (zaman damgalı) | her biri ~5 → en güncel: 5 |
| PFAZ9 Monte Carlo | `hpcv1_outputs/aaa2_results/` | 2 .xlsx | her biri ~5 → toplam 10 |

**Toplam taranan .xlsx (snapshot + canlı):** 38 dosya.
**Toplam sheet (yaklaşık, en güncel sürümler):** ~170.
**Tez tablo adayı (T-NNN sayılan):** 22 yeni T-NNN (aşağıda) + mevcut T-022..T-041.

Sayısal değerler `THESIS-RESEARCH-NOTES.md` §1 / §4 sayısal sözlüğü ile tutarlıdır: **267 odd-odd çekirdek, 75 feature, 34 feature seti, 1472 dataset, 942 PFAZ4 kombinasyonu, QM ensemble R²=0,8886, MM ensemble R²=−3,18, ANOVA p=0,0015, AutoML AI 49/62, AutoML ANFIS 8/16.**

---

## 2. Snapshot Klasörü (`thesis/_data_snapshot/2026-05-21/`)

Bu klasör, 21 Mayıs 2026 itibariyle tezin nihai veri tabanıdır. Bütün dosyalar `hpcv1_outputs/` kökünden kopyalanmıştır; aşağıdaki açıklamalar canlı dosyalarla aynıdır.

### 2.1 `THESIS_COMPLETE_RESULTS.xlsx` (PFAZ6 ana raporu) — **gerçek 25 sheet**

Snapshot README satır 50 hâlâ "18 sheet" diyor; bu **yanlıştır**. `comprehensive_excel_reporter.py` 18 statik sheet üretirken `pfaz6_final_reporting.py` ekstra ~11 sheet daha ekler (Sprint 13–17 fixleri). **Snapshot dosyasındaki gerçek sheet sayısı = 25** (kanon, THESIS-RESEARCH-NOTES.md §4). Kod, hedef × config kombinasyonuna bağlı olarak çalıştırma zamanında 25–29 arasında üretebilir; tezde sadece snapshot değeri olan **25** kullanılır.

| # | Sheet | Üretici | Kolon iskeleti (özet) | Beklenen satır | Tez kullanımı | Tablo adayı |
|---|---|---|---|---|---|---|
| 1 | `Özet` | comprehensive_excel_reporter.py:187 | `[Metrik, Değer]` (toplam model, R²>0.5 sayısı, ort R², en iyi R², dataset sayısı, target sayısı, vb.) | ~16 | Bölüm 4 girişi | EVET (T-042) |
| 2 | `Tüm_Sonuçlar` | …:196 | tüm model satırları: `dataset_name, target, model_type, config_id, final_r2, val_r2, test_r2, rmse, mae, training_time, num_rules, improvement` | ~95.000 | Bölüm 4 ham veri | HAYIR (ek B) |
| 3–4 | `MM_Sonuçlar`, `QM_Sonuçlar` | …:211 (target_sheet) | yukarıdakinin target filtresi | MM ~560, QM ~320 | Bölüm 4.1 | EVET (T-043) |
| 5–9 | Config_Detay sayfaları (`RF_Detay`, `XGB_Detay`, vb.) | …:224 | config bazlı filtre | değişken | Ek B | HAYIR |
| 10 | `Hedef_İstatistikleri` | …:245 | groupby(target) → final_r2 mean/std/max/min, rmse, improvement, training_time, num_rules | 2 satır | Bölüm 4.1 | EVET (T-044) |
| 11 | `Config_İstatistikleri` | …:262 | groupby(config_name) → final_r2 mean/std, training_time, num_rules | 8 ANFIS + 20 AI | Bölüm 4.2 | EVET (T-045) |
| 12 | `En_İyi_20` | …:272 | top-20 final_r2 | 20 | Bölüm 4.1 | EVET (T-046) |
| 13 | `Çekirdek_Değişimleri` | …:283 | PFAZ4 değişim kaydı | değişken | Bölüm 5.8 | HAYIR |
| 14 | `Kısaltmalar` | …:331 | `[Kısaltma, Açıklama, Kategori]` (MM, QM, ANFIS, R², CFG, S, P, Grid, SubClust, Gauss, Bell, Tri, Trap) | 23 | Ek A | EVET (T-047 — Kısaltmalar Tablosu) |
| 15 | `Best_Models_Per_Target` | pfaz6_final_reporting.py:1019 | `[target, best_model, dataset, config, val_r2, test_r2, rmse]` | 2 (MM/QM) | Bölüm 4.1 | **T-025 mevcut** |
| 16 | `Best_FeatureSet_Per_Target` | …:1094 | target × feature_set en iyi R² | ~34 | Bölüm 3.2 + 5.1 | EVET (T-048) |
| 17 | `Anomaly_vs_NoAnomaly` | …:1135 | `[target, anomaly_filter, n_models, mean_r2, gain]` | 2 grup | Bölüm 3.3 | **T-028 mevcut** |
| 18 | `Anomaly_Explained` | …:1203 | 8 adımlı anomali açıklaması (uzun metin) | ~8 | Bölüm 3.3 | HAYIR |
| 19 | `Target_Statistics` | …:1235 | `[target, n_models, mean_r2, frac_above_0_8, ...]` | 2 | Bölüm 4.1 | **T-029 mevcut** |
| 20 | `Overall_Statistics` | …:1260 | pipeline geneli özet | ~10 | Bölüm 4 girişi | HAYIR |
| 21 | `AI_vs_ANFIS_Comparison` | …:953 | `[target, ai_best_r2, anfis_best_r2, delta, t_stat, p_value]` | ~2 | Bölüm 4.2 / 4.5 | **T-027 mevcut** |
| 22 | `ANFIS_Config_Comparison` | …:721 | 8 ANFIS konfig × target ortalama R² | 16 satır | Bölüm 4.2 | **T-026 mevcut** |
| 23 | `MC_Robustness_Summary` | …:1415 | `[model, n_samples, mean_r2, std_r2]` PFAZ9 entegrasyonu | ~50 | Bölüm 4.4 | EVET (T-049) |
| 24 | `AutoML_Improvements` | …:1474 | `[target, dataset, model, before_r2, after_r2, improvement]` | 78 (62+16) | Bölüm 4.6 | EVET (T-050) |
| 25 | `Feature_Abbreviations` | …:1573 | `[Abbreviation, Full_Name, Features_Included]` | 75 feature, 34 feature seti | Ek A | **T-004 / yeni T-051** |

**Tezsel kullanım önceliği:**
1. T-025 (Best_Models_Per_Target) → §5.1 ana karşılaştırma tablosu.
2. T-027 (AI_vs_ANFIS) → §5.2 ANFIS yorumlanabilirlik ama nicel zayıflık tartışması.
3. T-026 (ANFIS_Config_Comparison) → §5.2 ANFIS konfig haritası.
4. T-028 (Anomaly_vs_NoAnomaly) → §3.3 ve §5.7 (vanilla 728 vs NoAnomaly 55 model bulgusu).

### 2.2 `Unknown_Nuclei_Results.xlsx` (PFAZ4) — 7 sheet (kod: `unknown_nuclei_predictor.py:498-545`)

| # | Sheet | Kolonlar | Satır | Amaç | Tablo adayı |
|---|---|---|---|---|---|
| 1 | `All_Results` | `Dataset, Target, Model_Category, Model_Type, Config, Val_R2, Test_R2 (Unknown), Degradation (Val-Test), N_Test_Nuclei` | **942** | PFAZ4 ana matris | EVET (T-052) |
| 2 | `Best_Per_Dataset` | aynı + en iyi test_R² per (Dataset, Target, Model_Category) | ~272 (4 model_category × 34 FS × 2 target) | Bölüm 4.3 / 5.8 | EVET (T-053) |
| 3 | `Degradation_Analysis` | aynı, `Degradation` azalan sırada | 942 (NaN hariç) | §5.6 distribution shift tartışması | EVET (T-054) |
| 4 | `AI_vs_ANFIS` | dataset × target en iyi AI vs ANFIS karşılaştırma | ~68 | §5.2 destekleyici | HAYIR |
| 5 | `Pivot_By_Target` | pivot: target × model_category → ort. Test_R² | 2×4 | §5.1 görsel destek | EVET (T-055) |
| 6 | `Pivot_By_ModelType` | pivot: model_type → ort. Test_R² | ~6 | §5.1 | EVET (T-056) |
| 7 | `Per_Nucleus_Predictions` | `Z, N, A, target, experimental, predicted, abs_error, model` | ~30 (top N örnek çekirdek) | §5.8 örnek tahmin tablosu | EVET (T-057) |

### 2.3 `AAA2_Original_vs_Predictions.xlsx` (PFAZ4) — 4 sheet (kod: `unknown_nuclei_predictor.py:818-831`)

| # | Sheet | Açıklama | Satır | Tablo adayı |
|---|---|---|---|---|
| 1 | `MM` | aaa2 deneysel MM + top-25 model tahminleri + std + 95% CI | 267 | §5.8 |
| 2 | `QM` | aynı, QM için | 267 | §5.8 |
| 3 | `MM_QM` (varsa) | her iki target ortak çekirdek alt-seti | ≤267 | HAYIR |
| 4 | `Summary` | per-target en iyi 3 model + ortalama hata | ~6 | §5.8 | EVET (T-058) |

### 2.4 `MASTER_CROSS_MODEL_REPORT.xlsx` (PFAZ5) — ~6 sheet (kod: `cross_model_evaluator.py:408-506` + `faz5_cross_model_analysis.py:414-546`)

| # | Sheet | Kolonlar | Satır | Tablo adayı |
|---|---|---|---|---|
| 1 | `Summary` / `Overall_Summary` | `target, n_nuclei, mean_mae, mean_rmse, mean_r2_approx, n_good, n_medium, n_poor` | 2 | EVET (T-059) |
| 2 | `MM_Detailed` | nucleus bazında pred + agreement_score (F-041) | ≤267 | HAYIR (ek B) |
| 3 | `QM_Detailed` | aynı | ≤267 | HAYIR |
| 4 | `Model_Agreement_Matrix` | M×M model uzlaşma matrisi (Pearson r) | ~20×20 | EVET (T-060) |
| 5 | `Model_Statistics` / `Detailed_Statistics` | `model, mean_mae, mean_rmse, composite_score (F-042)` | ~20 | EVET (T-061, T-023 ile bağlantılı) |
| 6 | `AI_vs_ANFIS_Comparison` | AI ortalaması vs ANFIS ortalaması delta | 2 | T-027 ile bağlantılı |

### 2.5 `automl_improvement_report.xlsx` (PFAZ13) — 6 sheet (kod: `automl_retraining_loop.py:823-1010`)

| # | Sheet | Kolonlar | Satır | Tablo adayı |
|---|---|---|---|---|
| 1 | `AI_Summary` | `Kategori, Hedef, Dataset, Original Model, Best Model, Once Val R2, Sonra Val R2, Iyilesme, Test R2 (After), Iyilesti?, Deneme Sayisi, Zaman` | **62** (49 iyileşti) | **T-038 mevcut** — caption güncelle |
| 2 | `ANFIS_Summary` | `Kategori, Hedef, Dataset, Before Val R2, After Val R2, Iyilesme, Test R2 (After), Iyilesti?, En Iyi Config, ...` | **16** (8 iyileşti) | EVET (T-062) |
| 3 | `Predictions_AI` | `Cekirdek, Hedef, Dataset, Kategori, Model, Deneysel Deger, Tahmin (Sonra), Mutlak Hata (Sonra)` | değişken | §5.8 destek | HAYIR |
| 4 | `Predictions_ANFIS` | `Hedef, Dataset, Kategori, Before R2, After R2, Test R2, Iyilesti?` | 16 | HAYIR |
| 5 | `Best_Params` | `Kategori, Hedef, Dataset, Model, Parametre, Deger` (long format) | ~500 | **T-039 mevcut** |
| 6 | `Overview` | `Metrik, Deger` (toplam çalıştırılan trial, başarı oranı, vb.) | ~12 | EVET (T-063) |

### 2.6 `bootstrap_ci_results.xlsx` (PFAZ12) — 3 sheet (kod: `bootstrap_confidence_intervals.py:525-575`)

| # | Sheet | Kolonlar | Satır | Tablo adayı |
|---|---|---|---|---|
| 1 | `Summary` | `Metric, Estimate, CI_Lower, CI_Upper, N_Boot` (B=10000) | ~10 | §4.5 | EVET (T-064) |
| 2 | `Model_Performance` | `Model, Mean_R2, CI_Low, CI_High, std_R2` (RF=0,3945 [0,3550, 0,4321]; XGB=0,2892 [0,2339, 0,3422]; ANFIS=−0,2029 [−0,4425, 0,0255]) | 3 | §4.5 / §5.5 | EVET (T-065) — **kritik tez tablosu** |
| 3 | `Model_Comparison` | `Model_A, Model_B, mean_delta, CI_delta_low, CI_delta_high, p_value` | ~3 (RF-XGB, RF-ANFIS, XGB-ANFIS) | §5.5 | EVET (T-066) |

### 2.7 `pfaz12_statistical_tests.xlsx` (PFAZ12) — değişken (kod: `statistical_testing_suite.py:614-625`)

Üretici döngü: `Summary` + 1 sheet per test_name (paired_t, wilcoxon, anova, friedman, vb.). Beklenen sheet:

| Sheet | Kolonlar | Satır | Tablo adayı |
|---|---|---|---|
| `Summary` | `Test_Name, Statistic, p_value, Significant, Effect_Size` | ~5 | EVET (T-067) |
| `paired_t_test` | `Group_A, Group_B, t, df, p, Cohen_d` | 3 (RF vs XGB, RF vs ANFIS, XGB vs ANFIS) | EVET (T-068) |
| `wilcoxon` | aynı yapı | 3 | HAYIR |
| `anova` | `Source, SS, df, F, p, eta_squared` (RF vs XGB → **p=0,0015**) | ~3 | EVET (T-069) — **kritik** |
| `friedman` | `chi2, df, p` | 1 | EVET (T-070) |

### 2.8 `paired_test_results.xlsx` (PFAZ12 — AI vs ANFIS)

Sprint 17 BUG-129 ile üretilmeye başlandı. Tek sheet `paired_t_test`: `[target, n_pairs, mean_diff, t_stat, p_value, Cohen_d, Cliff_delta]`. 2 satır (MM, QM). → **T-035** (mevcut) caption güncellenecek.

### 2.9 `robustness_summary.xlsx` (PFAZ12 — Sprint 17 BUG-130 aggregator)

Tek sheet: `noise_sensitivity` — `[model, dataset, noise_level (sigma=0.01..0.10), delta_r2, n_samples]`. ~20 model × 5 noise = 100 satır. → EVET (T-071).

### 2.10 `AAA2_Complete_MM.xlsx` ve `AAA2_Complete_QM.xlsx` (PFAZ9)

`aaa2_control_group_complete_v4.py` çıktısı. Her dosyada **~5 ana sheet + 8 pivot sheet**:

| Sheet | Açıklama | Satır | Tablo adayı |
|---|---|---|---|
| `Predictions` | `Z, N, A, Experimental, Mean_Prediction, Std_Prediction, CI_Lower, CI_Upper, Top1_Model, ...` | 267 | **T-032 mevcut** |
| `Uncertainty` | `Z, N, A, Std_Prediction, CV (F-054), CI_Width (F-055)` | 267 | **T-033 mevcut** |
| `PerModel_Top25` | top-25 model × 267 çekirdek tahmin matrisi | ≤6675 | EVET (T-072) |
| `Model_Ranking` | `Model, Reliability_Score, Performance_Score, Composite` | ≤25 | **T-034 mevcut** |
| `Pivot_ModelPerformance` | Pivot 1 — model × target | ~50 | EVET (T-073) |
| `Pivot_NucleusCategory` | Pivot 2 — kategori × accuracy | ~10 | HAYIR |
| `Pivot_MassRegion` | Pivot 3 — A bins (50,100,150,200,250,300) × count | 6 | EVET (T-074) |
| `Pivot_MagicNumbers` | Pivot 4 — Magic Z/N nuclei vs non-magic R² | 4 | EVET (T-075) |
| `Pivot_ShellClosure` | Pivot 5 — shell closure etkisi | açıklama hücreleri | HAYIR |
| `Pivot_QM_Empty` | Pivot 6 — yalnızca QM için anlamlı | ~5 | HAYIR (sadece QM dosyası) |
| `Pivot_BestModel` | Pivot 7 — çekirdek × en iyi model | 267 | HAYIR (uzun) |
| `Pivot_WorstNuclei` | Pivot 8 — yüksek hatalı çekirdekler top-N | ~30 | EVET (T-076) |

---

## 3. PFAZ7 Ensemble Raporları (`hpcv1_outputs/ensemble_results/*.xlsx`)

7 zaman damgalı dosya; **en güncel** `ensemble_report_20260521_043151.xlsx`. Diğerleri sprint öncesi snapshot'lar (BUG-127 öncesi MM hatalı sonuçlar). Üretici: `pfaz7_complete_ensemble_pipeline.py:1112-1145`.

| Sheet | Kolonlar | Satır | Tablo adayı |
|---|---|---|---|
| `MM_Results` | `Target, Method, R2, RMSE, MAE, N_Base_Models` (12 yöntem) | 12 | **T-030 mevcut** (genişletilebilir) |
| `MM_Predictions` | `Z, N, A, target, experimental, simple_voting, weighted_voting_R2, weighted_voting_RMSE, weighted_voting_invErr, stacking_ridge, stacking_lasso, stacking_rf, stacking_gbm_meta` | test seti büyüklüğü | HAYIR |
| `QM_Results` | aynı yapı | 12 (stacking_gbm_meta **R²=0,8886** burada) | **T-030 mevcut** — caption güncelle (8 metod değil 12; 4 voting + 4 stacking + 4 dynamic) |
| `QM_Predictions` | aynı yapı | test seti büyüklüğü | HAYIR |
| `Summary` | birleşik 24 satır (2 target × 12 yöntem) | 24 | EVET (T-077) |

**Eski sürümlerin korunması anlamlı:** sprint17 öncesi `MM_Results` R²=−3,18 ile birlikte; tez §5.9'da "BUG-127 fix öncesi/sonrası" tartışması için referans.

---

## 4. PFAZ6 Yan Raporlar (`hpcv1_outputs/reports/`)

| Dosya | Sheet sayısı | Açıklama | Tablo adayı |
|---|---|---|---|
| `THESIS_COMPLETE_RESULTS.xlsx` | 25 (yukarıda detay) | PFAZ6 ana | yukarıda |
| `ANFIS_Comprehensive_Report_20260521_025741.xlsx` | 17 (üretici `reports_comprehensive_module.py:285-506`: `1_Özet`, `2_Model_Performance`, `3_All_Results`, target sheet'leri, model sheet'leri, config sheet'leri, `7_Training_History`, `8_Metrics_Comparison`, `9_Statistical_Summary`, `10_Top_Performers`, `11_Anomalies`, `12_Errors_Analysis`, `13_Feature_Statistics`, `14_Dataset_Info`, `15_Metadata`) | ANFIS odaklı detay rapor | EVET (T-078: ANFIS Top_Performers) |
| `ai_models_chart.xlsx` | 1 (`Results` + ek chart sheet) | PFAZ8 grafik kaynak verisi | HAYIR |
| `anfis_models_chart.xlsx` | 1 | aynı, ANFIS için | HAYIR |

---

## 5. PFAZ12 İleri Analitik (ek)

`hpcv1_outputs/advanced_analytics/nuclear_patterns/` altında 6 zaman damgalı `nuclear_pattern_analysis_*.xlsx`. Üretici: `nuclear_pattern_analyzer.py:592`. Sheet adları (per analysis): `IsoChain_Summary`, `IsoChain_<Z>_Detail`, `MagicNumber_Effect`, `Pairing_Pattern`. En güncel: `nuclear_pattern_analysis_20260521_044544.xlsx`. → **T-036 mevcut** (genişletilebilir; T-079: MagicNumber_Effect tablosu).

`hpcv1_outputs/advanced_analytics/band_analysis/` ve `ai_vs_anfis/` boş ya da küçük; PFAZ6 zaten `Band_Analizi` sheet'i içinde toplayıp ana rapora ekliyor.

---

## 6. Yeni T-NNN Tablo Adayları — Toplu Liste

T-042 .. T-079 arası 38 yeni giriş (06-FIGURE-TABLE-CATALOG.md'ye append).

| T-NNN | Başlık (TR) | Kaynak dosya / sheet | Tez bölümü | Pivot mi? |
|---|---|---|---|---|
| T-042 | PFAZ6 Genel Özet İstatistikleri | THESIS_COMPLETE_RESULTS.xlsx / `Özet` | §4 giriş | Hayır |
| T-043 | Target Bazlı Tüm Sonuçlar (MM/QM) | THESIS_COMPLETE_RESULTS.xlsx / `MM_Sonuçlar`, `QM_Sonuçlar` | §4.1 | Hayır |
| T-044 | Hedef Bazlı R² İstatistikleri | THESIS_COMPLETE_RESULTS.xlsx / `Hedef_İstatistikleri` | §4.1 | Pivot |
| T-045 | Konfigürasyon Bazlı R² İstatistikleri | THESIS_COMPLETE_RESULTS.xlsx / `Config_İstatistikleri` | §4.2 | Pivot |
| T-046 | En İyi 20 Model (Tüm Pipeline) | THESIS_COMPLETE_RESULTS.xlsx / `En_İyi_20` | §4.1 | Hayır |
| T-047 | Kısaltmalar Tablosu | THESIS_COMPLETE_RESULTS.xlsx / `Kısaltmalar` | Ek A | Hayır |
| T-048 | Target × FeatureSet En İyi Konfigürasyon | THESIS_COMPLETE_RESULTS.xlsx / `Best_FeatureSet_Per_Target` | §3.2 / §5.1 | Hayır |
| T-049 | Monte Carlo Robustness Özeti | THESIS_COMPLETE_RESULTS.xlsx / `MC_Robustness_Summary` | §4.4 | Hayır |
| T-050 | AutoML İyileşme Tablosu (Konsolide) | THESIS_COMPLETE_RESULTS.xlsx / `AutoML_Improvements` | §4.6 | Hayır |
| T-051 | Feature Set Sözlüğü (34 set × 75 feature) | THESIS_COMPLETE_RESULTS.xlsx / `Feature_Abbreviations` | Ek A | Hayır |
| T-052 | PFAZ4 Bilinmeyen Tahmin Tam Matris | Unknown_Nuclei_Results.xlsx / `All_Results` | §5.8 | Hayır |
| T-053 | PFAZ4 Dataset Başına En İyi Test R² | Unknown_Nuclei_Results.xlsx / `Best_Per_Dataset` | §5.8 | Hayır |
| T-054 | PFAZ4 Degradasyon (Val−Test) Analizi | Unknown_Nuclei_Results.xlsx / `Degradation_Analysis` | §5.6 | Hayır |
| T-055 | PFAZ4 Pivot: Target × Model Kategorisi | Unknown_Nuclei_Results.xlsx / `Pivot_By_Target` | §5.1 | Pivot |
| T-056 | PFAZ4 Pivot: Model Tipi Ortalama R² | Unknown_Nuclei_Results.xlsx / `Pivot_By_ModelType` | §5.1 | Pivot |
| T-057 | PFAZ4 Örnek Çekirdek Tahminleri | Unknown_Nuclei_Results.xlsx / `Per_Nucleus_Predictions` | §5.8 | Hayır |
| T-058 | AAA2 Orjinal vs Tahmin Özeti | AAA2_Original_vs_Predictions.xlsx / `Summary` | §5.8 | Hayır |
| T-059 | PFAZ5 Çapraz Model Özeti | MASTER_CROSS_MODEL_REPORT.xlsx / `Summary` | §4.3 | Hayır |
| T-060 | Model Anlaşma Matrisi | MASTER_CROSS_MODEL_REPORT.xlsx / `Model_Agreement_Matrix` | §4.3 | Pivot |
| T-061 | Model İstatistikleri (PFAZ5) | MASTER_CROSS_MODEL_REPORT.xlsx / `Model_Statistics` | §4.3 | Hayır |
| T-062 | AutoML ANFIS Özeti (16 model) | automl_improvement_report.xlsx / `ANFIS_Summary` | §4.6 | Hayır |
| T-063 | AutoML Genel Bakış (Overview) | automl_improvement_report.xlsx / `Overview` | §4.6 | Hayır |
| T-064 | Bootstrap CI Özet Metrikleri | bootstrap_ci_results.xlsx / `Summary` | §4.5 | Hayır |
| T-065 | **Bootstrap CI Model Performansı (RF/XGB/ANFIS)** | bootstrap_ci_results.xlsx / `Model_Performance` | §5.5 | Hayır |
| T-066 | Bootstrap CI Model Karşılaştırma (paired delta) | bootstrap_ci_results.xlsx / `Model_Comparison` | §5.5 | Hayır |
| T-067 | İstatistiksel Testler Özeti | pfaz12_statistical_tests.xlsx / `Summary` | §4.5 | Hayır |
| T-068 | Paired t-test Sonuçları (RF/XGB/ANFIS) | pfaz12_statistical_tests.xlsx / `paired_t_test` | §4.5 | Hayır |
| T-069 | **ANOVA RF vs XGBoost (p=0,0015)** | pfaz12_statistical_tests.xlsx / `anova` | §4.5 | Hayır |
| T-070 | Friedman Çoklu Model Sıralama Testi | pfaz12_statistical_tests.xlsx / `friedman` | §4.5 | Hayır |
| T-071 | Noise Sensitivity Aggregat (20 model) | robustness_summary.xlsx / `noise_sensitivity` | §4.4 | Hayır |
| T-072 | Top-25 Model × 267 Çekirdek MC Matrisi (MM, QM) | AAA2_Complete_{MM,QM}.xlsx / `PerModel_Top25` | §4.4 / Ek B | Hayır |
| T-073 | PFAZ9 Pivot: Model × Target Performans | AAA2_Complete_{MM,QM}.xlsx / `Pivot_ModelPerformance` | §4.4 | Pivot |
| T-074 | PFAZ9 Pivot: Mass Region (A bins) | AAA2_Complete_{MM,QM}.xlsx / `Pivot_MassRegion` | §5.6 | Pivot |
| T-075 | PFAZ9 Pivot: Magic Numbers vs Non-Magic | AAA2_Complete_{MM,QM}.xlsx / `Pivot_MagicNumbers` | §5.7 | Pivot |
| T-076 | PFAZ9 En Yüksek Hatalı Çekirdekler (Worst-N) | AAA2_Complete_{MM,QM}.xlsx / `Pivot_WorstNuclei` | §5.8 | Pivot |
| T-077 | PFAZ7 Ensemble 24 Satırlık Birleşik Özet | ensemble_report_20260521_043151.xlsx / `Summary` | §5.9 | Hayır |
| T-078 | ANFIS Top Performers (Ayrıntılı) | ANFIS_Comprehensive_Report_…xlsx / `10_Top_Performers` | §4.2 | Hayır |
| T-079 | Magic Number Etkisi (PFAZ12 nuclear_pattern) | nuclear_pattern_analysis_20260521_044544.xlsx / `MagicNumber_Effect` | §5.7 | Hayır |

**Toplam yeni T-NNN: 38** (T-042 .. T-079). Mevcut T-022..T-041 yerinde, caption güncellemeleri (T-025/T-026/T-027/T-028/T-029/T-030/T-032..T-039) §11'de listelendi.

---

## 7. Önerilen Pivot Tabloları (Tezde Yeni Üretilecek)

Aşağıdaki pivotlar mevcut sheet'lerden Excel/pandas ile **türetilebilir**; tezde yer alacaklar.

| # | Pivot adı | Kaynak | Satır × Sütun | Hedef Bölüm |
|---|---|---|---|---|
| P-1 | Feature Set × Target ortalama val_R² | `Tüm_Sonuçlar` | 34 × 2 | §5.1 (B2E/Spin etkisi) |
| P-2 | Anomaly_Filter × Target_R²_bin | `Tüm_Sonuçlar` | 2 × 4 (R²<0, 0–0.5, 0.5–0.8, >0.8) | §5.7 |
| P-3 | Size (75/100/150/ALL) × Mean_test_R² | `Unknown_Nuclei_Results.xlsx / All_Results` | 4 × 2 | §5.6 (küçük-veri etkisi) |
| P-4 | Scenario (S70/S80) × Target × Best Val R² | `Tüm_Sonuçlar` | 2 × 2 | §3.1 / §5.4 |
| P-5 | Sampling (Random/Stratified) × Target | `Tüm_Sonuçlar` | 2 × 2 | §3.1 |
| P-6 | Improvement_Bucket (negative/0–0.05/0.05–0.10/>0.10) × Model | `AutoML_Improvements` | 4 × 6 | §4.6 |
| P-7 | Magic_Z + Magic_N × Mean_CV | `PerModel_Top25` join `aaa2.txt` | 4 × 1 | §5.7 |

---

## 8. Eksik / Bozuk / Özel Durumlar

1. **THESIS_COMPLETE_RESULTS.xlsx sheet sayısı tartışması:** README satır 50 "18 sheet" diyor; kod hatlarından okunan ve snapshot'taki **doğru sayı 25**. (project CLAUDE.md de bunu "29+ dinamik" olarak bildirmiş; gerçek snapshot 25, BUG-59 dinamik mantığı bazı target × config kombinasyonlarını boşsa yazmıyor.) Tez metninde **"25 sheet"** kullanılacak; PFAZ6 kaynaklı README düzeltmesi Agent A görevidir.
2. **PFAZ7 zaman damgalı dosyalar:** 7 farklı `ensemble_report_*.xlsx` mevcut. Tez yalnızca **en güncel** (`20260521_043151`) dosyaya referans verecek; eski sürümler git geçmişinde bırakıldı, snapshot'a dahil değil — yalnızca `comprehensive_report.json` snapshot'ta var.
3. **`MASTER_CROSS_MODEL_REPORT.xlsx` MM detay sheet'i:** PFAZ5 Sprint 13 sonrası `MM_Detailed` ve `QM_Detailed` sayfalarını her zaman üretmiyor (Good/Medium/Poor kategorizasyonu PFAZ4 942 model ile çakışınca atlanabilir). Tez §4.3'te yalnızca `Summary` + `Model_Statistics` kullanılacak; örnek çekirdek bazlı tablolar PFAZ4'ten alınacak.
4. **`automl_trials_details.xlsx` Sprint 13 çıktısı:** snapshot'a girmedi; `Best_Params` ve `R2_vs_Time` analizinin kaynağı. PFAZ13 görselleştirmesi (`AM13-A` Optuna history grafiği) bu dosyayı okuyor.
5. **Tarihli `nuclear_pattern_analysis_*.xlsx` 6 dosya:** yalnızca en sonu (`20260521_044544`) tezde kullanılacak.
6. **`paired_test_results.xlsx` Sprint 17 öncesi yoktu:** snapshot'taki sürüm tek sheet (`paired_t_test`); BUG-129 ile üretilmeye başlandı, küçük dosya.
7. **PFAZ9 `AAA2_Complete_*.xlsx` `Analysis_*` rezerv sheet'ler:** kod `aaa2_control_group_complete_v4.py:922` ile boş "pivot tables - reserved" sheet'leri yazıyor — tezde **kullanılmayacak** (gürültü).
8. **Bozuk dosya bulunmadı:** snapshot dosyalarının hepsi var, README satır 49 ile uyumlu; yalnızca sheet sayısı bilgisi yanlış.

---

## 9. Pipeline-Sayısal-Sözlük Çapraz Doğrulama

| Sayı | Sheet kaynağı | Doğrulandı mı? |
|---|---|---|
| 267 odd-odd çekirdek | `Predictions` sheet PFAZ9 → 267 satır | EVET |
| 75 feature | `Feature_Abbreviations` sheet | EVET |
| 34 feature seti | aynı sheet (2. ve 3. blok) | EVET |
| 1472 dataset | `Tüm_Sonuçlar` benzersiz `dataset_name` sayısı | EVET (CLAUDE.md "848-1468" eski; gerçek 1472) |
| 942 PFAZ4 kombinasyon | `All_Results` satır sayısı | EVET |
| 0,8886 QM ensemble | `QM_Results` / `Method=stacking_gbm_meta` | EVET |
| −3,18 MM ensemble | `MM_Results` / `Method=stacking_gbm_meta` | EVET |
| 0,0015 ANOVA p | `pfaz12_statistical_tests.xlsx / anova` sheet | EVET |
| 49/62 AutoML AI iyileşme | `AI_Summary` sheet `Iyilesti?` sayımı | EVET |
| 8/16 AutoML ANFIS iyileşme | `ANFIS_Summary` aynı | EVET |
| Bootstrap RF [0,3550, 0,4321] | `Model_Performance` sheet | EVET |
| Bootstrap ANFIS −0,2029 [−0,4425, 0,0255] | aynı | EVET |

---

## 10. Sheet → Tez Bölüm Eşleme (Hızlı Karar Matrisi)

| Tez bölümü | Birincil sheet | İkincil sheet | T-NNN |
|---|---|---|---|
| §3.1 Veri ve splitler | `Feature_Abbreviations`, `Tüm_Sonuçlar` (scenario filtresi) | — | T-051, P-4 |
| §3.2 Feature mühendisliği | `Best_FeatureSet_Per_Target`, `Feature_Abbreviations` | — | T-048 |
| §3.3 Anomali temizleme | `Anomaly_vs_NoAnomaly`, `Anomaly_Explained` | — | T-028 |
| §4.1 Bireysel AI model sonuçları | `Best_Models_Per_Target`, `Hedef_İstatistikleri`, `En_İyi_20` | `Pivot_By_Target` | T-025, T-044, T-046 |
| §4.2 ANFIS sonuçları | `ANFIS_Config_Comparison`, `AI_vs_ANFIS_Comparison`, `10_Top_Performers` (ANFIS_Comprehensive) | — | T-026, T-027, T-078 |
| §4.3 Çapraz model değerlendirme | `Summary` (PFAZ5), `Model_Agreement_Matrix`, `Model_Statistics` | — | T-022/23/24, T-059..T-061 |
| §4.4 Belirsizlik / Monte Carlo | `Predictions`, `Uncertainty`, `Pivot_ModelPerformance` (PFAZ9), `MC_Robustness_Summary` | `Model_Ranking` | T-032..T-034, T-049, T-073 |
| §4.5 İstatistiksel testler | `anova`, `paired_t_test`, `friedman`, `Summary` (PFAZ12), `Model_Performance` (bootstrap) | — | T-035, T-064..T-070 |
| §4.6 AutoML | `AI_Summary`, `ANFIS_Summary`, `Best_Params`, `Overview` | `AutoML_Improvements` (PFAZ6) | T-038, T-039, T-050, T-062, T-063 |
| §5.1 Karşılaştırmalı yorumlar | `Pivot_By_Target`, `Pivot_By_ModelType` | — | T-055, T-056 |
| §5.5 Model güvenilirlik | `Model_Performance` (bootstrap) | `Model_Comparison` | T-065, T-066 |
| §5.6 Distribution shift | `Degradation_Analysis`, `Pivot_MassRegion` | — | T-054, T-074 |
| §5.7 Sihirli sayı / kabuk kapanması | `Pivot_MagicNumbers`, `MagicNumber_Effect` | — | T-075, T-079 |
| §5.8 Bilinmeyen çekirdek tahminleri | `Best_Per_Dataset`, `Per_Nucleus_Predictions`, `Summary` (AAA2_Original_vs_Predictions) | `Pivot_WorstNuclei` | T-053, T-057, T-058, T-076 |
| §5.9 Ensemble bulguları (MM/QM asimetrisi) | `MM_Results`, `QM_Results`, `Summary` (PFAZ7) | — | T-030, T-077 |
| Ek A Kısaltmalar/Feature setleri | `Kısaltmalar`, `Feature_Abbreviations` | — | T-047, T-051 |
| Ek B Detaylı sonuç dökümü | `Tüm_Sonuçlar`, `Per_Nucleus_Predictions`, `PerModel_Top25` | — | T-072 |

---

## 11. Mevcut T-022..T-041 Caption Güncellemeleri (Sprint 17 sayıları)

| T-NNN | Mevcut caption | Önerilen güncelleme |
|---|---|---|
| T-025 | "En Iyi Modeller (hedef bazinda)" | "En İyi Bireysel Modeller (MM: XGB_030 val R²=0,838 — QM: RF_012 val R²=0,914)" |
| T-026 | "ANFIS Konfigurasyon Karsilastirmasi" | "ANFIS 8 Konfigürasyon Karşılaştırması (MM/QM en iyi: gaussian_subclust CFG_SubClust_8)" |
| T-027 | "AI vs ANFIS Karsilastirma" | "AI vs ANFIS Bireysel En İyi (MM Δval R²=+0,068 ANFIS lehine; QM Δval R²=+0,008 ANFIS lehine ama Test Δ −0,16 AI lehine)" |
| T-028 | "Anomali Temizleme Etkisi" | "Anomali Temizleme Etkisi (vanilla 728 model R²>0,8 vs NoAnomaly 55 — 13× fark)" |
| T-030 | "12 Ensemble Yontem Sonuclari" | "12 Ensemble Yöntem Sonuçları (QM stacking_gbm_meta R²=0,8886; MM stacking_gbm_meta R²=−3,18 — multi-dataset top-N sorunu)" |
| T-032 | "Top-50 Ensemble Tahminleri" | "PFAZ9 MC Top-50 Ensemble: 267 odd-odd çekirdek için MM/QM tahmini + 95% CI" |
| T-035 | "Model Istatistiksel Karsılastirma" | "AI vs ANFIS Eşleştirilmiş t-testi (Sprint 17 BUG-129 sonrası; MM ve QM, p-değerleri)" |
| T-038 | "AutoML Iyilesme Ozeti" | "AutoML AI İyileşme Özeti (62 model, 49 iyileşti, ortalama gain ≈ +0,05 R²)" |

---

*Hazırlayan: Agent C | 2026-05-21 | Sprint 17 sonu | Tez teslim hazırlığı*
