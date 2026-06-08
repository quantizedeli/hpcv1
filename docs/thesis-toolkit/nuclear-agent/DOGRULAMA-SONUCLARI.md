# DOĞRULAMA SONUÇLARI — Gerçek Veriyle (MCP üzerinden)

> Kaynak: `nucdatav2-truba` MCP connector ile `hpcv1_outputs/` doğrudan okundu (2026-06-03).
> Bu, önceki TESHIS-VE-STRATEJI.md'deki "[DOĞRULANMALI]" maddelerinin GERÇEK cevaplarıdır.
> Artık tahmin yok — her madde gerçek dosya çıktısına dayanıyor.

---

## ÖZET: Hoca %100 haklı. Sorun kanıtlandı ve kök neden bulundu.

`final_summary.json` (gerçek, mock değil — PFAZ1-6 tamam, 880 AI config + 578 ANFIS kaydı)
`per_target_best` bölümü Hoca'nın eleştirisini **birebir doğruluyor**:

| Hedef | Model | val R² | test R² | gap | Durum |
|---|---|---|---|---|---|
| QM | RF (AI) | **0.9138** | **0.2313** | **0.68** | KATASTROFİK overfit |
| QM | ANFIS | **0.9218** | **0.0756** | **0.85** | KATASTROFİK overfit |
| MM | XGBoost (AI) | 0.8379 | 0.7834 | **0.05** | ✓ TUTARLI (tek savunulabilir) |
| MM | ANFIS | 0.9056 | 0.5614 | 0.34 | Tutarsız |

Hoca'nın "eğitim %92, test %50" dediği tablo = QM satırları. **Tam isabet.**

---

## DOĞRULANMALI maddelerinin cevapları

### (a) R²=0.98 gerçek mi mock mu? → CEVAP: O DEĞER ARTIK YOK; gerçek özet farklı.
`/mnt/project`'teki eski `ensemble_evaluation_report.json` (R²=0.98) bu üretim koşusunda
KULLANILMIYOR. Gerçek üretim özeti `hpcv1_outputs/reports/final_summary.json` ve oradaki
en iyi değerler yukarıdaki tablo. **R²=0.98 figürü tezde kullanılmamalı** (eski/mock kalıntısı).
En iyi gerçek değerler: AI val=0.91/test=0.90 (genel), ama per-target kırılımda QM test çöküyor.

### (b) train/val/test üçlüsü ayrı kolon olarak var mı? → CEVAP: EVET, JSON'larda VAR.
ANFIS `metrics.train/val/test.r2` olarak açıkça saklıyor. Örnek (tek başarılı ANFIS işi):
train r2=0.2936, val r2=0.7933, test r2=0.2603. Üçlü mevcut — ama özet rapora
"best val" + "best test" diye AYRI AYRI en-iyiler olarak çekilmiş, gap denetimi yok.
**Yani veri var, raporlama disiplini yok.** (KURAL: gap kolonu eklenecek.)

### (c) aaa2 ve THESIS_COMPLETE_RESULTS gerçek hâli? → CEVAP: Gerçek, zengin, çekirdek isimli.
`aaa2_results/aaa2_enriched_with_theory.csv`: gerçek çekirdek etiketleri (`1 H 2`, `27 Co 58`,
`75 Re 188`...) + MM/QM deneysel değerleri + ~50 fiziksel feature (β2, magic_dist, shell_gap,
deformation_type, Q0_intrinsic...). Çekirdek-bazlı residual + fiziksel-gerekçeli ayıklama
TAMAMEN MÜMKÜN.

---

## YENİ KRİTİK BULGULAR (önceden bilinmiyordu)

### BULGU-1: ANFIS pipeline'ı pratikte çökmüş — 1225 işten 1224'ü FAILED.
`anfis_training_summary.json`: total_jobs=1225, **successful=1**, failed=1224.
- 1200 iş: "No valid training data in /arf/scratch/.../generated_datasets/..." → ANFIS
  dataset'leri OKUYAMAMIŞ (yol/veri/format hatası, çalışma zamanı).
- ~24 iş: val_R2 negatif veya <0.5 (diverge/poor).
- Tek başarılı iş bile tutarsız (train=0.29/val=0.79/test=0.26).
**Sonuç:** Tezde "ANFIS sonuçları" diye sunulan ne varsa ya bu tek işten ya da AI tarafından.
Bu, MM ensemble R²=−3.18 (BUG-127) bulgusunun da arka planını açıklıyor.

