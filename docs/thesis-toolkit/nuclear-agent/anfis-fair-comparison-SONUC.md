# ANFIS MF x Method Adil Karsilastirma Raporu

**Kaynak:** anfis-gercek-envanteri.csv
**Toplam model:** 482
**MM:** 232, **QM:** 250

> ## ⛔ KRITIK CONFOUND (master spot-check, 2026-06-03) -- ONCE OKU
> **`bell` MF'i YALNIZCA `grid` method'ta egitilmis (66 model, hepsi grid; bell-subclust = 0).**
> `subclust` icin SADECE gaussian var. Sonuclar:
> - **bell vs gaussian karsilastirmasi tamamen GRID-ICI.** En guclu MM ANFIS (gaussian-subclust
>   test=0.7645) ile kiyaslanacak bir bell-subclust modeli YOK. Yani §2 "MM'de bell kazaniyor
>   (12/12)" karsilastirmasi SADECE zayif grid modelleri arasinda (gaussian 0.19 vs bell 0.23 --
>   ikisi de kullanissiz). Yaniltici manset; MF degil, dataset/regime farki.
> - **En guclu ANFIS performansi method'tan (subclust) geliyor, MF'den DEGIL.** MM 0.76 ve
>   QM yuksek-test (gaussian-subclust) bunu gosteriyor.
> - **Grid arenasinda (tek adil karsilastirma):** QM gaussian > bell (§2: 43/62 cift);
>   MM her iki MF de zayif.
> - **Tez ifadesi:** "MF tek basina belirleyici degil; method (subclust) + dataset/feature secimi
>   baskin. bell yalnizca grid'de denendigi icin subclust gaussian ile adil kiyas yok." MF/method
>   tam capraz tasarim olsaydi (bell-subclust de) net karar verilebilirdi -- bu bir VERI SINIRI.
>
> Asagidaki ham sayilar dogru; yorumlarken bu confound'u uygula.

## 1. MF x Method Pivot (hedef bazinda)

| target | mf | method | n_model | test_medyan | test_maks | test_min | gap3_medyan | kati_tutarli |
|--------|-----|--------|---------|------------|----------|---------|------------|-------------|
| MM | gaussian | grid | 12 | 0.1912 | 0.1912 | 0.1912 | 0.5853 | 0 |
| MM | gaussian | subclust | 208 | 0.0109 | 0.7721 | -1.2588 | 0.6846 | 8 |
| MM | bell | grid | 12 | 0.2306 | 0.2306 | 0.2306 | 0.5622 | 0 |
| MM | bell | subclust | 0 | nan | nan | nan | nan | 0 |
| QM | gaussian | grid | 54 | 0.2931 | 0.7747 | -7.293 | 0.5202 | 0 |
| QM | gaussian | subclust | 142 | -0.0939 | 0.8727 | -24.3233 | 0.9187 | 4 |
| QM | bell | grid | 54 | 0.2922 | 0.775 | -7.1469 | 0.5244 | 3 |
| QM | bell | subclust | 0 | nan | nan | nan | nan | 0 |

*kati_tutarli: gap3<0.15 VE test>0.5*

## 2. bell vs gaussian Adil Eslestirme (paired)

Eslestirme kriteri: ayni (dataset x method) icinde hem bell hem gaussian modeli olan satirlar.

| target | n_cift | gaussian_kazandi | bell_kazandi | berabere | ort_delta_test(G-B) | ort_delta_gap3(G-B) |
|--------|--------|-----------------|-------------|---------|---------------------|---------------------|
| MM | 12 | 0 | 12 | 0 | -0.0394 | 0.0231 |
| QM | 62 | 43 | 6 | 13 | 0.0922 | -0.0127 |

*delta pozitif => gaussian daha iyi; |delta|<=0.02 berabere sayildi*

## 3. grid vs subclust Adil Eslestirme (paired)

Eslestirme kriteri: ayni (dataset x mf) icinde hem grid hem subclust modeli olan satirlar.

| target | n_cift | grid_kazandi | subclust_kazandi | berabere | ort_delta_test(Grid-Sub) | ort_delta_gap3(Grid-Sub) |
|--------|--------|-------------|-----------------|---------|--------------------------|--------------------------|
| MM | 24 | 12 | 12 | 0 | 0.2165 | -0.3021 |
| QM | 91 | 41 | 38 | 12 | 0.0467 | -0.0864 |

