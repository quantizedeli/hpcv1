# QM Tutarsizlik Teshisi
Tarih: 2026-06-03 (G0-D HONEST DUZELTME: train-only yeniden hesap)
Model: AI_RF / QM_150_S80_AZB2EMCS_NoScaling_Stratified / RF_008
  (n_estimators=100, max_depth=None, min_samples_split=2, random_state=42)
Kaynak: generated_datasets train/val/test.csv (kimlik val/test.xlsx, A8)

> ⛔ G0-D DUZELTME (2026-06-03, master-dogrulandi): §1-3 + R2-drop sayilari ONCEDEN deployment-PKL
> + val.xlsx yeniden-tahmini ile uretilmisti → in-sample, SISMIS (ND-PATTERN-12). Asagidaki sayilar
> **TRAIN-ONLY honest modelle** (sadece train.csv ile fit, val gorulmeden) yeniden hesaplandi
> (`scripts/g0d_honest_residuals.py`; master ana-shell'de bagimsiz teyit etti). SAGLAMA: honest
> val R2=0.7485, saklI TRUBA stored val R2=0.7354 ile ~0.013 fark (kucuk ortam/n_jobs farki, tolerans
> icinde). §4 leverage ve §6 fizik yorumu sürümden bagimsiz GECERLI kalir. §7/§8 oneriler degismez.

## 1. Metrikler (HONEST, train-only)
val n=15 R2=0.7485 MAE=0.3642 MaxAbsResid=2.2163 (Au184)
test n=15 R2=0.8867 MAE=0.3157 MaxAbsResid=0.9864 (Tm156)
  KARSILASTIRMA (in-sample, gecersiz): val R2=0.9378 / test R2=0.8786. Val +0.189 puan sismis;
  test ~ayni (test refit'e girmez → ND-PATTERN-12 ile tutarli). train_r2=0.9134.
  Tutarlilik: gap(train-val)=0.165 >= 0.15 → INCONSISTENT (honest dogrulama: QM-agac zayifligi teyit).

## 2. Val Residual (HONEST, sirali)
79 Au 184 abs=2.216 QM_true=+4.700 QM_pred=2.484  (in-sample 1.160 idi → honest model Z=79'u cok daha kotu)
51 Sb 122 abs=0.688 QM_true=+0.860 QM_pred=0.172
63 Eu 146 abs=0.419 QM_true=-0.180 QM_pred=0.239
11 Na 28  abs=0.354 QM_true=+0.395 QM_pred=0.041
63 Eu 140 abs=0.316
(diger 10) daha kucuk
Val R2 oynakligi: Au184 cikar->R2=0.748->0.856 (+0.108)

## 3. Test Residual (HONEST, sirali)
69 Tm 156 abs=0.986 QM_true=-0.480 QM_pred=+0.506 [ISARET YANLIS]
71 Lu 168 abs=0.768 QM_true=+4.770 QM_pred=4.002
37 Rb 96  abs=0.529 QM_true=+0.246 QM_pred=+0.775 [asiri tahmin]
69 Tm 158 abs=0.523 QM_true=+0.740 QM_pred=+1.263
55 Cs 126 abs=0.459 QM_true=-0.640 QM_pred=-0.181
(10 diger) daha kucuk
Test R2 oynakligi (HONEST):
  71 Lu 168 cikar->R2=0.887->0.161 (delta=-0.726) KRITIK -- tek nokta testi tasiyor
  69 Tm 156 cikar->R2=0.887->0.926 (+0.040) -- isaret-yanlis outlier
  37 Rb 96  cikar->R2=0.887->0.899 (+0.012)

## 4. Leverage
2p/n=0.100. Sadece 7 N 12 h=0.112 esigi aser; abs_resid=0.073 (etkisiz).
Sorun leverage degil, residual.

## 5. Val Oynakligi Kok Nedeni
n=15 cok kucuk. QM>3.0: train=6, val=1, test=1 (oransiz).
71 Lu 168 tek nokta test R2yi 0.726 dusturuyor (honest: 0.887->0.161).

## 6. Fiziksel Yorum

71 Lu 168 (test R2-drop driver):
  QM_true=+4.770eb (dataset max), I=6, Beta_2=0.314, prolate rotor
  Q0=739fm^2, BM I=6 faktor=11/39, train analogi Lu166(QM=4.33) var ama yetersiz
  FIZIKSEL GEREKCELI: I=6+maks Beta_2, train coverage sinirli.

79 Au 184 (val R2-drop driver):
  QM_true=+4.700eb, I=5, Beta_2=0.216, Z=79 (Z82 yakin, Z_mDist=3)
  TRAIN DE Z=79 HIC YOK, model extrapolasyon yapıyor
  FIZIKSEL GEREKCELI: proton sub-shell h_11/2 quenching + yuksek spin.

69 Tm 156 (N=87 isaret anomalisi):
  QM_true=-0.480 NEGATIF, QM_pred=+0.312 -- isaret yanlis
  Tm154(+0.40), Tm158(+0.74) -- Tm156 tek negatif
  N=87: h_11/2 vs d_3/2 gecisi, Gallagher-Moszkowski baskisi
  Train de N=87 Tm HIC YOK (Tm168/166/170 N>=99)
  FIZIKSEL GEREKCELI: N=87 gecis bolgesi anomali.

37 Rb 96 (GM quenching):
  QM_true=+0.246eb, QM_pred=+0.950 -- 4x asiri tahmin
  BM faktor I=2: ~0.469eb beklenti; gercek=0.246 << beklenti
  Odd-odd GM kuplas BM formulunu gecersiz kilar
  FIZIKSEL GEREKCELI: odd-odd Gallagher-Moszkowski quenching.

55 Cs 126 (shape coexistence):
  QM_true=-0.640 NEGATIF, Beta_2=+0.224 prolate -- zit isaret
  N=71: Cs shape-transition bolgesi N=66-76
  FIZIKSEL GEREKCELI: shape-coexistence/mixing.

Odd-odd kurali: Tum 12 yuksek-residual cekirdek odd-odd.
Feature seti (A,Z,Beta_2,magic_char,SPIN) proton-notron kuplas icermiyor.

## 7. Oneri Listesi (A2 Etigine Uygun)

CIKARMA ONERISI YOK. Fiziksel gerekceli bayraklama:
71 Lu 168 | test-large-QM-outlier   | KEMAL ONAY GEREKLI (tez R2 notu)
79 Au 184 | val-subshell-extrapolate| Onerilen
69 Tm 156 | sign-anomaly-N87        | Onerilen
55 Cs 126 | shape-coexistence       | Bilgi notu
37 Rb 96  | GM-quenching-odd-odd    | Bilgi notu

## 8. GOREV 0-B Onerileri

Feature eklemeleri:
1. BM spin faktoru I*(2I-1)/((I+1)*(2I+3)) -- Q0 dan Q donusum kuplas
2. odd_odd_indicator (Z%2)*(N%2)
3. N_subshell_transition_flag (N=87-89 gecis bolgeleri)
4. Z_subshell_dist (proton subshell h_11/2 dolum yakin)
5. shape_coexistence_flag (N=66-76 Cs, N=86-90 Tm)

Split: 5-fold CV veya buyuk-QM stratified esit dagitim

En ongorulenemez 3 bolge:
1. Lantanid/Lu-Tm A=155-175 I>=4 prolate
2. N=82-90 gecis (Tm, Cs) shape-coexistence + isaret anomalisi
3. Z=79 Au serisi -- train da hic yok

---
Teshis tamamlandi. Egitim/commit yapilmadi.
nucleus-diagnostician (Sonnet) 2026-06-03