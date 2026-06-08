# nuclear_data_team — Kalıcı takım konfigürasyonu

## Takım yapısı
- **nuclear-data-physicist** (Opus) — master/orkestratör. Plan kurar, alt-agent dispatch eder,
  her dönen sonucu ana shell'de DOĞRULAR, dokümante eder, Kemal onayına sunar.
- **metric-recomputer** (Haiku) — train/val/test üçlü tablo + gap türetir. Yargısız.
- **nucleus-diagnostician** (Sonnet) — çekirdek-bazlı residual/leverage + fiziksel gerekçe, A2.
- **retrain-runner** (Sonnet) — ANFIS bug fix → gap-cezalı Optuna → küratörlü yeniden eğitim, TRUBA.
- **thesis-writer** (Sonnet) — sonuç bölümü + Hoca cevabı, SAÜ format, KURAL-C.

## Kanonik sonuç konumları
- `hpcv1_outputs/reports/final_summary.json` — GERÇEK özet (per_target_best).
- `hpcv1_outputs/anfis_models/anfis_training_summary.json` — ANFIS (1/1225 başarılı).
- `hpcv1_outputs/automl_results/*.json` — Optuna trial'ları (RF/XGB/LGB, 30/hedef).
- `hpcv1_outputs/aaa2_results/aaa2_enriched_with_theory.csv` — gerçek çekirdek + MM/QM + ~50 feature.
- `hpcv1_outputs/generated_datasets/<DS>/{train,val,test}.xlsx` + `metadata.json` — içerik (A8).
- Doğrulama hub: `docs/thesis-toolkit/nuclear-agent/DOGRULAMA-SONUCLARI.md`.

## Kanonik sayılar (DOĞRULANMIŞ)
QM RF val=0.9138/test=0.2313 | QM ANFIS val=0.9218/test=0.0756 | MM XGB val=0.8379/test=0.7834
(gap=0.05, tutarlı) | MM ANFIS val=0.9056/test=0.5614. R²=0.98 YASAK (mock/eski).

## CV-KANONİK tutarlılık (2026-06-03 — ölçüt güncellemesi)
Tek 15-noktalı val/test KIRILGAN (CV ±0.27). Tutarlılık ölçütü = CV `r2_test_mean ± std`
(`cv_results_*.json`), tek val DEĞİL. **MM=8 CV-tutarlı** (en iyi cv≈0.61, XGBoost/AZS/NoScaling;
train0.81/CV0.61/test0.76), **QM (AI AĞAÇ) = 0 CV-tutarlı**. Detay: `MASTER-DOGRULAMA-2026-06-03.md`.
⚠️ QM=0 SADECE ağaç modelleri için. **ANFIS'te tutarlı QM modelleri VAR** (bell A-Z-SPIN test≈0.64;
gaussian Z-β2-magic-SPIN test≈0.636) — `anfis-gercek-envanteri.csv`. "QM hiç tutarlı yok" demek YANLIŞ.
⚠️ Kaydedilen PKL deployment modeli (val'i görmüş) → PKL ile val yeniden-tahmini GEÇERSİZ (ND-PATTERN-12).
⚠️ ANFIS metrikleri `anfis_training_summary.json`'dan OKUNMAZ (bayat) → per-model `metrics_*.json` (ND-PATTERN-13).

## Tuzaklar
- A8: çekirdek kimliği .xlsx'te, .csv eğitim için (Kemal'in tekrar tekrar vurguladığı kural).
- ANFIS: `anfis_training_summary.json` "1/1225 success" BAYAT (TRUBA yol hatası); gerçekte 482 dedup
  model eğitilmiş — per-model `metrics_*.json` doğru kaynak (ND-PATTERN-13).
- Optuna val'e overfit ediyor — gap-cezalı objective.
- QM verisi az/dengesiz — fiziksel kök neden.
- MATLAB(BAP) ≠ Python(hpcv1) — karıştırma.
- TRUBA: gerçek çıktı olmadan script yok. KURAL 29: submit/commit Kemal'in.

## Dokümantasyon sistemi (master tutar, A6)
`docs/thesis-toolkit/nuclear-agent/` altında: AGENT-GOREV-DEFTERI.md (her dispatch arşivi),
cekirdek-kuratorluk-defteri.md (her ayıklama+gerekçe+onay), tutarlilik-audit.md (üçlü+gap+pass/fail),
DOGRULAMA-SONUC.md. Global: `~/.claude/AGENT-PATTERN-HATALARI.md` (master yazar).

## Kemal tercihleri
Plan-onayla-uygula (KURAL 29). Adım adım terminal. Patch → Desktop\hpcv1\ → git am. Türkçe
iletişim, İngilizce kod. Az-ama-doğru (binlerce kör eğitim değil). Alt-agent hataları arşivlenir.