### BULGU-2: Optuna VAR ve düzgün çalışıyor (ama yanlış şeyi optimize ediyor).
`automl_results/*.json`: gerçek Optuna, hedef başına 30 trial, RF/XGB/LGB. Trial'lar tek
`value` optimize ediyor (val/CV R²). QM RF best value=0.8992 → ama aynı modelin test'i 0.2313.
**Optuna küçük val setine overfit ediyor.** Çözüm net: objective'i gap-cezalı yap
(`val_r2 − λ·max(0, gap−0.15)`) VEYA seçimi "val yüksek + gap<0.15" filtresine bağla.
NOT: LightGBM kullanılmış (memory'de "no LightGBM" yazıyordu — güncellenmeli).

### BULGU-3: QM verisi az ve heterojen — kök fiziksel neden.
- Birçok çekirdekte QM değeri BOŞ (Na-24/26, Cu-64, çoğu ağır çekirdek). QM seti MM'den seyrek.
- Örnek QM dataset metadata: 91 çekirdek, **%53 ağır (A>100), %1 hafif, magic çekirdek %0**,
  val=9 / test=10 nokta. Test 10 noktada R² çok oynak → val=0.79 muhtemelen şans.
**QM'nin çökmesi şaşırtıcı değil:** az + dengesiz + küçük test. Bu fiziksel/istatistiksel
gerçek, tezde dürüstçe "QM veri yetersizliği" olarak raporlanabilir (savunulabilir).

### BULGU-4: Veri yapısı çift katmanlı (Kemal'in uyarısı doğrulandı).
Her dataset klasörü (`generated_datasets/<DS>/`): `train/val/test` hem **.csv** (eğitim;
ham+ölçekli sayı, çekirdek ismi YOK, ilk kolonlar A,Z) hem **.xlsx** (içerik/inceleme;
çekirdek isimli) + `metadata.json` (tam künye: hangi çekirdek, kütle bölgesi, spin/parite
dağılımı, scaler parametreleri).
**KURAL (A8):** Veri-seti içeriğine bakarken / çekirdek ayıklarken KAYNAK = .xlsx (+ metadata.json
+ aaa2_enriched .xlsx). Asla .csv'den çekirdek kimliği çıkarma — orada `sample_N`/isimsiz.

---

## GÜNCELLENMİŞ STRATEJİ (gerçek veriyle netleşti)

Önceki strateji doğruydu; gerçek veri onu keskinleştirdi:

1. **MM-XGBoost zaten tutarlı (gap=0.05).** Bu tezin sağlam çekirdeği. Önce bunu
   train/val/test üçlü tabloyla düzgün raporla → Hoca'nın eleştirisinin büyük kısmı kapanır.

2. **QM için iki yol:**
   - (a) Dürüst raporlama: "QM verisi az/dengesiz; model val'e overfit; bu YZ'nin sınırı + veri
     sınırı" — savunulabilir bilimsel bulgu. Schmidt odd-odd'da uygulanamaz teziyle birleşir.
   - (b) İyileştirme denemesi: gap-cezalı Optuna + fiziksel-gerekçeli QM çekirdek küratörlüğü
     (ağır-bölge ağırlığını dengele, ölçüm-belirsizliği yüksek olanları metadata ile işaretle).
   Hangisi? TANI sonrası karar (A2 onay akışı).

3. **ANFIS "No valid training data" hatası ÖNCE çözülmeli** — yoksa ANFIS kolu tümüyle boş.
   Bu bir runtime/path bug'ı (KURAL 30 — runtime simülasyonu). retrain-runner'ın ilk işi bu.

4. **Optuna kararı (Kemal kararsızdı) → NET:** gap-cezalı objective'e geç. Gerçek veri
   gösteriyor ki mevcut "tek-değer Optuna" overfit üretiyor. Düşük riskli, yüksek kazançlı.

---

## Agent anayasasına eklenen yeni kural (Kemal talimatı)
**A8 — Veri kaynağı ayrımı:** Dataset içeriği/çekirdek kimliği için kaynak = `.xlsx` +
`metadata.json` + `aaa2_enriched_*.xlsx`. `.csv` yalnızca model eğitimi içindir (isimsiz/ölçekli).
Çekirdek ayıklama/ekleme (A2) kararları ASLA .csv'ye bakılarak verilmez.

---

## QA Dogrulama -- nuc_v2 Migrasyonu Hazirligi (2026-06-05)

**Yontem:** 5 boyutlu multiagent QA (41 ajan): model-callsites, excel-writers, visualization, bug-ledger, config-ssot; adversaryal dogrulama ile her bulgu baska agent tarafindan redde denendi.

**Sonuclar:** 32 dogrulanmis / 4 reddedilen / 6 dusuk-bilgi

---

### REDDEDILEN BULGULAR (bunlari tekrar gundeme getirme)

| Baslik | Konum | Red gerekçesi |
|--------|-------|---------------|
| PFAZ04 pivot_table MultiIndex flatten -- CatBoost yeni Model_Category ile yanlis kolon adlari | unknown_nuclei_predictor.py:799-805 | pandas pivot_table aggfunc=['mean','count'] her zaman 2-tuple uretir; f-string flatten dogru calisir; PFAZ10 bu sayfayi okumaz; ek CatBoost kolonu Excel'de gorsel olarak eklenebilir ama hic bir downstream consumer etkisi yok |
| PFAZ04 generate_aaa2_comparison_excel wide-pivot MultiIndex -- ucuncu seviye sorunu | unknown_nuclei_predictor.py:879-885 | pivot_table iki deger + bir columns ekseni her zaman 2-tuple; CatBoost uc model uretir, kolumlar dogru flatten edilir (RF_y_pred, XGBoost_y_pred, CatBoost_y_pred); "ucuncu seviye" iddiasi kod tarafindan desteklenmiyor |
| PFAZ09 MC Excel 'High_Uncertainty' sayfasi -- nuc_v2 + bm_spin ile genisleyince PFAZ10 reader bozulur | monte_carlo_simulation_system.py:1241-1245 | PFAZ10, High_Uncertainty sayfasini OKUMAZ (tam repo grep'i dogruladi); sayfa genislemesi saf kosmetik; hicbir downstream breakage yok |
| PFAZ06 Excel 18-sayfa writer openpyxl satir limiti asiminda sessiz truncation | pfaz06_final_reporting.py | _write_df_chunked (satir 161-181) max_rows=50_000 ile her buyuk sayfa icin kullaniliyor; satir say% 50k'yi asinca otomatik bolunuyor (All_AI_Models, All_AI_Models_2 vs.); sessiz veri kaybi yok |

---

### DOGRULANAN SAGLAM NOKTALAR

- **CatBoostTrainer TAMAMEN kurulu:** sinif :764, dispatch :1388 -- bir "kod kalintisi" degil, uretim kodu.
- **Config SSoT ift-ekleme yok:** auto-append (:1955-1967) + whitelist (:1974-1980) birlikte calisir; 'CatBoost' config'e eklendiginde tam bir entry uretilir; mukerrer yok.
- **9 mevcut feature set config'de tanimli:** config.json allowed_feature_sets'teki tum 9 set (AZB2EMCS, AZSB2E, AZS, ZB2EMCS, AZSMC, AZSMCB2E, AZSMCBEPA, AZSBEPA, AZSNNNP) feature_combination_manager.py'de karsilik buluyor; KeyError riski yok.
- **ANFIS Standard scaling uzerinde calisiyor:** PFAZ3 NoScaling + Standard datasetleri tuketen gercek ANFIS istatistigi mevcut.
- **nuc_v2.txt fiziksel olarak mevcut:** data/ altinda dosya var; Stone IAEA audit ile duzeltilmis versiyon.
- **output_dir BUG-133 kasitli tasarim intact:** config.json mutlak yol `hpcv1_outputs/`; degistirilmemeli; TRUBA scratch uyumu korunuyor.

---

### 32 DOGRULANMIS BULGUNUN OZET SINIFLAMASI

**5 KRITIK (TRUBA submit oncesi ZORUNLU duzeltme):**
1. CatBoost prefix-filter sessiz skip (parallel_ai_trainer.py:1297)
2. CatBoost/RF/XGB md5(config_id) seed -- multiseed std sahte-sifir (:573,660,777,1556)
3. PFAZ04 Best_Model argmin pred degeri uzerinde (yanlis model secimi) (:907)
4. bm_spin PFAZ1'de yok -- KURAL-47 BUG-123 tekrar riski (scripts/faz_lokal_deneme.py:49 only)
5. PFAZ5 bare pd.read_csv -- metadata guard yok (:169)

**12 YUKSEK:** CatBoost yanlis config key'leri (:773-775); training_configs_20.json bos; PFAZ8 renk dict tutarsizligi (7 site); multiseed per-job injection; data_loader.py default arg; ANFIS scaling asimetrisi; PFAZ04 argmin logic bug; PFAZ9 model path builder (legacy/guard'li -- dusuk oncelik); bm_spin ikinci bulgu (excel-writers boyutu); PFAZ02 robustness NaN; PFAZ13 ragged HP kolunlari; kutle-bolgesi 5 farkli tanim.

**9 ORTA:** Seed tracker :1556 hardcode; PFAZ02 sheet truncation (latent); PFAZ8 SHAP feat_cols bm_spin yok; PFAZ8 supplemental hardcoded xlsx yolu; PFAZ12 nuclear_band 3. farkli binning; PFAZ09 6-bin pivot farkli; DISCRETE_FEATURES bm_spin yok (dogru -- continuous feature); PFAZ13 partial headerless guard stale; CatBoost auto-append dead code.

**6 DUSUK/BILGI:** Bootstrap inf point_estimate; PFAZ06 stats index; PFAZ8 SHAP best-model 'cat' filter eksik; target whitelist bm_spin yok; BUG-05 satir numarasi yanlis (:1363 → :1556); allowed_scalings NoScaling-only sprintten kalma.

*QA dogrulama | 2026-06-05 | 41 agent, adversaryal dogrulama, master Opus fiziksel dosya teyidi*

---

## ADIM Dogrulama Kayitlari — nuc_v2 Uygulama (2026-06-08)

Her adim: subagent kod yazdi → master Opus bagimsiz dogruladi (py_compile + fonksiyonel smoke).

### ADIM 1 + ADIM 2 + ADIM 3 (commit 764b33abf)

**Dogrulama yontemi:** `python -c "import py_compile; py_compile.compile('...', doraise=True)"` + kucuk 1-dataset lokal egitim smoke.

| Kontrol | Sonuc |
|---------|-------|
| config.json JSON valid | PASS |
| data_file=nuc_v2.txt | PASS |
| output_dir mutlak yol korundu (BUG-133) | PASS |
| _mt_norm'a CB/CatBoost eklendi | PASS (grep dogrulandi) |
| training_configs_20.json 12 CB_* entry | PASS |
| model_type='CatBoost' metrics.json'da goruluyor | PASS |
| val R2 CatBoost smoke | 0.94 |
| 5 tohum → 5 farkli RF R2 | PASS |
| std > 0 (ornek: 0.00136) | PASS |
| catboost 1.2.10 kurulu | PASS |

### ADIM 5 (commit aefa1e708)

| Kontrol | Sonuc |
|---------|-------|
| theoretical_calculations_manager py_compile | PASS |
| bm_spin formul: I=0.5→0, 1.5→0.2, 3.5→0.467, 4.5→0.545 | PASS |
| AZSBMS/AZSMCBMS feature_combination_manager'da kayitli | PASS |
| metadata.json'da bm_spin feature_names'de goruluyor | PASS |
| kisaltmalar-listesi.tex BMS satiri eklendi | PASS |
| Alt-cizgi yok (BUG-123 positional-split guvenli) | PASS |

### ADIM 1.5 (commit 0e94c2c49)

| Kontrol | Sonuc |
|---------|-------|
| data_loader.py default 'nuc_v2.txt' | PASS (grep dogrulandi) |
| pfaz_status.json tum fazlar 'pending' | PASS |
| core_modules/mass_region.py olusturuldu | PASS (py_compile) |
| 4-bolge kanonik fonksiyon: Light/Medium/Heavy/VeryHeavy | PASS |
| pfaz08 3 site mass_region'a baglandi | PASS |
| pfaz12 band_analyzer SSoT'a baglandi | PASS |
| faz5_cross_model metadata guard | PASS (py_compile) |
| MODEL_COLORS sabiti 6 model (CB dahil) | PASS |
| 7 inline renk dict modül sabitine baglandi | PASS |

### ADIM 4-B (commit 43ceb8c45)

| Kontrol | Sonuc |
|---------|-------|
| pfaz04b_extrapolation py_compile | PASS |
| FORMAT_CONTRACT docstring mevcut | PASS |
| MM extrap R2 (ortalama, gercek holdout) | +0.246 |
| QM extrap R2 (ortalama, gercek holdout) | -0.076 |
| n_outer MM | 100 |
| n_outer QM | 82 |
| Max MM R2 (RF/CatBoost) | 0.384 |
| QM RF ic-val → dis R2 gecisin dramatikligi | 0.83 → 0.04 |
| main.py'ye baglanmamis (standalone, kasitli) | DOGRULANDI |

**Genel sure ozeti:** Tum 4 commit master tarafindan py_compile + fonksiyonel smoke ile bagimsiz dogrulandi. Subagent "PASS" demesi tek basina kabul edilmedi; her seferinde ana shell'de teyit yapildi.
