# Master Doğrulama Raporu — GÖREV 0 Başarılı Model Envanteri

**Tarih:** 2026-06-03 | **Yürüten:** nuclear-data-physicist (master, ana shell doğrulama)
**Durum:** KURAL 29 — hiçbir eğitim/commit yapılmadı; yalnızca okuma + analiz + envanter.

---

## 1. Yapılan iş
- `metric-recomputer` (Haiku) GÖREV 0 envanterini üretti: `basarili-model-envanteri.xlsx`
  + `model-inventory-flat.csv` (880 AI + 1225 ANFIS = 2105 kayıt, glob+pandas, ND-PATTERN-11).
- Master ana shell'de doğruladı; **iki kritik metodolojik bulgu** ortaya çıktı (aşağıda).
- CV-kanonik envanter üretildi: `basarili-model-envanteri-CV.xlsx` + `model-inventory-cv-canonical.csv`.

## 2. KRİTİK BULGU A — Saklı `val_r2` ≠ PKL yeniden-tahmini (kaydedilen model mutasyona uğramış)
**Kanıt (sklearn-bağımsız, hem 1.7.2 hem sabitlenmiş 1.5.2'de aynı):**
- QM RF_008: saklı val=0.7354, PKL ile val.xlsx yeniden-tahmini=**0.9378**. test eşleşiyor (0.896≈0.879).
- MM 9/9 örnek: saklı val≈0.51, yeniden-tahmin≈0.84–0.94; test eşleşiyor.

**Kök neden (kod, `parallel_ai_trainer.py`):** Pipeline önce train-only modelle held-out val'i
ölçüp `metrics_*.json`'a yazar (honest val), SONRA train+val'i birleştirir (L1469-1480 CV) ve
RobustnessTester (L2300+) aynı model nesnesini mutasyona uğratır; **kaydedilen PKL bu deployment
modelidir** (val'i görmüş). Bu yüzden PKL ile val yeniden-tahmini in-sample → şişer. test refit'e
girmediği için eşleşir.

**SONUÇ (tez için kritik):** Tutarlılık denetimi **saklı metriklerle** yapılır. Kaydedilen PKL ile
`val.xlsx` yeniden-tahmini val denetimi için GEÇERSİZDİR (test yeniden-tahmini geçerli). Çürütülen
ara-hipotez: "sklearn 1.5.2→1.7.2 sürüm-drift'i" — sabitlenmiş venv ile **çürütüldü** (aynı uyumsuzluk).

## 3. KRİTİK BULGU B — Tek 15-noktalı val/test istatistiksel olarak kırılgan
- val/test = 15 nokta. CV (3-fold, train+val): QM RF_008 r2_test_mean=**0.404 ± 0.271**.
- Tek-split R² ±0.27 oynuyor → "tutarlı/tutarsız" tek val skoruna bağlanamaz.
- **Çözüm:** Tutarlılık ölçütü = CV `r2_test_mean ± std` (saklı `cv_results_*.json`'dan), tek val değil.

## 4. CV-kanonik tutarlılık ölçütü (savunulabilir)
TUTARLI ⟺ `cv_r2_test_mean ≥ 0.50` ∧ `(train_r2 − cv_mean) < 0.25` ∧ `|test_r2 − cv_mean| ≤ cv_std + 0.10`.

> ⚠️ **KAPSAM:** Bu tablo SADECE AI ağaç modellerini (RF/XGB/GBM) kapsar. ANFIS ayrı koldur ve
> aşağıdaki ANFIS notuna bakılmalıdır — QM'de tutarlı ANFIS modelleri VARDIR.

| Hedef (AI ağaç) | CV'li model | TUTARLI | En iyi cv_test_mean |
|-------|------------|---------|---------------------|
| MM | 237 | **8** | 0.612 (XGBoost / AZS / NoScaling; train 0.81 / CV 0.61 / test 0.76) |
| QM | 145 | **0** | — |

- **QM (AI ağaç) = 0** iki bağımsız yoldan (gevşek stored-val ve dürüst CV) teyit. Ağaç modelleri
  QM'i CV-tutarlı düzeyde öğrenemiyor — artefakt değil.
- ⛔ **DÜZELTME (2026-06-03):** "QM = hiç tutarlı model yok" YANLIŞ olur. **ANFIS'te tutarlı QM
  modelleri VAR** (gerçek per-model metrics, dedup 482 — `anfis-gercek-envanteri.csv`):
  **bell** (A-Z-SPIN, test≈0.64) ve **gaussian** (Z-β2-magic-SPIN, test≈0.636; AZB2EMCS gaussian
  test≈0.54). Doğru manşet: **"QM ağaçta 0 CV-tutarlı, ANFIS'te tutarlı var (bell+gaussian, test 0.54–0.64)."**
- MM gevşek-val'de 28 → dürüst CV'de **8** (daha katı, savunulabilir).
- Nüans: MM en iyi genelleme **AZS** (A,Z,SPIN; B2E içermez). Sprint 15 "B2E+S kritik" notu MM için
  yeniden değerlendirilmeli (B2E ağırlıklı setler CV'de tepe değil).

## 5. Diğer doğrulanmış gerçekler
- **PKL eksikliği bug değil (Kemal teyidi + kod L106):** `val_R2 < 0.5` modeller PKL kaydetmez
  (Poor<0.5/Failed<0). 364/880 PKL = eşiği geçenler.
- **Provenance (zaman damgası):** PFAZ1-3 = TRUBA 2026-05-20 (sklearn 1.5.2); PFAZ4-13 (aaa2_results,
  automl, advanced_analytics, reports) = LOCAL 2026-06-01 (sklearn 1.7.2). Local PFAZ4+ tahminleri
  TRUBA 1.5.2 PKL'lerini yüklemiş — fakat PKL'ler deterministik; küçük-set R² yorumunda dikkat.
- **ANFIS:** ⛔ DÜZELTİLDİ — `anfis_training_summary.json`'daki "1224/1225 success:false" BAYAT
  (TRUBA `/arf/scratch` yol hatası). Gerçek per-model `metrics_*.json` taranınca **482 dedup model**
  eğitilmiş; MF = gaussian(464)+bell(114). Katı-tutarlı QM/MM ANFIS modelleri var (yukarıdaki §4 notu,
  `anfis-gercek-envanteri.csv`). Özet JSON'a güvenme → per-model tara (ND-PATTERN-13).

## 6. Diagnostician notu (düzeltme)
`nucleus-diagnostician` residual analizini deployment-PKL + val.xlsx ile yaptı → **mutlak val R²/residual
sayıları in-sample (val'i görmüş model) ve güvenilmez.** Niteliksel fizik (zor bölgeler: Lu/Tm lantanidler,
N=87 işaret anomalisi, Z=79 Au extrapolasyon, GM-quenching) sürümden/mutasyondan bağımsız geçerli.
Mutlak residual gerekiyorsa train-only modelle yeniden hesaplanmalı.

## 7. Strateji temeli
- **QM (AI ağaç):** dürüst kanıt = ağaç modelinde CV-tutarlı yok (en iyi CV<0.5). → GÖREV 0-B
  (QM başarı-odaklı yeni dataset + gap-cezalı Optuna) **gerekçeli**. `.venv-sklearn152` honest retrain hazır.
- **QM (ANFIS):** tutarlı modeller VAR (bell+gaussian, test 0.54–0.64) → QM kolu **ANFIS öncelik**;
  ağaç tek seçenek değil. ANFIS pipeline fail kök-neden düzeltilince adil MF karşılaştırması yapılır.
- **MM:** 8 CV-tutarlı ağaç modeli (cv~0.6) + tutarlı ANFIS (gaussian, test≈0.76) tez sonuç bölümüne
  taşınabilir; yeni eğitim gerekmez.

## Üretilen dosyalar
- `basarili-model-envanteri.xlsx`, `model-inventory-flat.csv` (Haiku envanteri, stored-val temelli)
- `basarili-model-envanteri-CV.xlsx`, `model-inventory-cv-canonical.csv` (CV-kanonik, master)
- `scripts/build_cv_canonical_inventory.py`, `scripts/verify_stored_vs_repred.py`
- `qm-tutarsizlik-teshisi.md` (diagnostician; §6 uyarısıyla)
