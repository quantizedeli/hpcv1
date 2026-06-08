# TRUBA Kod-Uygulama Planı (v2-FINAL şemasını koda geçirme)

> **Tarih:** 2026-06-05 | **Branch:** nuclear-data-revision
> **Kaynak şema:** [TRUBA-URETIM-SEMASI-PLAN.md](TRUBA-URETIM-SEMASI-PLAN.md) (v2-FINAL)
> **KURAL:** Her faz kod dosyasını değiştirmeden ÖNCE aslını YEDEKLE (`.bak` / git commit). Eğitim/TRUBA submit = Kemal onayı (KURAL 29).

Bu belge, onaylanmış v2-FINAL üretim şemasını **adım adım koda geçirme** sırasıdır. Sıradaki oturum buradan devam eder. Her adım bağımsız test edilir; master her adımdan sonra doğrular.

---

## QA BULGULARI (2026-06-05) -- TRUBA ONCESI ZORUNLU DUZELTMELER

Onceki oturum plani hatali/eksik yazmis; master Opus + 5-boyutlu multiagent QA (41 ajan) + adversaryal dogrulama ile 32 dogrulanmis bulgu cikti. Asagidakiler ADIM'lara islenmeden submit YAPILMAZ.

| # | Severity | Bulgu | Konum | Etki | Fix |
|---|----------|-------|-------|------|-----|
| 1 | KRITIK | CatBoost prefix-filter sessiz skip: _mt_norm dict'te 'CatBoost'/'CB' yok → her CatBoost config atlanir, 0 model uretilir, hata yok | parallel_ai_trainer.py:1297-1305 | CatBoost hicbir zaman egitilmez; config.json'a eklemenin etkisi sifir | _mt_norm dict'e 'CatBoost':'CB' ve 'CB':'CB' ekle; training_configs_20.json'a CB_* entry'leri ekle |
| 2 | KRITIK | CatBoost/RF/XGB seed md5(config_id) → multiseed std sahte-sifir | parallel_ai_trainer.py:573,660,716,777 + seed_tracker:1556 | 5 tohumda tum modeller ayni agirliklarla uretilir; std=0 (gorece istikrar artefakti) | Her egitim job config dict'ine 'random_seed':S enjekte et; seed_tracker'da 42 hardcode'u gercek seed ile degistir |
| 3 | KRITIK | PFAZ04 Best_Model argmin pred kolonunda (en dusuk tahmin = en iyi model) | unknown_nuclei_predictor.py:907-910 | Best_Model atamasi yanlisdir; hata degil tahmin degeri uzerinden secim yapiliyor | argmin'i err_cols (abs_error) uzerinde uygula; pred_cols degil |
| 4 | KRITIK | bm_spin PFAZ1'e baglanmamis -- sadece faz_lokal_deneme.py'de | scripts/faz_lokal_deneme.py:49 | Hicbir PFAZ modulu bm_spin hesaplamaz; metadata.json'a girmez; BUG-123 tekrarlanir (kolon kayması) | data_loader.py'de hesapla + feature_combination_manager.py'de register et; metadata.json feature_names'e dahil |
| 5 | KRITIK | PFAZ5 pd.read_csv bare -- metadata guard yok, BUG-123 tekrarlanir | faz5_cross_model_analysis.py:169 | bm_spin eklendikten sonra kolon kaymasi, sessiz veri bozulmasi | Metadata.json ilk okunmali; utils/_read_split_csv helper ile sart |
| 6 | YUKSEK | CatBoost yanlis config anahtarlari: trainer n_estimators/learning_rate/max_depth okuyor, iterations/depth/l2_leaf_reg OKUNMUYOR | parallel_ai_trainer.py:773-775 | CatBoost config grid aramasinin tamami default degerlerle egitilir (200/0.05/6); tuning etkisiz | Config entry'leri n_estimators/learning_rate/max_depth kullanmali VEYA trainer'da CatBoost anahtar isimleri duzeltilmeli |
| 7 | YUKSEK | training_configs_20.json'da CatBoost entry yok | training_configs_20.json:1-22 | CatBoost fallback default config ile egitilir; grid search sifir | CB_* id prefix'li 8-12 CatBoost config entry'si ekle |
| 8 | YUKSEK | 5 farkli kutle-bolgesi binning (4 mevcut + 1 yeni ekstrapolasyon onerisi) | pfaz01:640, pfaz08:2478/3374, pfaz12:184, pfaz09:369 | Tez tablo vs. sekil tutarsizligi; hakem/juri guvenilirlik riski | core_modules/mass_region.py'ye tek assign_mass_region(A, scheme) SSoT olustur; 6 inline site degistir |
| 9 | YUKSEK | PFAZ8 7 renk dict sadece {RF,XGBoost,DNN} -- CatBoost gri/mor fallback alir | visualization_master_system.py:1595,1708,1778,2222,2956,3025,3069 | CatBoost cizimde ayirt edilemez; DNN key'i artik dead weight | MODULE_LEVEL MODEL_COLORS sabitini tanimlayip 7 siteye bagla; CatBoost icin renk ata |
| 10 | YUKSEK | Multiseed per-job injection: global seed override yetmez | parallel_ai_trainer.py:573,660,716,777 | 5 kosum ayni config id → md5 sabiti → ayni agirliklar → sahte std=0 | Her job config dict'ine 'random_seed':S enjekte et; toplu override CALISMIYOR |
| 11 | YUKSEK | data_loader.py default arg 'aaa2.txt' -- nuc_v2'ye gecis sessiz eski semanin okunmasina yol acar | data_loader.py:47 | Test/script cagrisi argumansiz olursa eski veri okunur; metadata.json stale kalir | Default 'nuc_v2.txt' yap VEYA required arg; pfaz_status.json tamamen 'pending' sifirla |
| 12 | YUKSEK | ANFIS (PFAZ3) scaling filtresi yok -- config allowed_scalings sadece PFAZ2'yi governer | anfis_parallel_trainer_v2.py:1131-1192 | ANFIS disk'teki tum scaling varyantlarini tuketir; config SSoT iddiasi ANFIS icin gecersiz | Asimetriyi belgelenle; PFAZ3 README + CLAUDE.md'ye not duşülmeli |

