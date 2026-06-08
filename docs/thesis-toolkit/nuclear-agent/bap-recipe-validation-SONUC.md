# BAP-Reçete Doğrulaması — Sonuç (2026-06-03, master, KURAL 29: production yok)

> Soru: Python RF/XGB/GBM, BAP'ın küçük girdileriyle (QM: N-I-β2, MM: N-Z-I) BAP-ANFIS'in
> üçlü-tutarlılığını yakalıyor mu? Script: `scripts/bap_recipe_validation.py`, veri: `bap-recipe-validation.csv`.
> Taze train-only modeller (ND-PATTERN-12). BAP referans (ANFIS, interp): MM 0.86/0.85/0.90, QM 0.80/0.84.

## Özet tablo (train / interp_cv±std / extrap_cv / holdout_test)
| Hedef | Reçete | En iyi model | train | interp_cv | extrap_cv | holdout_test |
|---|---|---|---|---|---|---|
| **MM** | N-Z-I (BAP) | GBM | 0.89 | **0.62 ±0.08** | −0.36 | **0.60** |
| MM | A-Z-I | GBM | 0.89 | 0.64 | −0.46 | 0.61 |
| **QM** | N-I-β2 (BAP) | GBM | 0.97 | **0.44 ±0.24** | −0.51 | 0.49 |
| QM | rich (Q0,P,β2,I,N) | RF | 0.92 | 0.17 | −10 | 0.49 |

## Bulgular (tezsel)
1. **QM: Python ağaç modelleri bu girdiyle zayıf.** En iyi Python QM interp CV≈0.44 (GBM),
   büyük overfit gap'i (train 0.97 → CV 0.44). BAP-ANFIS aynı N-I-β2 girdisiyle 0.80/0.84 (interp, tek-split).
   → QM'de ANFIS BAP'ta daha iyi sonuç vermiş; **ama "ANFIS şart" DEĞİL.** Bu bir başlangıç işareti:
   QM için feature/girdi setine göre modeller **gerekirse yeniden koşulur**, veri setleri kontrol edilir
   (QM için ayrı notlar/çalışmalar mevcut — bkz ERTELENEN G0-QMNOTES). BAP referans, **birebir değil**.
   Uyarı: BAP %90/%10 tek-split ~16-nokta test (interpolasyon); bizimki 5-fold — metodoloji farkı önemli.
2. **MM: ağaç modelleri tutarlı ve makul** (GBM N-Z-I: train 0.89 / CV 0.62 / test 0.60). BAP-ANFIS
   rejimiyle aynı sınıf. MM için hem ağaç hem ANFIS çalışır.
3. **Minimal girdi > zengin girdi (QM):** rich set (Q0,P,β2,I,N) CV'yi DÜŞÜRÜYOR (0.44→0.17) —
   küçük QM verisinde fazla feature overfit. BAP'ın indirgenmiş-girdi bilgeliği + bizim "darboğaz veri,
   feature değil" bulgusu doğrulandı.
4. **GBM > RF ≈ XGB** bu küçük setlerde (her iki hedefte en iyi interp CV). Sprint-15 RF+XGB kapsamına
   **GBM eklenmeli** (Kemal "dataset makul olunca diğer modeller" demişti — kanıt burada).
5. **Ekstrapolasyon her yerde negatif** (−0.3 .. −18). Yeni kütle bölgesine genelleme yok — sağlam bulgu.

## GÖREV 0-B strateji güncellemesi (kanıt-temelli, düzeltilmiş)
- **QM kolu:** ağaç modelleri bu girdiyle ~0.44 tavan; ANFIS BAP'ta daha iyi → ANFIS **denenmeli** (şart değil).
  Feature/girdiye göre modeller gerekirse yeniden eğitilir; veri setleri + QM ayrı notları kontrol edilir.
- **MM kolu → GBM/RF/XGB (N-Z-I) + ANFIS çapraz-kontrol.** GBM ekle.
- **Minimal fiziksel girdi** (BAP reçete, birebir değil), zengin feature DEĞİL.
- **ANFIS MF:** ⛔ DÜZELTME (2026-06-03) — "1200/1225 veri-yükleme bug'ı, ~24 eğitilmiş" iddiası
  BAYAT `anfis_training_summary.json`'a dayanıyordu (TRUBA yol hatası). Gerçek per-model metrics:
  **482 dedup model** eğitilmiş (gaussian 464 + bell 114). **QM'de tutarlı ANFIS VAR**
  (bell A-Z-SPIN test≈0.64; gaussian Z-β2-magic-SPIN test≈0.636) → `anfis-gercek-envanteri.csv`.
  Yani Python ağacı QM'i yakalayamazken (yukarıda interp CV≈0.44), **ANFIS QM'de tutarlı çalışıyor.**
  Gözlem: grid > subclust; bell ≈ gaussian (Gauss tek seçenek değil — BAP başlangıç referansı).
  Adil MF/method karşılaştırması ANFIS pipeline fail kök-neden düzeltilince netleşir (ND-PATTERN-13).
- **İki rejim raporla**; ekstrapolasyon dürüstçe negatif (küçük-veri sınırı, tezsel bulgu).
