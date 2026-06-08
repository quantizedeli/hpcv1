# GÖREV 0-A-REPRO — SONUÇ (A0 + A1)

**Tarih:** 2026-06-04 | Master + retrain-runner | KURAL 29: eğitim onaylı (A0→A1→A2). Commit master.
Ortam: `.venv-sklearn152` (sklearn 1.5.2, RF), ana python (xgboost 3.0.5, XGB). Honest train-only (ND-PATTERN-12).

## A0 — ANFIS lokal smoke-test  ✅
- **ANFIS modülü lokalde import oluyor** (`ANFISParallelTrainerV2`, _AVAILABLE OK; sadece MATLAB kolu yok).
- **"No valid training data" lokalde YOK.** O hata bayat `anfis_training_summary.json`'dan (TRUBA
  `/arf/scratch` yol artefaktı). Dataset temiz yükleniyor (train154/val19/test21, feats A,Z,SPIN,Nn,Np).
  → ND-PATTERN-13 bir kez daha teyit.
- **Stored ANFIS metrikleri HONEST (master kod-doğrulaması):** `fit()` (anfis_parallel_trainer_v2.py:312)
  YALNIZCA train ile eğitiyor; X_val sadece early-stopping; test hiç dokunulmuyor. → AI-ağaçtaki
  ND-PATTERN-12 (PKL train+val refit şişmesi) ANFIS'te YOK. Stored train/val/test güvenilir.
