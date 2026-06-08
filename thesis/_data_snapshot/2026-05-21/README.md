# Tez Veri Anlık Görüntüsü — 2026-05-21

**Snapshot tarihi:** 21 Mayıs 2026
**Sprint:** 17 (Tam Pipeline Restorasyon sonu)
**Kaynak proje:** `nucdatav2-truba/`
**Pipeline çıktı dizini:** `C:\Users\Hakan Yakut\Desktop\ahmet\hpcv1_outputs\`

Bu dizin, tez metnine entegre edilecek tüm veri çıktılarının **22 Mayıs teslim
öncesi donmuş anlık görüntüsüdür**. Pipeline tekrar çalıştırılırsa bu dosyalar
güncel kalmayacak; tez yazımında bu klasördeki sürümler referans alınmalı.

## Önemli Sonuçlar (Hızlı Referans)

| Bulgu | Değer | Kaynak Dosya |
|-------|-------|--------------|
| QM Ensemble (best) | **stacking_gbm_meta R²=0.8886, RMSE=0.4147** | `comprehensive_report.json` |
| QM Voting (best) | weighted_voting_inv_rmse R²=0.8795 | `comprehensive_report.json` |
| MM Ensemble | R²=-3.1821 (single-dataset yetersiz) | `comprehensive_report.json` |
| ANOVA RF vs XGBoost | **p=0.0015 (anlamlı)** | `pfaz12_statistical_tests.xlsx` |
| Bootstrap CI RF R² | 0.3945 [0.3550, 0.4321] | `bootstrap_ci_results.xlsx` |
| Bootstrap CI XGB R² | 0.2892 [0.2339, 0.3422] | `bootstrap_ci_results.xlsx` |
| Bootstrap CI ANFIS R² | -0.2029 [-0.4425, 0.0255] | `bootstrap_ci_results.xlsx` |
| AutoML AI iyileşme | 49/62 (%79) | `automl_summary.json` |
| AutoML ANFIS iyileşme | 8/16 (%50) | `automl_summary.json` |
| PFAZ4 toplam kombinasyon | 942 model-dataset | `Unknown_Nuclei_Results.xlsx` |
| Generalization analiz | 931 model | (PFAZ4 generalization_analysis) |

## Dosya Listesi ve Kaynakları

### Tez Compilation Çıktıları (PFAZ10)

| Dosya | Kaynak Yol | İçerik |
|-------|-----------|--------|
| `thesis_report.tex` | `outputs/reports/thesis_report.tex` | PFAZ6 ön LaTeX raporu |
| `chapters/main.tex` | `outputs/thesis/main.tex` | Ana LaTeX belge (chapter'ları include eder) |
| `chapters/00_abstract.tex` | `outputs/thesis/chapters/` | TR + EN özet |
| `chapters/chapter1_giris.tex` | `outputs/thesis/chapters/` | §1 Giriş |
| `chapters/chapter2_literatur.tex` | `outputs/thesis/chapters/` | §2 Literatür İncelemesi (placeholder, manuel doldur) |
| `chapters/chapter3_metodoloji.tex` | `outputs/thesis/chapters/` | §3 Yöntem |
| `chapters/chapter4_sonuclar.tex` | `outputs/thesis/chapters/` | §4 Bulgular |
| `chapters/chapter5_tartisma.tex` | `outputs/thesis/chapters/` | §5 Tartışma |
| `chapters/chapter6_sonuc.tex` | `outputs/thesis/chapters/` | §6 Sonuç ve Öneriler |
| `execution_report.json` | `outputs/thesis/execution_report.json` | PFAZ10 yürütme raporu (read=11, fallback=0) |

### Ana Sonuç Excel'leri (PFAZ6, PFAZ4, PFAZ5)

| Dosya | Kaynak Yol | İçerik |
|-------|-----------|--------|
| `THESIS_COMPLETE_RESULTS.xlsx` | `outputs/reports/THESIS_COMPLETE_RESULTS.xlsx` | **PFAZ6 ana rapor: 25 sheet** (kanon; PFAZ6 statik 18 + dinamik 7 — hedef × config kombinasyonuna göre 25–29 aralığında üretilebilir, snapshot 25) |
| `final_summary.json` | `outputs/reports/final_summary.json` | PFAZ6 JSON özet (R² ortalamaları, en iyi modeller) |
| `Unknown_Nuclei_Results.xlsx` | `outputs/unknown_predictions/Unknown_Nuclei_Results.xlsx` | **PFAZ4: 942 model-dataset, test seti tahminleri**, val vs test R² karşılaştırması, generalization scores |
| `AAA2_Original_vs_Predictions.xlsx` | `outputs/unknown_predictions/AAA2_Original_vs_Predictions.xlsx` | PFAZ4: aaa2.txt deneysel veriler vs AI/ANFIS tahminleri |
| `MASTER_CROSS_MODEL_REPORT.xlsx` | `outputs/cross_model_analysis/MASTER_CROSS_MODEL_REPORT.xlsx` | PFAZ5: PKL + test.csv tahmin, Good/Medium/Fair sınıflandırması |

### Ensemble Sonuçları (PFAZ7)

| Dosya | Kaynak Yol | İçerik |
|-------|-----------|--------|
| `comprehensive_report.json` | `outputs/ensemble_results/evaluation/comprehensive_report.json` | **PFAZ7 detaylı ensemble: 8 metod × 2 target** (QM tam, MM negatif → tez §5'te bulgu) |
| `ensemble_summary.json` | `outputs/ensemble_results/ensemble_summary.json` | PFAZ7 özet: en iyi metod + R² + N_Models |

### AutoML (PFAZ13)

| Dosya | Kaynak Yol | İçerik |
|-------|-----------|--------|
| `automl_summary.json` | `outputs/automl_results/automl_summary.json` | PFAZ13 ana özet: AI=62/49, ANFIS=16/8 |
| `automl_retraining_log.json` | `outputs/automl_results/automl_retraining_log.json` | PFAZ13 detaylı log: her model için before/after R², Optuna params |
| `automl_improvement_report.xlsx` | `outputs/automl_results/automl_improvement_report.xlsx` | 6 sheet: AI_Summary, ANFIS_Summary, Predictions_AI/ANFIS, Best_Params, Overview |

### İstatistiksel Analizler (PFAZ12)

| Dosya | Kaynak Yol | İçerik |
|-------|-----------|--------|
| `pfaz12_statistical_tests.xlsx` | `outputs/advanced_analytics/statistical_tests/pfaz12_statistical_tests.xlsx` | **ANOVA p=0.0015 anlamlı**, Wilcoxon RF vs XGB, Comprehensive comparison 5 sonuç |
| `bootstrap_ci_results.xlsx` | `outputs/advanced_analytics/bootstrap_ci/bootstrap_ci_results.xlsx` | 3 sheet: Summary, Model_Performance, Model_Comparison (n=10000 bootstrap) |
| `paired_test_results.xlsx` | `outputs/advanced_analytics/ai_vs_anfis/paired_test_results.xlsx` | AI vs ANFIS karşılaştırma (PFAZ12 stat tests'ten Sprint 17 BUG-129 fix'i ile türetildi) |
| `robustness_summary.xlsx` | `outputs/trained_models/robustness_summary.xlsx` | **20 model noise_sensitivity aggregat** (PFAZ12 Sprint 17 BUG-130 aggregator) |

### Monte Carlo (PFAZ9)

| Dosya | Kaynak Yol | İçerik |
|-------|-----------|--------|
| `AAA2_Complete_MM.xlsx` | `outputs/aaa2_results/AAA2_Complete_MM.xlsx` | MM için 267 nükle × top-50 model Monte Carlo (95% CI) |
| `AAA2_Complete_QM.xlsx` | `outputs/aaa2_results/AAA2_Complete_QM.xlsx` | QM için 267 nükle × top-50 model Monte Carlo (95% CI) |

## Snapshot Dışında Kalan Bazı Önemli Veriler

Boyut nedeniyle bu snapshot'a alınmadı, ama tez için gerekirse buradan alın:

| İçerik | Yol |
|--------|-----|
| 193 görselleştirme PNG/HTML | `outputs/visualizations/` (PFAZ8) |
| Generalization analizi Excel | `outputs/unknown_predictions/generalization_analysis/Generalization_Analysis.xlsx` |
| Per-model robustness CSV | `outputs/trained_models/robustness/{model}/noise_sensitivity.csv` |
| Tüm trained models PKL | `outputs/trained_models/{dataset}/{model_type}/{config}/model_*.pkl` |
| Pipeline runtime logs | `nucdatav2-truba/logs/main_20260521_*.log` |
| Sensitivity analysis tornado | `outputs/reports/sensitivity_analysis/tornado_diagram.png` |
| Nuclear pattern analizi | `outputs/advanced_analytics/nuclear_patterns/` |

## Bu Klasörü Nasıl Kullan?

### Tez §4 (Bulgular) için
1. **R² tablosu**: `THESIS_COMPLETE_RESULTS.xlsx` → sheet "Tüm_Sonuçlar"
2. **En iyi modeller**: `final_summary.json` → "best_models" alanı
3. **Ensemble karşılaştırma**: `comprehensive_report.json` → "results" dict
4. **Bootstrap CI tablosu**: `bootstrap_ci_results.xlsx` → "Model_Performance" sheet

### Tez §5 (Tartışma) için
1. **AutoML değer katma**: `automl_summary.json` → before/after R² farkları
2. **MM vs QM asimetrisi**: `comprehensive_report.json` (QM R²=0.89, MM R²=-3.18)
3. **İstatistiksel anlamlılık**: `pfaz12_statistical_tests.xlsx` (ANOVA p=0.0015)
4. **ANFIS zayıflığı**: `bootstrap_ci_results.xlsx` (ANFIS CI negatif bölgede)

### Tez §3 (Yöntem) için
1. **Generalization analizi**: `tez-yazim-not-defteri.md` Sprint 17 bölümü
2. **Robustness**: `robustness_summary.xlsx` → noise_sensitivity etkisi

### LaTeX Derleme
```bash
cd thesis/_data_snapshot/2026-05-21/chapters
# pdflatex kurulu ise (manuel):
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

