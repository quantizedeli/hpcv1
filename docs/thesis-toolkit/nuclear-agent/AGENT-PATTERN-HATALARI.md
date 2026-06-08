# AGENT-PATTERN-HATALARI — Alt-agent tuzak referansı

> Her alt-agent PREFLIGHT'ta bunu okur. Master yazar, alt-agent ASLA yazmaz/değiştirmez.
> Yeni tuzak çıktıkça master ekler (tarih + hangi dispatch'te yakalandı).

## PATTERN-1 — Rakam şişirme
Alt-agent "şu kadar satır işledim / R² şu" derken gerçek komut çıktısı vermeli. Master ana
shell'de tekrar ölçer. Hatırlanan/tahmin edilen rakam yasak.

## PATTERN-2 — A8 veri kaynağı (Kemal talimatı, KRİTİK)
Çekirdek kimliği / dataset içeriği → kaynak `.xlsx` + `metadata.json` + `aaa2_enriched_*.xlsx`.
ASLA `.csv` (csv'de isim yok, ham/ölçekli sayı, ANFIS'te `sample_N`). CSV yalnızca eğitim.

## PATTERN-3 — Kolon/sabit repo-geneli tarama
Bir metrik/kolon ararken tüm yazma (to_excel/to_csv) ve okuma (read_excel/read_csv)
noktalarını grep'le. Tek dosyaya bakıp "yok" deme.

## PATTERN-4 — Kolon adı cross-layer uyuşmazlığı
`Test_R2` vs `R2_test` vs `test_r2` vs `test.r2` — aynı şey farklı adla. Hepsini yakala,
çıktıda tek standart ada indir. (BUG-74 tarzı: Target kolonu eksikliği.)

## PATTERN-5 — Gerekçesiz çekirdek ayıklama = cherry-picking (A2)
Fiziksel gerekçe yoksa sessizce çıkarma. İstatistiksel sebep varsa bile master→Kemal onayı
şart. Onaysız çıkarma tezin savunulabilirliğini yok eder.

## PATTERN-6 — TRUBA tahmin yasağı
Modül/partition/IP/core sayısı tahminle yazılmaz. Gerçek terminal çıktısı olmadan SLURM
scripti üretme. `-C weka` + `--account=ahmacar` zorunlu, core 56/112 katları.

## PATTERN-7 — Runtime simülasyonu (KURAL 30)
Statik kod okuma davranışsal bug'ı kaçırır. ANFIS "No valid training data" (1224 fail) bunun
kanıtı — yol/kolon/format hatası ancak runtime izlenince bulunur. Codex'in Sprint 13'te
yakaladığı 4 bug bu yüzden.

## PATTERN-8 — KURAL-C uydurma yasağı
Atıf, sayı, sonuç icat etme. Doğrulanmamışsa boşluk bırak + "master onayı bekleniyor" yaz.

## PATTERN-9 — Eski/mock değer sızması
R²=0.98'lik ensemble_evaluation_report.json ESKİ/mock — tezde kullanma. Kanonik kaynak
final_summary.json + DOGRULAMA-SONUCLARI.md. Her sayıyı kanonik kaynağa karşı denetle.

## PATTERN-10 — İki kolu karıştırma (A7)
MATLAB(BAP, Elif Kemah/Ayşenur Özçetin) ≠ Python(hpcv1). Hangi sonuç hangi koldan, hep etiketle.

## PATTERN-11 — Büyük veriyi tek tek okuma = YASAK (Kemal yakaladı, 2026-06-03)
Yüzlerce/binlerce dosya veya 61283 metrik kaydı `Read` ile TEK TEK açılmaz. Bu token
israfı + hata + modelin "hatırlama" moduna girmesi demek. KURAL: 1 örnek dosyayı Read ile
incele (şema anla) → Python scripti yaz (glob + json.load + pandas) → Bash ile TOPLU işle →
çıktıyı raporla. Pivot/agregasyon hep kodla. "Dosyaları gezip topladım" tarzı satır-satır
işlem görülürse dur, scripte çevir. (metric-recomputer envanteri ve diagnostician residual'ı
buna tabi.)

## PATTERN-12 — Deployment-PKL ile val denetimi GEÇERSİZ (master, 2026-06-03)
PFAZ2 kaydedilen PKL, held-out val metriği yazıldıktan SONRA train+val refit + RobustnessTester ile
mutasyona uğramış deployment modelidir (val'i görmüş). Bu PKL ile val.xlsx yeniden-tahmini in-sample →
şişer (saklı val=0.735 ↔ yeniden-tahmin=0.938; test eşleşir). Tutarlılık denetimi saklı metrics_*.json +
cv_results_*.json ile yapılır; PKL ile val yeniden-tahmin EDİLMEZ. Honest ölçüt = CV r2_test_mean ± std
(tek 15-noktalı val değil). "sklearn sürüm-drift'i" ara-hipotezini sabitlenmiş venv ile çürütmeden kabul etme.
Detay: `MASTER-DOGRULAMA-2026-06-03.md`.

## PATTERN-13 — Plan yazarken kod-gerçeğini doğrulamadan iddia (master, 2026-06-05)
Önceki oturum Claude Code, TRUBA-KOD-UYGULAMA-PLANI'nı yazarken kodu açmadan ezbere/eski-nottan
yazdı → 5+ hatalı madde: (1) seed satırı `:1363` dedi, gerçek `:1556` + per-model md5 `:573/660/716/777`;
(2) CatBoost'u "kod kalıntısı, var mı kontrol et" sandı, oysa TAM kurulu trainer (`:764`+`:1388`);
(3) bm_spin "tek dosya, düşük risk" dedi, gerçek IKI dosya (data_loader + feature_combination_manager) +
metadata.json; (4) CatBoost config anahtarları `iterations/depth/l2_leaf_reg` önerdi, trainer
`n_estimators/learning_rate/max_depth` okuyor → sessiz default; (5) en kritik: CatBoost'u config'e
eklemenin yeterli olduğunu sandı, oysa `_mt_norm` prefix-filtresi (`:1297`) onu sessizce atlar (0 model).
KURAL: plan/iddia yazmadan ÖNCE her dosya:satır referansını Read/Grep ile doğrula (KURAL 63 plan↔fs drift).
"Önceki sohbetten biliyorum" = PATTERN-1 türevi. Master 5-boyutlu multiagent QA (41 ajan) + adversaryal
doğrulama ile yakaladı; 32 doğrulanmış bulgu. Detay: `DOGRULAMA-SONUCLARI.md` (QA 2026-06-05),
`pipeline-hatalari.md` BUG-176..180.
