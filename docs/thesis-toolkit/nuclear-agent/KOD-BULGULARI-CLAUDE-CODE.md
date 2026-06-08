# KOD & ÇIKTI BULGULARI — Claude Code İnceleme Listesi

> Kaynak: nucdatav2-truba MCP (gerçek çıktılar) + /mnt/project kaynak dosyaları (2026-06-03).
> Bu, Claude Code'un doğrulayıp düzeltmesi için somut, dosya-satır bazlı bulgular listesidir.
> Her madde "GÖZLEM → KANIT → CLAUDE CODE NE YAPMALI" formatında.
> KURAL 30 (runtime simülasyonu) ve KURAL 32 (varsayım yasağı) gereği: bunları statik okumayla
> değil, çalıştırarak/grep'leyerek TEYİT et, sonra düzelt.

---

## BULGU-A1 — ANFIS pipeline çökmüş: 1225 işten 1224 FAILED [EN KRİTİK]
**GÖZLEM:** ANFIS eğitimlerinin neredeyse tamamı başarısız.
**KANIT:** `hpcv1_outputs/anfis_models/anfis_training_summary.json`
- `total_jobs: 1225, successful: 1, failed: 1224`
- 1200 işin hatası: `"No valid training data in /arf/scratch/ahmacar/hpcv1_outputs/generated_datasets/<DS>"`
- ~24 iş: val_R2 negatif veya <0.5 (diverge/poor)
- Tek başarılı iş (`QM_ALL_S80_AZB2EBEA_Standard_Stratified_NoAnomaly / CFG_SubClust_5`):
  train r2=0.2936, val r2=0.7933, test r2=0.2603 → tutarsız (val şanslı).
**CLAUDE CODE NE YAPMALI:**
1. ANFIS data-loader'ı bul (muhtemelen `anfis_*trainer*.py` / `pfaz_modules/`). "No valid
   training data" stringini grep'le, hangi koşulda fırlatıldığını gör.
2. RUNTIME SİMÜLASYONU: tek bir dataset klasöründe (`generated_datasets/<DS>/`) loader'ı
   elle çalıştır. Hangi dosyayı arıyor? `.csv` mi `.xlsx` mi? Hangi yolda (mutlak/göreli,
   TRUBA scratch vs local)? Beklediği kolonlar (`feature_cols` + target) gerçek dosyada var mı?