---

## ADIM 0 — Hazırlık + yedek
- [x] `nuclear-data-revision` güncel, working tree temiz (bu commit'ten sonra).
- [x] Değişecek dosyaların `.bak` kopyası: `config.json`, `core_modules/feature_set_builder.py`,
      `pfaz_modules/pfaz01_dataset_generation/dataset_generator.py`,
      `pfaz_modules/pfaz02_ai_training/parallel_ai_trainer.py`.
- [x] `pfaz_status.json` mevcut durumu not edilir (yeni output klasörü → sıfırlanacak).
> **DONE (2026-06-08):** Hazırlık tamamlandi; onceki uretim QA bulgulari yukarıdaki tabloya eklendi.

## ADIM 1 — config.json güncelle (düşük risk)
> **DONE (commit 764b33abf, 2026-06-08)**
- [x] `data_file` → `data/nuc_v2.txt` (Stone IAEA audit duzeltilmis veri; aaa2.txt referans olarak kalir).
- [x] `pfaz01.dataset_sizes` → `[150, 267]` (100 ve 200 çıkartıldı).
- [x] `pfaz01.scalings` → `['NoScaling', 'Standard']` (ANFIS Standard için; ağaçlar NoScaling).
- [x] `pfaz02.models` → `['RF', 'XGBoost', 'CatBoost']`.
- [x] `pfaz02.allowed_feature_sets` → `[AZS, AZNS, AZSMC, ZB2EMCS, AZSB2E, AZSBMS, AZSMCBMS]`. nn/np setleri reddedildi.
- [x] `pfaz02.allowed_scalings` → ağaçlar için `NoScaling`; ANFIS için ayrı.
- [x] `output_dir` (2 yer) → `C:\Users\Hakan Yakut\Desktop\ahmet\hpcv1_outputs_nucv2\` (BUG-133 mutlak-yol kuralı korundu).
- [x] **UYARI (QA bulgusundan):** Config'e 'CatBoost' eklemek YETMEZ. parallel_ai_trainer.py:1297 _mt_norm dict'inde 'CatBoost'/'CB' entry OLMALI; yoksa her CatBoost job sessizce atlanir (BUG-QA-1). Config degisikligini tek basina yapip PFAZ2 calistirma -- once ADIM 2'deki kod duzeltmesini yap.
- [x] **Doğrulama:** `python main.py --check-deps`; config json valid.

## ADIM 2 — CatBoost modelini pfaz02'ye etkinlestir (orta risk)
> **DONE (commit 764b33abf, 2026-06-08) -- BUG-QA-1 duzeltmesi**
**QA dogrulamasi:** CatBoost bir "kod kalintisi" DEGILDIR. `CatBoostTrainer` sinifi parallel_ai_trainer.py:764'te TAMAMEN uygulanmis ve :1388'de dispatch'e baglanmistir. Yapilmasi gerekenler:

- [x] **(a) KRITIK -- BUG-QA-1 duzeltmesi:** parallel_ai_trainer.py:1297 `_mt_norm` dict'ine `'CB': 'CB', 'CatBoost': 'CB'` eklendi. Satirindaki yorum da guncellendi.
- [x] **(b) training_configs_20.json'a CB_* configleri:** 12 adet CB_* config eklendi; n_estimators [100,200,300] x learning_rate [0.03,0.05,0.1] x max_depth [4,6,8] gridi (n_estimators/learning_rate/max_depth isimleri kullaniyor -- BUG-QA-6 cozuldu). Toplam 12 CatBoost config.
- [x] **(c) PFAZ9 model_id path builder:** guard'li; dusuk oncelik; dogrulandi.
- [x] `allow_writing_files=False`, `verbose=0`.
- [x] **Dogrulama:** master smoke: model_type=CatBoost, val R2=0.94; metrics.json'da model_type='CatBoost' goruluyor. catboost 1.2.10 kuruldu.

## ADIM 3 — Multiseed (5 tohum) wiring (orta risk)
> **DONE (commit 764b33abf, 2026-06-08) -- BUG-QA-2/10 duzeltmesi**
**QA duzeltmesi -- onceki plandaki satir numarasi yanlistir:**
- Eski plan: "seed=42 hardcode parallel_ai_trainer.py:1363" -- YANLIS. Satir 1363 artik o kod degil.
- Gercek durum: seed_tracker'in audit log cagrisi :1556'da `seed=42, # Currently hardcoded` -- bu sadece raporlama logu, modelin gercek seed'i degil.
- Gercek per-model seed: :573 (RF), :660 (XGB), :716 (LGB), :777 (CatBoost) -- her biri `self.config.get("random_seed", md5(config_id))` pattern'i kullanir.

- [x] **Dogru multiseed implementasyonu:** Her egitim config dict'ine `'random_seed': S` key'i ENJEKTE EDILDI (S in [42, 7, 123, 456, 789]). Global override YETMEZ -- md5(config_id) fallback devreye girerdi.
- [x] Her seed icin ayri cikti alt-klasoru: seed_X/ alt-klasor + mean/std/CI95 + Excel/JSON (MultiSeedPFAZ2Runner).
- [x] seed_tracker :1556'daki '42 hardcode' gercek seed ile guncellendi.
- [x] metrics.json'a 'random_seed' alani eklendi.
- [x] **Dogrulama:** RF 5 tohum → 5 farkli R2; std=0.00136>0. Onceki seed'siz config: md5-deterministik (geriye uyumlu, std=0 sahte-istikrar kalktı). Tohum listesi: [42, 7, 123, 456, 789] -- Kemal karari.

## ADIM 4 — Dual-değerlendirme (random + ekstrapolasyon teşhisi) (YUKSEK RISK / YENI ALTYAPI)
> **ADIM 4-B DONE (commit 43ceb8c45, 2026-06-08) -- Kemal karari: B secenegi (gercek ekstrapolasyon)**
**QA not:** Bu adim "orta risk" degil. Kitle-bolgesi holdout ayrı uretici-tuketici sozlesmesi gerektiriyor (KURAL 47).

**ON KOSULLAR:**
- [x] **kutle-bolgesi SSoT olusturuldu (BUG-QA-8):** `core_modules/mass_region.py` olusturuldu.
  KANONIK 4-bolge: Light(A<40)/Medium(40-100)/Heavy(100-160)/VeryHeavy(>160).
  nuc_v2 dagilimi: 31/70/79/87 (en dengeli; 5-bolge >300 ve 220-300 bos/seyrek idi).
  Ekstrapolasyon icin ayri 3-bolge semasi: Inner(<70)/Mid(70-150)/Outer(>150) = 60/105/102.
  pfaz08 (3 site) + pfaz12 band_analyzer SSoT'a baglandi. pfaz09/pfaz01'de gercek binning yok (dogrulandi).
- [x] **Ekstrapolasyon split FORMAT_CONTRACT belgelendi:** pfaz04b modulunde docstring.

**Adim icerigi -- SECENEK B (gercek ekstrapolasyon, Kemal karari):**
- [x] **A secenegi REDDEDILDI:** A (mevcut modeli agir bolgede test) saf ekstrapolasyon DEGIL (random split modeli agir cekirdekleri zaten gormus). B (ic bolgeden yeni model egit) gercek ekstrapolasyon.
- [x] Yeni modul: `pfaz_modules/pfaz04b_extrapolation/ExtrapolationEvaluator` (standalone, main.py'ye baglanmamis). Ic bolge A<150 train/val; dis bolge A>=150 holdout test. MM/QM ayri. NoScaling.
- [x] **SONUCLAR (master dogruladi, gercek holdout):**
  MM extrap R2 ort +0.246 (max 0.384 RF/CatBoost) → agir bolgeye KISMI genelleme.
  QM extrap R2 ort -0.076 (RF ic-val 0.83 → dis 0.04 COKUS; XGBoost/CatBoost NEGATIF).
  n_outer: MM=100, QM=82.
- [x] **TEZ-KRITIK:** "QM ekstrapolasyonu coker, MM kismen genellesir" iddiasi ILK KEZ GERCEK holdout ile kanitlandi. QM agir-deforme bolgede asiri-uyum/zayif-genelleme. Onceki random-split sonuclari iyimserdi.

## ADIM 5 — bm_spin feature ekle (IKI dosya degisiklik gerekli -- "dusuk risk" DEGILDIR)
> **DONE (commit aefa1e708, 2026-06-08) -- BUG-QA-4 duzeltmesi**
**QA duzeltmesi:** Onceki plan "tek dosya degisiklik" diyordu -- YANLISTIR. bm_spin sadece `scripts/faz_lokal_deneme.py:49`'da mevcuttu; pfaz_modules/ altinda HICBIR yerde yoktu.

- [x] **(1) theoretical_calculations_manager:** `bm_spin = I*(2*I-1)/((I+1)*(2*I+3))` hesaplaniyor (SPIN kolunundan; Schmidt early-return'lerinden BAGIMSIZ → odd-odd setlerde de mevcut). `inf/nan guard→0`. I=0.5 → bm_spin=0 (beklenen).
- [x] **(2) feature_combination_manager.py:** FEATURE_ABBREV'e BMS=bm_spin eklendi. 2 yeni MM-odakli set: AZSBMS [A,Z,SPIN,bm_spin], AZSMCBMS [A,Z,SPIN,magic_character,bm_spin] (tek-token, underscore yok → BUG-123 positional-split guvenli).
- [x] **FIZIK DOGRULAMA (master):** I=0.5→0, 1.5→0.2, 3.5→0.467, 4.5→0.545. Formul dogru; payda sifir degil.
- [x] **Dogrulama:** metadata.json'da 'bm_spin' feature_names'de gorunuyor. kisaltmalar-listesi.tex guncellendi.

## ADIM 1.5 -- Downstream consumer guvenligi (YENI -- ADIM 2-5 tamamlandiktan sonra)
> **DONE (commit 0e94c2c49, 2026-06-08) -- BUG-QA-5/8/9/11 duzeltmesi**

- [x] **PFAZ5 bare read_csv duzelt (BUG-QA-5):** faz5_cross_model_analysis.py:169 metadata.json ilk okunarak col_names ile `header=None+names` ile okuma eklendi; metadata yoksa bare-read fallback. 1464 dataset hizalama dogrulandi. PFAZ4 equivalenti DOGRULANDI-YOK (o iddia uydurmaymis; sadece PFAZ5 fix gerekliydi).
- [x] **PFAZ8 renk dict'leri (BUG-QA-9):** modul-seviye MODEL_COLORS sabiti tanimlandi (CatBoost #F44336 dahil 6 model); 7 inline renk dict baglandi. feat_cols listelerine (:3562,:3819) bm_spin eklendi (guard'li, geriye uyumlu).
- [x] **Kutle-bolgesi SSoT (BUG-QA-8):** `core_modules/mass_region.py` olusturuldu. Kanonik 4-bolge + ekstrapolasyon 3-bolge; pfaz08 (3 site) + pfaz12 band_analyzer baglandi.
- [x] **data_loader.py default arg (BUG-QA-11):** default 'aaa2.txt' → 'nuc_v2.txt'. pfaz_status.json TUM fazlar 'pending' sifirlandi.
- [x] **pfaz_status.json sifirlandi:** stale metadata.json riski ortadan kaldirildi (KURAL 100).

## ADIM 6 — Lokal smoke (TRUBA öncesi)
> **DONE (commit 57efbda5c, 2026-06-08) -- PFAZ1/2/3 smoke PASS**
- [x] `pfaz_status.json` sifirlandi (ADIM 1.5'te yapildi).
- [x] `python main.py --pfaz 1 --mode run` → **1537 dataset** uretildi (nuc_v2, 7 FS; bm_spin setleri TARGET_RECOMMENDED_SETS ile wiring duzeltildi, AZSBMS feature_names=[A,Z,SPIN,bm_spin] metadata dogrulandi).
- [x] PFAZ2 kismi smoke → RF=37 + XGBoost=27 + CatBoost=36 model; CatBoost test R2=0.64 (BUG-QA-1 uctan uca dogrulandi).
- [x] PFAZ3 ANFIS smoke → 19 model; ~7 s/model.
- [x] Sure olculdu → TRUBA tahmini ~1 saat (110 worker).

> **BUG-178/QA-3 KAPANDI (commit 5d53d5744, 2026-06-08):** PFAZ04 Best_Model secimi duzeltildi -- argmin pred_cols (yanlis) → argmin err_cols/abs_error (dogru). CatBoost ile kotulesmis kririk hata kapatildi.

## ADIM 7 — TRUBA submit paketi (KEMAL ONAYI ŞART)
> **KEMAL ONAYI BEKLIYOR (2026-06-08) -- Lokal smoke gecti; pipeline hazir; submit Kemal onayina takildi.**
- [ ] `truba/slurm_jobs/` guncelle (yeni output, 3 model, multiseed).
- [ ] PFAZ akisi 1→2→3→4→5→7→9→12→13→6→8 (PFAZ10 ATLA).
- [ ] Kemal TRUBA ciktisi/komut teyidi (CLAUDE.md TRUBA workflow) → submit.

---

## ACIK / KAPANDI

### Kapanan kararlar (bu oturum)
- **CatBoost config:** 12 CB_* config, n_estimators x learning_rate x max_depth -- UYGULANARAK KAPATILDI.
- **Multiseed tohum:** [42, 7, 123, 456, 789] -- Kemal onayladi, UYGULANARAK KAPATILDI.
- **Kutle-bolgesi SSoT:** 4-bolge kanonik + 3-bolge ekstrapolasyon -- KAPATILDI (mass_region.py).
- **Ekstrapolasyon secenegi:** B (ic bolgeden yeni model) -- Kemal karari, UYGULANARAK KAPATILDI.
- **PFAZ5 bare read_csv:** KAPATILDI (Adim 1.5).

### HALA ACIK (bir sonraki oturum)
- **ADIM 7:** Kemal TRUBA onayi bekleniyor. Pipeline hazir; lokal smoke gecti.
- **Raman QM zenginlestirme (opsiyonel):** lokal kanit mevcut; Kemal onayi bekleniyor.

### Kapatilan (bu oturum 2026-06-08)
- **BUG-QA-3 / BUG-178 KAPANDI:** PFAZ04 Best_Model abs_error argmin duzeltmesi (commit 5d53d5744).
- **ADIM 6 TAMAMLANDI:** PFAZ1 1537 dataset + PFAZ2 smoke (RF/XGB/CB) + PFAZ3 ANFIS smoke (commit 57efbda5c).

## TAMAMLANAN LOKAL KANIT (bu plan öncesi)
- FAZ-LOKAL-DENEME: nuc_v2>aaa2, MM genellesir, QM ekstrapolasyon coker → `outputs_lokal_deneme/lokal_deneme_sonuc.csv`.
- nn/np probe: REDDEDILDI → `outputs_lokal_deneme/nnnp_probe_sonuc.csv`.
- CatBoost lokal en guclu model → Adim 2 gerekçesi.
- Sure: TRUBA paralel ~4.5 dk (Sprint15 scope; yeni sema ~5-10×).

**NOT (QA 2026-06-05):** Lokal kanit CatBoostTrainer'in tam kurulu oldugunu dogruluyor (:764+:1388). Prefix-filter BUG-QA-1 lokalde de tetiklenebilir -- lokal test sirasinda metrics.json'da CatBoost gozukmuyor ise ilk kontrol edilen yer :1297 olmali.

*Master Opus kararları; her kod adımı önce yedek + adım sonu doğrulama; submit Kemal onayı.*