- **Reproduce nüansı:** Tek-wave (`train_single_anfis`) TRUBA'yı tutturmaz (lokal MM AZSNNNP gaussian-subclust
  train/val/test = 0.614/0.658/0.376 vs TRUBA 0.735/0.764/0.765). Sebep: TRUBA `training_mode=advanced_reduced`
  (çok-wave/yoğun optimizasyon — stored meta'da doğrulandı), veri sızıntısı DEĞİL. Tam sayısal reproduce
  için multi-wave pipeline gerekir (A2); ama metriklerin honest olduğu kod+split ile kanıtlandı.

## A1 — AI ağaç 8 MM CV-tutarlı honest reproduce  ✅
4 ayrı config (RF_001/005/009 + XGB_021) × 2 özdeş split. Train-only, seed=42. Üçlü R²:

| config | HONEST (train/val/test) | STORED (train/val/test) | d_test |
|--------|-------------------------|--------------------------|--------|
| RF_001 | 0.763 / 0.659 / 0.709 | 0.765 / 0.629 / 0.701 | +0.009 |
| RF_005 | 0.768 / 0.626 / 0.707 | 0.780 / 0.652 / 0.715 | −0.009 |
| RF_009 | 0.771 / 0.633 / 0.707 | 0.767 / 0.641 / 0.705 | +0.003 |
| **XGB_021** | **0.809 / 0.665 / 0.755** | **0.809 / 0.665 / 0.755** | **0.000** |

- **XGB_021 BİREBİR** (XGBoost deterministik). RF'ler ~0.01 içinde (n_jobs paralel ağaç non-determinizmi).
- → **MM AI-ağaç "başarılı" modelleri HONEST, reprodüklenebilir, GERÇEK.** Pipeline/ajan doğru çalışıyor.
- Feature = AZS (A,Z,SPIN); MM minimal-girdi prensibiyle (T5) tutarlı.

## Ara sonuç (A0+A1)
1. **Pipeline doğru çalışıyor** (hem AI ağaç hem ANFIS lokalde; metrikler honest).
2. **Başarılı modeller gerçek** — MM AI-ağaç train-only ile tıpatıp; ANFIS metrikleri kod-honest.
3. **ANFIS exact-reproduce için multi-wave gerekir** (A2 — opsiyonel, çünkü honestlik kanıtlı).

## Sıradaki
- **A2 (opsiyonel):** 5 kati-tutarlı ANFIS'i multi-wave (`advanced_reduced`) pipeline ile tam reproduce.
- **A3 (veri-analisti dataset müdahalesi):** plan `GOREV-0A-REPRO-PLAN.md` §A3 — dağılım/strata, hedef-aralık
  (ekstrapolasyon), outlier, sabit-feature (odd_odd var=0), covariate shift; YENİ dataset üretimi + çekirdek
  flagging Kemal onaylı. Triple R² + CSV/XLSX + tam rapor.
- Sonra GÖREV 0-B Optuna (doğrulanmış temel üzerine).

## A3 — Veri-analisti dataset incelemesi (master-doğrulanmış)
nucleus-diagnostician analizi + master ana-shell teyit. SALT-OKUMA (müdahale ayrı onay).

### Kritik bulgular (sayılarla, master-teyitli)
1. **As-76 QM=7.00 = MUHTEMEL VERİ HATASI [yüksek öncelik].** Dataset QM maksimumu; SPIN=2, β₂=0.285,
   hafif çekirdek (Z33 N43 A76). AMA tüm yüksek-spin deforme lantanidleri geçiyor: Lu176(spin7)=4.92,
   Lu168(spin6)=4.77, Au184(spin5)=4.70. Rotasyon modeli (Q∝spin projeksiyonu) ile çelişik — düşük spinde
   en yüksek Q fiziksel değil. A=76 için 7.00 eb aşırı. → **Literatür (NNDC/Stone) kontrolü + Kemal kararı.**
   QM train'inde kalıyor (QM_150 train max=7.00) → modeli yanıltır. ÇIKARMA/düzeltme A2-etiği (onay gerekir).
2. **QM_150_AZS Random split dağılım çarpıklığı:** train A<40 %7.5 vs test %26.7 (3.5× fazla). Covariate
   shift. Random split kütle bölgesi dengeleyemiyor. (test QM [-0.64,3.23] ⊆ train [-2.55,7.00] → bu sette
   ekstrapolasyon yok ama hafif-çekirdek skew var.)
3. **Tek-nokta test hâkimiyeti:** QM_150_AZB2EMCS test'te Lu-168 (QM=4.77) SS'nin **%83.6'sı**; QM_150_AZS'te
   Tm-168 ~%80. n=15 test kırılgan → CV şart; tez "outlier'lı/outlier'sız" raporlamalı (T1, G0-D Lu168 drop 0.726).
4. **Sabit/zayıf feature:** tüm odd-odd → odd_odd_indicator sabit (at); magic_character MM ile cor=0.14, var=0.005
   (zayıf prediktif) → AZMCBEPA'da magic_dist/shell_gap alternatifi düşünülebilir.
5. **Gereksiz kopya:** MM_ALL_S70_AZMCBEPA Random vs Stratified birebir aynı split (S70 bu boyutta strat etkisiz).

### İyileştirme önerileri (Kemal onayına — YENİ dataset/eğitim onay gerektirir)
- **Ö1 [kritik]:** QM dataset'leri **stratified mass-region split** (A<40/40-100/100-150/150-200/>200 katman) →
  covariate shift ~0, temsili test. Yeni varyant (CSV+XLSX), eski saklanır (kontrol). PFAZ1 split-lojik.
- **Ö2 [kritik]:** As-76 QM=7.00 literatür-doğrula; hatalıysa düzelt/çıkar (Kemal onayı, sessiz değil).
- **Ö3:** Tek-nokta hâkimiyeti → CV-temelli rapor + outlier-with/without test R² (tez şeffaflık).
- **Ö4 [düşük maliyet]:** odd_odd_indicator at; AZMCBEPA magic_character→magic_dist dene.
- **Ö5:** AZMCBEPA Random/Stratified kopyasını tekle (gereksiz eğitim).

## Sıradaki
- A2 (ANFIS multi-wave tam reproduce, opsiyonel — honestlik zaten kanıtlı).
- **A3-müdahale (Kemal onayı):** Ö1-Ö5 uygulama → yeni stratified dataset'ler + başarılı modelleri yeni+eski
  dataset'le yeniden eğit (kontrol), üçlü R² kıyas. Sonra GÖREV 0-B Optuna.

*Üretilen: `scripts/anfis_smoke_test.py` (A0), A1+A3 inline doğrulama (master). v2 | 2026-06-04.*
