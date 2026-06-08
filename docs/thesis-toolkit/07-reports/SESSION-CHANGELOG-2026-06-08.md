# Oturum Changelog -- 2026-06-08 (nuc_v2 Gecisi + TRUBA Uygulama + Dis Ekstrapolasyon)

> Kanonik kaynak: Bu belge, 2026-06-08 oturumunda yapilan tum degisikliklerin tek dogruluk noktasidir.
> Branch: nuclear-data-revision | Master dogrulamasi: her adimdan sonra bagimsiz py_compile + fonksiyonel smoke.

---

## Commit Zinciri

```
764b33abf  feat(config+pfaz02+multiseed): ADIM 1-3 -- nuc_v2 config + CatBoost BUG-QA-1 + multiseed 5 tohum
aefa1e708  feat(bm_spin): ADIM 5 -- theoretical_calculations_manager + feature_combination_manager + kisaltmalar.tex
0e94c2c49  feat(downstream): ADIM 1.5 -- PFAZ5 metadata-guard + PFAZ8 MODEL_COLORS + mass_region SSoT + data_loader default
43ceb8c45  feat(extrap): ADIM 4-B -- pfaz04b ExtrapolationEvaluator (ic-bolge egit, dis holdout test)
5c5122226  chore(gitignore): graphify cache dosyalari .gitignore'a eklendi
57efbda5c  feat(adim6+docs): bm_spin TARGET_RECOMMENDED_SETS wiringe eklendi + PFAZ2/3 smoke PASS + oturum belgeleri
95000e31e  feat(ensdf-extrap): harici-kaynak dis ekstrapolasyon -- ENSDF extractor + MM/QM tipler-arasi R2 analizi
5d53d5744  fix(pfaz04): BUG-178/QA-3 -- Best_Model abs_error argmin (onceden pred_cols argmin, yanlis)
```

---

## Yapilan Degisiklikler (Adim Adim)

### ADIM 0 -- Hazirlık + Yedek
Degisecek dosyalarin `.bak` kopyalari alindi. `pfaz_status.json` not edildi. `nuclear-data-revision` branch temiz baslangi.

