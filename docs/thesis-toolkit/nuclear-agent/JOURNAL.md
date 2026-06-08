# Nuclear-Data Agent — Proje Journal

> **Amaç:** Oturumlar arası proje durumunu takip etmek. **Her commit/branch ÖNCESİ ve her yeni
> sohbet ÖNCESİ güncellenir.** Yeni sohbette master bunu OKUR, kaldığı yerden devam eder.
> En üstte en yeni giriş. Master tutar.

---

## 2026-06-05 (devam 6) — FAZ-LOKAL-DENEME SONUÇLARI: nuc_v2 iyileşiyor + QM stratified çöküşü [TEZ-KRİTİK]

**Script:** `scripts/faz_lokal_deneme.py` | **Çıktı:** `outputs_lokal_deneme/lokal_deneme_sonuc.csv` (90 satır) + `run.log`  
**Tasarım:** 2 veri (aaa2 vs nuc_v2) × 2 hedef (MM, QM) × 5 feature set × 2 split (random, stratified mass-region) × 3 model (RF, XGB, GBM) × 3 tohum × 5-fold CV. Honest: train+val 5-fold CV + ayrı %15 test.

**BULGULAR (4 ana):**

1. **nuc_v2 (düzeltilmiş veri) > aaa2 — tutarlı pozitif delta:**
   - MM random: en iyi test 0.53 (aaa2) → 0.579 (nuc_v2).
   - QM random: aaa2=0.675 (ZNIB/XGB) → nuc_v2=0.759 (ZNIB/RF), delta +0.084.
   - Küçük ama tüm senaryolarda tutarlı pozitif. **nuc_v2 KULLANILMALI.**

2. **MM kütle-bölgesi ekstrapolasyonunda GENELLEŞİYOR:**
   - Stratified split'te bile test pozitif (0.51–0.62).
   - En iyi: nuc_v2 AZNS/GBM stratified test=0.6206.
   - Std artıyor (0.13–0.21) çünkü test küçülüyor; çöküş değil, normaldir.

3. **QM kütle-bölgesi ekstrapolasyonunda ÇÖKÜYOR [TEZ-KRİTİK]:**
   - nuc_v2 ZNIB random: CV 0.43–0.52, test +0.72…+0.76, gap 0.22–0.33.
   - nuc_v2 ZNIB stratified: CV 0.45–0.59, test **−0.36…−0.53 (NEGATİF)**, gap >1.0.
   - Yani random split QM'de **sahte iyimserlik** (test~0.75 görünüyor ama CV~0.45 = gap 0.3; bölge-içi veri sızıyor).
   - Stratified split bunu ifşa ediyor: bölge dışına çıkılınca test negatif.
   - QM interpolasyonda makul, ekstrapolasyonda güvenilmez.
   - Bu bulgu, önceki "QM'de 0 CV-tutarlı model" (ND-PATTERN-12) bulgusunu **bağımsız doğruluyor**.

4. **Multiseed güvenilirlik:**
   - MM std küçük (0.02–0.05): sonuçlar güvenilir.
   - QM stratified std büyük (tutarsızlığın kendisi zaten tezsel bulgu).

**HÜKÜM:**
(a) nuc_v2 kullan.
(b) **Stratified split = TEŞHİS/DÜRÜSTLÜK aracı, performans iyileştirmesi değil.** TRUBA'da eğitim split'i olarak tek başına kullanılmaz; ama random+stratified **ikisi birlikte** dürüstçe raporlanır. QM ekstrapolasyon çöküşü gizlenmez, tezsel bulgu olarak raporlanır.
(c) QM için gap-cezalı seçim (GÖREV 0-B) artık lokal kanıtla desteklenmiş, gerekli.

---

## 2026-06-04 (OTURUM KAPANIŞI) — Branch + nuc_v2 + üretim-şeması kararları [YENİ SOHBET BURADAN DEVAM]

**Bu oturumun büyük resmi:** β₂ kaynak doğrulama → aaa2 veri-kalite audit (Stone) → FAZ1 düzeltilmiş
dataset → TRUBA-odaklı 2-aşamalı strateji (önce bilinen-ama-görülmemiş çekirdeklerde doğrula, sonra
hiç-ölçülmemişte tahmin = literatür gap). YENİ BRANCH: **`nuclear-data-revision`** (tüm bu iş burada).

