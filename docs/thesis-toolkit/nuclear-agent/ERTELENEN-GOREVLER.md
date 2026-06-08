# Nuclear-Data Agent — Ertelenen / Yarım Kalan Görevler (Backlog)

> **Amaç:** Yarım kalan işleri, ertelenen görevleri, açık soruları takip etmek. Master sürekli
> günceller; yeni sohbette referans. Tamamlanan → "KAPANDI (tarih)" işaretlenir, JOURNAL'a taşınır.

## AÇIK — yüksek öncelik [branch: nuclear-data-revision]

### FAZ-LOKAL-DENEME — ✅ KAPANDI (2026-06-05)
`scripts/faz_lokal_deneme.py` koşuldu. Sonuçlar: nuc_v2>aaa2 (MM +0.05, QM +0.084 delta, tutarlı).
QM stratified mass-region split'te test R² **negatif** (ekstrapolasyon çöküşü teşhis edildi); MM stratified'de
pozitif kalıyor (genelleşiyor). Dual-split raporlama kararı: random=interpolasyon, stratified=dürüstlük teşhisi;
ikisi birlikte raporlanır. Detay: JOURNAL 2026-06-05 + `TRUBA-URETIM-SEMASI-PLAN.md`.

### TRUBA-ŞEMA — ✅ PLAN ÇIKTI (2026-06-05): `TRUBA-URETIM-SEMASI-PLAN.md`

### FAZ1 — ✅ KAPANDI: `data/nuc_v2.txt` (düzeltilmiş, QA'lı, byte-tutarlı) + provenance.csv.

### FAZ2-4 — TRUBA üretim (Kemal onayı + gerçek TRUBA çıktısı şart — bkz TRUBA-URETIM-SEMASI-PLAN.md)
- FAZ2 Belge B (validation): bölge-içi, aaa2-dışı, hem-MM-hem-QM bilinen odd-odd (hedefli ENSDF parse). YAKIN/UZAK ayrı.
- FAZ3 Belge A (gap-fill): hiç-ölçülmemiş bölge-içi odd-odd + tek-moment çekirdeklerin eksik momenti. Feature: β₂ Raman-komşu.
- FAZ4 2-aşama: düzeltilmiş veri → başarılı modeller (RF/XGB/GBM+ANFIS, MM+QM) yeniden eğit → Belge B doğrula → Belge A tahmin.
- TRUBA: PFAZ1-9,12,13 koş, **PFAZ10 ATLA**. ANFIS ~7dk/config tek-çekirdek → TRUBA paralel gerek.

