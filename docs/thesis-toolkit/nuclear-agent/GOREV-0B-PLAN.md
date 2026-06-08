# GÖREV 0-B — QM/MM Başarı-Odaklı Dataset + Gap-Cezalı Optuna (PLAN v2 — kanıt-revize)

> **Durum:** PLAN — KURAL 29: eğitim/dataset üretimi YAPILMADI, Kemal onayı bekleniyor.
> **v2 dayanağı:** feature-impact-analizi.md (2026-06-03, master-doğrulanmış) + MASTER-DOGRULAMA-2026-06-03.md.

## 0. Doğrulanmış gerçekler
- QM dolu 199/267, MM dolu 264/267. Kütle dağılımı dengeli. |QM|>2:26, QM<0:45.
- **GENELLEME REJİMİ (Kemal kararı: İKİSİNİ DE RAPORLA):**
  | | İnterpolasyon (rastgele 5-fold) | Ekstrapolasyon (bölge-bazlı / LORO) |
  |---|---|---|
  | QM (A,Z,SPIN baz) | +0.40 | **−0.29** |
  | MM (A,Z,SPIN baz) | +0.55 | **−0.06** |
  Modeller komşuluk varsa tahmin ediyor; yeni kütle bölgesine ekstrapolasyon yapamıyor. Tez bunu
  dürüst çerçeveler. PFAZ2 orijinal rastgele split = interpolasyon rejimi.

## 1. Feature seti — DATA-TEMELLİ (önerilenlerin çoğu reddedildi)
| Hedef | KRİTİK (kanıtlı) | OPSİYONEL | EKLENMEZ (kanıtsız/zararlı) |
|---|---|---|---|
| **QM** | Q0_intrinsic, P_FACTOR, Beta_2, SPIN, magic_character/shell_closure_effect | BM_spin_factor (+0.014) | N_shell_transition, Z_subshell, odd_odd_indicator (sabit) |
| **MM** | SPIN, PARITY, A, Z (MİNİMAL) | — | Beta_2/deformasyon (MM'i DÜŞÜRÜR), tüm yeni feature'lar |
- **MM = minimal-feature prensibi** (Schmidt tek-nükleon, kolektif değil) ampirik+fiziksel doğrulandı.
- QM zirve interpolasyon CV≈0.46 — feature değil **veri** darboğazı.

## 2. Split + örnekleme (ÇİFT REJİM)
- **İnterpolasyon:** rastgele stratified 5-fold (strata: |QM| bandı × kütle bölgesi × işaret).
- **Ekstrapolasyon:** leave-one-region-out (kütle bölgeleri: A≤40 / 40-90 / 90-150 / 150-200 / >200).
- Held-out test ~20% (interpolasyon raporu için). Çekirdek SESSİZ çıkarılmaz (A2).
- Her model HER İKİ rejimde de raporlanır (interp_cv_mean±std, extrap_cv_mean±std).

## 3. Gap-cezalı Optuna (metodoloji belgesi: tutarlilik-ceza-metodolojisi.md — arka plan araştırması)
- Objektif: `max(interp_cv_mean − λ·|train − interp_cv| − μ·interp_cv_std)`; ekstrapolasyon ayrı raporlanır.
- λ,μ başlangıç ~0.5/0.3 — **gerekçe + atıf belgede** (Shang 2022 / Utama 2016 / Cawley-Talbot 2010 vb.,
  arka plan agent topluyor; Kemal tezde savunabilsin).
- Modeller: RF + XGBoost (Sprint 15). Dataset sayısı makul olunca diğer modeller (SVR/GBM/LightGBM) denenebilir (Kemal opsiyonu).
- Ortam: **lokal `.venv-sklearn152`** (TRUBA kuyruğu belirsiz; çok-koşmayacağız). Honest, deployment-refit metriği değil.

## 4. Strateji — "az ama doğru" (Kemal direktifi)
- Yüzlerce dataset / binlerce eğitim YOK. CV-envanterindeki başarılı modellerden başla; eksik feature varsa
  o dataset'e ekle. Hedef: birkaç GERÇEKTEN başarılı (test geçmiş, makul tahmin) model — yüzlerce değil.
- **ANFIS AYRI (BAP referanslı — `BAP-ANFIS-ara-raporlari-OZET.md`):** Kod giriş-kolonuna göre yapı
  kurar → ANFIS dataset'leri **AYRI ve KÜÇÜK-girdili**. BAP'ın kanıtlı reçetesi:
  - **MF başlangıç = Gauss**, grid partition, hybrid, ~100 epoch.
  - **QM girdi = N–I–β2** (SHAP: β2,N,I en yüksek), yapı **[5 5 4]** → BAP train 0.80 / test 0.84.
  - **MM girdi = N–Z–I**, yapı **[6 5 5]** → BAP train 0.86 / checking 0.85 / test 0.90.
  - Bölme %90/%10 (BAP) ya da bizim CV; üçlü-tutarlılık hedefi BAP referansı.
  - ⛔ **GÜNCELLEME (Yapılacak-2, 2026-06-03 — `anfis-fair-comparison-SONUC.md`):**
    - "1224/1225 fail" iddiası **BAYAT summary artefaktıydı**; gerçekte **482 dedup model eğitilmiş**
      (gaussian 416 + bell 66). Pipeline tümüyle çökmemiş — `anfis_training_summary.json` bayat (ND-PATTERN-13).
    - **"Gauss tek kazanan, bell koşturma" YANLIŞ:** en iyi katı-tutarlı QM = **bell-grid AZS test 0.644**;
      QM grid arenasında gaussian genelde bell'i geçse de (43/62 çift) **bell rekabetçi** → kör eleme YOK.
    - **Asıl boşluk = TASARIM DENGESİZLİĞİ (ND-PATTERN-14):** `bell` YALNIZCA grid'te koşmuş (bell-subclust=0).
      En güçlü modeller gaussian-**subclust** (MM 0.7645; QM ZB2EMCS 0.636) — yani **method (subclust) baskın**.
      Adil MF kararı için **bell-subclust eklenmeli** (tam-çapraz: {gauss,bell}×{grid,subclust}).
    - **Revize ANFIS önceliği:** subclust + gauss baz (en güçlü kanıt); QM'de bell-grid de dahil;
      bell-subclust tam-çapraz için eklenir. MF/method tam-çapraz olmadan "kazanan MF" iddiası = veri sınırı.

## 5. Başarı ölçütü
- İnterpolasyon: en az 1 QM modeli interp_cv_mean ≥ 0.5 ∧ gap < 0.25 ∧ test bandda.
- Ekstrapolasyon: dürüst raporlanır; pozitif çıkarsa kazanım, negatif kalırsa "küçük-veri ekstrapolasyon sınırı" tezsel bulgu.
- Negatif sonuç da savunulabilir (dürüstlük > şişirme).

## 6. Açık bağımlılıklar (eğitim ÖNCESİ)
- [x] tutarlilik-ceza-metodolojisi.md (TAMAM — 9 atıf, master DOI-doğruladı; JOURNAL devam 2).
- [x] ANFIS BAP ara raporu (TAMAM — `BAP-ANFIS-ara-raporlari-OZET.md`; JOURNAL devam 3).
- [x] ANFIS gerçek envanteri + adil karşılaştırma (TAMAM — Yapılacak-2; §4 güncellendi).
- [ ] G0-D: diagnostician residual'ını train-only modelle yeniden hesapla (mutlak sayılar için).
- [ ] Production eğitim onayı (KURAL 29). Plan v2 "güvenli hazırlık" onaylı; FİİLİ eğitim ayrı onay.
