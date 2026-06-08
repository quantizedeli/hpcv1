# Feature Etki Analizi -- QM ve MM (GOREV 0-B icin)

**Tarih:** 2026-06-03  **Script:** scripts/feature_impact_analysis.py
**Kaynak:** aaa2_enriched_with_theory.csv (267 satir, 57 kolon)
**Yontem:** Pearson/Spearman + MI + RF/GBM impurity + permutation importance, 5-fold CV (taze fit).

---

## 1. odd_odd_indicator DOGRULAMA

**SONUC: SABIT (sifir varyans) -- DATASET E EKLENMESIN.**

- unique values: [1]  variance: 0.000000
- Tum cekirdekler odd-odd => (Z%2)*(N%2) = 1 sabittir. ML icin faydasi sifir.
- Diagnostician onceki onerisinde hata vardi, burada sayisal olarak dogrulandi.
---

## 2. QM (Kuadrupol Moment) -- 199 satir

### 5-fold CV R2 (RF, tum featurelar)

- mean=0.3886  std=0.2697
- Per-fold: [0.756, 0.324, 0.573, -0.045, 0.336]
- Yorum: Yuksek fold-to-fold degiskenlik kucuk-veri limitini gosteriyor. RF max=0.76 ama ortalama dusuk.

### Top-20 Feature Onem (QM) -- composite_rank = RF/perm/MI/Pearson rank ortalamasi

| Feature | RF_imp | perm_imp | MI | pearson_r | composite_rank |
|---|---|---|---|---|---|
| Q0_intrinsic | 0.1685 | 0.0632 | 0.5864 | +0.454 | 4.3 |
| P_FACTOR | 0.1231 | 0.1386 | 0.2831 | +0.470 | 7.0 |
| magic_character | 0.0777 | 0.0277 | 0.3392 | -0.292 | 10.9 |
| shell_closure_effect | 0.0780 | 0.0211 | 0.3374 | -0.292 | 11.1 |
| BE_total | 0.0114 | 0.0160 | 0.6955 | +0.147 | 13.5 |
| Z_subshell_proximity (YENi) | 0.0106 | 0.0074 | 0.2789 | +0.348 | 14.0 |
| BM_spin_factor (YENi) | 0.1177 | 0.1308 | 0.1513 | +0.247 | 14.3 |
| SPIN | 0.1072 | 0.1026 | 0.1386 | +0.220 | 15.3 |
| WS_fermi_energy | 0.0056 | 0.0026 | 0.5438 | -0.154 | 17.8 |
| Z | 0.0095 | 0.0020 | 0.4906 | +0.133 | 19.3 |

### Incremental CV R2 (QM)

| Feature Seti | n | R2_mean | R2_std | Not |
|---|---|---|---|---|
| Base: A,Z,SPIN | 3 | +0.387 | 0.306 | |
| +Beta_2 | 4 | +0.460 | 0.279 | ZIRVE |
| +Q0_intrinsic | 5 | +0.435 | 0.325 | |
| +deformation_type | 6 | +0.438 | 0.318 | |
| +P_FACTOR | 7 | +0.433 | 0.297 | |
| +shell | 12 | +0.400 | 0.278 | |
| +BE | 15 | +0.376 | 0.298 | |
| +WS_Nilsson | 19 | +0.381 | 0.289 | |
| +NEW:BM_spin_factor | 20 | +0.395 | 0.288 | +0.014 KATKI |
| +NEW:N_shell_transition | 21 | +0.388 | 0.287 | -0.007 ETKI_YOK |
| +NEW:Z_subshell_proximity | 22 | +0.381 | 0.300 | -0.007 ETKI_YOK |
---

## 3. MM (Manyetik Moment) -- 264 satir

### 5-fold CV R2 (RF, tum featurelar)

- mean=0.5838  std=0.1499
- Per-fold: [0.661, 0.730, 0.346, 0.710, 0.471]
- Yorum: MM, QM dan daha iyi (R2=0.58 ortalama). Fold stabilite daha iyi (std=0.15 vs 0.27).

### Top-20 Feature Onem (MM)

| Feature | RF_imp | perm_imp | MI | pearson_r | composite_rank |
|---|---|---|---|---|---|
| SPIN | 0.1791 | 0.1131 | 0.4775 | +0.576 | 5.3 |
| BM_spin_factor (YENi) | 0.1741 | 0.1163 | 0.4757 | +0.535 | 5.8 |
| PARITY | 0.2059 | 0.5016 | 0.2248 | +0.534 | 7.8 |
| BE_coulomb | 0.0173 | 0.0102 | 0.5191 | -0.098 | 8.5 |
| Z | 0.0071 | 0.0044 | 0.5275 | +0.090 | 12.3 |
| Z_shell_gap | 0.0138 | 0.0101 | 0.2375 | +0.105 | 13.0 |
| Z_subshell_proximity (YENi) | 0.0196 | 0.0084 | 0.2171 | -0.089 | 14.0 |
| Nilsson_omega | 0.0122 | 0.0016 | 0.5321 | -0.058 | 16.0 |
| BE_per_A | 0.0432 | 0.0176 | 0.2849 | +0.021 | 17.0 |
| Nilsson_level_density | 0.0033 | 0.0013 | 0.5416 | +0.067 | 17.3 |

### Incremental CV R2 (MM)