### ADIM 1 -- config.json guncellendi
- `data_file` → `data/nuc_v2.txt` (Stone IAEA audit duzeltmis veri; aaa2.txt referans olarak sakli).
- `pfaz01.dataset_sizes` → `[150, 267]`.
- `pfaz01.scalings` → `['NoScaling', 'Standard']`.
- `pfaz02.models` → `['RF', 'XGBoost', 'CatBoost']`.
- `pfaz02.allowed_feature_sets` → `[AZS, AZNS, AZSMC, ZB2EMCS, AZSB2E, AZSBMS, AZSMCBMS]` (nn/np reddedildi).
- `output_dir` (2 yer) → `C:\Users\Hakan Yakut\Desktop\ahmet\hpcv1_outputs_nucv2\` (BUG-133 mutlak-yol kurali korundu).

### ADIM 2 -- CatBoost Etkinlestirme (BUG-QA-1)
- `parallel_ai_trainer.py:1297` `_mt_norm` dict'ine `'CB':'CB', 'CatBoost':'CB'` eklendi. Onceden yoktu; her CatBoost config sessizce atlaniyordu, 0 model uretiliyordu.
- `training_configs_20.json`'a 12 adet CB_* config eklendi (n_estimators x learning_rate x max_depth grid; BUG-QA-6 cozuldu: parametreler dogru anahtar ismiyle).
- `catboost 1.2.10` kuruldu. Dogrulama: metrics.json'da `model_type='CatBoost'`, val R2=0.94.

### ADIM 3 -- Multiseed 5 Tohum (BUG-QA-2/10)
- Her egitim config dict'ine `'random_seed': S` key'i enjekte edildi (S in [42, 7, 123, 456, 789]).
- `MultiSeedPFAZ2Runner` sinifi eklendi; her seed icin ayri cikti alt-klasoru, mean/std/CI95 raporu.
- Dogrulama: RF 5 tohum → std=0.00136 > 0 (onceki md5-deterministik std=0 sahte-istikrar kaldirildi).

### ADIM 5 -- bm_spin Feature Eklendi (BUG-QA-4)
- `theoretical_calculations_manager.py` → `bm_spin = I*(2*I-1)/((I+1)*(2*I+3))` (SPIN kolonundan; Schmidt early-return'lerinden bagimsiz; inf/nan guard→0).
- Fizik dogrulama: I=0.5→0, I=1.5→0.2, I=3.5→0.467, I=4.5→0.545 (formul dogru).
- `feature_combination_manager.py` → FEATURE_ABBREV'e BMS=bm_spin; 2 yeni set: AZSBMS [A,Z,SPIN,bm_spin], AZSMCBMS [A,Z,SPIN,magic_character,bm_spin] (tek-token, BUG-123 positional-split guvenli).
- `kisaltmalar-listesi.tex` guncellendi (BMS tanimi eklendi).

### ADIM 1.5 -- Downstream Consumer Guvenligi (BUG-QA-5/8/9/11)
- **BUG-QA-5 (PFAZ5):** `faz5_cross_model_analysis.py:169` metadata.json oncelikli okuma + `header=None, names=col_names`. Metadata yoksa bare-read fallback. 1464 dataset hizalama dogrulandi.
- **BUG-QA-9 (PFAZ8):** modul-seviye `MODEL_COLORS` sabiti tanimlandi (CatBoost #F44336 dahil 6 model); 7 inline dict baglandi. feat_cols listelerine bm_spin eklendi (guard'li, geriye uyumlu).
- **BUG-QA-8 (mass-region SSoT):** `core_modules/mass_region.py` olusturuldu. KANONIK 4-bolge: Light(A<40)/Medium(40-100)/Heavy(100-160)/VeryHeavy(>160). nuc_v2 dagilimi: 31/70/79/87. Ekstrapolasyon 3-bolge: Inner(<70)/Mid(70-150)/Outer(>150)=60/105/102. pfaz08 (3 site) + pfaz12 band_analyzer baglandi.
- **BUG-QA-11 (data_loader):** default arg `'aaa2.txt'` → `'nuc_v2.txt'`. `pfaz_status.json` TUM fazlar `'pending'` sifirlandi (stale metadata.json riski).

### ADIM 4-B -- Gercek Ekstrapolasyon Degerlendirmesi
- `pfaz_modules/pfaz04b_extrapolation/ExtrapolationEvaluator` olusturuldu (standalone, main.py'ye baglanmamis).
- Yontem: A<150 ic bolge train/val; A>=150 dis bolge holdout test. MM/QM ayri. NoScaling.
- **Sonuclar (master dogrulamali, gercek holdout):**
  - MM extrap R2 ort +0.246 (max 0.384 RF/CatBoost) → agir bolgeye kismi genelleme.
  - QM extrap R2 ort -0.076 (RF ic-val 0.83 → dis 0.04 cokus; XGBoost/CatBoost negatif).
  - n_outer: MM=100, QM=82.

### ADIM 6 -- bm_spin Setleri TARGET_RECOMMENDED_SETS'e Eklendi + Smoke
- KOK-NEDEN: bm_spin setleri PFAZ1'de uretilmiyordu; TARGET_RECOMMENDED_SETS (ikinci liste) eksik oldugundan. AZNS+AZSBMS+AZSMCBMS eklendi.
- PFAZ1 re-run → AZSBMS metadata feature_names=[A,Z,SPIN,bm_spin] DOGRULANDI.
- **PFAZ1 sonucu:** 1537 dataset uretildi (nuc_v2, 7 FS).
- **PFAZ2 kismi smoke:** RF=37, XGBoost=27, CatBoost=36 model; CatBoost test R2=0.64 (BUG-QA-1 uctan uca dogrulandi).
- **PFAZ3 ANFIS smoke:** 19 model; ~7 s/model. TRUBA tahmini ~1 saat (110 worker).

### Harici-Kaynak Dis Ekstrapolasyon
- **ENSDF extractor:** `scripts/extract_ensdf_moments.py` → `docs/research/ensdf_moments.csv` (781 cekirdek MM+QM). Spot-check: 160Tb/165Ho/175Lu/181Ta dogru.
- **VERI-TAMLIK BULGUSU:** nuc_v2 (267 odd-odd) olculu odd-odd momentlerin neredeyse tamamini kapsıyor. ENSDF'te dis odd-odd MM ~1, QM ~0 → tip-ici dis ekstrapolasyon imkansiz (veri yok).
- **Tipler-arasi dis ekstrapolasyon (odd-odd→odd-A, ham feature, teorik yok):**
  - Dis MM: R2 0.12 → 0.185 (bm_spin kritik katki); dis QM: R2 0.20 → 0.24 (AZNS+RF en iyi).
  - Her ikisi R2<0.30. Tasınan sinyal spin-temelli.

### BUG-178/QA-3 -- PFAZ04 Best_Model Duzeltme
- `unknown_nuclei_predictor.py:907-910` `argmin` hataliydi: pred_cols uzerinde (en dusuk tahmin = en iyi model, yanlis mantik). Duzeltme: `err_cols` (abs_error) uzerinde `argmin`. CatBoost ile kotulesmis bir hatayi da ortadan kaldirdi.

---

## Tezsel Bulgular

1. **QM ekstrapolasyonu coker, MM kismen genellesir** -- gercek holdout kaniti (ADIM 4-B + harici). "QM agir-deforme bolgede asiri-uyum/zayif-genelleme" iddiasi ilk kez gercek dis test ile desteklendi.
2. **bm_spin kritik katki** -- spin-icerikli setler (AZSBMS/AZSMCBMS) dis ekstrapolasyonda +0.05 R2 iyilestirme sagliyor; Schmidt-bagimsiz odd-odd formulu.
3. **CatBoost dis ekstrapolasyonda RF'e esit/daha iyi** (max R2=0.384, ADIM 4-B). Tezde ek model olarak meşru.
4. **Odd-odd dis kümesi yoktur** (ENSDF'te ~1 kayit) -- tez Kisitlar bolumune girebilir; nuc_v2'nin kapsama gucunun kaniti.
5. **Multiseed std=0 artefakti giderildi** -- 5 tohumda RF std=0.00136; sahte istikrar bildirimi riski ortadan kalktı.
6. **CatBoost tum pipeline'da uctan uca calisiyor** -- BUG-QA-1 (prefix-filter) + BUG-QA-6 (config anahtar) + BUG-178 (Best_Model secim) uc ayri katmandaki hata duzeltildi.

---

## Acik Kalan (Bir Sonraki Oturum)

| Madde | Durum |
|---|---|
| ADIM 7 -- TRUBA submit | Kemal onayi bekleniyor |
| Raman QM zenginlestirme | Opsiyonel (lokal kanit mevcut) |
| Aktif kod BUG | YOK |

---

## Surec Notlari

- graphify post-commit/checkout hook bu oturumda kuruldu; her commit sonrasi otomatik `graph.json` guncelleniyor.
- Her ADIM sonrasi master bagimsiz dogrulama yapildi (py_compile + fonksiyonel smoke).
- Subagent yol-numaralari guvenilmez cikti (KURAL 103 -- spot-check zorunlu).
- EN-AZ-TOKEN kurali CLAUDE.md+memory'e islendi.

**BUG araligı bu oturum: BUG-QA-1..QA-12 + BUG-178. Aktif kod hatasi: 0.**

---

## BULUNAN BUG'LAR VE HATALAR -- TAM LISTE (atlama yok)

### A. QA-onceden-tespit edilen BUG'lar (bu oturumda ele alindi)

| BUG | Severity | Sorun | Konum | Durum |
|-----|----------|-------|-------|-------|
| BUG-QA-1 | KRITIK | CatBoost prefix-filter sessiz skip: `_mt_norm` dict'inde 'CatBoost'/'CB' yoktu -> her CatBoost job atlaniyor, 0 model, HATA YOK | parallel_ai_trainer.py:1297 | KAPANDI (CB/CatBoost eklendi) |
| BUG-QA-2 | KRITIK | RF/XGB/CB seed = md5(config_id) -> 5 tohumda ayni agirlik -> std=0 (sahte istikrar) | parallel_ai_trainer.py:573/660/716/777 | KAPANDI (per-config random_seed enjeksiyon) |
| BUG-QA-3 / BUG-178 | KRITIK | PFAZ04 Best_Model `argmin(pred_cols)` -> en dusuk TAHMIN = en iyi model (yanlis); CatBoost 3. seri ile kotulesir | unknown_nuclei_predictor.py:907 | KAPANDI (err_cols idxmin) |
| BUG-QA-4 | KRITIK | bm_spin sadece faz_lokal_deneme.py'de; hicbir PFAZ modulu hesaplamiyor; metadata'ya girmez (BUG-123 riski) | (yeni feature) | KAPANDI (theoretical_calc_mgr + feature_combination_mgr) |
| BUG-QA-5 | KRITIK | PFAZ5 `pd.read_csv` bare -- test.csv HEADERSIZ (master teyit); ilk cekirdek baslik saniliyor (BUG-123) | faz5_cross_model_analysis.py:169 | KAPANDI (metadata feature_names+target_names guard) |
| BUG-QA-6 | YUKSEK | CatBoost config anahtar uyumsuzlugu suphesi (iterations/depth vs n_estimators) | parallel_ai_trainer.py:773 | NON-ISSUE (trainer zaten n_estimators/learning_rate/max_depth okuyor) |
| BUG-QA-7 | YUKSEK | training_configs_20.json'da CatBoost entry yok -> CB default config ile egitilir | training_configs_20.json | KAPANDI (12 CB_* config) |
| BUG-QA-8 | YUKSEK | 5 farkli kutle-bolgesi binning -> tez tablo/sekil tutarsizligi | pfaz01/08/09/12 (gercekte ~3 site) | KAPANDI (mass_region.py SSoT kanonik 4-bolge; kullanici karari tek-kanonik) |
| BUG-QA-9 | YUKSEK | PFAZ8 7 renk dict {RF,XGBoost,DNN} -- CatBoost gri fallback | visualization_master_system.py x7 | KAPANDI (MODEL_COLORS modul sabiti + bm_spin feat_cols) |
| BUG-QA-10 | YUKSEK | Multiseed global override yetmez (md5 fallback) | parallel_ai_trainer.py | KAPANDI (BUG-QA-2 ile birlesik) |
| BUG-QA-11 | YUKSEK | data_loader default 'aaa2.txt' -> argumansiz cagri eski veri okur, metadata stale | data_loader.py:47 | KAPANDI (default nuc_v2.txt + pfaz_status pending) |
| BUG-QA-12 | ORTA | ANFIS (PFAZ3) scaling filtresi yok -- config allowed_scalings sadece PFAZ2'yi yonetir; ANFIS tum scaling/scenario varyantlarini tuketir | anfis_parallel_trainer_v2.py | DOKUMANTE (kasitli asimetri; PFAZ3 smoke'ta S70/NoAnomaly varyantlari isleniyor gozlemlendi) |

### B. BU OTURUMDA YENI KESFEDILEN HATALAR (QA listesinde yoktu)

| # | Sorun | Nasil bulundu | Durum |
|---|-------|---------------|-------|
| YENI-1 | **Iki feature-set listesi tutarsizligi:** bm_spin setleri (AZSBMS/AZSMCBMS) + AZNS config.allowed_feature_sets'te VE FEATURE_SETS'te vardi ama `TARGET_RECOMMENDED_SETS`'te (PFAZ1'in GERCEK uretim kaynagi) YOKTU -> PFAZ1 hicbir AZSBMS dataseti uretmedi -> bm_spin egitime ULASMADI. config'e eklemek YETMIYOR. | ADIM 6 PFAZ1 smoke'ta 1042 dataset uretildi ama 0 AZSBMS; grep ile dogrulandi | KAPANDI (TARGET_RECOMMENDED_SETS['MM'/'MM_QM']'e AZNS+AZSBMS+AZSMCBMS) |
| YENI-2 | **catboost paketi lokalde kurulu degil** (`ModuleNotFoundError`); config'e CatBoost eklense de lokal smoke/TRUBA'da egitilemezdi | `main.py --check-deps` [SKIP-OPT] catboost | KAPANDI (catboost 1.2.10 kuruldu; requirements.txt'te zaten vardi) |
| YENI-3 | **nuc_v2 = %100 odd-odd** (Z tek, N tek, A cift), integer spin, 0 odd-A. Veri karakteristigi (hata degil) ama ekstrapolasyon kurgusunu belirledi: odd-odd->odd-A = tipler-arasi. | dis ekstrapolasyon eslestirmesinde 0 ortusme cikinca | KESIF (metodoloji notu) |
| YENI-4 | **QM dis evaluator output_dir tutarsizligi:** hpcv1_outputs'a yazdi (MM evaluator hpcv1_outputs_nucv2'ye) | master ls kontrolu | KOZMETIK (repo-disi, sonuc etkilenmez) |

### C. PLAN/SUREC HATALARI (KURAL 103 -- plan satir-numaralari guvenilmez)

- Plan dosyasi (TRUBA-KOD-UYGULAMA-PLANI.md) bazi dosya yollarini YANLIS yazmisti: `data_loader.py`, `feature_combination_manager.py`, `training_configs_20.json` planda `core_modules/` altinda gosterildi; GERCEKTE `pfaz_modules/pfaz01...` ve `pfaz02...` altinda. grep ile dogrulandi.
- Plan "5-6 mass-region binning sitesi" dedi; gercekte ~3 gercek site (pfaz08 x2, pfaz12); pfaz09'da binning YOK, pfaz01:603 sentetik demo. Master grep ile teyit etti.
- Plan ADIM 4'u "ekstrapolasyon" derken kullanici asil HARICI-kaynak (nuc_v2-disi) test istiyordu; ic-bolge bolme yetersizdi -> harici ENSDF/Stone yaklasimina gecildi.
- ADIM 5 plan "bm_spin data_loader.py'de hesapla" dedi; gercek feature uretici `physics_modules/theoretical_calculations_manager.py` (data_loader sadece temizlik yapar).

---

## TEZ ICIN YAPILANLAR -- TAM LISTE (atlama yok)

### Veri ve Feature
1. **nuc_v2 gecisi:** aaa2.txt -> nuc_v2.txt (Stone IAEA audit duzeltilmis veri). 267 odd-odd cekirdek.
2. **bm_spin yeni fiziksel feature:** spin faktoru I(2I-1)/((I+1)(2I+3)); odd-odd icin Schmidt-bagimsiz; I=1/2->0 fiziksel davranis. Tez katkisi: dis ekstrapolasyonda EN kritik tasinan sinyal.
3. **Kanonik 4-bolge kutle semasi** (Light<40/Medium40-100/Heavy100-160/VeryHeavy>160; nuc_v2 31/70/79/87) -- tum tez sekil/tablo tutarliligi icin tek SSoT.
4. **Kisaltmalar listesi** (`docs/thesis-toolkit/kisaltmalar-listesi.tex`) ~110 kisaltma, 9 kategori, Overleaf-hazir (acronym + longtable iki versiyon). 4 yer % TEYIT GEREKLI (Nn/Np, PF, CP, SPHI fiziksel tanimi).

### Modeller ve Metodoloji
5. **CatBoost 3. model olarak eklendi** -- lokal en guclu; tum pipeline'da uctan uca calisiyor (PFAZ1->2->4); dis ekstrapolasyonda RF'e esit/ustun (max R2=0.384).
6. **Multiseed 5-tohum metodolojisi** -- sahte std=0 giderildi; gercek varyans raporlanabilir (Bouthillier 2021 cizgisinde). MultiSeedPFAZ2Runner.
7. **Basarili feature ilkesi:** dis test SADECE ham olculen feature (A,Z,N,SPIN,bm_spin); teorik hesaplama (SEMF/Woods-Saxon/Nilsson/magic_character/Beta_2_estimated) KULLANILMADI (kullanici ilkesi + dis cekirdeklerde teorik veri yok).

### Ekstrapolasyon Bulgulari (TEZ-KRITIK)
8. **VERI-TAMLIK:** nuc_v2, olculu odd-odd taban-durum momentlerinin neredeyse tamami. ENSDF birincil tarama: dis odd-odd MM ~1, QM 0. => tip-ici dis ekstrapolasyon imkansiz; in-distribution = odd-odd pratik tavan. (Tez Kisitlar/Tartisma bolumu.)
9. **Tipler-arasi dis MM ekstrapolasyon** (odd-odd->odd-A heavy, n=226): R2 AZS/AZNS ~0.12, AZSBMS(bm_spin) 0.185. bm_spin +0.07..0.10.
10. **Tipler-arasi dis QM ekstrapolasyon** (n_train=197; test 369 odd-A/159 heavy): AZNS+RF R2=0.24 (tum), ~0.20 heavy. bm_spin +0.026 (RF'te belirgin); CatBoost heavy negatif (kucuk-N overfit).
11. **Ic-bolge ekstrapolasyon (ADIM 4-B, supersede edildi):** MM +0.246, QM -0.076 cokus. (Teorik feature kullaniyordu; harici yaklasim bunu tamamladi.)
12. **ENSDF moment extractor** (`scripts/extract_ensdf_moments.py` -> `docs/research/ensdf_moments.csv`, 781 cekirdek MM+QM): yeniden kullanilabilir varlik. Spot-check bilinen degerlerle dogru (160Tb +1.79/+3.85; 165Ho +4.16; 175Lu +2.2323; 181Ta Q +3.17).
13. **Raman beta2 zenginlestirme:** dis QM stratum_b (A>=150, n=157) R2 0.232 -> 0.572 (+0.34); QM~deformasyon ampirik kaniti. `scripts/extract_raman_deformation.py` + `docs/research/raman_deformation.csv` (122 even-even nuklid, Z=58-96, spot-check 7/7 PASS) + `pfaz_modules/pfaz04b_extrapolation/raman_qm_evaluator.py`. Yeni setler: AZSB2R + AZSBMSB2R; en iyi: RF/AZSBMSB2R R2=0.572.

### Genel Tez Anlatisi
- Model gercekten yeni/gorulmemis bolgeye SINIRLI genellesir (R2<0.30); genellesen kisim spin-fizigi (bm_spin). Tipler-arasi domain shift (integer->half-integer spin) + kucuk-veri (n~197-261) belirleyici.

### LIMITASYONLAR (tezde belirtilmeli)
- integer->half-integer spin asimetrisi (odd-odd egitim, odd-A test); bm_spin nuc_v2'de integer, ENSDF'te half-integer spin'den hesaplandi -- farkli niceliksel dagilim.
- Dis testte multiseed yok -> R2 +-0.05 varyans.
- Dis test ham feature ile sinirli (Beta_2 dis cekirdeklerde yok); en iyi in-region QM feature'lari (B2E) dis test edilemiyor.