*delta pozitif => grid daha iyi; |delta|<=0.02 berabere sayildi*

## 4. En Iyi Konfigurasyonlar (hedef bazinda)

### MM

#### 4a. Kati-tutarli (gap3<0.15 & test>0.5) -- top 10

| dataset | feats | mf | method | n_rules | train | val | test | gap3 |
|---------|-------|----|--------|---------|-------|-----|------|------|
| MM_ALL_S80_AZSNNNP_NoScaling_Random | A|Z|SPIN|Nn|Np | gaussian | subclust | 8 | 0.7349 | 0.7639 | 0.7645 | 0.0296 |
| MM_ALL_S80_AZSNNNP_MinMax_Stratified | A|Z|SPIN|Nn|Np | gaussian | subclust | 8 | 0.7349 | 0.7639 | 0.7645 | 0.0296 |
| MM_ALL_S80_AZSNNNP_MinMax_Random | A|Z|SPIN|Nn|Np | gaussian | subclust | 8 | 0.7349 | 0.7639 | 0.7645 | 0.0296 |
| MM_ALL_S80_AZSNNNP_NoScaling_Stratified | A|Z|SPIN|Nn|Np | gaussian | subclust | 8 | 0.7349 | 0.7639 | 0.7645 | 0.0296 |
| MM_ALL_S80_AZSNNNP_Standard_Random | A|Z|SPIN|Nn|Np | gaussian | subclust | 8 | 0.7349 | 0.7639 | 0.7645 | 0.0296 |
| MM_ALL_S80_AZSNNNP_Standard_Stratified | A|Z|SPIN|Nn|Np | gaussian | subclust | 8 | 0.7349 | 0.7639 | 0.7645 | 0.0296 |
| MM_150_S70_AZMCBEPA_Standard_Random | A|Z|magic_character|BE_per_A | gaussian | subclust | 8 | 0.6492 | 0.5260 | 0.5400 | 0.1232 |
| MM_150_S70_AZMCBEPA_NoScaling_Random | A|Z|magic_character|BE_per_A | gaussian | subclust | 8 | 0.6362 | 0.5468 | 0.5366 | 0.0997 |

#### 4b. Yuksek-test (test>0.5, gap esnek) -- top 10

| dataset | feats | mf | method | n_rules | train | val | test | gap3 |
|---------|-------|----|--------|---------|-------|-----|------|------|
| MM_150_S80_AZSMCB2E_NoScaling_Stratified | A|Z|SPIN|magic_character|Beta_2_est... | gaussian | subclust | 5 | 0.5890 | 0.5218 | 0.7721 | 0.2503 |
| MM_ALL_S80_AZSNNNP_NoScaling_Random | A|Z|SPIN|Nn|Np | gaussian | subclust | 8 | 0.7349 | 0.7639 | 0.7645 | 0.0296 |
| MM_ALL_S80_AZSNNNP_MinMax_Stratified | A|Z|SPIN|Nn|Np | gaussian | subclust | 8 | 0.7349 | 0.7639 | 0.7645 | 0.0296 |
| MM_ALL_S80_AZSNNNP_MinMax_Random | A|Z|SPIN|Nn|Np | gaussian | subclust | 8 | 0.7349 | 0.7639 | 0.7645 | 0.0296 |
| MM_ALL_S80_AZSNNNP_NoScaling_Stratified | A|Z|SPIN|Nn|Np | gaussian | subclust | 8 | 0.7349 | 0.7639 | 0.7645 | 0.0296 |
| MM_ALL_S80_AZSNNNP_Standard_Random | A|Z|SPIN|Nn|Np | gaussian | subclust | 8 | 0.7349 | 0.7639 | 0.7645 | 0.0296 |
| MM_ALL_S80_AZSNNNP_Standard_Stratified | A|Z|SPIN|Nn|Np | gaussian | subclust | 8 | 0.7349 | 0.7639 | 0.7645 | 0.0296 |
| MM_ALL_S70_AZSBEPA_Standard_Stratified_NoAnom | A|Z|SPIN|BE_per_A | gaussian | subclust | 8 | 0.8162 | 0.6338 | 0.7568 | 0.1824 |
| MM_150_S70_AZSBEPA_Standard_Random_NoAnomaly | A|Z|SPIN|BE_per_A | gaussian | subclust | 8 | 0.8162 | 0.6338 | 0.7568 | 0.1824 |
| MM_150_S70_AZSBEPA_Standard_Stratified_NoAnom | A|Z|SPIN|BE_per_A | gaussian | subclust | 8 | 0.8162 | 0.6338 | 0.7568 | 0.1824 |

