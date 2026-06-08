# BAP ANFIS Ara Raporları — Kanonik Referans Özeti (A7: MATLAB/ANFIS kolu)

> **Kaynak:** SAÜ BAP Proje **2024-25-54-60** "Tek-tek çekirdeklerin taban durum MD ve EK
> momentlerinin ANFIS ile modellenmesi ve tahmin edilmesi". Yürütücü: Hakan YAKUT.
> Araştırmacılar: Elif KEMAH, Ayşenur ÖZÇETİN (bildiri: +A.K. Acar). Ara Rapor 1 (04/2024-04/2025)
> + Ara Rapor 2 (07/2025-01/2026). MATLAB R2024a, ANFIS toolbox.
> **A7 / ND-PATTERN-10:** Bu MATLAB/ANFIS kolu — Python/hpcv1 kolu DEĞİL. Karıştırma. Hoca'nın
> "böyle olmalı" (train/checking/test üçlü tutarlı) referansı budur.

## MM (Manyetik Dipol) — Ara Rapor 1, EK-1
- **Girdiler (3):** N, Z, I (spin/parite). [N,Z,P de denenmiş.]
- **ANFIS:** yapı **[6 5 5]**, 3 giriş / 1 çıkış, **grid partition**, **hybrid** optim, **100 epoch**.
  MF tipi: Gauss (Ara Rapor 1'de checking RMSE=0.6345, training RMSE=0.6912).
- **Bölme:** eğitim %90 / test %10 (+ checking/doğrulama).
- **Performans (ÜÇLÜ — tutarlı):**
  | Metrik | Eğitim | Doğrulama(checking) | Test |
  |---|---|---|---|
  | R² | **0.86** | **0.85** | **0.90** |
  | MAE | 0.50 | 0.52 | 0.49 |
  | RMSE | 0.69 | 0.63 | 0.64 |
- ~267 nokta (Şekil 4). MD %85-90 doğrulukla tahmin.

## QM (Elektrik Kuadrupol) — Ara Rapor 2, EK-1
- **SHAP analizi (Şekil 1):** en yüksek katkı → **β2, N, I (spin)**. Z ve R yakın/düşük katkı.
- **Seçilen indirgenmiş girdi: N–I–β2** (ayrıca Z–I–β2 ve R–I–β2 kıyaslandı).
- **ANFIS:** MF **Gauss**, üyelik sayısı **[5 5 4]**. Bölme eğitim %90 / test %10.
- **Performans (Tablo 1):**
  | Girdi | Eğitim R² | Test R² | (MAE eğ/test, RMSE eğ/test) |
  |---|---|---|---|
  | **N–I–β2** | **0.80** | **0.84** | 0.12/0.15, 0.18/0.18 ← EN İYİ (tutarlı) |
  | Z–I–β2 | 0.75 | 0.55 | 0.13/0.18, 0.16/0.24 |
  | R–I–β2 | 0.73 | 0.73 | 0.13/0.17, 0.17/0.19 |
- 166 nokta, RMSE=0.16, R²≈0.80. QM %80 doğrulukla tahmin.
- **Not (rapor):** QM yüksek-derecede doğrusal olmayan + çekirdeğe özgü; veri homojen değil →
  R² %90 üstüne çıkamıyor. Amaç birebir üretim değil, fiziksel sistematiği yakalamak.

## ÇIKARIMLAR (GÖREV 0-B + tez için)
1. **MF stratejisi = Gauss** (hem MM hem QM). Bizim tek başarılı ANFIS'imiz de gaussian/SubClust →
   uyumlu. Diğer MF'leri (bell/tri/trap) kör koşturmaya gerek yok.
2. **İndirgenmiş 3-girdi yaklaşımı kritik** (40+ feature DEĞİL): MM=N,Z,I; QM=N–I–β2. ANFIS giriş
   kolonuna göre yapı kurar → ANFIS dataset'leri AYRI ve KÜÇÜK-girdili olmalı.
3. **Bizim feature-impact bulgusuyla ÇAPRAZ-DOĞRULAMA:** SHAP(QM)=β2,N,I ≈ bizim QM kritik
   (Beta_2, SPIN, Q0~β2). MM minimal (N,Z,I) ≈ bizim MM minimal (SPIN,PARITY,A,Z). Bağımsız iki
   yöntem aynı fiziğe işaret ediyor — tez için güçlü.
4. **Üçlü-tutarlılık referansı:** BAP MM 0.86/0.85/0.90, QM(N-I-β2) 0.80/-/0.84 → train/checking/test
   yakın. Python kolumuzun hedefi bu tutarlılığı yakalamak (gap-cezalı seçim).
5. **Rejim uyarısı:** BAP de %90/%10 rastgele split (küçük test ~10-27 nokta) = interpolasyon rejimi;
   test>eğitim (0.90>0.86) küçük-test şansı. Yani BAP tutarlılığı da interpolasyon; ekstrapolasyon ayrı.

## Yayın çıktısı
Bildiri (kabul): H.Yakut, E.Kemah, A.Özçetin, A.K.Acar, "Prediction Of Ground-State Magnetic Dipole
Moments For Certain Odd-Odd Nuclei Near Shell Closures Using A Neuro-Fuzzy Inference System", TFD-41.