3. Kök neden adayları: (a) yol uyuşmazlığı (scratch path local'de yok), (b) dosya formatı
   (loader csv bekliyor ama dosya yok / kolon adı farklı), (c) target kolon adı (`QUADRUPOLE
   MOMENT [Q]` vs beklenen). Hangisi olduğunu KANITLA, sonra düzelt.
4. Düzeltince 1 dataset'te başarıyla eğitildiğini göster, sonra genele yay.

## BULGU-A2 — Optuna tek-değer optimize ediyor → val'e overfit
**GÖZLEM:** AutoML var ve çalışıyor ama yanlış metriği optimize ediyor.
**KANIT:** `hpcv1_outputs/automl_results/*.json` (MM/QM × rf/xgb/lgb, 30 trial/hedef).
Her trial tek `value` (val/CV R²). QM RF best value=0.8992 → AMA `final_summary.json`'da
aynı QM RF test_r2=0.2313. Optuna val'i 0.90'a çıkarmış, test 0.23 (gap 0.67).
**CLAUDE CODE NE YAPMALI:**
1. Optuna objective fonksiyonunu bul (automl/optuna ilgili .py). Şu an `return val_r2`
   (veya CV) tarzı.
2. Gap-cezalı objective'e çevir: `objective = val_r2 - lambda * max(0, abs(train_r2 -
   test_r2) - 0.15)`, lambda≈1.0. train ve test R²'yi trial içinde hesapla.
3. NOT: Bu eğitim/seçim mantığını değiştirir → KURAL 29, Kemal onayı + TRUBA'da yeniden koşu.

## BULGU-A3 — LightGBM kullanılmış (dokümantasyon/memory yanlış)
**GÖZLEM:** "LightGBM/CatBoost/SVR eğitime DEĞİL" notu (Sprint 13) gerçeğe aykırı.
**KANIT:** `automl_results/MM_lgb_automl.json`, `QM_lgb_automl.json` var; automl_summary.json'da
`"lgb"` bölümü dolu (MM lgb best=0.8444, QM lgb best=0.8860).
**CLAUDE CODE NE YAPMALI:** İlgili dokümanları (`claude-hatalarim-ve-dersler.md`, sprint
notları, CLAUDE.md) düzelt: LightGBM AutoML'de KULLANILIYOR. Tez metodoloji bölümü de
buna göre güncellenmeli (RF + XGBoost + LightGBM + ANFIS).

## BULGU-A4 — Özet rapor "best val" ve "best test"i AYRI çekiyor (gap denetimi yok)
**GÖZLEM:** `final_summary.json` üçlüyü saklıyor ama özetleme tutarlılığı denetlemiyor.
**KANIT:** `per_target_best` her hedef için `AI_best_val_r2` ve `AI_best_test_r2`'yi AYRI
alanlar olarak veriyor — bunlar aynı modelden mi yoksa "en iyi val veren" + "en iyi test
veren" farklı modeller mi belirsiz. Üst düzey `ai_best_val_r2=0.9138` ve
`ai_best_test_r2=0.8957` muhtemelen FARKLI datasetlerden (biri QM val, diğeri başka).
**CLAUDE CODE NE YAPMALI:**
1. Özet üreten kodu bul (`comprehensive_excel_reporter.py` / `best_model_selector.py` /
   final_summary yazıcısı). Seçim mantığını grep'le (`nlargest`, `idxmax`, `sort_values`).
2. Seçimi "aynı model satırında train/val/test üçlüsü + gap<0.15" koşuluna bağla. "En iyi
   val" ile "en iyi test"i ayrı ayrı en-iyi seçmeyi bırak.
3. Tüm tablolara `gap` kolonu ekle (PATTERN-4: kolon adı tutarlılığı).

## BULGU-A5 — Eski/mock ensemble değeri (R²=0.98) dolaşımda
**GÖZLEM:** /mnt/project'teki `ensemble_evaluation_report.json` R²≈0.98 veriyor; bu üretim
özetiyle (final_summary.json) çelişiyor.
**KANIT:** `faz7_ensemble_pipeline.py` incelendiğinde mock/np.random veri akışı izi vardı
(önceki analiz). Gerçek özet final_summary.json (QM test 0.23, MM test 0.78).
**CLAUDE CODE NE YAPMALI:** `faz7_ensemble_pipeline.py` ve `ensemble_evaluator.py`'de gerçek
veri mi mock mu kullanıldığını RUNTIME ile doğrula (KURAL 30). Mock ise: ya gerçek veriyle
besle ya da bu çıktıyı tezden/rapordan çıkar. R²=0.98 tezde KULLANILMAMALI.

## BULGU-A6 — cross_model_evaluator.py geçersiz per-nucleus R² hesaplıyor (şüpheli)
**GÖZLEM:** Önceki kaynak incelemesinde `cross_model_evaluator.py`'nin per-nucleus R²'yi
`1 - (error/target)²` gibi bir formülle hesapladığı görüldü — bu standart R² değil, tek
nokta için R² zaten tanımsız.
**CLAUDE CODE NE YAPMALI:** Bu dosyada R² hesabını grep'le, gerçek formülü gör. Tek-nokta
"R²" raporlanıyorsa kaldır/düzelt (yanıltıcı; Hoca bunu da eleştirebilir). Doğru metrik:
residual (|y_true−y_pred|) veya dataset-geneli R².

## BULGU-A7 — QM verisi az/dengesiz (kod değil, veri tasarımı)
**GÖZLEM:** QM datasetleri ağır-bölge ağırlıklı, çoğu çekirdekte QM boş, test ~10 nokta.
**KANIT:** `generated_datasets/QM_ALL_S80_AZB2EBEA_Standard_Stratified_NoAnomaly/metadata.json`:
91 çekirdek, mass_region {light<40:1, medium:37, heavy>100:53}, magic %0, n_test=10.
`aaa2_enriched_with_theory.csv`: birçok çekirdekte QUADRUPOLE MOMENT boş (Na-24/26, Cu-64...).
**CLAUDE CODE NE YAPMALI:** Yeni QM dataset üretiminde (GÖREV 0-B): QM-dolu çekirdekleri
Excel'den süz (A8), bölge dengesini düzelt, test setini büyüt. Dataset üretici
(`generate_comprehensive_datasets.py` / `data_enricher.py`) buna göre parametrize edilmeli.

## BULGU-A8 — Çekirdek kimliği eğitim çıktısında kayboluyor (sample_N)
**GÖZLEM:** ANFIS çıktısı çekirdekleri `sample_0, sample_1...` diye anonimleştiriyor.
**KANIT:** anfis_training_summary.json tek başarılı işte `nucleus_train: [sample_0...sample_71]`.
**CLAUDE CODE NE YAPMALI:** Bu A8 kuralının teknik nedeni. Çekirdek-bazlı analiz GEREKTİĞİNDE
kaynak = `.xlsx` + `metadata.json` (isimli). Eğitim CSV'si isimsiz olması NORMAL (sorun değil),
ama residual/küratörlük analizi ASLA sample_N üzerinden değil, xlsx eşlemesiyle yapılır.
İSTEĞE BAĞLI iyileştirme: ANFIS çıktısına gerçek çekirdek adını da yazmak (izlenebilirlik).

---

## ÖZET — Düzeltme öncelik sırası (master kararı, Kemal onayına tabi)
1. **GÖREV 0**: Başarılı model envanteri (yeni dataset'ten ÖNCE — belki tutarlı model vardır).
2. **BULGU-A1**: ANFIS "No valid training data" bug'ı (ANFIS kolu tümüyle boş, en kritik).
3. **BULGU-A4 + A2**: Seçim/özet mantığına gap<0.15 filtresi + gap-cezalı Optuna.
4. **GÖREV 0-B**: QM başarı-odaklı yeni dataset (envanter "yok" derse).
5. **BULGU-A5, A6**: Mock/şüpheli metrikleri temizle (tez güvenilirliği).
6. **BULGU-A3, A8**: Dokümantasyon düzeltmeleri (LightGBM, izlenebilirlik).

> Tüm düzeltmeler KURAL 29: plan → Kemal onayı → uygula. TRUBA koşusu gerektirenler retrain-runner.