### QM

#### 4a. Kati-tutarli (gap3<0.15 & test>0.5) -- top 10

| dataset | feats | mf | method | n_rules | train | val | test | gap3 |
|---------|-------|----|--------|---------|-------|-----|------|------|
| QM_150_S80_AZS_Standard_Random | A|Z|SPIN | bell | grid | 8 | 0.5183 | 0.6083 | 0.6439 | 0.1256 |
| QM_150_S80_AZS_MinMax_Random | A|Z|SPIN | bell | grid | 8 | 0.5183 | 0.6083 | 0.6439 | 0.1256 |
| QM_150_S80_AZS_NoScaling_Random | A|Z|SPIN | bell | grid | 8 | 0.5183 | 0.6083 | 0.6439 | 0.1256 |
| QM_ALL_S80_ZB2EMCS_NoScaling_Stratified | Z|Beta_2_estimated|magic_character|... | gaussian | subclust | 8 | 0.5702 | 0.5324 | 0.6364 | 0.1040 |
| QM_ALL_S80_ZB2EMCS_NoScaling_Random | Z|Beta_2_estimated|magic_character|... | gaussian | subclust | 8 | 0.5702 | 0.5324 | 0.6364 | 0.1040 |
| QM_ALL_S80_AZB2EMCS_NoScaling_Stratified | A|Z|Beta_2_estimated|magic_characte... | gaussian | subclust | 5 | 0.5134 | 0.6547 | 0.5434 | 0.1413 |
| QM_ALL_S80_AZB2EMCS_NoScaling_Random | A|Z|Beta_2_estimated|magic_characte... | gaussian | subclust | 5 | 0.5134 | 0.6547 | 0.5434 | 0.1413 |

#### 4b. Yuksek-test (test>0.5, gap esnek) -- top 10

| dataset | feats | mf | method | n_rules | train | val | test | gap3 |
|---------|-------|----|--------|---------|-------|-----|------|------|
| QM_150_S80_AZB2EMCS_NoScaling_Stratified | A|Z|Beta_2_estimated|magic_characte... | gaussian | subclust | 8 | 0.7094 | 0.5158 | 0.8727 | 0.3568 |
| QM_150_S70_AZB2EMCS_NoScaling_Stratified | A|Z|Beta_2_estimated|magic_characte... | gaussian | subclust | 8 | 0.5378 | 0.7348 | 0.8110 | 0.2732 |
| QM_150_S80_AZB2EMCS_NoScaling_Stratified | A|Z|Beta_2_estimated|magic_characte... | gaussian | subclust | 5 | 0.6007 | 0.7574 | 0.8090 | 0.2083 |
| QM_150_S70_AZSB2E_NoScaling_Stratified | A|Z|SPIN|Beta_2_estimated | bell | grid | 16 | 0.4689 | 0.8288 | 0.7750 | 0.3598 |
| QM_150_S70_AZSB2E_NoScaling_Stratified | A|Z|SPIN|Beta_2_estimated | gaussian | grid | 16 | 0.4687 | 0.8214 | 0.7747 | 0.3528 |
| QM_150_S70_AZB2EMCS_NoScaling_Stratified | A|Z|Beta_2_estimated|magic_characte... | gaussian | subclust | 5 | 0.5709 | 0.6941 | 0.7276 | 0.1567 |
| QM_ALL_S80_AZB2EMCS_NoScaling_Random | A|Z|Beta_2_estimated|magic_characte... | gaussian | subclust | 8 | 0.5787 | 0.5386 | 0.7227 | 0.1841 |
| QM_ALL_S80_AZB2EMCS_NoScaling_Stratified | A|Z|Beta_2_estimated|magic_characte... | gaussian | subclust | 8 | 0.5787 | 0.5386 | 0.7227 | 0.1841 |
| QM_150_S70_AZSB2E_NoScaling_Stratified | A|Z|SPIN|Beta_2_estimated | gaussian | subclust | 8 | 0.4671 | 0.8611 | 0.7055 | 0.3940 |
| QM_150_S80_AZS_NoScaling_Random | A|Z|SPIN | gaussian | grid | 27 | 0.4809 | 0.7728 | 0.6526 | 0.2919 |

---
*Rapor otomatik uretildi: anfis_fair_comparison.py*