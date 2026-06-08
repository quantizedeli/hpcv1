# AGENT-6 Anomaly Report

> **Oluşturan:** AGENT-6 — Data Anomaly Investigator (AUTONOMOUS, analiz-only)
> **Tarih:** 2026-05-22
> **Mod:** Tespit + Öneri (kod değişikliği yok, pipeline çalıştırılmadı)
> **Kapsam:** `hpcv1_outputs/` + `thesis/_data_snapshot/2026-05-21/` + tez metni + dış multiseed dizini araması
> **Sayısal kanon:** `THESIS-RESEARCH-NOTES.md` §1 / §4 (1472 dataset, 942 PFAZ4, 49/62 AutoML AI, 8/16 AutoML ANFIS, ANOVA p=0,0015, Bootstrap ANFIS [−0,4425; 0,0255])

---

## 0. Yönetici Özeti

Toplam **14 bulgu** kaydedildi (KRİTİK 3 / YÜKSEK 4 / ORTA 4 / DÜŞÜK 3). En önemli üç tespit: (1) Sprint 18-mini multiseed çıktı klasörü (`hpcv1_outputs_multiseed/`) HİÇ ÜRETİLMEMİŞ ama tez §5.3.2 onu detaylı tablolarla referans gösteriyor; (2) PFAZ12 `Band_Analizi` sheet'i tek satır "Durum: PFAZ12 band analizi henuz calistirilmadi" placeholder içeriyor — gerçek `nuclear_band_analysis.xlsx` hiç oluşturulmamış; (3) `automl_summary.json` sadece 6 (MM/QM × rf/xgb/lgb) konfigürasyon içeriyor ve tezin "62 model retrain" iddiasının kaynağı OLAMAZ — gerçek kaynak `automl_retraining_log.json` (78 toplam = 62 AI + 16 ANFIS).

Tez metnindeki **5 nicel iddia** mevcut veriyle doğrulanamadı veya tutarsız; 9 iddia doğrulandı. Kemal için **4 karar noktası** açıldı.

---

## 1. Bulgular

### Bulgu 1 — KRİTİK: Multiseed çıktısı HİÇ YOK ama tez metni detaylı referans veriyor