| Feature Seti | n | R2_mean | R2_std | Not |
|---|---|---|---|---|
| Base: A,Z,SPIN | 3 | +0.550 | 0.142 | Guclu baslangic |
| +Beta_2 | 4 | +0.517 | 0.134 | -0.034 DUSUYOR |
| +Q0_intrinsic | 5 | +0.495 | 0.166 | |
| +deformation_type | 6 | +0.492 | 0.169 | |
| +P_FACTOR | 7 | +0.463 | 0.179 | |
| +shell | 12 | +0.453 | 0.200 | |
| +BE | 15 | +0.449 | 0.192 | |
| +WS_Nilsson | 19 | +0.448 | 0.180 | |
| +NEW:BM_spin_factor | 20 | +0.449 | 0.184 | +0.001 ZAYIF |
| +NEW:N_shell_transition | 21 | +0.445 | 0.184 | -0.004 ETKI_YOK |
| +NEW:Z_subshell_proximity | 22 | +0.446 | 0.180 | +0.001 ZAYIF |
---

## 4. Onerilen Yeni Feature Verdict

| Feature | QM rank/52 | QM incremental | MM rank/52 | MM incremental | Verdict |
|---|---|---|---|---|---|
| odd_odd_indicator | N/A | N/A | N/A | N/A | KULLANILAMAZ (variance=0) |
| BM_spin_factor | 14.2 | +0.014 KATKI | 5.8 | +0.001 ZAYIF | QM: EKLE; MM: opsiyonel (SPIN ile cakisik) |
| N_shell_transition | 32.2 | -0.007 ETKI_YOK | 38.5 | -0.004 ETKI_YOK | Her ikisi icin EKLEME |
| Z_subshell_proximity | 14.0 | -0.007 ETKI_YOK | 14.0 | +0.001 ZAYIF | MI guclu ama incremental fayda yok, EKLEME |

---

## 5. GOREV 0-B Feature Seti Onerisi

### QM icin

**Kritik:** Q0_intrinsic, P_FACTOR, Beta_2, SPIN, magic_character/shell_closure_effect
**Opsiyonel:** BM_spin_factor (kanitli katki +0.014)
**Ekleme:** N_shell_transition, Z_subshell_proximity, odd_odd_indicator

Fiziksel gerekce:
- Q0_intrinsic: Dogrudan QM ile iliskili (Q = eQ0*I(2I-1)/[(I+1)(2I+3)])
- Beta_2: Tek baslarina en buyuk incremental katki (+0.073)
- magic_character/shell_closure: Kapali kabuk civarinda QM sifira yaklasir -- tutarli
- BM_spin_factor: QM Schmidt formulundeki spin faktoru I(2I-1)/[(I+1)(2I+3)]

### MM icin

**Kritik:** SPIN, PARITY, A/Z
**UYARI:** Daha fazla feature MM R2 ni DUSURUYOR. Minimum feature seti = en iyi.
**Ekleme:** N_shell_transition, Z_subshell_proximity, odd_odd_indicator, deformasyon featurelari (Beta_2 MM i BOZUYOR)

Fiziksel gerekce:
- MM temel olarak tek nukleon katkisi (Schmidt siniri): mu = g_s*SPIN +/- g_l*(SPIN-0.5)
- SPIN ve PARITY Schmidt degerini dogrudan belirliyor
- Beta_2/deformasyon MM yi BOZUYOR: kollektif model MM icin ikincil

---

## 6. Fizik Yorumu

### QM: Deformasyon onculugu
- Q0_intrinsic rank 1 -- Q0 = 3ZeR^2*beta2/sqrt(5pi)
- P_FACTOR rank 2 -- uzaysal yapiyi kodluyor
- magic_character/shell_closure: Buyulu sayilara yakin QM sifira yaklasiyor -- ampirik bulgular fizigle uyuyor
- BM_spin_factor: QM formulu I(2I-1)/[(I+1)(2I+3)] -- SPIN in nonlineer transformasyonu, ek bilgi var

### MM: Spin/Parite dominasyonu
- SPIN rank 1, PARITY rank 3 (perm_imp=0.50 -- en yuksek!) -- Schmidt sinirlarinda beklenen
- BM_spin_factor SPIN ile cakisik (pearson MM-SPIN=0.576, MM-BM=0.535)
- Beta_2 ve deformasyon featurelar MM yi BOZUYOR -- dogru fizik
- Incremental: Base R2=0.55, her ekleme dusuruyor => minimum feature seti prensibi dogrulanmis

---

## 7. Ozet Bulgular

1. **odd_odd_indicator = SABIT** (variance=0). EKLENMEMELI.
2. **QM kritik:** Q0_intrinsic > P_FACTOR > Beta_2. Zirve R2=0.46 (Base+Beta_2).
3. **MM kritik:** SPIN > PARITY. Base 3 feature R2=0.55; ek feature DUSURUYOR.
4. **BM_spin_factor:** QM icin KATKI kaniti var (+0.014). MM icin ZAYIF (SPIN cakisimi).
5. **N_shell_transition + Z_subshell_proximity:** Iki hedef icin de incremental fayda YOK.
6. **Genel:** Kucuk-veri (199-267 satir) -- fazla feature RF varyansini artiriyor. Minimum etkili set optimal.

**CSV ciktilar (gercek hesap):**
- docs/thesis-toolkit/nuclear-agent/qm_feature_importance.csv
- docs/thesis-toolkit/nuclear-agent/mm_feature_importance.csv
- docs/thesis-toolkit/nuclear-agent/qm_incremental_r2.csv
- docs/thesis-toolkit/nuclear-agent/mm_incremental_r2.csv