**TAMAMLANAN:**
- **Branch `nuclear-data-revision`** açıldı (sprint18-cleanup-reorg'dan; geçmiş karışmasın).
- **β₂ NİHAİ:** Raman 2001 deneysel B(E2)-türevli, odd-odd'a (Z−1,N−1) komşudan atanmış (medyan |fark|=0.0023);
  spektroskopik Q hedefiyle dairesel DEĞİL → QM'de MEŞRU girdi (Kemal onayı). B(E2) ablasyonu gereksiz (T9).
- **aaa2 veri-kalite audit (Stone IAEA `mm qm kaynak.md`):** 3 blok CSV (`docs/research/stone-moments/`).
  Otomatik audit %40 yanlış-pozitif → kaynak-teyit ŞART. Gerçek hatalar düzeltildi (T11).
- **FAZ1 → `data/nuc_v2.txt`** (QA'lı, aaa2 ile byte-tutarlı, sadece 13 planlı değişiklik) + `nuc_v2_provenance.csv`.
  Düzelt: Sb-124 MM işaret/QM, Cl-44 MM ×2, Cs-118 MM+QM, Au-182, Pm-148. QM boşalt (kaynaksız): As-76,
  Na-30, Al-30, Ga-82, Tc-98. Yanlış-pozitiflere dokunulmadı (At-218 Barzakh2019, Bi-202, Y-102, Sc-40 FRIB2022, Mn-64 = DOĞRU).
- **GÖREV 0-A-REPRO A0+A1+A3:** pipeline doğru (AI-ağaç reproduce birebir; ANFIS metrikleri honest kod-teyit);
  ANFIS lokal benchmark = **~7 dk/config tek-çekirdek** (darboğaz → TRUBA paralel gerek).
- **`datasetlibary/` (ENSDF+XUNDL, her biri 300 dosya)** Kemal yükledi — Belge A/B çekirdek havuzu için
  (hedefli parse ilk, tam parse sonra). gitignore'a EKLENMEYECEK (Kemal "yükleme katılıyorum" = untracked kalsın).

**KEMAL KARARLARI (bu oturum — üretim şeması):**
- TRUBA = compute platformu; **sadece PFAZ10 (tez) atlanır**, diğer hesap+rapor fazları koşar.
- Her iki model ailesi (RF/XGB/**GBM** + ANFIS) × **her iki hedef (MM+QM)** eğitilir.
- **Robustluk: HİBRİT'e sıcak** (CV+multiseed [yol b] + PFAZ1'de feature başına 3-5 çekirdek-split gerçeklemesi [yol a]).
- **Yeni feature kombinasyonu: EVET ama LİMİTLİ** (yüzlerce set YOK, hedef-odaklı).
- **ÖNCE LOKAL küçük-çaplı dene** (ML öneriler gerçekten işe yarıyor mu) → sonra TRUBA/kalanı planla.
- **Faz kod dosyası değiştirmeden ÖNCE aslını YEDEKLE** (kopya/backup).

**YENİ SOHBETE TAŞINAN AÇIK SORULAR (Kemal kısmen cevapladı):**
1. Robustluk: hibrit (eğilim EVET) — kaç split-gerçeklemesi (3? 5?) netleşmeli.
2. Feature setleri: kanıtlı ~5 mi 9 mu — Kemal "hedef-odaklı, yüzlerce yok" dedi → focused; tam sayı netleşmeli.
3. Yeni feature kombinasyonları: hangileri (limitli) — somut liste netleşmeli.

**SIRADAKİ İŞ (yeni sohbet):** (1) Lokal küçük-çaplı deneme: nuc_v2 + birkaç feature set × multiseed/split ile
RF/XGB/GBM eğit, üçlü R² + delta bak — öneriler işe yarıyor mu? (2) İşe yararsa PFAZ1/config şemasını
(hibrit, focused FS, limitli yeni kombo, yeni output yolu) kur — kod değiştirmeden önce YEDEKLE. (3) TRUBA submit paketi.
Detay plan: `GOREV-0A-REPRO-PLAN.md`, `beta2-source-verification-SONUC.md`, `AAA2-VERI-KALITE-AUDIT.md`, ONEMLI-TESPITLER T1-T11.

## 2026-06-04 (devam 5) — aaa2 VERİ-KALİTE AUDIT (Stone otoriter) [TEZ-KRİTİK]

**Kemal `mm qm kaynak.md` (IAEA Stone) sağladı + combo/CSV/tam-tarama istedi.**
- 3 blok temiz CSV: `docs/research/stone-moments/stone_{mm,qm,combo}.csv` (2357/1140/4595 satır).
- **Combo TAM DEĞİL** (recommended'da 130 MM+135 QM fazla) → recommended ana kaynak, combo ek.
- aaa2 (z,A,**SPIN**) eşleşmeli audit (spin ŞART — Ga-80 spin-3 izomer örneği). MM 251 / QM 184 eşleşti.
- **GERÇEK HATALAR:** Sb-124 MM işaret (−1.20 vs +1.20); Cl-44 MM çarpan-2; In-110 QM ~3×; Tb-160/Sb-124 QM;
  **As-76 QM=7.00 = combo'da 7±8 güvenilmez, recommended dışlamış** (çöp değer). 6 MM+6 QM Stone'da yok.
- **TEZSEL:** aaa2 hedef verisi gürültülü/hatalı → QM düşük performansını kısmen açıklar. En değerli
  iyileştirme = hedefi Stone'dan düzelt. Bilinmeyen tahminde Stone referans. ONEMLI-TESPITLER T11.
  Detay: `docs/research/stone-moments/AAA2-VERI-KALITE-AUDIT.md`.
- **Bekleyen:** veri düzeltme onayı (Kemal, A2-etiği) → düzeltilmiş dataset → yeniden eğitim.

## 2026-06-04 (devam 4) — GÖREV 0-A-REPRO başladı: A0 (ANFIS) + A1 (AI ağaç) ✅

**Kemal onayı: başarılı modellerin honest yeniden-üretimi (Optuna ÖNCESİ). Üçlü R² (train/val/test) zorunlu.**
Plan: `GOREV-0A-REPRO-PLAN.md`. Sonuç: `GOREV-0A-REPRO-SONUC.md`.

- **A0 (ANFIS lokal smoke-test, retrain-runner + master):** ANFIS lokalde çalışıyor; "No valid training data"
  YOK (bayat TRUBA artefaktı, ND-PATTERN-13 teyit). **Master kod-doğrulaması: stored ANFIS metrikleri HONEST**
  (`fit()` train-only, val early-stop, test held-out → AI-ağaçtaki ND-PATTERN-12 şişmesi ANFIS'te YOK).
  Tek-wave reproduce TRUBA'yı tutturmaz (training_mode=advanced_reduced multi-wave); honestlik kanıtlı, tam
  sayısal reproduce A2'de.
- **A1 (AI ağaç 8 MM honest reproduce, master):** 4 config (RF_001/005/009 + XGB_021). **XGB_021 BİREBİR**
  (0.809/0.665/0.755=stored); RF'ler ~0.01 içinde (n_jobs). → MM AI-ağaç başarılı modelleri HONEST,
  reprodüklenebilir, GERÇEK. Pipeline doğru çalışıyor.
- **A3 (veri-analisti dataset incelemesi, nucleus-diagnostician + master teyit):** Kritik bulgular:
  (1) **As-76 QM=7.00 muhtemel VERİ HATASI** (SPIN=2 ama tüm yüksek-spin lantanidleri geçiyor; A=76 için aşırı)
  → literatür kontrol + Kemal kararı. (2) QM_150_AZS Random split hafif-çekirdek çarpıklığı (train %7.5 vs
  test %26.7). (3) Lu-168 test SS %83.6 (tek-nokta hâkimiyeti). (4) odd_odd_indicator sabit, magic_character zayıf.
  Öneriler: stratified mass-region split, As-76 düzelt, CV+outlier-raporlama. ONEMLI-TESPITLER T10.
- **Sıradaki:** A3-müdahale (Kemal onayı: yeni stratified dataset + yeniden eğitim) / A2 (ops.) / 0-B.

## 2026-06-04 (devam 3) — Q-LEAKAGE KESİNLEŞTİRİLDİ: β₂ meşru QM girdisi

**Kemal "kesinleştir":** Q-LEAKAGE KAPANDI. β₂ = Raman deneysel B(E2)-türevli (kanıtlı) → dairesel değil →
**QM modellerinde MEŞRU fiziksel girdi (Kemal onayı 2026-06-04).** Q0_intrinsic + schmidt_moment hâlâ
leakage (dışarıda). CLAUDE.md "Beta_2_estimated removed" QM için gevşetildi (β₂ dahil). GÖREV 0-B QM kolu
β₂-girdili kesin. Güncellendi: ERTELENEN Q-LEAKAGE→KAPANDI, GOREV-0B-EXECUTION-PLAN §1.4.
**B(E2) ablasyonu KARARI (Kemal "gereksiz, atla"):** B(E2)'li ayrı dataset YAPILMAYACAK. Gerekçe (T9):
β₂↔B(E2) monotonik dönüşüm (aynı bilgi); ağaç modelleri monoton-değişmez (birebir aynı sonuç); β₂
boyut-normalize = daha iyi feature (B(E2) boyut confound'lu); ANFIS'te β₂ MF-uyumu daha iyi. Tek
deformasyon feature'ı = β₂. Belgelendi: ONEMLI-TESPITLER T9. Boşa eğitim önlendi.

## 2026-06-04 (devam 2) — β₂ KAYNAK BULUNDU: Raman 2001 değer-değer doğrulama

**Kemal Raman 2001 tam-metnini temin etti (`docs/research/raman2001.pdf`) + Table I kolon görseli.**
- markitdown ile .md; **md PDF ile birebir** (¹⁵²Sm Sm90 satırı 0.3064 her ikisinde).
- PyMuPDF x-koordinat parser (β=5. kolon, x≈269); bilinen β₂ sınaması özdeş (Sm/Er/U/Dy/Sm150-154).
- **KESİN BULGU:** aaa2 odd-odd β₂ = **(Z−1,N−1) çift-çift çekirdeğin Raman deneysel β₂'si.** Sabit
  komşu-kuralı testi: (Z−1,N−1) medyan |fark|=**0.0023**, 33/45 <0.01; diğer 3 köşe çok kötü →
  rastlantı/cherry-pick DEĞİL. Örnek: Eu154 0.306=0.306, Lu168 0.314≈0.315, Tm160-170 hepsi <0.005.
- **NİHAİ KÜNYE:** Raman/Nestor/Tikkanen 2001, ADNDT 78, DOI 10.1006/adnd.2001.0858, B(E2)↑-türevli
  deneysel β₂; odd-odd'a (Z−1,N−1) çift-çift komşudan atanmış. MM/QM = Stone deneysel moment.
- **LEAKAGE NİHAİ:** β₂ = deneysel B(E2) (farklı gözlemlenebilir + farklı/komşu çekirdek) → spektroskopik Q
  hedefiyle dairesel DEĞİL (r=0.18 ile de teyitli). Tezde β₂ meşru QM girdisi; Q0_intrinsic/schmidt dışarıda.
- Belgelendi: `beta2-source-verification-SONUC.md` §4-EK2, ONEMLI-TESPITLER T7.
- **Bekleyen:** sadece Kemal + fizik danışmanı β₂-QM-girdisi onayı (kanıt tam, çerçeve hazır).

## 2026-06-04 (devam) — β₂ kaynak-avı: KESİN leakage testi + odd-odd gerçeği

**Kemal: "β₂'nin gerçek kaynağını bul, değer-değer kontrol et; adımları belgele."**
- **Adım A (proje dokümanı):** ON_SUNUM.md ham-kolon tablosu "Beta_2 = Deneysel deformasyon" (ham girdi,
  türetilmiyor). MM/QM = Stone derlemeleri.
- **Adım B (KESİN leakage testi):** Pearson(β₂, aaa2-QM)=**0.18** (Spearman 0.16). Q'dan türetilse ~1.0
  olurdu → β₂ aaa2'nin kendi QM'inden TÜRETİLMEMİŞ = **dairesellik DEĞİL** (en güçlü kanıt).
- **Adım C (veri gerçeği):** aaa2 = **267 çekirdeğin TAMAMI odd-odd.** Odd-odd'da B(E2;0→2) doğrudan
  ölçülemez → β₂ komşu çift-çift sistematiğinden (deneysel). Önceki tüm bulguları pekiştirir.
- **Adım D (dürüst sınır):** Pritychenko/Raman çift-çift; aaa2 tüm odd-odd → satır-satır birebir eşleşme yok.
  PDF tablo çıkarımı (markitdown/PyMuPDF/pdfplumber) çizgisiz tablo → güvenilmez; uydurma sayı üretilmedi (KURAL-C).
  Tam künye için: derleyici teyidi (Ahmet/Hakan) veya Raman 2001 tam-metni.
- Belgelendi: `beta2-source-verification-SONUC.md` §4-EK, ONEMLI-TESPITLER T7.
- **Bekleyen:** β₂ derleme kaynağı (Ahmet/Hakan teyidi en hızlı); β₂'yi QM girdisinde kullanma onayı.

## 2026-06-04 — β₂ kaynak doğrulaması (literatür kıyası) + MM/QM hedef kontrolü

**Kemal: "β₂ = B(E2) mi? kaynak? MM/QM'i de kontrol et."** Pipeline: source-acquirer (OA indir) →
markitdown (.md) → master kıyas. `beta2-source-verification-SONUC.md`.

- **İndirilen OA:** Pritychenko 2016 (arXiv:1312.5975, B(E2)+β₂), Möller FRDM2012 (arXiv:1508.06294,
  teorik β₂). Raman 2001 OA değil (Elsevier; kütüphane gerek).
- **β₂ ≠ B(E2):** aaa2 Beta_2 = deformasyon parametresi (14 negatif değer + boyutsuz; B(E2) hep pozitif).
  β₂, B(E2)↑'tan türetilir (Raman bağıntısı).
- **aaa2 β₂ = FRDM teorisi DEĞİL:** 255 çekirdek r=0.46, offset +0.12, 13/255 özdeş, 58 işaret uyuşmazlığı.
  Hafiflerde aaa2≫FRDM (²²Na 0.72 vs 0.38) = deneysel B(E2)-β₂ imzası; ağır-deformede yakın (r=0.77).
  → aaa2 β₂ = **deneysel B(E2)-türevli deformasyon.**
- **MM/QM hedefleri = gerçek deneysel momentler:** ²H MM=0.857/QM=0.00286, ¹⁴N eşleşti (birebir, Stone tarzı).
  MM 264/267, QM 199/267 dolu.
- **LEAKAGE KARARI (kanıt-temelli):** β₂ (B(E2)'den) ≠ spektroskopik Q (hedef) = farklı gözlemlenebilir →
  β₂ ile QM tahmini **fiziksel MEŞRU, dairesellik DEĞİL.** Pipeline "β₂ removed" fazla-temkinli (Q0_intrinsic
  β₂'den hesaplandığı için bundle). **Öneri:** QM'de β₂ meşru girdi; BAP N-I-β2 reçetesi meşru. ONEMLI-TESPITLER T7 güncellendi.
- **Bekleyen:** Kemal + fizik danışmanı son onayı (β₂ QM girdisi); istenirse Raman 2001 tam-metni.

## 2026-06-03 (devam 8) — (a)+(c) paralel: 0-B uygulama planı + 3 düşük-öncelikli iş + KRİTİK çelişki

**Paralel: 2 Sonnet agent (plan taslağı + CODE-AUDIT) + master (MM-FEATURE + TEAM-CANON + doğrulama).**

- **(a) GÖREV-0B-EXECUTION-PLAN.md yazıldı** (10 bölüm, script iskeletleri, onay kapıları). Önerilen
  koşu: MM GBM ~50 fit; QM ağaç Optuna ~80 trial; QM ANFIS bell-subclust 8-12 model; toplam ~50-85 dk lokal.
- **(c) CODE-AUDIT KAPANDI (master-doğrulandı, dosya:satır):** ND-PATTERN-12 kesin mekanizması =
  `RobustnessTester.test_outlier_sensitivity` (model_validator ~L497) `self.model.fit(_X_combined)` ile
  modeli train+val'de IN-PLACE refit; PKL (parallel_ai_trainer L1545) bu mutasyonu kaydeder. BUG-96 yan
  etkisi; tez metriklerini etkilemez (metrics.json honest, L1401 train-only). Master 4 satırı git'le teyit etti.
- **(c) MM-FEATURE KAPANDI (niceliksel):** 8 MM tutarlı modelin HEPSİ AZS; B2E'siz cv 0.522 > B2E'li 0.428.
  B2E MM'i düşürür. Sprint 15 "B2E+S kritik" MM için geçersiz → MM = minimal AZS.
- **(c) TEAM-CANON KAPANDI:** CV-katman + QM scope zaten Yapılacak-1'de eklenmişti.
- ⛔ **KRİTİK ÇELİŞKİ YAKALANDI (Q-LEAKAGE):** AI ağaç `Beta_2_estimated`'i QM'de leakage sayıp çıkarıyor,
  AMA QM ANFIS tutarlı modeller + BAP β2'yi ANA QM girdisi kullanıyor. β2 bağımsız teori (FRDM) ise meşru,
  QM'den türetildiyse dairesel. **Kemal + fizik kararı** gerek; çözülmeden QM kolu feature seti kesinleşmez.
  ERTELENEN'e "Q-LEAKAGE" (Kemal kararı) + EXECUTION-PLAN §1.4'e işlendi (S1 yasak / S2 meşru senaryo).

- **Q-LEAKAGE kaynak doğrulandı (Kemal "aaa2.txt'e de bak"):** `theoretical_calculations_manager.py:221-228`
  → `Beta_2_estimated` = aaa2.txt ham `Beta_2` sütunu (sütun 8); yoksa shell-model `_estimate_beta2(Z,N)`.
  **Kodda Q'dan TÜRETİLMİYOR — dairesellik yok.** Leakage olup olmadığı aaa2.txt Beta_2 ölçüm kaynağına
  bağlı (deneysel/FRDM=meşru; Q'dan=dairesel). Kalan: Kemal + veri-provenance fizik kararı.
- **ÖNEMLİ TESPİTLER belgesi (Kemal talebi: "süreçten buraya geldik diye yazarım"):**
  `ONEMLI-TESPITLER.md` (T1-T8, her biri NE/NASIL/NEDEN/TEZE-ETKİSİ + karar zinciri). Tez defteri B-bölümü
  link verdi; memory feedback süreç-anlatısı pratiğiyle güncellendi. Yeni tezsel bulgu çıktıkça eklenecek.

**Bekleyen:** Q-LEAKAGE veri-provenance kararı (Kemal), production GÖREV 0-B eğitim onayı (KURAL 29).

## 2026-06-03 (devam 7) — G0-D: train-only honest residual yeniden hesap (KAPANDI)

**retrain-runner (Sonnet) + master ana-shell bağımsız teyit (birebir uyuştu):**
- Tek model, train-only RF fit (RF_008: n_est=100, max_depth=None, seed=42), val görülmeden.
- **SAĞLAMA:** honest val R²=0.7485 ≈ stored TRUBA 0.7354 (fark 0.013, ortam/n_jobs) → metodoloji doğru.
- **HONEST sayılar:** val R²=0.7485 (in-sample 0.9378 SİŞMİŞ, +0.189 — ND-PATTERN-12 kanıtı);
  test R²=0.8867 (≈in-sample 0.8786, test refit'e girmez → tutarlı); gap(train-val)=0.165 INCONSISTENT.
- **Honest residual:** Au184 val outlier (abs 2.216, Z=79 ekstrapolasyon); Tm156 test en büyük
  (abs 0.986, işaret yanlış); Lu168 test R²-drop **0.726** (0.887→0.161, KRİTİK tek-nokta).
- `qm-tutarsizlik-teshisi.md` §1-3+§5 honest güncellendi; §4 leverage + §6 fizik korundu (sürümden bağımsız).
- Çıktı: `scripts/g0d_honest_residuals.py`. ERTELENEN G0-D → KAPANDI.

**Bekleyen:** production GÖREV 0-B eğitim onayı (KURAL 29 — tek kalan eğitim işi).

## 2026-06-03 (devam 6) — YAPILACAK-1 + YAPILACAK-2 (ANFIS adil karşılaştırma)

**YAPILACAK-1 (commit `68d57557e`):** "QM=0 tutarlı" manşeti taşıyan 5 docs kapsam-düzeltildi
(tez-defteri B1, nuclear_data_team, MASTER-DOGRULAMA §4/5/7, bap-recipe-SONUC, JOURNAL ileri-işaret).
AI-ağaç QM=0 geçerli; ANFIS QM tutarlı boyutu eklendi. Kanonik manşet artık tutarlı.

**YAPILACAK-2 (ANFIS adil MF/method karşılaştırması — Sonnet sub-agent + master doğrulama):**
- Script `scripts/anfis_fair_comparison.py` (salt-okuma, eğitim yok). Çıktı:
  `anfis-fair-comparison-SONUC.md` + `anfis-mf-method-pivot.csv`.
- **MASTER SPOT-CHECK KRİTİK BULGU (ND-PATTERN-14):** `bell` MF'i YALNIZCA grid'te eğitilmiş
  (bell-subclust=0). Sub-agent "MM'de bell kazanır" dedi ama bu sadece zayıf grid modelleri
  arasında (ikisi ~0.2). **En güçlü ANFIS = method'tan (subclust), MF'den değil.** Confound
  uyarısı SONUC.md başına eklendi.
- **Adil bulgular:** Grid arenasında QM gaussian > bell (43/62 çift). En iyi katı-tutarlı:
  MM = gaussian-subclust AZSNNNP test 0.7645; QM = bell-grid AZS test 0.6439 (+ gaussian-subclust
  ZB2EMCS 0.636). grid genelde test↑ ama subclust gap↓.
- MF/method tam-çapraz tasarım yok (bell-subclust eksik) = VERİ SINIRI; tezde böyle raporlanmalı.

**Plan uzlaştırma:** `GOREV-0B-PLAN.md` §4+§6 Yapılacak-2 ile güncellendi — "Gauss tek kazanan/bell
koşturma" ve "1224/1225 fail" iddiaları düzeltildi; revize ANFIS önceliği = subclust+gauss baz,
QM'de bell-grid dahil, tam-çapraz için bell-subclust eklenmeli. §6 bağımlılıkların 3'ü TAMAM işaretlendi.

**Bekleyen (eğitim ÖNCESİ kalan):** G0-D (diagnostician residual train-only — küçük), production
GÖREV 0-B eğitim onayı (KURAL 29 — Kemal'in açık go'su).

## 2026-06-03 — GÖREV 0: Başarılı Model Envanteri + CV-kanonik tutarlılık

**Bağlam:** nuclear-data-agent-system.patch `git am` ile uygulandı (5 agent + nuclear-agent/ docs).
Kemal talimatı: önce başarılı model envanteri, sonra QM stratejisi. KURAL 29 (plan-onayla-uygula).

**Yapıldı:**
1. Global `~/.claude/AGENT-PATTERN-HATALARI.md`'ye evrensel ledger korunarak `ND-PATTERN-1..12`
   namespaced bölümü eklendi (çakışma `ND-` önekiyle çözüldü).
2. `metric-recomputer` (Haiku) envanteri üretti (880 AI + 1225 ANFIS, glob+pandas).
3. **Master doğrulaması 2 metodolojik bulgu yakaladı** (detay: `MASTER-DOGRULAMA-2026-06-03.md`):
   - **Bulgu A:** Kaydedilen PKL = deployment modeli (val metriği sonrası train+val refit +
     RobustnessTester mutasyonu). PKL ile `val.xlsx` yeniden-tahmini in-sample → şişer.
     **Tutarlılık denetimi saklı `metrics_*.json` + `cv_results_*.json` ile yapılmalı.**
     "sklearn sürüm-drift'i" ara-hipotezi sabitlenmiş 1.5.2 venv ile **çürütüldü**.
   - **Bulgu B:** Tek 15-noktalı val/test kırılgan (CV ±0.27) → ölçüt CV `r2_test_mean ± std`.
4. `.venv-sklearn152` kuruldu (sklearn 1.5.2/numpy 1.26.4 — TRUBA eşleşmesi, ayrı; ana ortam dokunulmadı).
5. **CV-kanonik envanter:** `basarili-model-envanteri-CV.xlsx` + `model-inventory-cv-canonical.csv`.

**SONUÇ (kanonik):** MM = **8 CV-tutarlı** (en iyi cv_test_mean≈0.61, XGBoost/AZS/NoScaling),
QM = **0 CV-tutarlı**. QM=0 iki bağımsız yoldan teyit (gerçek, artefakt değil).
> ⛔ KAPSAM DÜZELTMESİ (bkz aşağıda "devam 5"): QM=0 SADECE AI ağaç modelleri için. **ANFIS'te
> tutarlı QM modelleri VAR** (bell+gaussian, test 0.54–0.64). "QM hiç tutarlı yok" demek yanlış.
Nüans: MM en iyi genelleme **AZS** (B2E içermez) — Sprint 15 "B2E+S kritik" notu MM için yeniden bakılmalı.

**Provenance:** PFAZ1-3 = TRUBA 2026-05-20 (sklearn 1.5.2); PFAZ4-13 = LOCAL 2026-06-01 (1.7.2).
PKL eksikliği (364/880) bug değil — val_R2<0.5 kaydedilmez (kod L106, Kemal teyidi).

**Üretilen dosyalar:** `MASTER-DOGRULAMA-2026-06-03.md`, `basarili-model-envanteri-CV.xlsx`,
`model-inventory-cv-canonical.csv`, `scripts/{build_cv_canonical_inventory,verify_stored_vs_repred}.py`,
ND-PATTERN-12 (global+repo), memory `project_qm_consistency_audit.md`, `qm-tutarsizlik-teshisi.md`.

**Sıradaki:** GÖREV 0-B planı — bkz `ERTELENEN-GOREVLER.md`.

## 2026-06-03 (devam) — GÖREV 0-B feature araştırması + genelleme rejimi bulgusu

**Yapıldı (commit `13fd3ad81` sonrası):**
- Feature-etki araştırması (nucleus-diagnostician, master-doğrulandı): `feature-impact-analizi.md`.
  - QM kritik: Q0_intrinsic, P_FACTOR, Beta_2, SPIN, magic_character (interp CV zirve≈0.46).
  - MM: **minimal set (SPIN+PARITY+A,Z) en iyi**; feature eklemek DÜŞÜRÜR (Schmidt tek-nükleon).
  - Önerilen yeni feature'lar büyük ölçüde REDDEDİLDİ: odd_odd_indicator SABİT (var=0),
    N_shell_transition/Z_subshell etkisiz; sadece BM_spin_factor QM'e hafif (+0.014).
- **KRİTİK (master spot-check):** agent SHUFFLED CV kullanmış. İnterpolasyon vs ekstrapolasyon uçurumu:
  QM 0.40 vs **−0.29**, MM 0.55 vs **−0.06**. Modeller yeni kütle bölgesine EKSTRAPOLE EDEMİYOR.
- **Kemal kararı:** İKİSİNİ DE RAPORLA (interp + ekstrapolasyon CV yan yana).
- GÖREV 0-B PLAN **v2**'ye revize (data-temelli feature, çift-rejim CV): `GOREV-0B-PLAN.md`.
- Arka plan: ceza-metodolojisi atıf araştırması başlatıldı (`tutarlilik-ceza-metodolojisi.md` üretecek).
- BAP raporu `125Y149` YANLIŞ çıktı (radon projesi) — silindi. Gerçek ANFIS BAP ara raporu Kemal'den bekleniyor.

**Ceza-metodolojisi TAMAM:** `tutarlilik-ceza-metodolojisi.md` (9 atıf, master DOI-doğruladı: Cawley&Talbot
2010 JMLR, Varma&Simon 2006, Meinshausen&Bühlmann 2010, Roberts 2017 Ecography blocked-CV, Hawkins 2004,
Utama 2016 PRC, Shang 2022 NST, Hastie ESL 2009, Arlot&Celisse 2010). 6 DOĞRULANMALI bayrağı (Shang/Utama
eşik değerleri tam-metin erişimsiz). Uydurma yok.

**Atıf doğrulama TAMAM (web):** Niu&Liang 2022 = PRC 106 L021303 (arXiv 2208.04783); He et al. 2023 =
SCPMA 66 282001 (arXiv 2301.06396). İkisi de DOĞRULANMALI'dan çıkarıldı, gerçek künye yazıldı.
**Tez defteri güncellendi:** `tez-yazim-not-defteri.md` → "TEZ-KRİTİK BULGULAR" bölümü (B1-B5).
**Yeni kalıcı kural:** tez-kritik teknik bilgiyi otomatik yakala-kaydet (memory feedback_tez_kritik_bilgi_yakala).

**Bekleyen:** ANFIS BAP raporu (Kemal), G0-D residual, plan v2 onayı, bu checkpoint commit'i.

## 2026-06-03 (devam 3) — ANFIS BAP referansı alındı + atıf doğrulama + tez defteri

- **Atıflar doğrulandı (web):** Niu&Liang 2022 PRC 106 L021303; He et al. 2023 SCPMA 66 282001. Metodoloji belgesi güncel.
- **Tez defteri:** TEZ-KRİTİK BULGULAR B1-B5 eklendi. Otomatik-yakala kuralı memory'ye işlendi.
- **ANFIS BAP raporları (Proje 2024-25-54-60, Ara Rapor 1+2) alındı + işlendi** → `BAP-ANFIS-ara-raporlari-OZET.md`:
  - MF=**Gauss**; **MM=N-Z-I [6 5 5]** → R² 0.86/0.85/0.90; **QM=N-I-β2 [5 5 4]** → 0.80/0.84 (SHAP: β2,N,I).
  - **BAP SHAP ≈ bizim feature-impact** (QM: β2/N/I; MM: minimal N,Z,I) — bağımsız çapraz-doğrulama, tez için güçlü.
  - A7: bu MATLAB/ANFIS kolu (Hoca'nın "böyle olmalı" üçlü-tutarlı referansı); Python/hpcv1 kolundan ayrı.
  - ANFIS stratejisi GÖREV 0-B planına girdi. G0-ANFIS backlog KAPANDI; kalan: 1224/1225 fail kök-neden (retrain-runner).

**Bekleyen:** G0-D residual, plan v2 onayı (eğitim), bu checkpoint commit'i.

## 2026-06-03 (devam 4) — Plan v2 ONAYLANDI + BAP-reçete doğrulaması

Kemal plan v2'yi onayladı → güvenli hazırlık (production yok). `bap_recipe_validation.py` çalıştı
(`bap-recipe-validation-SONUC.md`). Kanıt-temelli strateji netleşti:
- **QM: Python ağaç modelleri BAP-ANFIS'i yakalayamıyor** (en iyi GBM interp CV≈0.44 vs ANFIS 0.84) →
  **QM kolu ANFIS öncelik** (Gauss N-I-β2). Önce ANFIS pipeline fail kök-neden düzeltilmeli.
- **MM: GBM/RF/XGB (N-Z-I) makul+tutarlı** (GBM 0.89/0.62/0.60) — ağaç modelleri MM'de çalışıyor.
- **Minimal girdi > zengin** (QM rich set 0.44→0.17 düşürdü); **GBM > RF≈XGB** → GBM eklenmeli.
- Ekstrapolasyon her yerde negatif (sağlam bulgu).

**Bekleyen:** ANFIS pipeline fail fix (1224/1225 → retrain-runner), production GÖREV 0-B eğitim onayı, G0-D.

## 2026-06-03 (devam 5) — KRİTİK DÜZELTME: ANFIS bayat summary'den okunmuş

**Kemal yakaladı:** "ANFIS için yanlış yere bakıyor olabilir misin?" → EVET.
- `anfis_models/anfis_training_summary.json` **BAYAT** (1/1225 success, /arf/scratch TRUBA yol hatası).
  Gerçek sonuçlar **578 per-model `metrics_*.json`** dosyasında (hem parent hem in-project hpcv1_outputs —
  ikisi senkron/aynı). AI 880 metrics doğruydu; **ANFIS summary yanlıştı**.
- **GERÇEK ANFIS (dedup 482 model):** MF = gaussian(464) + **bell(114)**. Katı-tutarlı (gap3<0.15 & test>0.5)
  = **15** (MM gaussian 8; **QM: bell + gaussian, ~3 farklı config test 0.54–0.64**). Grid > subclust.
- ⛔ **"QM=0 tutarlı" manşeti DÜZELTİLDİ:** QM'de tutarlı ANFIS VAR (bell A-Z-SPIN 0.64; gaussian
  Z-β2-magic-SPIN 0.636). β2/SPIN/magic/Z ≈ feature-impact + BAP. **bell de işe yarıyor (sadece gaussian değil).**
- Envanter: `anfis-gercek-envanteri.csv`. Düzeltilecek docs: MASTER-DOGRULAMA, basarili-model-envanteri-CV,
  bap-recipe-SONUC, tez defteri B1 (hepsi "QM=0" / "sadece gaussian" iddialarını taşıyor).
- **YENİ PATTERN:** Özet/summary JSON bayat olabilir → her zaman per-model gerçek metrics'i tara (ND-PATTERN-13).
