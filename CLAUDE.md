# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Nuclear physics AI research project predicting nuclear **magnetic moments (MM)** and **quadrupole moments (QM)** for 267 nuclei using ML models (RF, GBM, XGBoost, DNN, BNN, PINN) and ANFIS. The pipeline consists of 13 numbered phases called **PFAZ 0–13** (PFAZ 11 is intentionally skipped/disabled).

Primary data source: `data/aaa2.txt` — 267 nuclei with 44+ engineered features.

## Common Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run a single phase
python main.py --pfaz 1 --mode run

# Resume an interrupted phase
python main.py --pfaz 1 --mode resume

# Skip a phase (use cached results)
python main.py --pfaz 1 --mode pass

# Update outputs of a completed phase
python main.py --pfaz 1 --mode update

# Run all phases sequentially
python main.py --run-all

# Interactive mode (guided phase selection)
python main.py --interactive

# Single nucleus prediction (Z and N minimum)
python main.py --predict "Z=26 N=30 A=56"
```

To force re-run a phase that already shows `completed` or `failed`, edit `pfaz_status.json` and set its `status` to `"pending"`.

## Utility Scripts

```bash
python scripts/health_check.py            # Verify imports, data files, and PFAZ module availability
python scripts/check_pfaz_completeness.py # Check each phase's expected output files exist
python scripts/log_parser.py              # Parse logs/main_*.log for errors and warnings
```

## Testing

```bash
pytest tests/test_smoke -v              # Quick sanity checks (~seconds)
pytest tests/test_units -v              # Unit tests
pytest tests/test_integration -v        # Multi-component tests
pytest tests/ -v --cov                  # Full suite with coverage
pytest tests/ -m "not slow" -v          # Skip slow tests
pytest tests/test_smoke/test_basic_smoke.py::test_config_file_valid_json -v  # Single test
```

Test markers: `smoke`, `unit`, `integration`, `system`, `slow`.

## Architecture: PFAZ Pipeline

Phases run sequentially. Each phase reads outputs from prior phases. Status is tracked in `pfaz_status.json` (states: `pending` / `running` / `completed` / `failed` / `skipped`).

| Phase | Module | Primary Class | Purpose |
|-------|--------|---------------|---------|
| PFAZ 1 | `pfaz01_dataset_generation/` | `DatasetGenerationPipelineV2` | Load `aaa2.txt`, engineer features (SEMF, Woods-Saxon, Nilsson, Shell models), apply anomaly detection and SHAP-based selection, export **848 datasets** in CSV/Excel/MAT formats |
| PFAZ 2 | `pfaz02_ai_training/` | `ParallelAITrainer` | Train 6 model types × 50 configs each in parallel; 5-fold CV; GPU optional |
| PFAZ 3 | `pfaz03_anfis_training/` | `ANFISParallelTrainerV2` | Real TakagiSugeno ANFIS (8 configs: Grid/SubClust × Gauss/Bell/Tri/Trap); hybrid LSE+L-BFGS-B; adaptive n_mfs; MATLAB optional (Python fallback) |
| PFAZ 4 | `pfaz04_unknown_predictions/` | `UnknownNucleiPredictor` | Predict MM/QM for nuclei outside training set (top-25 models); single nucleus via `SingleNucleusPredictor`; 95% CI; `GeneralizationAnalyzer` |
| PFAZ 5 | `pfaz05_cross_model/` | `CrossModelEvaluator` | PKL model + test.csv prediction; Good (R²>0.90) / Medium / Fair classification; `MASTER_CROSS_MODEL_REPORT.xlsx` |
| PFAZ 6 | `pfaz06_final_reporting/` | `ComprehensiveExcelReporter` | 18-sheet Excel (95k AI + 5.5k ANFIS rows); LaTeX; anomaly vs NoAnomaly; `ExcelStandardizer` |
| PFAZ 7 | `pfaz07_ensemble/` | `EnsemblePipeline` | Voting (simple/weighted) and stacking (ridge, lasso, RF, GBM, MLP) ensembles |
| PFAZ 8 | `pfaz08_visualization/` | `VisualizationSystem` | Two-pass: pass 1 standard (PFAZ6 data), pass 2 supplemental (PFAZ9/12/13 — MC9/ST12/AM13 graphs) |
| PFAZ 9 | `pfaz09_aaa2_monte_carlo/` | `MonteCarloSimulationSystem` | Top-50 models × 267 nuclei; per-model feature set from metadata; 95% CI |
| PFAZ 10 | `pfaz10_thesis_compilation/` | `ThesisCompilationSystem` | 11 chapters + 2 appendices; TR/EN abstract; PFAZ12/13 content; `compile.bat`; `compile_pdf=False` default |
| PFAZ 11 | `pfaz11_production/` | — | **Disabled by design** — web interface / API / Docker (skipped) |
| PFAZ 12 | `pfaz12_advanced_analytics/` | `StatisticalTestingSuite` | Paired t-test, Wilcoxon, Friedman, Bootstrap (n=5000); `NuclearPatternAnalyzer`; sensitivity analysis |
| PFAZ 13 | `pfaz13_automl/` | `AutoMLRetrainingLoop` | Optuna (TPE+MedianPruner); retrain low-R² models; `automl_improvement_report.xlsx` |

## Key Data Flow

```
aaa2.txt (267 nuclei, 44 features)
  → PFAZ 1: 848 datasets (train/val/test splits, CSV/Excel/MAT)
  → PFAZ 2: trained_models/ (AI)
  → PFAZ 3: anfis_models/ (ANFIS)
  → PFAZ 4: unknown_predictions/ (with uncertainty)
  → PFAZ 5: cross_model_analysis/
  → PFAZ 6: reports/ (Excel 18-sheet, LaTeX)
  → PFAZ 7: ensemble_results/
  → PFAZ 8: visualizations/
  → PFAZ 9: aaa2_results/ (Monte Carlo)
  → PFAZ 10: thesis/