`pdflatex` kurulu değilse: MiKTeX (https://miktex.org) veya TeX Live kur.

## Snapshot'ı Yenilemek

Pipeline'da değişiklik yapıldıktan sonra snapshot'ı yenilemek için yeni dizin oluştur:
`thesis/_data_snapshot/YYYY-MM-DD/` ve dosyaları yeniden kopyala. Eski snapshot'ları
silme; tez history için saklı kalsın.

## Sprint 17 Düzeltme Etkisi

Bu snapshot **Sprint 17 sonrası** durumu yansıtır. Önceki run'larda (Sprint 16 ve öncesi):
- `Unknown_Nuclei_Results.xlsx` 0 satır içeriyordu (BUG-123: PFAZ4 0 model)
- `comprehensive_report.json` MM için "0 common nuclei" hatası (BUG-127)
- `paired_test_results.xlsx` üretilmiyordu (BUG-129)
- `robustness_summary.xlsx` üretilmiyordu (BUG-130)
- `bootstrap_ci_results.xlsx` sadece Model_Comparison sheet'i (BUG-128)
- `automl_improvement_report.xlsx` 'Summary' sheet eksikti (BUG-125)
- Tez chapter'ları %25 placeholder ile yazılıyordu (read=7, fallback=4)

Sprint 17 fixleri (BUG-123..131 + 125b): Detaylar `../../../docs/thesis-toolkit/pipeline-hatalari.md`.

---

**Snapshot kurucu:** Sprint 17 final | 2026-05-21
**Tez teslim hedefi:** 22 Mayıs 2026