### ÜRETİM ŞEMASI KARARLARI (Kemal, 2026-06-04) + AÇIK SORULAR
- **Robustluk: HİBRİT** (CV+multiseed + PFAZ1'de feature başına 3-5 çekirdek-split gerçeklemesi). [kaç split netleşmeli]
- **Feature setleri: FOCUSED** (kanıtlı ~5, yüzlerce YOK). [tam sayı netleşmeli]
- **Yeni feature kombinasyonu: EVET ama LİMİTLİ** (hedef-odaklı). [somut liste netleşmeli]
- PFAZ1 output yolu YENİ klasör (çakışma). Stratified mass-region split (A3 bulgusu).

### ⚠️ KOD DEĞİŞİMİ KURALI (Kemal): faz kod dosyası değiştirmeden ÖNCE ASLINI YEDEKLE (kopya/.bak).

### G0B — GÖREV 0-B: QM başarı-odaklı yeni dataset + gap-cezalı Optuna  [FAZ4 sonrası]
QM'de 0 CV-tutarlı model (kanıtlı). Plan yapılacak; eğitim öncesi Kemal onayı (KURAL 29).
Diagnostician feature önerileri (re-doğrulanmalı, bkz G0-D): BM spin faktörü
`I(2I-1)/((I+1)(2I+3))`, odd_odd_indicator (Z%2·N%2), N_subshell_transition_flag (N=87-89),
Z_subshell_dist (h_11/2), shape_coexistence_flag. Split: 5-fold CV + |QM|>2 strata dengeleme.
Kaynak A8: `aaa2_results/AAA2_Complete_QM.xlsx` + dataset xlsx. Retrain → `.venv-sklearn152` (honest).

### G0-ANFIS — ✅ KAPANDI (2026-06-03): BAP raporları alındı
Gerçek BAP ara raporları (Proje 2024-25-54-60, Ara Rapor 1+2) işlendi → `BAP-ANFIS-ara-raporlari-OZET.md`.
MF=Gauss, QM=N-I-β2 [5 5 4] (0.80/0.84), MM=N-Z-I [6 5 5] (0.86/0.85/0.90). ANFIS stratejisi plana girdi.
**Kalan:** ANFIS pipeline 1224/1225 fail kök-neden (yol/kolon, runtime) → retrain-runner görevi (eğitim onayı sonrası).

### G0B-METODOLOJİ — Ceza-metodolojisi atıf belgesi (arka plan agent çalışıyor)
`tutarlilik-ceza-metodolojisi.md` üretilecek (Shang2022/Utama2016/Cawley-Talbot2010 + interp/ekstrap CV).
Tamamlanınca master atıfları doğrular (KURAL-C, uydurma DOI kontrolü).

## AÇIK — orta öncelik

### G0-D — ✅ KAPANDI (2026-06-03): train-only honest residual yeniden hesaplandı
`qm-tutarsizlik-teshisi.md` §1-3 + R2-drop honest sayılarla güncellendi (retrain-runner + master teyit).
HONEST: val R2=0.7485 (in-sample 0.9378 sişmiş, +0.189), test R2=0.8867 (≈in-sample, ND-PATTERN-12 tutarlı),
gap=0.165 INCONSISTENT. Au184 honest val outlier (abs 2.216); Lu168 test R2-drop 0.726 (KRİTİK).
§6 fizik korundu. Script: `scripts/g0d_honest_residuals.py`. JOURNAL devam 7.

### TEAM-CANON — ✅ KAPANDI (2026-06-03): CV-kanonik katman + QM ANFIS scope
`nuclear_data_team.md`'ye CV-kanonik katman + QM=0 ağaç-scope + ANFIS QM tutarlı notu + ND-PATTERN-13
uyarısı eklendi. Tez sayıları CV'den alınır. (Yapılacak-1 commit `68d57557e`.)

## AÇIK — KEMAL KARARI gereken (tezsel metodoloji)

### Q-LEAKAGE — ✅ KAPANDI (2026-06-04, Kemal "kesinleştir"): β₂ MEŞRU QM GİRDİSİ
**KARAR:** β₂ kaynağı kanıtlandı = Raman 2001 deneysel B(E2)↑-türevli β₂, odd-odd'a (Z−1,N−1) çift-çift
komşudan atanmış (medyan |fark|=0.0023). β₂ = deneysel B(E2) (farklı gözlemlenebilir + farklı/komşu çekirdek)
→ spektroskopik Q hedefiyle **dairesel DEĞİL** (β₂↔QM r=0.18 ile de teyitli). **Kemal onayı (2026-06-04):
β₂ QM modellerinde MEŞRU fiziksel girdi.** Q0_intrinsic + schmidt_moment leakage olarak DIŞARIDA kalır.
(İsteğe bağlı: Hakan hoca fizik teyidi.) GÖREV 0-B QM kolu artık β₂-girdili kesin. Detay: `beta2-source-verification-SONUC.md`.

### Q-LEAKAGE (arşiv kayıt) — Beta_2_estimated QM'de leakage mı, fiziksel girdi mi?
**Çelişki:** CLAUDE.md + AI ağaç pipeline `Beta_2_estimated`'i QM için **leakage sayıp çıkarıyor**
(Q0=f(β2), QM ile ilişkili). AMA **QM ANFIS tutarlı modellerimiz + BAP reçetesi β2'yi ANA QM girdisi
olarak kullanıyor** (BAP SHAP: β2 en yüksek; QM N-I-β2 → 0.80/0.84). İki kol çelişiyor.
**KOD DOĞRULANDI (2026-06-03):** `theoretical_calculations_manager.py:221-228` → `Beta_2_estimated` =
`aaa2.txt` ham `Beta_2` sütunu (sütun 8, numeric'e çevrilir); Beta_2 yoksa shell-model `_estimate_beta2(Z,N)`.
**Kodda Q'dan TÜRETİLMİYOR — pipeline dairesellik üretmiyor.** Leakage olup olmadığı yalnızca aaa2.txt'teki
Beta_2 değerlerinin ölçüm kaynağına bağlı (deneysel B(E2)/FRDM = meşru; Q'dan türetilmiş = dairesel).
**LİTERATÜR KIYASI YAPILDI (2026-06-04, `beta2-source-verification-SONUC.md`):** Pritychenko 2016 +
Möller FRDM2012 OA indirildi (markitdown). aaa2 β₂ = **deneysel B(E2)-türevli** (FRDM teori DEĞİL:
r=0.46, hafiflerde aaa2≫FRDM). β₂ (B(E2)'den) ≠ spektroskopik Q (hedef) → **fiziksel meşru, dairesellik
DEĞİL.** "always removed" fazla-temkinli (Q0_intrinsic β₂'den hesaplandığı için bundle). **ÖNERİ:** QM'de
β₂ meşru girdi. **KALAN:** Kemal + fizik danışmanı onayı; istenirse Raman 2001 tam-metni (kütüphane) ile
tam derleme künyesi. Bu onayla GÖREV 0-B QM kolu β₂-girdili kesinleşir.

## AÇIK — düşük öncelik / araştırma

### CODE-AUDIT — ✅ KAPANDI (2026-06-03): ND-PATTERN-12 mekanizması izole edildi
**Kesin kök-neden (master-doğrulandı, dosya:satır):** `RobustnessTester.test_outlier_sensitivity`
(`model_validator.py` ~L497) baseline ölçümü için `self.model.fit(_X_combined)` ile **aynı model
nesnesini train+val birleşiminde IN-PLACE refit** ediyor (`__init__` deepcopy yok, `self.model=model`).
Çağrı `parallel_ai_trainer.py` L2304-2306 (X=_X_combined, L1469-1470 vstack), PKL kaydından (L1545)
ÖNCE. metrics.json honest val (L1401 train-only) değişmez → PKL deployment modeli ŞİŞER. BUG-96 yan etkisi.
Not: Bu bir tasarım kusuru (robustness TESTİ deployment modelini mutasyona uğratıyor); tez metriklerini
ETKİLEMEZ (metrics.json honest). İstenirse ayrı BUG açılıp düzeltilebilir (Kemal onayı).

### MM-FEATURE — ✅ KAPANDI (2026-06-03): AZS > B2E niceliksel doğrulandı
CV-kanonik envanter: 8 MM tutarlı modelin **HEPSİ AZS** (A,Z,SPIN; B2E yok). B2E içeren setler
ortalama cv 0.428 vs B2E'siz 0.522 (max 0.615 vs 0.648). B2E MM'i DÜŞÜRÜR (Schmidt tek-nükleon,
kolektif değil). Sprint 15 "B2E+S kritik" MM için GEÇERSİZ; **MM = minimal AZS**. (QM için β2 ayrı
mesele → Q-LEAKAGE.) Yüksek-cv AZSMCBEPA'lar test≈0.26 = CV-test gap, tutarsız (sayılmaz).

## KAPANDI
- (2026-06-03) GÖREV 0 envanteri + CV-kanonik tutarlılık → JOURNAL 2026-06-03.
- (2026-06-03) G0-D honest residual, TEAM-CANON, CODE-AUDIT, MM-FEATURE → JOURNAL devam 7/8.