```

Dataset variants encode: `{target}_{size}_{scenario}_{feature_set}_{scaling}_{sampling}[_NoAnomaly]`
- Targets: MM, QM, Beta_2, MM_QM
- Sizes: 75, 100, 150, 200, ALL(197) — sizes ≤100 only produce S70 + Basic/Standard feature sets
- Scenarios: S70 (70/15/15 split), S80 (80/10/10 split)
- NoAnomaly variants: only for 150/200/ALL sizes (IQR threshold=3.0)

## Configuration

`config.json` — central config for all phases including hyperparameters, paths, CV folds, GPU flags, and per-target thresholds.

`pfaz_status.json` — auto-managed status file; edit manually only to force re-runs (set `status` to `"pending"`).

## Module Layout

```
pfaz_modules/pfaz{01-13}_*/          # Phase modules
core_modules/                        # Shared utilities (constants, progress, anomaly detection)
analysis_modules/                    # Interpretability, robustness, real-data integration
visualization_modules/               # Plot integration helpers
physics_modules/                     # Shell model calculations (SEMF, Woods-Saxon, Nilsson)
utils/warning_tracker.py             # Pipeline-wide WARNING/ERROR tracker (singleton: get_tracker())
scripts/                             # Developer utilities (health_check, log_parser, etc.)
data/aaa2.txt                        # Primary dataset
logs/main_*.log                      # Rotating logs (200 MB × 5 files)
outputs/pipeline_warnings.json       # Real-time warning accumulator
outputs/generated_datasets/          # 848 datasets (CSV/XLSX/MAT + metadata.json each)
outputs/trained_models/              # {dataset}/{model_type}/{config}/model_*.pkl + metrics_*.json
outputs/anfis_models/                # {dataset}/{config}/model_*.pkl + metrics_*.json
outputs/reports/THESIS_COMPLETE_RESULTS_*.xlsx
outputs/visualizations/              # Standard + supplemental/ (MC9/ST12/AM13)
outputs/thesis/                      # LaTeX + compile.bat
```

## GRAPHIFY — Her Sohbette Otomatik (kullanici talimati 2026-06-07)

- **Oturum basi:** `graphify-out/` tazeligini kontrol et (mtime vs son commit). "Nerede / neye bagli / drift" sorularinda ONCE grafigi sorgula, grep'ten once.
- **Her commit/branch ONCESI:** `graphify update .` calistir (AST, LLM'siz, bedava). Post-commit + post-checkout hook'lari KURULU (2026-06-07) — commit sonrasi otomatik rebuild; yine de commit oncesi guncelle.
- **EN AZ TOKEN kurali:** graphify-out'a bakarken en ucuz yeterli kaynagi sec:
  1. ONCE `graphify explain "X"` / `graphify path "A" "B"` CLI (birkac satir doner, en dusuk token).
  2. GRAPH_REPORT.md sadece gerekirse, PARCA parca (offset/limit).
  3. graph.json (5 MB) / graph.svg (16 MB) ASLA Read ile dokulmez (svg kullanici icin gorsel, benim icin degil).

## BUG-133: output_dir Is Intentionally Outside the Project Tree

**KASITLI TASARIM — config degistirme, TRUBA akisini bozar.**

`config.json` icinde iki yerde `output_dir` tanimlidir:
- `paths.output_dir` (satir 266): `C:\Users\Hakan Yakut\Desktop\ahmet\hpcv1_outputs`
- `output_dir` (satir 297, kok duzey): ayni mutlak yol

Bu yol **proje dizini DISINDA**dir. Bu kasitlidir:
- TRUBA ARF kümesinde job ciktilari `/arf/scratch/...` gibi harici bir scratch dizinine yazilir.
- Lokalde o scratch dizini `hpcv1_outputs/` olarak `nucdatav2-truba/`'nin USTUNDE (`Desktop/ahmet/`) baglidir.
- Proje-ici `outputs/` dizini bu konumun **senkron kopyasi veya sembolik linki** olabilir; bos gorunmesi normaldir.

**Agent'lar icin kural (KURAL 78 — BUG-133):**
- `outputs/` proje icinde bos veya eksik gorunuyorsa bunu hata sayma.
- Gercek cikti dosyalari `C:\Users\Hakan Yakut\Desktop\ahmet\hpcv1_outputs\` altindadir.
  Ornegin: `hpcv1_outputs\generated_datasets\`, `hpcv1_outputs\trained_models\` vb.
- Dosya varligini kontrol ederken `hpcv1_outputs\` konumuna bak, `outputs\` konumuna degil.
- `main.py` satir 327-329: `output_dir` mutlak ise oldugu gibi kullanir, goreceli ise proje kokundeki `outputs/`'e donusturur.

**Ne yapilmamali:**
- `output_dir`'i goreceli yola cevirmek (TRUBA submit kiri — TRUBA'da bu yol gecersiz olur).
- `outputs/` bos diye PFAZ fazlarini basarisiz sayip tekrar calistirmak.
- Veri tasima veya config degisikligi yapmak (riskli, onaylanmamis).

## Critical Coding Rules

- **No emoji/Unicode in log messages** — Windows console encoding; use ASCII only (`[OK]` not `✓`)
- **Always use `pathlib.Path`** — no hardcoded paths, no Linux `/mnt/...` paths
- **Wrap every optional module call in `try/except Exception`** and call `get_tracker().warn(...)` on failure
- **`_AVAILABLE` flag pattern** — each phase `__init__.py` wraps optional imports in `try/except` and exports a `MODULE_NAME_AVAILABLE` bool; callers must check this flag before using the class
- **DNN minimum samples**: `DNN_MIN_SAMPLES = 80` — raise ValueError to skip, not warning to continue
- **Document every change** in `PFAZ_DEVELOPMENT_NOTES.md` under the relevant PFAZ section

## Reference Files (Most Up-to-Date)

1. `PFAZ_DEVELOPMENT_NOTES.md` — per-phase change log (most comprehensive)
2. `PIPELINE_STATUS_REPORT.md` — current runtime status per phase (last run: 2026-04-21)
3. `QA_WIRING_REPORT.md` — which optional modules are wired vs. pending vs. deleted
4. `QA_PROJECT_STATUS_REPORT.md` — QA audit summary
5. `VISUALIZATIONS_INDEX.md` — all plot outputs catalog

## System Requirements

- Python 3.8+, RAM ≥ 16 GB, Disk ≥ 50 GB
- CUDA 11.0+ and GPU ≥ 8 GB VRAM (optional, for PFAZ 2/3 acceleration)
- MATLAB engine (optional, for native ANFIS in PFAZ 3; Python fallback exists)

---

## Sprint 15 Scope Changes (2026-05-20)

**KAPSAMLI DEGISIKLIK:** TRUBA Job2 timeout krizi sonrasi veri-bazli kucultme. Detaylar `docs/thesis-toolkit/sprints/sprint-15-truba-kriz-ve-iyilestirme.md`.

### Active Models
**Eski:** RF, GBM, XGBoost, DNN, BNN, PINN (belgede) / RF, XGBoost, LightGBM, CatBoost, SVR, DNN (kodda otomatik)
**Yeni (Sprint 15+):** **Sadece RF + XGBoost** (config.json -> pfaz02.model_types)

### Dataset Scope
**Eski:** 848-1468 dataset (24 FS × 2 senaryo × 3 scaling × 2 anomaly × 4 boyut × 2 sampling)
**Yeni:** **36 dataset** (9 FS × 1 senaryo S80 × 1 anomaly vanilla × 1 scaling NoScaling × 2 boyut 150+ALL × 2 sampling)

### Config Count
**Eski:** 50 (training_configs_50.json)
**Yeni:** **20** (training_configs_20.json -- top RF/XGB)

### Tahmini Sure
**Eski:** Job1: 2-3h | Job2: 14-27h | Job3: 7-15h | Job4: 2-3h | Toplam: 25-48h
**Yeni:** Job1: 5dk | Job2+3 (RF+XGB+ANFIS): ~1h | Job4 (PFAZ4-12): ~30dk | **Toplam: ~2h**

### Yeni BUG'lar
BUG-101..108 (Sprint 15 fix), BUG-109/110 (Sprint 17 ertelendi). Detaylar `pipeline-hatalari.md`.

### Yeni KURAL'lar
KURAL 34..40. Detaylar `claude-hatalarim-ve-dersler.md`.

### Sprint 15 Tezsel Bulgular (10 niceliksel)
Detaylar `tez-yazim-not-defteri.md` Sprint 15 eki. Ana iki bulgu:
- **B2E (Beta_2) ve Spin (S) feature'lari kritik** -- iceren setler test_R²>0.3, icermeyenler <0
- **Anomali cikarmak performansi DUSURUR** (vanilla 728 model >0.8, NoAnomaly 55 -- 13× fark)

### Tez Cercevesi Degisikligi
**Eski:** "R²>0.96 yuksek dogruluk"
**Yeni:** "Feature secimi belirleyici + kucuk-veri sinirlari" (R² max gozlemlenen ~0.92, R²>0.85 alt bolge literatur kiyasinda rekabetci)

---

## Sprint 16 -- SON SPRINT (2026-05-20)

**Bu son sprint.** Sprint 16'da geriye kalan iki BUG kapatildi, tum testler gecti, TRUBA submit'e hazir.

### Yapilanlar
- **BUG-109 dokumante** (kasitli tasarim karari, kod yorum eklendi, refactor yok)
- **BUG-110 fix** (ExcelStandardizer `utils/`'e tasindi, PFAZ6 -> stub, dairesel import kirildi)
- **KURAL 41-42** eklendi (sprint atlamama, kapsamli QA tanimi)
- **Sprint 15 audit raporu** yazildi (`docs/thesis-toolkit/SPRINT15_AUDIT_REPORT.md`)
- **TRUBA submit checklist** olusturuldu (`docs/thesis-toolkit/TRUBA_SUBMIT_CHECKLIST.md`)

### Tum BUG Durumu
- BUG-1..110: hepsi DUZELTILDI veya dokumante edildi
- **Sprint 17 yapildi (2026-05-20/21):** BUG-118..131 (PFAZ7/PFAZ13 entegrasyonu, headerless CSV uyumu)
- Sprint 18+ yok
- Tez teslim sonrasi opsiyonel iyilestirmeler `tez-yazim-not-defteri.md`'de

### Bu Sprint'ten Sonra Ne Var?
Sadece TRUBA submit + tez metnine veri entegrasyonu. Detay: `TRUBA_SUBMIT_CHECKLIST.md`.

Tahmini sure: ~2 saat TRUBA + 1 gun tez metni guncelleme = 22 Mayis teslime hazir.

---

## Sprint 17 — Tam Pipeline Restorasyon (2026-05-21)

**Bağlam:** TRUBA çıktıları lokalde işlenirken PFAZ4 0 model üretiyordu, PFAZ7 ensemble
hesaplayamıyordu, PFAZ10 tez chapter'ları %25 placeholder ile yazıyordu. Sprint 17 sonu
HEPSI DUZELDI.

### Sonuçlar (TRUBA submit gerekmez)
- PFAZ4: **942 model-dataset kombinasyonu**
- PFAZ7: QM ensemble stacking_gbm_meta **R²=0.8886**, MM ensemble hesaplandı
- PFAZ12: **ANOVA p=0.0015 anlamlı**, bootstrap CI + paired test + robustness aggregat
- PFAZ13: **AI=62 model optimize (49 iyileşti), ANFIS=16 (8 iyileşti)**
- PFAZ10: **read=11 / fallback=0** (Sprint 16 sonu: read=7/fallback=4)

### Yeni BUG'lar (Sprint 17, hepsi KAPATILDI)
- BUG-123: PFAZ1 headerless CSV → metadata.json kullanımı (PFAZ4/7/8/13)
- BUG-124: PFAZ4 GeneralizationAnalyzer MultiIndex Excel
- BUG-125 + 125b: PFAZ13 AutoMLVisualizer sheet adı uyumsuzluğu
- BUG-126: PFAZ7 comprehensive_report.json eksik yol/format
- BUG-127: PFAZ7 ensemble dataset bazlı top-N (BÜYÜK katkı: MM artık çalışıyor)
- BUG-128: PFAZ12 bootstrap Summary + Model_Performance sheet
- BUG-129: PFAZ12 paired_test_results.xlsx üretimi
- BUG-130: PFAZ2 robustness_summary.xlsx aggregator
- BUG-131: PFAZ12 stat tests API çağrı düzeltmesi

Detaylar `docs/thesis-toolkit/pipeline-hatalari.md`.

### Yeni KURAL'lar
- KURAL 47: Üretici-tüketici fazlar arasındaki dosya formatı sözleşmesini tek noktada belgele
- KURAL 48: pandas MultiIndex sütunları Excel'e yazmadan flatten et

Detaylar `docs/thesis-toolkit/claude-hatalarim-ve-dersler.md`.

### TRUBA Tekrar Çalıştırma Gerekmez

Tüm Sprint 17 fixleri **lokalde TRUBA çıktıları üzerinde** uygulandı. PFAZ1
(generated_datasets) ve PFAZ2 (trained_models) orijinal TRUBA Job2/3 çıktıları;
Sprint 17 fixleri sadece tüketici fazları (PFAZ4/7/8/10/12/13) etkiledi. Tez verilerinin
hepsi mevcut ve gerçek.

TRUBA'da YENİDEN ÇALIŞTIRMA SADECE şu durumda:
- PFAZ1 dataset üretimi (feature set/scaling) değiştirilecekse
- PFAZ2/3 hyperparameter aralığı değiştirilecekse

**Sprint 17 sonrası: Tez yazımına hazır.** Manuel adımlar:
1. `outputs/thesis/compile.bat` ile PDF derle (pdflatex kur)
2. chapter1-6 tex dosyalarını gözden geçir
3. chapter2 (literatür) tezsel kaynakları ekle

---

## Sprint 18 + Pre-Teslim BUG Temizliği (2026-06-01)

**Bağlam:** docs/thesis-toolkit 7-tema reorganizasyonu, graphify bilgi grafiği regen, ve 12 aktif BUG'ın sprint öncesi kapatılması. Detay: `docs/thesis-toolkit/07-reports/SESSION-CHANGELOG-2026-06-01.md`.

### Sonuçlar
- **Çözülebilir kod-hatası BUG'ı kalmadı.** 169 BUG'tan tüm aktif kod hataları kapatıldı; geriye yalnızca veri/tasarım sınırı kategori-B durumlar (dokümante).
- Canlı doğrulama: PFAZ4/8/9/10/12 `--mode update` exit 0, çıktılar fiziksel kanıtla teyit edildi.

### Kapatılan kritik BUG'lar
- **BUG-171 (KRİTİK):** PFAZ12 bootstrap nan/inf → sahte "significant=True". Fix: nan/inf guard + score-level bootstrap. Tezsel yanlış-istatistik riski giderildi.
- **BUG-132:** PFAZ12 band_analysis NUCLEUS şema → nuclear_band_analysis.xlsx üretiliyor.
- **BUG-170:** PFAZ12 Friedman 2-model guard; ANOVA p=0,0015 çalışıyor.
- **BUG-172:** PFAZ10 read_automl AI_Summary fallback.
- **BUG-138:** PFAZ4 NUCLEUS gerçek isim (14.779/211).
- **BUG-168:** PFAZ8 3 viz klasörü sütun-normalizasyonu (BUG-42 patern).
- **BUG-139:** matplotlib mathtext cases → substack.
- **tables/:** PFAZ10 standalone .tex üretimi.
- **monte_carlo (BUG-169):** legacy yol supersede; gerçek MC AAA2_Complete_{MM,QM}.xlsx'te.

### Dokümante (kod hatası değil)
- **BUG-133:** config output_dir parent hpcv1_outputs (TRUBA scratch) — kasıtlı (yukarıda).
- **BUG-136:** sayım sözlüğü tezde mevcut (§3.3.4), canlı doğrulandı.
- **BUG-169 kalan → KATEGORİ-B KAPANDI (2026-06-01):** Ampirik teşhis 2 gizli bug ortaya çıkardı: **BUG-175** (isotope_chain `sep='\t'` → IsoChain_Detail 131 satır), **BUG-174** (automl Sprint17 format → master AutoML sheet'leri). 6 vestigial/veri-sınırı klasör dokümante (isotope_chains viz = odd-odd fizik sınırı; gerçek veri master xlsx'lerde). Aralık BUG-001..175.

### Önemli: Monte Carlo Belirsizlik Verisi
Tezsel MC belirsizliği `outputs/aaa2_results/AAA2_Complete_{MM,QM}.xlsx` içindedir (Uncertainty + Ensemble_Std_Pred + PerModel_Top25). Legacy `monte_carlo_analysis/` yolu supersede edildi — kullanılmaz.

### Süreç Kazanımları
- `docs/thesis-toolkit/05-checklists/SPRINT-SONU-QA-CHECKLIST.md` — her sprint sonu uygulanır.
- graphify bilgi grafiği güncel; `graphify-out/architecture-thesis.svg` tez mimari figürü.

**Sprint 18 sonrası: pipeline tez teslimine hazır.** Aktif kod BUG'ı yok.