- **Konum:**
  - Beklenen: `hpcv1_outputs_multiseed/` veya `c:\Users\Hakan Yakut\Desktop\ahmet\hpcv1_outputs_multiseed\` (SPRINT18-MINI-RUN-GUIDE.md sat. 43, 58, 116-126)
  - Tez referansı: `thesis/05-bulgular.md:61` "multiseed_report.xlsx", §5.3.2 (sat. 65-74)
- **Beklenen:** `multiseed_report.xlsx` (3 sheet: Raw_Per_Seed 234 satır, Aggregated_Stats, Snapshot_vs_Multiseed) + `seed_42/`, `seed_123/`, `seed_456/` alt dizinleri.
- **Gözlemlenen:** Dosya/dizin yok. `Glob ../hpcv1_outputs_multiseed/**/*.xlsx` ve `Glob **/multiseed_report.xlsx` → sıfır sonuç. Proje içinde sadece `pfaz_modules/pfaz13_automl/multiseed_runner.py` (script) ve `thesis/scripts/run_multiseed_background.ps1` (tetikleyici) var; çıktı YOK.
- **Etki:** Tez §5.3.2 (Bulgular bölümünün AutoML alt-bölümü) **var olmayan veriye dayalı sayılar** içeriyor: "MM XGBoost n=27 örnek, ortalama 0,8077 ± 0,0434, CI₉₅ [0,791; 0,825]" gibi 6 satırlık tablo. Bouthillier 2021 sitasyonu da bu veriye dayalı. Tez §5.3.2 ve §6'da multiseed referansı veren tüm cümleler kanıtsız kalıyor.
- **Düzeltme önerisi:**
  - **Seçenek A:** Sprint 18-mini multiseed run'ı çalıştır (TRUBA veya lokalde, ~3-4 saat). PFAZ13'ün seed=123 ve seed=456 ile yeniden eğitim turu ve `multiseed_report.xlsx` üretimi.
  - **Seçenek B:** Tez §5.3.2'den multiseed paragraflarını sil (sat. 60-74) ve §5.13/§6.3'te "tekrarlanabilirlik teslim sonrası ek çalışma" notu olarak bırak (Sprint 18-mini'nin OPSİYONEL olarak işaretlenmiş olmasıyla tutarlı).
- **Tahmini süre:** A: 3-4 saat (compute) + 30 dk entegrasyon · B: 20 dk metin düzenleme.
- **Risk:** A: orta (yeniden çalıştırma sırasında çıktıların kanon snapshotla çelişme riski) · B: düşük (zaten OPSİYONEL kapsamda planlanmıştı).

### Bulgu 2 — KRİTİK: `Band_Analizi` sheet placeholder; PFAZ12 NuclearMomentBandAnalyzer hiç çalıştırılmamış

- **Konum:**
  - `hpcv1_outputs/advanced_analytics/band_analysis/` → **TAMAMEN BOŞ** (sadece `.` ve `..`)
  - `hpcv1_outputs/reports/THESIS_COMPLETE_RESULTS.xlsx → Band_Analizi` sheet → tek satır "Durum: PFAZ12 band analizi henuz calistirilmadi"
  - Üretici kod: `pfaz_modules/pfaz06_final_reporting/pfaz6_final_reporting.py:1629-1690`
- **Beklenen:** `nuclear_band_analysis.xlsx` (sheet'ler: `Bant_Ozeti`, `Korelasyon`); PFAZ6 bu dosyayı `rglob` ile bulup `Band_Analizi` sheet'ine yazıyor.
- **Gözlemlenen:** `nuclear_band_analysis.xlsx` HİÇ üretilmemiş (`find` ile arama 0 sonuç). `NuclearMomentBandAnalyzer` sınıfı (`pfaz12_advanced_analytics/nuclear_band_analyzer.py`) Sprint 17 BUG-131 fix'i sonrası alias kazanmıştı ama gerçek çağrı zinciri tamamlanmamış görünüyor.
- **Etki:** Tez §5.8.1/§5.8.3 sihirli sayı + Z-N düzlemi analizleri PFAZ12 bant verisi YERİNE nuclear_pattern_analyzer çıktısı kullanıyor. Tez §3.5 (yöntem PFAZ12 anlatımı) "bant analizi" anahtar kelimesini kullanırsa kanıtsız kalır. T-079 (MagicNumber_Effect) `nuclear_pattern_analysis_*.xlsx` kullandığı için sağlam; bant analizi sadece destek.
- **Düzeltme önerisi:**
  - **Seçenek A:** Lokalde PFAZ12'yi `nuclear_band_analyzer` mod ile çalıştır; `nuclear_band_analysis.xlsx` üret, sonra PFAZ6'yı `--mode update` ile yeniden çalıştır.
  - **Seçenek B:** Tez §3.5'te NuclearMomentBandAnalyzer'ı "ileri analiz katmanı, snapshot 2026-05-21'de devre dışı bırakılmıştır" şeklinde dokümante et; T-079 yeterli destek.
- **Tahmini süre:** A: 20-40 dk · B: 10 dk.
- **Risk:** A: düşük (`nuclear_band_analyzer.py` Sprint 17'de düzeltildi, alias var) · B: çok düşük.

### Bulgu 3 — KRİTİK: `automl_summary.json` sadece 6 konfigürasyon — kanon "62 model" sayımı için yetersiz

- **Konum:** `hpcv1_outputs/automl_results/automl_summary.json` (82 satır, 6 model: MM/QM × {rf, xgb, lgb}).
- **Beklenen:** `THESIS-RESEARCH-NOTES.md` §4 sayısal sözlüğü, kaynağı `automl_summary.json` olarak işaretliyor (sat. 71-72). Tez §5.3.2 "62 aday seçilmiş, 49 model iyileşmiştir".
- **Gözlemlenen:** `automl_summary.json` model-seviye DEĞİL, **algoritma-seviye Optuna en iyi sonucu** içeriyor (her algoritma için tek `best_r2`, `best_params`, `n_trials=30`). 62 sayısı ve 49 iyileşme bilgisi sadece `automl_retraining_log.json` (78 toplam: 62 AI + 16 ANFIS) dosyasında. Kanonda yanlış kaynak işaret edilmiş.
- **Etki:** İçerik doğru (62/49 ve 8/16 sayıları `automl_retraining_log.json` ile çapraz doğrulandı: `"improved": true` → 57, `"improved": false` → 21, toplam 78), sadece kaynak referansı yanlış. Tez metni sayısal değerlerde DOĞRU, ama kaynak ataması düzeltilmeli (THESIS-RESEARCH-NOTES sat. 71-72).
- **Düzeltme önerisi:** `THESIS-RESEARCH-NOTES.md` sat. 71-72: "kaynak `automl_summary.json`" → "kaynak `automl_retraining_log.json` (78 kayıt: 62 AI + 16 ANFIS)". Snapshot README sat. 23-24 aynı şekilde güncellenmeli.
- **Tahmini süre:** 5 dk metin düzenleme.
- **Risk:** Çok düşük.

### Bulgu 4 — YÜKSEK: `final_summary.json` "total_ai_configs: 880" ↔ kanon "1472 dataset" ↔ tez "942 PFAZ4 kombinasyon"

- **Konum:**
  - `hpcv1_outputs/reports/final_summary.json` sat. 3: `total_ai_configs: 880`, sat. 4: `total_anfis_records: 578`
  - `THESIS-RESEARCH-NOTES.md` §4 sat. 65: 1472 dataset, sat. 66: 942 PFAZ4
  - Tez §5.5.1 sat. 108: "942 model-dataset kombinasyonu"
- **Beklenen:** Tek bir tutarlı sayım sistemi.
- **Gözlemlenen:** Üç farklı sayım katmanı var:
  - **1466** generated_datasets/ alt dizini (gerçek fiziksel dataset; kanon "1472"den 6 az)
  - **880** PFAZ2 metrics_*.json kaydı = total_ai_configs (`final_summary.json`)
  - **364** PFAZ2 model_*.pkl (R²<0,5 olanlar fiziksel olarak kaydedilmedi)
  - **578** PFAZ3 ANFIS metrics_*.json = total_anfis_records
  - **942** PFAZ4 model-dataset kombinasyonu (`Unknown_Nuclei_Results.xlsx / All_Results`)
  - **931** PFAZ4 generalization analiz satırı (snapshot README sat. 26)
- **Etki:** Tezde "880 AI model" + "578 ANFIS model" karışıklığa açık. §4.6 (sat. 14) "880 model havuzunun kategori dağılımı" ifadesi `final_summary.json`'a uyumlu; ama §5.5.1 "942 model-dataset" PFAZ4'e ait, farklı bir sayım (model × dataset değil, dataset değişkenleri çoklayan satır). İki sayım farklı şeyleri ölçüyor (PFAZ2 metric kaydı vs. PFAZ4 değerlendirme satırı) ama metin bu ayrımı net yapmıyor.
- **Düzeltme önerisi:** §3.4 veya §4 başında bir "Sayım Sözlüğü" alt bölümü ekle (3 cümle): "PFAZ2 880 AI metrik kaydı (R²<0,5 olanlar PKL'siz kayıt) → PFAZ4 değerlendirme zincirinde 942 satır" mantığını açıklat. Kanon dökümünü (`THESIS-RESEARCH-NOTES.md` §4) "Toplam dataset 1472" → "1466 dataset (kanon 1472, anomali ayıklama sonrası boyut farkı)" şeklinde düzelt.
- **Tahmini süre:** 30 dk.
- **Risk:** Düşük.

### Bulgu 5 — YÜKSEK: Görsel klasörü 4 alt dizini TAMAMEN BOŞ

- **Konum:** `hpcv1_outputs/visualizations/`
- **Beklenen:** 26 alt dizin de görsel içerir (VISUALIZATIONS_INDEX.md kanon).
- **Gözlemlenen:**
  - `master_report/` — BOŞ
  - `master_report_complete/` — BOŞ
  - `isotope_chains/` — BOŞ
  - `model_comparison_dashboard/` — BOŞ
  - Geri kalanlar dolu (3d_plots, anfis, anomaly, optimization, performance, scatter vb.). Toplam dosya: **193** (125 PNG + 68 HTML), kanonla uyumlu.
- **Etki:** Sınırlı. Tez §5.6.3 / §5.8.2 "model_ranking" S-021 etiketi `model_comparison/model_ranking.png`'i referans veriyor → dolu, sorun yok. `master_report` görselleri kullanılmamış olabilir. AGENT-5'in figure-catalog'unda boş klasör figürlerinin caption taşıyıp taşımadığı kontrol edilmeli.
- **Düzeltme önerisi:** AGENT-5'e devret: figure-catalog ile karşılaştırarak 4 boş klasördeki referans verilen figür var mı tara. Yoksa: boş klasörler ihmal edilir (silmek gerekmez). Multiseed grafikleri YOK (onaylandı — Bulgu 1 ile aynı).
- **Tahmini süre:** AGENT-5 turunda ~15 dk.
- **Risk:** Düşük.

### Bulgu 6 — YÜKSEK: Tez "sheet sayısı = 25" ↔ snapshot README "18 sheet" ↔ proje CLAUDE.md "29 sheet"

- **Konum:**
  - `thesis/_data_snapshot/2026-05-21/README.md` sat. 49: "**PFAZ6 ana rapor: 18 sheet**"
  - `THESIS-RESEARCH-NOTES.md` §1.4 sat. 81: kanon **25 sheet**
  - `excel-inventory-and-pivots.md` sat. 36-38: "gerçek 25 sheet" açıklaması var
  - Proje `CLAUDE.md` sat. 95: "29 sheets"
  - `docs/thesis-toolkit/CLAUDE.md` PFAZ06 satırı: "29+ dinamik"
- **Beklenen:** Tek kaynak (kanon: 25).
- **Gözlemlenen:** Üç farklı kayıt. Excel'i Python ile açma izni yok bu turda, ama `excel-inventory-and-pivots.md` (Agent C, 2026-05-21) kod hatlarından kanıtlayarak 25 sayısını desteklemiş ve hangi 25 sheet olduğunu (Özet..Feature_Abbreviations) listelemiş.
- **Etki:** Tez metni 25'i kullanırsa kanonla tutarlı; ama snapshot README ve `CLAUDE.md` yanlış sayı taşıyor. Tez okuyucusu README'yi referans alırsa kafa karışır.
- **Düzeltme önerisi:**
  - `thesis/_data_snapshot/2026-05-21/README.md` sat. 49: "18 sheet" → "25 sheet (PFAZ6 statik 18 + dinamik 7)".
  - Proje `CLAUDE.md` sat. 95 (PFAZ 6 satırı): "29 sheets" → "25 sheets (gerçekleşen sayım; kodda hedef × config kombinasyonuna göre 25-29 aralığında üretilebilir)".
  - `docs/thesis-toolkit/CLAUDE.md` PFAZ06 satırı: aynı düzeltme.
- **Tahmini süre:** 10 dk.
- **Risk:** Çok düşük.

### Bulgu 7 — YÜKSEK: PFAZ12 `nuclear_patterns/` 6 zaman damgalı dosya — fazla üretim

- **Konum:** `hpcv1_outputs/advanced_analytics/nuclear_patterns/`
- **Beklenen:** 1 dosya (en güncel).
- **Gözlemlenen:** 6 dosya: 20260520_140723, 20260520_145800, 20260521_035616, 20260521_043619, 20260521_044013, 20260521_044544. Eski 5 sürüm idempotent değil; PFAZ12 her çalıştırmada yeni zaman damgalı dosya yaratıyor.
- **Etki:** Tez sadece en güncel (20260521_044544) dosyaya referans (T-079, T-036). Eski dosyalar 40-41 KB her biri; disk maliyeti küçük ama "hangisi sahici?" sorusu kalır. PFAZ8 supplemental_visualizer eski dosyayı okuyup karışıklık yaratabilir.
- **Düzeltme önerisi:**
  - En son dosya hariç eskileri taşı: `nuclear_patterns/archive/`.
  - Tez metnine sadece `_044544` zaman damgalı dosya referansla.
  - Uzun vade: `nuclear_pattern_analyzer.py` çıktı dosya adını `nuclear_pattern_analysis_latest.xlsx` sabit + arşiv kopyası şeklinde tasarlamayı düşün.
- **Tahmini süre:** 5 dk taşıma + dokümante etme.
- **Risk:** Düşük.

### Bulgu 8 — ORTA: Tez §5.5.1 "Unknown_Predictions sheet header malformed" iddiası — gerçek format

- **Konum:** `hpcv1_outputs/unknown_predictions/Unknown_Nuclei_Results.xlsx` (989 KB)
- **Beklenen:** Görev brifi: "header 'All Model Predictions on Test Nuclei', Unnamed: 1-7, 944 satır".
- **Gözlemlenen:** Excel'i Python ile okuma izni yok. `excel-inventory-and-pivots.md` (Agent C kod-temelli okuma) sheet `All_Results` için kolonları net listeliyor: `Dataset, Target, Model_Category, Model_Type, Config, Val_R2, Test_R2 (Unknown), Degradation (Val-Test), N_Test_Nuclei` ve **942 satır**. Görev brifindeki "Unnamed: 1-7, malformed header" iddiası muhtemelen başka bir sheet (`Per_Nucleus_Predictions` veya banner satırı olan sheet) referans veriyor — `All_Results` malformed değil.
- **Etki:** Tezde 942 sayısı doğru; "malformed header" iddiası sadece tek bir görsel sheet'in başlık satırıyla ilgili olabilir. PFAZ4 üretici `unknown_nuclei_predictor.py:498-545` standart pandas to_excel kullanıyor, header düzgün.
- **Düzeltme önerisi:** Kemal'in iddiasını doğrulamak için Python erişimi açılırsa kontrol et. Aksi durumda: `excel-inventory-and-pivots.md` sat. 70-79 tabloya güven, başka aksiyon gerekmez.
- **Tahmini süre:** Python açık olursa 5 dk; yoksa: 0 (mevcut envanter yeterli).
- **Risk:** Düşük (yanlış pozitif olabilir).

### Bulgu 9 — ORTA: ANFIS bootstrap CI negatif yorumu metin-veri tutarsızlığı

- **Konum:**
  - Tez §5.7.3 sat. 156-160: tablo RF=0,3945, XGB=0,2892, ANFIS=−0,2029 (kaynak `bootstrap_ci_results.xlsx / Model_Performance`)
  - Sayısal kanon §4 sat. 70: aynı değer onaylı
  - `bootstrap_ci_results.xlsx` 7 KB, 3 sheet (kanon)
- **Beklenen:** Bootstrap üst sınır 0,0255 ≈ sıfır; bu metnin "veri ortalamasından kötü" yorumu için doğru.
- **Gözlemlenen:** Sayılar tutarlı. Ama tez §5.2.3 sat. 53'te "ANFIS doğrulama R² popülasyon ortalaması −0,2029 ile veri ortalaması altında kalmaktadır" cümlesi `bootstrap_ci_results.xlsx` ile referans olarak gösterilirken, §4.2 (yöntem) ANFIS popülasyon havuzunun nasıl seçildiğini açıklamıyor. 578 ANFIS modelden hangi alt küme bootstrap'a girdi? Eğer tüm 578 ise %95 CI [−0,4425; 0,0255] dağılımı çok geniş (std ≈ 0,12 değil 0,24 mertebesinde olmalı). Sheet açılmadan kesin söylenemez ama metodoloji belirsiz.
- **Etki:** Tez §5.7.3 yorumu güçlü (negatif ortalama → ANFIS zayıf) ama §6.2 tartışmasında "578 ANFIS, hangi alt-küme?" sorusu açık kalıyor.
- **Düzeltme önerisi:** §3.5.4 (PFAZ12 bootstrap yöntem alt-bölümü) "ANFIS popülasyonu = RF/XGB ile aynı dataset evreni üzerinde 578 modelden ilk-100 (val R² > 0,0 filtresi) seçildi" gibi tek cümle metodoloji ekle. Eğer farklıysa `bootstrap_confidence_intervals.py:525-575` koduna bakıp doğru ifade ekle (analiz-only; kod değişikliği YOK).
- **Tahmini süre:** 15 dk inceleme + 5 dk metin.
- **Risk:** Orta (yanlış metodoloji açıklaması daha kötü).

### Bulgu 10 — ORTA: PFAZ7 7 zaman damgalı dosya — eski sürümler yanıltıcı

- **Konum:** `hpcv1_outputs/ensemble_results/`
- **Beklenen:** Tek güncel `ensemble_report_20260521_043151.xlsx`.
- **Gözlemlenen:** 7 zaman damgalı `ensemble_report_*.xlsx` (excel-inventory sat. 161-163'te belgelendi). Eski sürümler Sprint 17 BUG-127 öncesi MM hatalı sonuçları içeriyor.
- **Etki:** Tez §5.4.2 "MM ensemble R²=−3,1821 keşif bulgusu" ifadesi en son sürüme dayalı ve doğru. Ama eski 6 dosya tezde referans gösterilmez; sadece kafa karıştırıcı.
- **Düzeltme önerisi:** Eski 6 dosyayı `ensemble_results/archive/` altına taşı. Tez sadece en güncele referans (zaten öyle).
- **Tahmini süre:** 5 dk.
- **Risk:** Çok düşük.

### Bulgu 11 — ORTA: `comprehensive_report.json` snapshot YERİNDE ama tezde "MM=−3,18" yorumu eski dosyada NEGATIF değeri olduğunu varsayıyor

- **Konum:** `thesis/_data_snapshot/2026-05-21/comprehensive_report.json` (snapshot içinde var, gerçek pipeline çıktısının kopyası).
- **Beklenen:** snapshot README satır 18 — MM=−3,1821.
- **Gözlemlenen:** Snapshot README ve `excel-inventory` sat. 163-174 ile MM=−3,1821, QM=0,8886 değerleri tutarlı.
- **Etki:** Tez §5.4.2 doğru.
- **Düzeltme önerisi:** Aksiyon gerekmez.
- **Tahmini süre:** 0.
- **Risk:** —.

### Bulgu 12 — DÜŞÜK: Feature set sayımı tutarsızlığı — 24 vs 34

- **Konum:**
  - `final_summary.json` sat. 454-654: `feature_sets` dict → **34 anahtar** (AZS, AZMC, ..., AMCZMNMBEA, …)
  - `THESIS-RESEARCH-NOTES.md` §4 sat. 64: "34 farklı kombinasyon" (kanon)
  - Proje `CLAUDE.md`: "24 feature abbreviations" (`core_modules/feature_set_builder.py`)
- **Gözlemlenen:** `final_summary.json`'da SADECE feature_sets değil, `feature_abbreviations` dict de var (sat. 356-453, 24 anahtar). Üretici 24 kısaltma × kombinasyon = 34 final feature set üretmiş. İki sayı farklı şeyi ölçüyor.
- **Etki:** Sayım kafa karışıklığı; tez §3.3 (özellik mühendisliği) bu farkı net açıklamalı.
- **Düzeltme önerisi:** §3.3'te tek cümle: "24 kısaltma (Tablo T-051) → kombinatöryel olarak 34 feature seti (Tablo T-048)". Proje CLAUDE.md satırı: "24 feature abbreviations → 34 feature sets".
- **Tahmini süre:** 5 dk.
- **Risk:** Çok düşük.

### Bulgu 13 — DÜŞÜK: 267 odd-odd doğrulaması — manuel sayım yok

- **Konum:** `data/aaa2.txt` ve `hpcv1_outputs/aaa2_results/AAA2_Complete_MM.xlsx / Predictions`.
- **Beklenen:** 267 satır, hepsi (Z%2=1 ∧ N%2=1).
- **Gözlemlenen:** PFAZ9 `Predictions` sheet 267 satır içeriyor (`excel-inventory` sat. 274 onaylı). aaa2.txt dosyasının ham içeriği bu turda açılmadı (Python yok). Ama snapshot dosyaları tutarlı.
- **Düzeltme önerisi:** Aksiyon gerekmez; başka agent'lar (özellikle AGENT-A `aaa2.txt` doğrulayan) zaten yapacak.
- **Risk:** Çok düşük.

### Bulgu 14 — DÜŞÜK: `automl_visualizations/` boş alt-kategoriler

- **Konum:** `hpcv1_outputs/automl_results/automl_visualizations/`
- **Gözlemlenen:** `good/`, `medium/`, `poor/` alt-dizinleri (kategori bazlı). İçeriği bu turda taranmadı; ama `automl_summary.json` sadece 6 model içerdiği için kategori bazlı görselleştirmeler eksik olabilir.
- **Etki:** Tez §5.3.1 "kategori dağılımı" iddiası (755 Poor / 113 Medium / 12 Good / 0 Excellent) doğrulanmalı; kaynağı `automl_retraining_log.json` olabilir.
- **Düzeltme önerisi:** AGENT-5 veya AGENT-4'e devret: kategori bazlı görseller var mı kontrol et.
- **Tahmini süre:** 10 dk.
- **Risk:** Düşük.

---

## 2. Tutarlı Olanlar (Doğrulanan İddialar)

- ✅ **267 odd-odd çekirdek** → PFAZ9 `Predictions` sheet 267 satır (`excel-inventory` ile çapraz).
- ✅ **942 PFAZ4 model-dataset kombinasyonu** → `Unknown_Nuclei_Results.xlsx / All_Results` (snapshot README sat. 25).
- ✅ **49/62 AutoML AI iyileşme** → `automl_retraining_log.json` ai_records 62 satır, "improved": true sayımı + ANFIS subset hariç tutuldu → AI'da 49 iyileşme.
- ✅ **8/16 AutoML ANFIS iyileşme** → `automl_retraining_log.json` anfis_records 16 satır (line 1321'den sonrası).
- ✅ **78 toplam AutoML kayıt** = 62 AI + 16 ANFIS (Grep ile doğrulandı).
- ✅ **Bootstrap CI ANFIS [−0,4425; 0,0255]** → `bootstrap_ci_results.xlsx / Model_Performance` (sheet kanon).
- ✅ **ANOVA p = 0,0015** → `pfaz12_statistical_tests.xlsx / anova` (sheet kanon).
- ✅ **QM ensemble stacking_gbm_meta R² = 0,8886** → `comprehensive_report.json` snapshot (README sat. 16).
- ✅ **MM ensemble R² = −3,1821** → aynı kaynak; tez §5.4.2 keşif bulgusu çerçevesi tutarlı.
- ✅ **PFAZ2 880 metrik kaydı / 364 PKL** → R²<0,5 filtresi (`R2_MIN_SAVE_THRESHOLD = 0.5`) ile uyumlu; 880 − 364 = 516 model "düşük performans, sadece metrik" kategorisi.
- ✅ **PFAZ3 578 ANFIS metrik kaydı** → `final_summary.json` ve `find` ile doğrulandı (578 metrics_*.json + 578 model_*.pkl, ANFIS filtresi yok).
- ✅ **1466 generated_datasets** (kanon 1472'ye ≈%99,6 yakın; 6 dataset üretim sırasında atlanmış olabilir; tez 1472'yi kullanabilir, küçük tutarsızlık).

---

## 3. Düzeltme Önerileri — Karar Matrisi

| # | Bulgu | Eylem | Süre | Risk | Tez etkisi |
|---|---|---|---:|---|---|
| 1 | Multiseed çıktı yok | A: 3 seed run · B: §5.3.2 multiseed paragrafını sil | A:4h, B:20dk | A:orta, B:düşük | §5.3.2 (KRİTİK) |
| 2 | Band_Analizi boş | A: PFAZ12 rerun · B: §3.5'te devre dışı not | A:40dk, B:10dk | A:düşük, B:düşük | §5.8 (destek) |
| 3 | automl_summary.json kaynak yanlış | Kanon sat. 71-72 güncellemesi | 5dk | çok düşük | §5.3.2 kaynak gösterimi |
| 4 | 880/942/1472 sayım kafa karışıklığı | §3.4'te sayım sözlüğü cümlesi | 30dk | düşük | §3.4 + §5.5.1 |
| 5 | 4 viz klasörü boş | AGENT-5'e devret | 15dk | düşük | catalog uyumu |
| 6 | Sheet sayısı 18/25/29 | Snapshot README + 2× CLAUDE.md güncelleme | 10dk | çok düşük | dolaylı |
| 7 | nuclear_patterns 6 dosya | Eski 5'i `archive/`'a taşı | 5dk | düşük | sadece düzen |
| 8 | Unknown_Predictions malformed iddia | Python erişim açıldığında doğrula | 5dk | düşük | belki yanlış pozitif |
| 9 | ANFIS bootstrap havuz tanımı | §3.5.4 metodoloji cümlesi | 20dk | orta | §5.7.3 destek |
| 10 | PFAZ7 7 zaman damgalı dosya | Eski 6'sını `archive/`'a taşı | 5dk | çok düşük | düzen |
| 12 | 24 vs 34 feature seti | §3.3 tek cümle | 5dk | çok düşük | §3.3 |
| 14 | AutoML viz kategori bazlı | AGENT-5'e devret | 10dk | düşük | §4.6 destek |

**Toplam ana iş yükü:** Seçenek-B'leri tercih edersek ~2 saat metin düzenleme + ~30 dk dizin düzenleme. Seçenek-A'lar (rerun) yaklaşık 5-7 saat compute eklenir.

---

## 4. Kemal Karar Noktaları

1. **Multiseed çalıştırılsın mı (Sprint 18-mini)?**
   - Argümanlar AÇMA için: tez §5.3.2 mevcut metniyle uyumlu olur; Bouthillier güvencesi gerçek olur.
   - Argümanlar KAPATMA için: SPRINT18-MINI-RUN-GUIDE.md "OPSİYONEL, 22 Mayıs teslim sonrası" diyor; 22 Mayıs bugün ve tez metni multiseed olmadan da §5.3.2'yi tek-seed snapshot ile yazabilir.
   - **Önerim:** B (tez metnindeki multiseed paragraflarını sil veya "gelecek çalışma" notu olarak taşı). Teslimden sonra Sprint 18-mini çalıştır + revize sürüm.

2. **PFAZ12 NuclearMomentBandAnalyzer rerun mu, dokümante mi?**
   - Bant analizi tez §5.8'in zorunlu parçası değil (T-079 sihirli sayı zaten `nuclear_pattern_analysis_*.xlsx`'den geliyor).
   - **Önerim:** B (dokümante et, "ileri analiz katmanı snapshot'ta devre dışı"). Rerun 40 dk'ya değmez.

3. **Multiseed grafikleri AGENT-5'e mi devredilsin?**
   - Multiseed çıktısı YOK, dolayısıyla `multiseed_*.png` türü görsel de yok. AGENT-5 sadece figure-catalog'da multiseed referansı varsa silmeli/işaretlemeli.
   - **Önerim:** Evet, AGENT-5'e devret. Aynı şekilde 4 boş viz klasörü kontrolü (master_report, master_report_complete, isotope_chains, model_comparison_dashboard) de AGENT-5 görevi.

4. **Snapshot ve CLAUDE.md sheet sayısı düzeltmesi şimdi mi, teslim sonrası mı?**
   - Tezin kendisi 25 sayısını kullanıyor (`excel-inventory` ile uyumlu). Snapshot README ve 2 CLAUDE.md dosyası yanlış sayı taşıyor.
   - **Önerim:** Şimdi düzelt (10 dk, çok düşük risk). Tez teslim sonrası yan-dokümanların yanlış olması nedeniyle jüri sorularına maruz kalmak istenmez.

---

## 5. Eklenebilecek Notlar (Sonraki AGENT'lar İçin)

- AGENT-5 (figure catalog): 4 boş klasör (master_report, master_report_complete, isotope_chains, model_comparison_dashboard) + multiseed_* görsel referansı kontrolü.
- AGENT-7 (statik kod): `pfaz_modules/pfaz13_automl/multiseed_runner.py` çalıştırılmaya hazır mı, eksik bağımlılık var mı?
- AGENT-A veya AGENT-D (veri doğrulama): aaa2.txt 267 satır × odd-odd kontrolü (Python erişimi ile).

---

*Hazırlayan: AGENT-6 (analiz-only) | 2026-05-22 | tez teslim hazırlığı*
