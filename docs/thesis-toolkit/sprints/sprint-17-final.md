# Sprint 17 — Final Rapor
## PFAZ4/7/8/10/12/13 Lokal Entegrasyon + Tez Yazım Altyapısı

> **Sprint dönemi:** 2026-05-21 (Lokal çalıştırma)
> **Önceki sprint:** Sprint 16 (son kod sprint'i, BUG-109/110)
> **Sonraki sprint:** Sprint 18-mini (AutoML multiseed, isteğe bağlı)
> **Tez teslim:** 22 Mayıs 2026 — Yol α aktif
> **Durum:** TAMAMLANDI

---

## Özet

Sprint 17, TRUBA'da üretilen çıktıların (Job1: 360 dataset, Job2: 6615 PKL + 61283 metrics)
lokal ortamda tez için kullanılabilir hale getirilmesine odaklandı. Toplam **21 BUG** kapatıldı
(BUG-111..131 + BUG-125b). Tez yazım altyapısı (THESIS-RESEARCH-NOTES.md, agent sistem,
skill dosyaları, Bölüm 1-2 taslakları) Claude Code Opus 4.7 ile oluşturuldu.

**Ana kazanım:** PFAZ10 `read=11, fallback=0` — tüm tez veri okumaları gerçek veriye bağlandı.

---

## BUG Özeti

### Grup 1 — PFAZ10 path fix'leri (BUG-111..116)

| BUG | Başlık | Etki |
|---|---|---|
| BUG-111 | PFAZ10 bootstrap_ci yolu yanlış | ORTA |
| BUG-112 | PFAZ10 paired_test yolu yanlış | ORTA |
| BUG-113 | PFAZ10 robustness_summary yolu yanlış | DÜŞÜK |
| BUG-114 | PFAZ10 automl_summary yolu yanlış | ORTA |
| BUG-115 | PFAZ10 cross_model yolu yanlış | DÜŞÜK |
| BUG-116 | PFAZ10 visualization_report yolu yanlış | DÜŞÜK |

**Kök neden:** Sprint 15 output_dir yapısı değişti; PFAZ10 reader eski yolları hardcode tutuyordu.
**Fix:** `pfaz10_data_reader.py`'de tüm path referansları güncellendi.

### Grup 2 — Sprint 17 erken fix'ler (BUG-117..122)

| BUG | Başlık | Etki |
|---|---|---|
| BUG-117 | PFAZ3 r2_category UnboundLocalError | KRİTİK |
| BUG-118 | PFAZ13 target field eksik (dataset adından çıkar) | KRİTİK |
| BUG-119 | AutoMLRetrainingLoop target/dataset field eksik | ORTA |
| BUG-120 | target field eksik — modül 1 (aynı pattern) | DÜŞÜK |
| BUG-121 | target field eksik — modül 2 (aynı pattern) | DÜŞÜK |
| BUG-122 | target field eksik — modül 3 (aynı pattern) | DÜŞÜK |

**KURAL 45:** Yeni alan eklendiğinde aynı pattern'i kullanan tüm dosyaları tara.
**KURAL 46:** PFAZ13 kurtarma — PFAZ10'un fallback=0 olması için upstream fix şart.

### Grup 3 — PFAZ4/7/13 entegrasyon (BUG-123..127)

| BUG | Başlık | Etki |
|---|---|---|
| BUG-123 | PFAZ1 headerless CSV → PFAZ4/8/13 sıfır sonuç | **KRİTİK** |
| BUG-124 | PFAZ4 GeneralizationAnalyzer MultiIndex Excel | DÜŞÜK |
| BUG-125 | PFAZ13 AutoMLVisualizer sheet adı uyumsuzluğu | DÜŞÜK |
| BUG-125b | PFAZ10 read_automl fallback zinciri | DÜŞÜK |
| BUG-126 | PFAZ7 comprehensive_report.json eksik yol/format | ORTA |
| BUG-127 | PFAZ7 ensemble multi-dataset top-N → 0 common nuclei | **KRİTİK** |

**BUG-123 tezsel önemi:** PFAZ4 0 → **942** kombinasyon.
**BUG-127 tezsel önemi:** MM ensemble R²=-3.18 artık bir **keşif** (within-dataset top-N bulgusu).

### Grup 4 — PFAZ12 stats entegrasyonu (BUG-128..131)

| BUG | Başlık | Etki |
|---|---|---|
| BUG-128 | PFAZ12 bootstrap Summary+Model_Performance sheet eksik | ORTA |
| BUG-129 | PFAZ12 paired_test_results.xlsx üretilmiyordu | ORTA |
| BUG-130 | PFAZ2 robustness_summary.xlsx aggregator eksik | DÜŞÜK |
| BUG-131 | PFAZ12 stat tests API positional arg hatası | ORTA |

**Sonuç:** ANOVA p=0.0015 (anlamlı), Bootstrap CI, Wilcoxon — tümü gerçek veriye bağlandı.

---

## Yeni KURAL'lar (KURAL 43..50)

| KURAL | Özet |
|---|---|
| 43 | Path hatası görünce önce üreticiyi kontrol et, tüketiciyi değil |
| 44 | PFAZ10 data_reader fallback → upstream bug olduğunu düşün |
| 45 | Yeni alan eklendiğinde grep ile aynı pattern'i tüm dosyalarda ara |
| 46 | PFAZ13 kurtarma: target field her zaman dataset adından çıkarılabilir |
| 47 | Üretici-tüketici Excel format sözleşmesi: sheet adları değişirse consumer'a bildir |
| 48 | pandas MultiIndex sütunları Excel'e yazmadan flatten et |
| 49 | Ensemble için top-N seçimi multi-dataset'ten YAPMA; tek dataset içinden seç |
| 50 | Excel sheet adı uyumsuzluğunda consumer fallback tercih; alias zinciri tutarlı tut |

---

## Tez Yazım Altyapısı (Opus 4.7 ile oluşturulan)

### Yeni dosyalar

```
docs/thesis-toolkit/
  THESIS-RESEARCH-NOTES.md      (437 satır — canonical bilgi havuzu)
  THESIS-PLAN-v2.md             (375 satır — karar matrisi)
  HAKAN-HOCA-SORULAR.md         (130 satır)
  CLAUDE-CODE-ORCHESTRATION.md  (277 satır)
  UMBERTO-ECO-METODOLOJI.md     (257 satır)
  SUBMISSION-CHECKLIST.md       (339 satır)
  SCHEDULER-SETUP.md            (242 satır)
  guide/PARALLEL-AGENTS-SYSTEM.md (374 satır)
  agents/agent-A-phases-update.md  (194 satır)
  sprints/sprint-18-mini-automl-multiseed.md (666 satır)
  skills/academic-shield-v2.md      (312 satır)
  skills/academic-writing-pro-v2.md (464 satır)
  skills/humanizer-thesis-mode.md   (322 satır)

thesis/
  01-giris.md            (Bölüm 1 — SAÜ IEEE formatında)
  02-literatur-incelemesi-v2.md  (Bölüm 2 v2 — 8 yeni kaynak dahil)
  _data_snapshot/2026-05-21/     (donmuş tez veri arşivi)
```

### Snapshot Durumu (2026-05-21 04:46)

| Metrik | Değer |
|---|---|
| MM bireysel en iyi test R² | 0.783 (XGBoost XGB_030) |
| MM bireysel en iyi val R² | 0.838 |
| QM bireysel en iyi val R² | 0.914 (RF RF_012) |
| QM bireysel test R² | 0.231 (dağılım kayması!) |
| MM ensemble R² | -3.18 (within-dataset top-N bulgusu) |
| QM ensemble R² | 0.8886 (stacking_gbm_meta) |
| ANOVA p-değeri | 0.0015 (anlamlı) |
| PFAZ4 unknown predictions | 942 kombinasyon |
| AutoML AI iyileşme | 49/62 = %79 |
| AutoML ANFIS iyileşme | 8/16 = %50 |
| PFAZ10 read/fallback | 11/0 (tümü gerçek veri) |
| Visualizations | 193 PNG + 68 HTML |

---

## Sonraki Adımlar

- [ ] `thesis-batch1-prep.patch` → git am ile thesis-batch-merge branch'e uygula
- [ ] `thesis-batch2-full.patch` (bu sprint + agent sistem) → git am ile uygula
- [ ] VS Code Claude Code paneli → MASTER PROMPT yapıştır → otonom çalıştır
- [ ] Sprint 18-mini (opsiyonel): multiseed seed 42/123/456, PFAZ13 + PFAZ6/8/10

---

*Sprint 17 Final Rapor | 2026-05-21 | BUG-111..131 + KURAL 43..50 | Yol α aktif*
