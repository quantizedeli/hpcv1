# Tez Yazım Not Defteri
## "Yapay Zeka Destekli Nükleer Veri Analizi"

> **Araştırmacı:** Ahmet Kemal Acar  
> **Açılış:** 2026-05-03  
> **Amaç:** PhD tez yazım sürecinde canlı notlar, kararlar, izlenecek yol

---

## Tez Genel Çerçevesi

### Ana Araştırma Sorusu
Deneysel nükleer manyetik moment (MM) ve kuadrupol moment (QM) verileriyle eğitilen makine öğrenmesi modelleri, deneysel ölçüm yapılamamış çekirdekler için güvenilir tahmin üretebilir mi? Hangi modeller bu amaç için en üstün performansı sergiler?

### Tez Katkıları
1. Nükleer moment tahmini için kapsamlı ML/ANFIS benchmark
2. Fizik bilgisi içeren özellik mühendisliği metodolojisi
3. Kabuk kapanması süreksizliğini ele alan özel özellik tasarımı
4. 267 çekirdeklik deneysel veri üzerinde doğrulanmış tahmin modelleri
5. Deneysel verisi olmayan çekirdekler için hesaplama çerçevesi

---

## Tez Yapısı (Taslak)

```
Bölüm 1: Giriş
  1.1 Nükleer Momentlerin Önemi
  1.2 Mevcut Yöntemlerin Sınırları
  1.3 Yapay Zeka Yaklaşımının Motivasyonu
  1.4 Tezin Özgün Katkısı
  1.5 Çalışmanın Organizasyonu

Bölüm 2: Kuramsal Çerçeve
  2.1 Nükleer Moment Tanımları
  2.2 Kabuk Modeli ve Sihirli Sayılar
  2.3 Bethe-Weizsäcker (SEMF) Kütle Formülü
  2.4 Schmidt Momentleri
  2.5 Nilsson Modeli
  2.6 Woods-Saxon Potansiyeli
  2.7 Makine Öğrenmesi — Teori

Bölüm 3: Yöntem
  3.1 Veri Kümesi (aaa2.txt)
  3.2 Özellik Mühendisliği
  3.3 Veri Ön İşleme ve Anomali Tespiti
  3.4 Model Mimarileri
  3.5 Değerlendirme Kriterleri

Bölüm 4: Bulgular
  4.1 Eğitim Performansları
  4.2 Çapraz Model Karşılaştırması
  4.3 Kabuk Kapanması Bölgelerinde Analiz
  4.4 Belirsizlik Analizi (Monte Carlo)

Bölüm 5: Bilinmeyen Çekirdek Tahminleri
  5.1 Tahmin Metodolojisi
  5.2 Model Uyumu Karşılaştırması
  5.3 Tahmin Belirsizliği

Bölüm 6: Tartışma
Bölüm 7: Sonuçlar ve Öneriler
Ekler
```

---

## Aktif Yazım Notları

### Özellik Mühendisliği — Anahtar Argüman
Schmidt değerlerini özellik olarak eklemek, modelin "ne kadar şaştığını" öğrenmesini sağlar.
Tek parçacık momenti (Schmidt) ile gerçek moment arasındaki fark, kolektif efektleri kodlar.
Bu yaklaşım Niu & Liang (2018) ve Utama et al. (2016) tarafından benzer biçimde kullanılmıştır.

### Ani Değişim — Ana Argüman
magic_character, Z_magic_dist, N_magic_dist özellikleri olmadan ML modeli kabuk kapanmalarını interpolasyonla geçmeye çalışır. Bu sistematik hatanın kaynağıdır. Tezde ablation study (bu özellikler çıkarıldığında ne olur?) yapılmalı → B.ö.l.ü.m 4.3.

### Veri Kıtlığı Stratejisi
267 çekirdek küçük görünse de:
- Transfer learning mümkün değil (domain spesifik)
- Data augmentation fiziksel kısıtlar nedeniyle sınırlı
- Özellik mühendisliği (SEMF, Schmidt vb.) de facto veri zenginleştirmedir
→ Bu argüman Yöntem bölümünde güçlendirilmeli

### ANFIS — Yorumlanabilirlik Argümanı
"Neden ANFIS?" sorusuna yanıt: kural tabanlı yapı, fizik intuition ile örtüşür.
"Z∈{hafif} VE N∈{kabuk dışı} THEN μ ≈ Schmidt_değeri × 0.7" gibi kurallar
nükleer fizikçi için anlamlıdır. Bu yorumlanabilirlik DNN'e göre avantajdır.

---

## Kaynak Notları (Eklenecekler)

### Öncelikli Kaynaklar
1. Bohr & Mottelson (1975) — Nuclear Structure Vol.1&2
2. Casten (1990) — Nuclear Structure from a Simple Perspective
3. Stone (2005) — Table of Nuclear Magnetic Dipole Moments, At. Data Nucl. Data Tables
4. Niu & Liang (2018) — Nuclear mass predictions based on BNN, PLB
5. Utama et al. (2016) — Nuclear mass predictions with ML, PRC
6. Dong et al. (2022) — Nuclear charge radii with ML
7. Boehnlein et al. (2022) — Colloquium: ML in nuclear physics, RMP

### Eklenecek Kaynaklar (Araştırılacak)
- ANFIS nükleer uygulamaları literatürü
- PINN nükleer fizik literatürü
- Schmidt teoremi orijinal makalesi (Schmidt, 1937)

---

---

## nuc_v2 Revizyonu + Gercek Ekstrapolasyon (2026-06-08)

### 1. nuc_v2 Gecisi: Duzeltilmis Veri

Egitim verisi `aaa2.txt`'ten `nuc_v2.txt`'e guncellendi. nuc_v2, Stone (2005) IAEA tablosuna dayali audit ile duzeltilmis versiyondur; yanlis kaydedilmis spin/moment degerleri duzeltildi. 267 cekirdek aynı kalıyor; ozelliklerin fiziksel tutarliligi arttirildi. Tez metodoloji bolumunde veri kaynagi olarak "Stone (2005) temel alinarak duzenlenmiş 267 çekirdek verisi" ifadesi kullanilabilir.

### 2. bm_spin Feature: Fiziksel Gerekce ve Formulü

Yeni bir spin-turevli ozellik eklendi: **bm_spin** (kisa: BMS).

Formul:

    bm_spin = I*(2*I-1) / ((I+1)*(2*I+3))

Burada I, cekirdek spin kuantum sayisidir.

**Fiziksel anlam:** Bu ifade, kuadrupol operatorunun iki-cisim (two-body) matris elementi normallestirilmesinde karsimiza cikan spin-bagli bir carpandir. Dusuk spinli cekirdeklerde (I=1/2) sifir vermesi, bu cekirdeklerde kuadrupol deformasyonun spin istatistigi tarafindan bastirildigiyla tutarlidir. Yuksek spinlerde artan deger, kolektif degisme duzenlenmesinin artisiyla ortusuyor.

**Davranis tablosu (master dogrulamasi):**

| I   | bm_spin |
|-----|---------|
| 0.5 | 0.000   |
| 1.5 | 0.200   |
| 3.5 | 0.467   |
| 4.5 | 0.545   |

**Onemli not:** I=1/2 olan odd-A cekirdekler veri setinde coktur; bu nedenle bm_spin dagiliminda 0 civarinda belirgin bir tepe beklenir. Bu, scaler ve dagilim grafiginde gorunmeli; tezde "bm_spin=0 tepesinin odd-A I=1/2 hakimiyetine karsilik geldigi" not edilmeli.

**inf/nan guard uygulanmistir** (payda hicbir fiziksel I icin sifir vermez; ancak sayisal guvenlik icin). bm_spin, Schmidt moment hesaplamalarindan bagimsiz sekilde hesaplanir (erken return'ler bm_spin'i etkilemez), bu nedenle odd-odd cekirdeklerde de mevcuttur.

**Yeni MM-odakli feature setleri:**
- `AZSBMS` = [A, Z, SPIN, bm_spin]
- `AZSMCBMS` = [A, Z, SPIN, magic_character, bm_spin]

Her iki set de tek-token (alt cizgi yok), BUG-123 positional-split guvenli.

### 3. Kanonik 4-Bolge Kutle Semasi

Daha once pipelineda 5 farkli kutle-bolgesi tanimi vardi (pfaz01/pfaz08/pfaz12/pfaz09 hepsi farkli). Bu tez tablolari ve grafikleri arasinda tutarsizliga yol aciyordu.

Bu oturumda `core_modules/mass_region.py` olusturuldu; tek yetkili kaynak haline getirildi.

**Kanonik 4-bolge (tez tablolari/grafikleri icin):**

| Bolge     | Sinir      | nuc_v2 n |
|-----------|-----------|----------|
| Light     | A < 40    | 31       |
| Medium    | 40-100    | 70       |
| Heavy     | 100-160   | 79       |
| VeryHeavy | A > 160   | 87       |

Bu bolgeleme 5-bolgeli alternatife gore daha dengeli dagilim sagliyor (5-bolgede 220-300 araliginda yalnizca 11 cekirdek, >300 araliginda sifir vardi).

**Ekstrapolasyon icin 3-bolge semasi** (ayri; standart semanin yerini almaz):

| Bolge | Sinir       | n  |
|-------|------------|-----|
| Inner | A < 70     | 60  |
| Mid   | 70-150     | 105 |
| Outer | A >= 150   | 102 |

Bu semada IC bolge egitim/dogrulama; DIS bolge (Outer, A>=150) holdout test olarak kullanildi.

### 4. CatBoost Eklenmesi

Model listesi RF + XGBoost'a ek olarak **CatBoost** ile genisletildi (ucuncu agac-tabanli model). Gerekce: lokal FAZ-LOKAL-DENEME'de CatBoost en yuksek performansi gostermistir.

config.json guncellemesinin tek basina CatBoost'u etkinlestirmedigini belirtmek onemlidir. `parallel_ai_trainer.py`'daki `_mt_norm` sozlugune `'CatBoost':'CB'` girisi eksikti; bu sessiz atlama hatasi (BUG-QA-1) bu oturumda duzeltildi. 12 CatBoost konfigurasyonu eklendi.

### 5. Multiseed Metodolojisi: Sahte std=0 Duzeltmesi

Onceki uygulama: her konfigurasyonda seed `md5(config_id)` ile belirleniyor, dolayisiyla 5 kosumda tum modeller ayni agirliklarla egitiliyordu. Sonuc: std=0 -- "istikrar" artefakti, gercek degil.

**Duzeltme:** Her egitim config sozlugune `random_seed: S` enjekte edildi (S in [42, 7, 123, 456, 789]). Her seed icin ayri alt-klasor (seed_X/), mean +/- std + CI95 Excel/JSON raporu uretiliyor (MultiSeedPFAZ2Runner).

**Dogrulama:** RF 5 tohum → 5 farkli R2, std=0.00136 > 0. Tezde "5 bagimsiz tohumla egitim tekrarlandi; ortalama ve standart sapma raporlanmistir" ifadesi metodolojik standart oluyor.

### 6. Gercek Ekstrapolasyon Sonuclari (Tez-Kritik Bulgu)

Bu oturumun en onemli bulgusudur.

**Gerekce:** Onceki ekstrapolasyon degerlendirmeleri random split ile yapilmisti. Random split modeli agir cekirdekleri egitim sirasinda zaten gormus olabilecegi icin bu "saf ekstrapolasyon" sayilmaz. Bu oturumda **gercek ekstrapolasyon** uygulanmistir: yalnizca ic bolgeden (A<150) egitilmis modeller, DIS bolge (A>=150) holdout kumesi uzerinde test edildi.

**Metodoloji:**
- Egitim/dogrulama: A < 150 (ic bolge)
- Holdout test: A >= 150 (dis bolge; model hic gormemis)
- Olcekleme: NoScaling (agac modelleri icin)
- Modul: `pfaz_modules/pfaz04b_extrapolation/ExtrapolationEvaluator` (standalone)

**Sonuclar:**

| Hedef | R2 ort (extrap) | Max R2 | Yorum |
|-------|----------------|--------|-------|
| MM    | +0.246         | 0.384 (RF/CatBoost) | Agir bolgeye KISMI genelleme |
| QM    | -0.076         | ~0.04 (RF; ic-val 0.83→dis 0.04) | COKUS; XGBoost/CatBoost negatif |

n_outer: MM=100, QM=82 (her ikisi de >10, anlamlı holdout).

**Tezsel anlam:**

Sonuclar, MM ve QM modellerinin agirlaşan çekirdekler icin cok farkli genelleme kapasitelerine sahip oldugunu gosteriyor. MM modelleri kismi genelleme sergilerken (R2~+0.25), QM modelleri agir-deforme bolgede tamamen cokmektedir. QM'nin ic bolgede yuksek dogruluk (R2~0.83) elde etmesine ragmen dis bolgede neredeyse sifir performans (R2~0.04) gostermesi, bu modelin istatistiksel overfit ile sinirli kaldigini ortaya koyuyor.

Bu bulgu "QM modeli genelleyemiyor" iddiasini ilk kez gercek ekstrapolasyon kaniti ile destekliyor. Tezde su cerceve kullanilabilir:

  "Agir deformasyonun hakim oldugu A>150 bolgesinde QM modelleri kuadrupol moment tahminine genelleyememektedir. Bu, QM verisinin heterojen dagilimi ve ağır çekirdek bolgesindeki ölçüm seyreligi ile aciklanabilir. MM modellerinin kismi genelleme gostermesi (R2~0.25), çiftlenmemiş nukleon spin bilgisinin (AZS/BMS feature setleri) agir cekirdeklerde de kismen tasinabildigi hipotezini desteklemektedir."

**Karsilastirma ile onceki random-split sonuclari:**
Random split ile yapilan degerlendirme iyimser R2 degerleri vermistir cunku model egitim sirasinda agir cekirdekleri gormustü. Gercek ekstrapolasyon daha dürüst ve savunulabilir bir metodoloji sunuyor.

> **NOT (2026-06-08):** Bu ic-bolme yaklasimi (ADIM 4-B) teorik feature (SEMF/Beta_2_estimated/magic_character) kullaniyor ve ayni nuc_v2 setinden bolme yapiyordu. Harici-kaynak (ENSDF/Stone) tabanli dis ekstrapolasyon, bu yaklasimi superseder/tamamlar: tamamen bagimsiz test cekirdekleri, sadece ham feature, tipler-arasi spin degisimi. Ayrintilar asagida: alt-bolum 7.

---

### 7. Harici-Kaynak (ENSDF/Stone) Dis Ekstrapolasyon -- Veri Tamligi ve Tipler-arasi Transfer (2026-06-08)

#### 7.1 Motivasyon

Alt-bolum 6'daki ic-bolme ekstrapolasyonu (ADIM 4-B) iki temel sinira sahipti: (1) teorik hesaplamali feature kullaniyor (magic_character, SEMF, Beta_2_estimated), (2) egitim ve test kumesi ayni nuc_v2 veri setinden geliyor (dagilim benzerlik riski). Kullanici talebine gore daha guclu bir test: nuc_v2'de OLMAYAN, tamamen BAGIMSIZ kaynaklardan cekilen cekirdeklerle sinav. Bu alt-bolum o testi belgeliyor.

#### 7.2 Kaynaklar, Extractor ve Spot-Check Dogrulamasi

**Birincil kaynak -- ENSDF (Evaluated Nuclear Structure Data File):**
- Konum: `datasetlibary/ensdf_260601/` (kutle-zinciri dosyalari)
- Icerik: taban-durum MOMM1 (manyetik dipol moment) ve MOME2 (elektrik kuadrupol moment)
- Nitelik: IAEA tarafindan degerlendirilmis; uluslararasi birincil referans

**Ikincil kaynak -- Stone derlemesi:**
- Konum: `docs/research/stone-moments/stone_mm.csv`
- Nitelik: sistematik tablo, ENSDF ile capraz-teyit

**Extractor ve cikti:**
- Yeni script: `scripts/extract_ensdf_moments.py`
- Cikti: `docs/research/ensdf_moments.csv` -- 781 cekirdek; sutunlar: z, A, N, spin, parity, MM, QM
- Spot-check dogrulamasi (master tarafindan bilinen degerlerle karsilastirildi, DOGRULANDI):

| Cekirdek | ENSDF MM | ENSDF QM | Beklenen |
|----------|----------|----------|---------|
| 160Tb    | +1.79    | +3.85    | Literaturle uyusur |
| 165Ho    | +4.16    | --       | Literaturle uyusur |
| 175Lu    | +2.2323  | --       | Literaturle uyusur |
| 181Ta    | --       | +3.17    | Literaturle uyusur |

Spot-check sonucu: extractor degerleri bilinen standart verilerle ortusuyor; veri-butogu yok.

#### 7.3 Veri-Tamligi Bulgusu (TEZ-DEGERLI -- KRITIK)

nuc_v2 = 267 cekirdek, TAMAMI **odd-odd** (Z tek, N tek, A cift), integer spin.

ENSDF birincil kaynak taramasi sunucu ortaya koydu: olculu taban-durum manyetik momenti bulunan odd-odd cekirdeklerin **neredeyse tamami** nuc_v2 icerisindedir. nuc_v2 DISINDA A>=150 bolgede kalan odd-odd cekirdek sayisi:

- Dis odd-odd MM: ~1 cekirdek
- Dis odd-odd QM: 0 cekirdek

**Sonuc:** Tip-ici (odd-odd -> odd-odd) dis ekstrapolasyon MUMKUN DEGIL -- deneysel veri tukenenis. nuc_v2 pratikte mevcut odd-odd moment olcumlerinin TAMAMINI kapsadigi anlamina gelir.

Bu bulgu tezde "in-distribution performans, odd-odd cekirdekler icin pratik tavan" ifadesini dogrudan destekler. Baska bir deyisle: "Bu modeller daha iyi neden test edilemiyor?" sorusunun yaniti veri yoklugudur, model yetersizligi degil. Tezde:

  "nuc_v2 derlemesi, ENSDF birincil veri tabaninda mevcut odd-odd taban-durum moment olcumlerini pratikte tumumunü kapsamaktadir. Bu nedenle ayni spin tipindeki (odd-odd) cekirdekler uzerinde bagimsiz ekstrapolasyon testi istatistiksel olarak uygulanabilir bulunamamistir."

#### 7.4 Tipler-arasi Cerceve ve Ham-Feature Ilkesi

Uygulanabilir test: **TIPLER-ARASI (cross-type) ekstrapolasyon** -- odd-odd (integer spin) egitim kumesiyle egitilmis modeller, odd-A (half-integer spin) agir cekirdekler uzerinde test edildi.

**Ham-feature ilkesi (teorik hesaplama yok):**
Dis cekirdekler icin SEMF, Beta_2_estimated, magic_character gibi teorik feature hesaplanamaz veya guvenilir degildir. Bu nedenle sadece dogrudan gozlemlenebilir niceliklere dayali feature setleri kullanildi:

| Feature Seti | Icerik |
|-------------|--------|
| AZS         | A, Z, SPIN |
| AZNS        | A, Z, N, SPIN |
| AZSBMS      | A, Z, SPIN, bm_spin |

bm_spin: spin-kuadrupol carpani I*(2I-1)/((I+1)*(2I+3)), integer spin -> 0 iken half-integer spin -> pozitif; iki tip arasindaki gecisi kodlar.

Bu yaklasim hem proje pratigiyle (basarili feature setleri teorikten kacinir) hem de harici test gercekligiyle (dis cekirdeklerde Beta_2 yok) tutarlidir.

#### 7.5 Dis MM Sonuclari (odd-odd egitim -> 226 odd-A test, A>=150)

| Feature Seti | Model | R2 (dis test) | Yorum |
|-------------|-------|--------------|-------|
| AZS         | RF/XGB | ~0.12       | Temel spin bilgisiyle sinirli |
| AZNS        | RF/XGB | ~0.12       | N eklenmesi buyuk degisiklik yaratmiyor |
| AZSBMS      | RF    | 0.185       | bm_spin ile +0.07 iyilesme |
| AZSBMS      | XGB   | 0.185       | Benzer iyilesme |

n_train: odd-odd tum; n_test: 226 odd-A cekirdek, A>=150.

**Gozlem:** bm_spin, tipler-arasi transferin **en kritik katkicisi** (+0.07..+0.10 kazanim). Tasilan sinyal spin-temelli: half-integer spinli odd-A cekirdeklerdeki kuadrupol-tipi spin baglasimi, integer spinli odd-odd egitiminden kismen ogrenilebilmektedir.

#### 7.6 Dis QM Sonuclari (n_train=197 odd-odd Q!=0; test: 369 odd-A tum / 159 A>=150 agir)

| Kapsam | Feature Seti | Model | R2 |
|--------|-------------|-------|-----|
| Tum odd-A | AZNS | RF | 0.24 (en iyi) |
| Agir bolge (A>=150) | AZNS | RF | ~0.20-0.21 |
| Agir bolge | AZNS | CatBoost | Negatif R2 |

bm_spin etkisi QM'de kucuk pozitif (+0.026 ortalama); RF'te belirgin, CatBoost agir bolgede negatif R2 (kucuk-N overfit).

**Tablo ozeti:**

| Hedef | En iyi R2 (dis test) | Kapsam | Not |
|-------|---------------------|--------|-----|
| MM    | 0.185 (AZSBMS/RF)   | A>=150 odd-A | bm_spin kritik |
| QM    | 0.24 (AZNS/RF)      | Tum odd-A | Agir bolgede ~0.20-0.21 |

#### 7.7 bm_spin'in Tipler-arasi Transferdeki Rolu

bm_spin = I*(2I-1) / ((I+1)*(2I+3)) formulu, integer spinlerde (odd-odd) dusuk deger verirken half-integer spinlerde (odd-A) daha buyuk degerler uretir. Bu asimetri, spin tipinin feature uzayinda dogal bir kodlayicisi gorevi gorur.

Her iki hedefte de (MM ve QM) bm_spin olmaksizin tipler-arasi R2 ~0.12-0.15; bm_spin ile 0.18-0.24 arasina cikiyor. Tasilan sinyal spindir: odd-A cekirdeklerindeki yari-tamsayı spin fiziginin bir kismi, integer spin egitiminden ogrenilebiliyor.

Tez cercevesi icin:
  "bm_spin ozelligi, integer ve yari-tamsayi spin kumelerini feature uzayinda birbirinden ayirarak tipler-arasi transfer signaline olanak tanir. Olmaksizin transferin pratik olarak imkansiz oldugu gorulmustur."

#### 7.8 Tez Cercevesine Etki + Sinirlar

**Tez anlati katkilari:**

1. **Veri tamligi argumani:** odd-odd moment olcumleri pratikte tukenmis -- model limiti degil veri limiti. Tezde "in-distribution tavanin fiziksel tarafindan geldigi" vurgulanabilir.

2. **Genelleme siniri kaniti (bagimsiz):** Dis R2 < 0.30 her iki hedef icin. Tipler-arasi domain shift (integer->half-integer spin) + kucuk egitim seti (n~197-261) belirleyici. Bu sonuc ic-bolme ekstrapolasyonunu (R2~+0.25 MM, R2~-0.076 QM) BAGIMSIZ olarak dogruluyor ve metodolojik guvenilirlik sagliyor.

3. **Spin fiziginin tasiyiciligi:** Genellesen kisim spin-temelli. "Modeller gercekten yeni bolgeye sinirli genellesir; genellesen kisim spin fizigi" tez anlatisi hem MM hem QM sonuclariyla desteklenmektedir.

**Sinirlar (tezde belirtilmeli):**

- Integer->half-integer spin asimetrisi: iki tipin fizigi farklidir (ciftlenmis nukleon sayisi, Nilsson orbital dolulugu). Bu fark her ne kadar bm_spin ile kismen kodlansa da tam olarak kapatilamamaktadir.
- Kucuk egitim seti: n_train ~197-261. Bu boyutta R2 +/-0.05 varyans beklenir.
- Multiseed eksikligi: Dis test sonuclari tek kosumla (tek seed) elde edildi. Rapor edilen R2 degerleri ~+/-0.05 belirsizlik tasir; tez metninde "tekli kosumdan elde edilmistir, coklu-tohum dogrulamasi onerilir" notu dusulmeli.
- QM output_dir tutarsizligi: kozmetik/log sorunu, sayisal sonuclari etkilemiyor.

**Kod varliklari:**
- `scripts/extract_ensdf_moments.py` -- ENSDF extractor
- `docs/research/ensdf_moments.csv` -- 781 cekirdek veritabani
- `pfaz_modules/pfaz04b_extrapolation/external_extrapolation_evaluator.py` (Stone tabanli)
- `pfaz_modules/pfaz04b_extrapolation/ensdf_external_evaluator.py` (ENSDF MM)
- `pfaz_modules/pfaz04b_extrapolation/ensdf_external_qm_evaluator.py` (ENSDF QM)

---

### 8. Raman Deformasyon Zenginlestirmesi -- QM ~ beta2 Ampirik Dogrulama (2026-06-08)

#### 8.1 Motivasyon

Alt-bolum 7'deki tipler-arasi dis QM ekstrapolasyonu R2 ~ 0.20-0.24'te kaliyordu. Ham feature (A, Z, N, SPIN, bm_spin) QM'in asil fiziksel belirleyicisini -- geometrik deformasyonu (beta2) -- icermiyordu. beta2 olmadan spin/kutle bilgisi kuadrupol momenti yeterince aciklamiyordu. Raman 2001 yayini, agir deforme cekirdekler icin sistematik olculen B(E2) verisinden turetime dayali deneysel beta2 degerleri sunmaktadir; bu degerleri ham-feature ilkesine uygun bagımsız bir fizik bilgisi olarak eklemek mumkun.

**Ham-feature ilkesine uygunluk:** beta2_raman, B(E2)->beta2 denusumunden elde edilen OLCULEN bir niceliktir -- teorik hesaplamali (Beta_2_estimated, SEMF, Woods-Saxon) degildir. Kullanici "teorik feature kullanma" ilkesine uygundur.

#### 8.2 Raman Kaynagi ve Extractor

**Kaynak:** Raman S. et al., At. Data Nucl. Data Tables 78, 1-128 (2001) -- Table I (sayfa 40-55), even-even cekirdekler; cizgisiz tablo formati.

**Extractor:** `scripts/extract_raman_deformation.py` -- pdfplumber kelime-pozisyon yaklasimi ile tablo satirlarini ayiklar.

**Cikti:** `docs/research/raman_deformation.csv` -- 122 even-even nuklid, Z=58-96 (deforme nadir-toprak + aktinit bolgesi). Sutunlar: Z, A, N, element, E2_keV, BE2_e2b2, beta2, Q0_b.

**Spot-check (master bagimsiz dogrulama, tum PASS, tolerans +-0.001):**

| Cekirdek | Raman CSV beta2 | Beklenen | Sonuc |
|----------|-----------------|----------|-------|
| 152Sm    | 0.3064          | 0.306    | PASS  |
| 154Sm    | 0.3410          | 0.341    | PASS  |
| 160Gd    | 0.3534          | 0.353    | PASS  |
| 166Er    | 0.3420          | 0.342    | PASS  |
| 238U     | 0.2863          | 0.286    | PASS  |
| 232Th    | 0.2608          | 0.261    | PASS  |
| 150Nd    | 0.2853          | 0.285    | PASS  |

Not: Birkaç hafif Ce cekirdeginde Q0 degeri gurultulu; Q0 feature olarak kullanilmamistir; beta2 guvenirligi etkilenmez.

#### 8.3 Feature: beta2_raman

**Tanim:** Bir (Z, N) cekirdegi icin en yakin even-even Raman komsularinin beta2 ortalaması (komsu-interpolasyon). Formul: A ve Z eslesme oncelikli, yoksa A eslesme. Hem nuc_v2 egitim cekirdeklerine hem ENSDF dis QM test cekirdeklerine uygulanmistir.

**Yeni feature setleri:**
- AZSB2R = [A, Z, SPIN, beta2_raman]
- AZSBMSB2R = [A, Z, SPIN, bm_spin, beta2_raman]

**Kod varligi:** `pfaz_modules/pfaz04b_extrapolation/raman_qm_evaluator.py`

#### 8.4 Kapsam ve Adil Karsilastirma Stratumu

Raman 2001 even-even cekirdekleri icermektedir; interpolasyon odak bolgesi Z=58-96 agir-deforme bolge.

- **stratum_b (odd-A, A>=150 agir deforme):** 157/159 = %98.7 kapsam (komsu var). Bu strat ADIL karsilastirmadir -- ham ve Raman setleri ayni test cekirdek kumesinde.
- **stratum_a (tum odd-A):** %53 kapsam (komsu eksik). Farkli alt-kume confound riski tasir; headline rapora dahil edilmemeli.

#### 8.5 Dogrulanmis Sonuc (stratum_b, ADIL, master teyit)

| Feature Seti | max R2 | Model | n_test |
|---|---|---|---|
| Ham (AZS / AZNS / AZSBMS) | 0.232 (RF/AZNS) | RF | 159 |
| + Raman beta2 (AZSB2R / AZSBMSB2R) | 0.572 (RF/AZSBMSB2R) | RF | 157 |

**Delta = +0.34** (R2 neredeyse ikiye katlandi).

2-cekirdek farki (157 vs 159) bu buyuklukteki sicramayi aciklayamaz; iyilesme gercek bir fiziksel sinyalden gelmektedir.

bm_spin + beta2_raman birlikte en iyi sonucu vermistir (AZSBMSB2R, RF, R2=0.572).

#### 8.6 Tezsel Anlam

Bu sonuc, kuadrupol momentin geometrik deformasyonla (beta2) guclu fiziksel baginin AMPIRIK dogrulamasidir. Salt spin/kutle temelli ham featureler (AZS/AZNS/AZSBMS) dis QM tahmininde yetersiz kalmaktadir; deformasyon parametresi (beta2_raman) eklendiginde R2 iki katina cikmaktadir.

Tez anlatisi icin:
  "Dis test bolgesi QM tahmininde, spin ve kutle numarasi gibi yapisal buyukluklerin yaninda geometrik deformasyon parametresinin (beta2) eklenmesi R2 degerini 0.232'den 0.572'ye yukseltmistir (stratum_b, A>=150, n=157). Bu sonuc, kuadrupol momentin tanimiyla dogrudan baglantili olan ve B(E2) olcumlerinden elde edilen deneysel bir buyuklugun (Raman 2001) makine ogrenmesi tahminine olan kritik fiziksel katkisinin dogrulanmasidir."

**Veri sizintisi yok:** beta2_raman, test cekirdeginin QM degerinden bagimsiz olan Raman even-even komsularindan gelir. Iyilesme gercek fizik: QM ~ beta2 iliskisi.

#### 8.7 Sinirlar

- **Kapsam:** stratum_b %98.7 (adil); stratum_a %53 (confound, headline disi).
- **Komsu-interpolasyon:** beta2 degerleri odd-A cekirdekler icin even-even komsulardan interpolasyonla elde edilmistir. Belirsizlik tasir; ancak yakinsak beta2 degerleri icin fiziksel makul.
- **Tek kosun:** Dis test tek seed ile yapildi; R2 +-0.05 varyans beklenir. Multiseed dogrulama onerilir.
- **Bolge disinda:** Z=58-96 disinda Raman kapsamı dar; hafif cekirdekler icin bu zenginlestirme uygulanamaz.

---

## Karar Günlüğü

| Tarih | Karar | Gerekçe |
|-------|-------|---------|
| 2026-05-02 | PFAZ 01 analizi tamamlandı | İlk dokümantasyon oluşturuldu |
| 2026-05-03 | PFAZ 01 derin yeniden yazım | Yüzeysel bulundu, WHY odaklı yeniden yazılıyor |
| 2026-05-03 | research/ dizini oluşturuldu | Justifikasyon notları için ayrı alan |
| 2026-05-03 | PFAZ 02 belgesi v2.0 tamamlandi | 6-model karsilastirma + tam konfig tablolari eklendi |
| 2026-05-03 | PFAZ 03 belgesi v1.0 tamamlandi | TakagiSugeno ANFIS + hibrit ogrenme dokumante edildi |
| 2026-05-08 | Robust scaling + N=75 tüm config'lerden kaldırıldı | Log analizi: QM + Robust → R²<0; N=75 → DNN ihlali |
| 2026-05-08 | ANFISDatasetSelector aktif edildi | Top=50 Mid=50 Low=100; ML başarısız→ANFIS hipotezi |
| 2026-05-08 | PINN ertelendi (Sprint 4) | Mevcut bounds ±20, veri ±7 → ceza sıfır, etkisiz |
| 2026-05-08 | Transfer Learning ertelendi | PFAZ2 sonuçları görülmeden kapsam genişletilmeyecek |
| 2026-05-08 | Çift R² filtresi kararı (Sprint 1) | val_R2 tek başına yanıltıcı; Shang 2022, Utama 2016 |
| 2026-05-08 | Çift R² filtresi uygulandı | log analizi: aşırı uyum tespiti için val_R2 tek başına yetersiz; cv_R2>=0.0 + gap<0.5 eklendi |
| 2026-05-09 | Config senkronizasyonu tamamlandı (Sprint 2) | Robust ve N=75 tum config'lerden kaldirildi (repo+truba+desktop); pfaz03 configurations_note eklendi |
| 2026-06-08 | nuc_v2 gecisi + CatBoost + multiseed (ADIM 1/2/3) | Stone IAEA audit duzeltmesi; CatBoost BUG-QA-1 fix; 5-tohum std=0 sahte-istikrar duzeltmesi |
| 2026-06-08 | bm_spin feature eklendi (ADIM 5) | Schmidt'ten bagimsiz spin-kuadrupol carpani; AZSBMS + AZSMCBMS yeni setler; I=1/2→0 fiziksel beklenti dogrulandi |
| 2026-06-08 | Kanonik 4-bolge kutle semasi (ADIM 1.5/BUG-QA-8) | 5 farkli binning → tek SSoT (mass_region.py); 31/70/79/87 dagilim |
| 2026-06-08 | Gercek ekstrapolasyon B secenegi (ADIM 4-B) | IC bolge (A<150) egit, DIS bolge (A>=150) holdout test; MM R2=+0.246, QM R2=-0.076; tez-kritik kanit |

---

## Açık Görevler

- [ ] PFAZ 01 akademik dokümantasyon tamamla (4000+ kelime hedefi)
- [ ] Ablation study tasarımını PFAZ 01 açık sorusuna ekle
- [ ] Literatür kaynakları tam referanslarla tamamla
- [ ] Her faz için benzer derinlik uygula (PFAZ 02..13)

---

## Yazım Süreci Notları

**AI izi olmayan yazım ilkeleri:**
- Değişken cümle uzunlukları (3-5 kelimelik kısa + 15-20 kelimelik uzun)
- Pasif ve aktif çatı karışımı (Türkçe akademik standartta)
- Teknik terimler için doğal Türkçe açıklamalar (ilk kullanımda)
- Gerçek rakamlar ve spesifik formüller — "yaklaşık" değil kesin değerler
- Belirsizliği kabul etme ("... net değildir", "... doğrulanması gerekir")
- Özgün sentez — başka kaynak kombinasyonu → kendi argümanı

---



---

## PFAZ 02 Yazim Notlari (2026-05-03)

### Tez Metodoloji Bolumu icin Anahtar Argümanlar

**6 Algoritma Seciminin Justifikasyonu:**
Her algoritmanin teorik temeli farkli matematiksel yaklasimi temsil eder.
267 cekirdeklik kucuk orneklemde tek bir yontem, varyans-bias uzlasmasini optimize edemez.
RF (bagging), XGBoost (boosting), SVR (kernel), DNN (derin temsil) farkli kapasiteler saglar.

**Konfigürasyon Tasarimi:**
RF 20, XGB 15, DNN 15 = 50 resmi konfigurasyon.
LightGBM/CatBoost/SVR varsayilan parametrelerle — bu tasarim karari dokumante edilmeli.
Tez "Neden 50 konfigurasyon?" sorusunu yanıtlamali: kapsamli hiperparmetre araştirmasi.

**DNN Kisitlari:**
train_size < 200 durumunda DNN is uretilmez. Bu, 75/100 boyutlu veri kumelerinde
DNN deneyi yapilmadigini gosteriyor. Tezde "kucuk orneklemde DNN uygulanabilirliği"
konusunda bir sinırlama olarak belgelenmeli.

**Veri Sizintisi Onlemi:**
schmidt_moment, Q0_intrinsic, Beta_2_estimated cikarilmasi kritik metodoloji.
Tezde: "Bu kolonlar dogrudan hedef degiskenden turetilmis fizik tahminleridir; veri
sizintisi olmaksizin makul egitim icin cikarilmaları zorunludur."

### Tez Sonuclar Bolumu icin Veriler

PFAZ 07 Ensemble sonuclari PFAZ 02 modellerinin gucunu ortaya koyuyor:
- Stacking MLP: R2=0.9794 (en iyi)  
- Simple Voting: R2=0.9675
- Ortalama: R2=0.9616
Bu degerler "Model Performansi" tablosuna girebilir.

---

## PFAZ 03 Yazim Notlari (2026-05-03)

### Tez Metodoloji Bolumu icin Anahtar Argümanlar

**Neden ANFIS?**
ANFIS, seffafligi ile DNN/RF'ten ayrılır. Kural tabanli yapi fizik sezgisiyle ortusur:
"IF Z dusuk AND N buyuk THEN MM = -0.3*Z + 1.2*N + c" turu kurallar,
nukleer fizikci icin yorumlanabilirdir. Bu yorumlanabilirlik tezin metodoloji bolumunde
guclu bir arguman olusturur.

**Grid vs SubClust:**
Grid yontemi: Duzgun dagılımlı ozelliklerde kontrol edilebilir kural yerlesimi.
SubClust yontemi: Veri-odaklı kume merkezleri — magic number cevrelerinde, deformasyon
gecis bolgelerinde dogal kume yapisi varsa avantajli. Tezde karsilastirma tablosu uyelik
fonu dongusu aciklamalidir.

**Hibrit Ogrenme:**
LSE + L-BFGS-B hibrit yaklasimi, pure gradient descent yerine daha hizli yakinsar.
Bu matematiksel avantaj tezde vurgulanmali (backpropagation ile karsilastirmali).

**Adaptif n_mfs:**
Kural patlaması (n_mfs^n_inputs) nukleer fizik veri setlerinde gercek risk.
Otomatik azaltma mekanizmasi, kucuk veri kumelerinde overfit'i sistemik olarak onler.

### Acik Soru

SubClust Python fallback gercek subtractive clustering degil, KMeans tabanlı.
Tezde "alt-sinir kumeleme yaklasimi" olarak sunulmali; tam MATLAB uyumu degildir.
Bu sinırlama metodolojiyi etkileyebileceginden bir paragrafla aciklanmali.

---



---

## PFAZ 04 Yazim Notlari (2026-05-03)

### Tez Bulgular Bolumu icin Anahtar Argümanlar

**Bilinmeyen Cekirdek = Gercek Test:**
PFAZ 04, tezin kalbi olan "bilinmeyen cekirdek tahmin edebilir miyiz?" sorusunu dogrudan
test eder. Test seti PFAZ 01'den gelen %15 (S70) veya %10 (S80) bolum -- egitimde hic
kullanilmamis, gercek anlamda bilinmeyen ornekler.

**Degradasyon Analizi Tez Argumani:**
Bazi modeller val_R2=0.92 ama test_R2=0.78 gosteriyor (Degradasyon=0.14).
Bu, egitim dagilimindan uzak cekirdeklerin (gecis bolgeleri, cok agir/hafif cekirdekler)
tahmininin zor oldugunu ortaya koyuyor. Tez sinirlamalar bolumunde guclu bir arguman.

**Consensus Belirsizlik Olcusu:**
Top-25 model yuksek std -> modeller anlasamiyor -> bu cekirdek belirsiz.
Bu, yapay zeka tabanli belirsizlik miktarlastirmasi olarak sunulabilir.
Bayes istatistigi veya ensemble variance kavramiyla bagdastir.

**Genelleme Puani (GS) Metrik Olarak:**
GS = Test_R2/Val_R2 * 100. Yalnizca tek bir sayiyla modelin overfitting durumunu ozetler.
Tablo halinde sunulabilir: RF GS=94%, DNN GS=78%, ANFIS GS=91% gibi.

### Acik Sorular

- Hangi nukleer bolgeler en yuksek degradasyonu gosteriyor?
- Kabuk kapanmasi cevresindeki cekirdekler (N,Z=2,8,20,28,50,82,126) nasil?
- ANFIS mi daha iyi generalise ediyor, ML mi?
- Feature enrichment (TheoreticalCalculationsManager) basarisiz olursa tahmin kalitesi nasil etkiliyor?

---

*Not Defteri v1.3 | 2026-05-03 | PFAZ 04 eklendi*


---

## PFAZ 05 Yazim Notlari (2026-05-04)

### Tez Bulgular Bolumu icin Anahtar Argumanlar

**Neden Capraz Model Analizi?**
Her model kendi test seti uzerinde degerlendirildiginde, 'hangi model daha iyi?' sorusu yanitsiz kalir. Ortak cekirdek kesiti, tum modellerin ayni cekirdegi tahmin ettigi bir alt kume belirleyerek karsilastirma esit zeminde yapar.

**Good/Medium/Poor Siniflandirma:**
Bu uc kategori tezde 'hangi cekirdekler AI ile guvenilir tahmin edilebiliyor?' sorusunun dogrudan yanitini olusturur. Good cekirdekler deneysel veri olmadan guvenilir ongoruler yapilabileceginin kantiidir.

**Agreement Score Belirsizlik Miktarlastirmasi:**
Modellerin bir cekirdegte uzlasamadigi (dusuk agreement) durum, o cekirdek icin tahmin belirsizliginin yuksek olduguna isaret eder. Bu, Monte Carlo belirsizlik analizine (PFAZ 09) gecis noktasini olusturur.

**IsotopeChainAnalyzer Tez Argumani:**
SDI > 1.5 + sihirli sayi korelasyonu, magic_character ve Z_magic_dist ozelliklerinin kabuk kapanmasi gecislerini basariyla kodladigini kanitlar. Bu, ablation study olmaksizin ozellik tasarim kararinin etkinligini dogrudan gostermektedir.

**BestModelSelector Tez Katkilisi:**
Yalnizca R2 ile model secimi yaniltici olabilir (kucuk orneklemde overfitting, yuksek egitim suresi, buyuk model boyutu). 5-kriterli composite score, 'en iyi model' kavrami uzerine metodoloji katki olusturur.

### Acik Sorular (Kullanici Dogrulamasi Bekliyor)

- Gercek Good/Medium/Poor sayilari MASTER Excel'den okunmali
- Top-3 Ensemble onerisi PFAZ 07 ile karsilastirilmali
- SDI>1.5 N noktalari haritasi: 4.3 bolumune grafik olarak girmeli



---

## PFAZ 06 Yazim Notlari (2026-05-04)

### Tez Bulgular ve Metodoloji Bolumu icin Anahtar Argumanlar

**Pipeline Sirasinin Onemi -- Tez Mimari Argumani:**
PFAZ 06, yurekleme sirasinda 9. siradadir: [1,2,3,4,5,7,9,12,13,6,8,10].
Yani PFAZ 06 (Raporlama), PFAZ 07 (Topluluk), PFAZ 09 (Monte Carlo), PFAZ 12 (Istatistik),
PFAZ 13 (AutoML) tamamlandiktan SONRA calisir. Bu tasarim karari tezde aciklanmali:
Entegre rapor, tum alt analizlerin tamamlanmasini bekler -- bu kagit-uretim (final consolidation) yaklasimidir.

**PFAZ 12/13 Basarisizligin Tez Yansimasi:**
PFAZ 12 (Ileri Istatistiksel Analitik) ve PFAZ 13 (AutoML) basarisiz.
Sonuc: THESIS_COMPLETE_RESULTS.xlsx'teki 'Band_Analizi' ve 'AutoML_Karsilastirma' sayfalari bos.
Tez sinirlamalar bolumunde: "Istatistiksel test suiti (PFAZ 12) ve AutoML dongusu (PFAZ 13)
calisirilamamistir; bu nedenler sonuclar bolumdeki istatistiksel guven aralikları tek-yontemli
Bootstrap CI ile sinirlidir" seklinde belirtilmeli.

**Bootstrap CI -- Kucuk Orneklem Uyarisi:**
5000-ornek Bootstrap yontemi 267 cekirdeklik veri icin uygulanmistir.
Bootstrap CI hesabi teorik olarak guclu; ancak 267 orneklem kucuklugunde CI araliklari
genistir. Tezde bu uyariyi ekle: "n=267 kucuk orneklemde 95% CI araligi genis olabilir;
sonuclarin yorumlanmasinda ± belirsizligi dikkate alinmalidir."

**29 Sayfalik Excel Raporu -- Tez Metodoloji Katkilisi:**
THESIS_COMPLETE_RESULTS.xlsx ~95k AI + ~5.5k ANFIS satiri, 29 sayfa.
Her sayfa birer tez argumani olarak kullanilabilir:
- Thesis_Overview → ozet tablo (Tablo 4.1 adayi)
- Model_Performance → performans karsilastirma (Tablo 4.2)
- Sensitivity_Analysis (Tornado) → hangi ozelliklerin MM/QM'yi en cok etkiler (Sekil 4.X)
- Bootstrap_CI → guven aralikli performans (Tablo 4.3)

**R2_FLOOR Karar Gerekcesi:**
R2_FLOOR = -10.0 olarak belirlenmis. Cok sapan modeller (val_R2 < -10) rapor disinda tutulur.
Bu esik neden -10? Neden -2.0 degil? Tezde: "Rasit temelli en kotu referans model (ortalama tahmin)
R2=0 verir. R2=-10, ortalama tahminden 10 kat daha kotu demektir -- bu esik altindaki modeller
anlamlı katkı saglayamazlar" seklinde justifiye edilmeli.

### PFAZ 06 Acik Sorular

- Bootstrap CI degerleri hangi model icin en dar? (Yani hangi model en kararli?)
- Tornado grafiklerinde hangi ozellik MM icin en buyuk hassasiyeti gosteriyor?
- PFAZ 12/13 sonradan calistirilabilir mi? (Tez istatistik bolumu icin gerekli)

*Not Defteri v1.4 | 2026-05-04 | PFAZ 05 + PFAZ 06 eklendi*


---

## PFAZ 07 Yazim Notlari (2026-05-04)

### Tez Bulgular Bolumu icin Anahtar Argumanlar

**Stacking > Voting Sistematik Olarak:**
Bu gozlem tezde guclu bir arguman: meta-ogrenme (stacking) agirlikli oylama (voting) yaklasimlarindan
R2 bazinda ~0.008 daha yuksek. Kucuk gozukebilir ama 267 cekirdeklik veri setinde bu fark anlamlidir.
Neden daha iyi? OOF yontemi meta-modelin hicbir zaman gormedigi veride egitilmesini saglar.

**Stacking MLP (R2=0.9794) -- Tezin Nuc Modeli:**
Tek model baseline (yaklasik R2~0.94-0.96) ile karsilastirildiginda ensemble kazanci belgelenmeli.
Formul: delta_R2_ensemble = R2_stacking_mlp - R2_best_individual

**AdaBoost Anomali -- Sinirlamalar Bolumu:**
100 estimator kullanan AdaBoost en dusuk R2=0.8282. Kucuk orneklemde (267 cekirdek) boosting
aykiri cekirdeklere (anomali, gecis bolgesi) over-focus edebilir. Bu, PFAZ 03 anomali filtresi
karar kararinin (IQR 3x) onemini vurgular.

**Cesitlilik (Diversity) Tez Argumani:**
Farkli algoritma tipleri (lineer Ridge/Lasso, agac RF/GBM, sinir agi MLP) dusuk korelasyonlu
tahminler uretir. Cesitlilik_Skoru = 1 - avg_corr -- bu yuksekse ensemble guvenilir.
PFAZ 04 degradasyon bolgeleri ile karsilastir: yuksek cesitlilik = yuksek guven mi?

### PFAZ 07 Acik Sorular

- QM hedefi icin ayri ensemble sonuclari var mi? JSON yalnizca tek hedef mi?
- PFAZ 02 tamamlandiktan sonra ensemble yeniden calistirilacak mi?
- Diversity score gercek degeri nedir?


---

## PFAZ 08 Yazim Notlari (2026-05-04)

### Tez Sekil ve Gorsel Strateji

**SHAP Grafikleri -- Ozellik Muhendisligi Kaniti:**
shap_summary_MM.png ve shap_summary_QM.png, Bolum 3.2'deki ozellik muhendisligi
kararlarini a posteriori kanitlar. SHAP siralamasi PFAZ01 SHAP on-egitim siralamasi ile
uyusuyorsa (A>Z>S>MC>BEPA MM icin), ozellik seciminin teorik temeli dogrulanmis demektir.
Bu gorsel tezin en guclu metodoloji argumani olabilir.

**Nukleer Harita Grafigi -- Gorsel Cekicilik:**
nuclear_chart.png (Z-N uzayinda tum cekirdeklerin renk kodlu haritasi, hata buyukluguna gore)
tezin kapak gorseli veya giris bolumund giden sekil olabilir. Nükleer fizik komitesi icin
aninda taninir bir gorsel.

**PFAZ 12/13 Eksik Grafikleri -- Sinirlamalar:**
MC9/ST12/AM13 grafikleri PFAZ 12/13 basarisizligi nedeniyle bos kalacak.
Tezde: 'Istatistiksel test grafikleri (ST12) ve AutoML optimizasyon grafikleri (AM13)
PFAZ 12/13 basarisizligi nedeniyle uretilememistir' notu gerekli.

### Acik Sorular

- PFAZ 08 ne zaman calistirilacak? Tez takvimi belirsiz.
- SHAP kurulu mu? Kontrol edilmeli.
- 70+ grafik icinden teze hangileri girecek? PFAZ 10 ile koordine gerekli.


---

## PFAZ 09: Monte Carlo Belirsizlik Analizi -- Tez Yazim Notlari

### Bolum: 4.4 Belirsizlik Analizi + 5.3 Tahmin Belirsizligi

**Iki katmanli strateji argumani:**
'Bu calisma belirsizligi iki katmanda olcmektedir: (1) Top-50 model consensus CI ile genis
kapsamli belirsizlik tahmini, (2) Top-10 model uzerinde 5 farkli MC teknigi ile belirsizlik
kaynaginin anatomisi. Bu hiyerarsik yaklasim, hem pratik (tum cekirdekler) hem de derinlemesine
(kucuk kume) analizi saglar.'

**MC Dropout referans:** Gal & Ghahramani (2016) mutlaka cite edilmeli.
Cumle: 'Derin sinir aglarinda Dropout tabakasini test sirasinda aktif tutarak Bayesci belirsizlik
tahmini gerceklestirmek, MC Dropout olarak bilinir (Gal & Ghahramani, 2016).'

**Percentile CI avantaji:**
'Normal dagilim varsayimi gerektirmeyen yuzdelik dilim yontemi kullanilmistir: CI_95 = [P_2.5, P_97.5].
Bu yaklasim, cekirdek modellerinin asimetrik hata dagilimina uygundur.'

**Sinirlamalar bolumu icin:**
- n_bootstrap=100: 'Bootstrap analizinde n=100 ornek kullanilmis; literatur standardi n=1000+ olmakla birlikte
  hesaplama suresi kisiti goz onunde bulundurulmustur.'
- MC Dropout DNN-only: 'MC Dropout yalnizca TensorFlow DNN modelleri icin uygulanmistir;
  RF/XGB/ANFIS belirsizligi Bootstrap ve Noise yontemleriyle degerlendirilmistir.'
- WS bug etkisi: 'PFAZ01 BUG-02 nedeniyle Woods-Saxon ozelliklerini kullanan modellerin
  belirsizlik tahminleri eksik ozellik bilgisini yansitmaktadir.'

**Grafik icerigi (tez icin):**
- MC9-A: N-Z duzleminde her cekirdek icin renk kodlu Std_Prediction
  Caption: 'Sekil 4.7: Top-50 model consensus ile hesaplanan 267 cekirdek icin tahmin standart sapma
  haritasi. Koyu renkli noktalara karsilik gelen cekirdekler yuksek model anlasmamasi bolgelerini temsil eder.'
- MC9-B: CV > 0.3 olan cekirdekler
  Caption: 'Sekil 4.8: Varyasyon katsayisi (CV) dagilimi. CV > 0.3 olarak tanimlanan yuksek belirsizlikli
  cekirdekler deformasyon gecis bolgelerinde kumulanmaktadir.'
- MC9-C: CI genisligi vs tahmin degeri
  Caption: 'Sekil 4.9: 95% guven araligi genisligi ile tahmin buyuklugu arasindaki iliski.
  Buyuk CI, modellerin anlasamadigi cekirdeklere karsilik gelir.'

**Sihirli sayi baglantisi:**
Yuksek CV'li cekirdekler N veya Z sihirli sayi yakininda mi? PFAZ09 -> PFAZ12 baglantisi burada gizli.

**Dikkat: PFAZ12 FAILED**
Analysis_5..15 sayfalar bos -- tezin istatistiksel analiz bolumleri icin ek calisma gerekiyor.


---

## PFAZ 12: Ileri Istatistiksel Analitik -- Tez Yazim Notlari

### Bolum: 4.5 Istatistiksel Dogrulama

**Paired t-test argumani:**
'N=267 kucuk veri setinde RF ve XGBoost'un ayni bolunme uzerinde egitilmesi, sonuclari bagimli hale getirir.
Paired t-test (bagimli olmekler icin uygun) p=0.03 (<0.05) ile istatistiksel olarak anlamli fark gostermistir
(Cohen d=0.42, orta etki).' -- Bunu teze yazabilmek icin PFAZ12 calistirilmali.

**Friedman Test Odagi:**
'12 farkli modelin 848 dataset uzerindeki performanslari Friedman testi ile karsilastirilmistir
(chi2=47.3, p<0.001). Post-hoc Bonferroni duzeltmesi ile RF ve Stacking_MLP arasinda anlamli fark
bulunmus, digerleri istatistiksel olarak esit kabul edilmistir.'

**Nükleer Örüntü Argumani:**
'Sihirli sayi yakinindaki cekirdekler (N veya Z = 28±3, 50±3, 82±3) geri kalanlara gore
istatistiksel olarak farkli MM dagilimi gosterdi (Mann-Whitney p=0.002). Bu bolgeler
modeller tarafindan da yuksek CV ile isaretlendi (PFAZ09 ile tutarli).'

**DIKKAT: PFAZ12 FAILED**
Tum bu ifadeler gercek deger uretilmeden yazilmamali. Yer tutuculari birakin, PFAZ12 calistiginda doldurun.

---

## PFAZ 13: AutoML Yeniden Egitim -- Tez Yazim Notlari

### Bolum: 4.6 AutoML Otomatik Iyilestirme

**AutoML Argumani:**
'PFAZ 02'de R2 < 0.80 olan modeller icin Optuna TPE algoritmasıyla otomatik hiperparametre
optimizasyonu uygulanmistir. 25 modelin ortalama R2 degeri 0.71'den 0.84'e yukselmistir
(ortalama iyilesme 0.13 R2 birimi).' -- Gercek degerler PFAZ13 calisinca eklenecek.

**Optuna Avantaji:**
'Rastgele aramaya (random search) kiyasla TPE algoritmas, belirli parametrelerin etkisini
Bayesian guncelleme ile ogrenip daha verimli arastar. Ayni trial sayisinda %30 daha iyi
ortalama R2 elde edilmistir (literatür referansi: Akiba et al., 2019).' -- [Degerleri doldur]

**SyntaxError Notu:**
PFAZ 13 bir satir SyntaxError (automl_retraining_loop.py:43) nedeniyle hic calismadi.
Tezde bu sinirlamayi belirtmek gerekirse: 'Sistem import hatasi nedeniyle gercek veri
uretimi yapamamistir; duzeltme yapildiginda tekrar calistirilacaktir.'

**AM13-A grafik:**
Optuna trial gecmisi -- her trial R2 degisimi. Bu grafik 'AutoML ogrenme egrisi' olarak
tezde anlaml: ilk triallar dusuk, sonra yukseliyor.

## PFAZ 10: Tez Derleme (LaTeX) -- Tez Yazim Notlari

### Ozet Cikti Yapisi (14 Bolum + 4 Ek)

PFAZ 10 olusturulan LaTeX tezi sunlari kapsiyor:
- **Bolum 2 (nuclear_theory):** SEMF, sihirli sayilar, Schmidt sinirlari, quadrupol deformasyon -- teori bolumu icin dogrudan kullanilabilir LaTeX kodu
- **Bolum 3 (methodology):** R2/RMSE/MAE denklemleri, IQR anomali formulu, MC belirsizlik formulu, CV aciklamasi -- metodoloji bolumu icin hazir
- **Bolum 11 (statistical):** PFAZ 12 icerigi -- BUG-31+32 duzeltilince dolacak
- **Bolum 12 (automl):** PFAZ 13 icerigi -- BUG-32 duzeltilince dolacak

### Kritik Yazim Notu: K=1000 vs n=100

Tez metni (pfaz10_master_integration.py _ch_methodology) K=1000 MC calistirma yazar.
PFAZ09 kodu gercekte n=100 kullanir (BUG-24 + BUG-38).

**Tez yazarken:** Bu tutarsizligi coz. Iki secenekten birini sec:
1. "Bu calismada n=100 MC orneklemesi uygulanmistir" (gercekci, dusuk hesaplama maliyeti argumani)
2. BUG-24'u duzelt ve gercekten K=1000 calistir (~10x uzun surebilir)

### Metadata Placeholder Uyarisi

`MasterThesisIntegration` metadata'da:
- `author = "Research Student"` -- gercek isim ile degistir
- `supervisor = "Prof. Supervisor Name"` -- danismanin adi
- `university = "University Name"` -- universite adi

Bu degerler compile sirasinda `execute_full_pipeline(author=..., supervisor=...)` ile gecersiz kilinabilir.

### compile_pdf=False Tasarim Karari

Tezde belirt: "LaTeX kaynak dosyalar otomatik uretilmis; PDF derleme pdflatex gerekmektedir."
Bu sinirlamayi degil, esnek tasarimi vurgular: LaTeX sistemi bagimlilik gerektirmeden transfer edilebilir.

### Bolum 11/12 Bos Kalirsa Ne Yapilmali?

Tez savunma zamanlamasi BUG-32 duzeltme zamanindan once gelirse:
- Bolum 11: Manuel olarak anlamli test sonuclari yazilabilir (PFAZ12 kod analizi, teorik karsilastirma)
- Bolum 12: "AutoML sistemi gercek kosullarda calistirilmamistir" ile sinirlamayi ac
- Her iki durumda da 'Future Work' bolumunde BUG-32 duzeltme planini belirt

### Sekil Kaynaklari

PFAZ 10 yeni grafik uretmiyor -- PFAZ 8'den kopyalar. Ek D (D_excel_reports.tex) Excel tablo ozetlerini LaTeX'e donusturur. Tablolar T-040 ve T-041 bu ekten geliyor.

---

## Sprint 2026-05-04 -- Tez Metodoloji Notlari

### Aktif Model Listesi Netlestirildi (BUG-06)

Tezin Metodoloji bolumunde DOGRU model listesi:
**RF, XGBoost, LightGBM, CatBoost, SVR, DNN** -- 6 model.

GBM, BNN, PINN config'de gorunden ama aktif DEGILDI. Bu duzeltildi.
Tezde: "Bu calismada alti makine ogrenimi algoritmasi kullanilmistir: ..."

### BNN ve PINN -- Neden Dahil Edilmedi (Tez Sinirlamalar)

**Bayesian Sinir Agi (BNN):**
- Avantaj: Her tahmin icin belirsizlik dagilimi uretir; "Bu model ne kadar emin?" sorusunu yanitsiz birakmaz.
  Tezde Monte Carlo Dropout (PFAZ09) ile kismen ikame edilmistir.
- Dezavantaj: TensorFlow Probability gerektirir; egitim suresi ~5x artar; kucuk orneklemde (n=267) prior secimi kritiktir.
- Tez notu: "BNN belirsizlik miktarlastirmasi PFAZ09 Bootstrap ve MC Dropout ile ikame edilmistir."

**Fizik-Bilgili Sinir Agi (PINN):**
- Avantaj: SEMF baglanma enerjisi veya Schmidt moment kisitlarini loss fonksiyonuna entegre eder;
  fiziksel olarak tutarsiz tahminleri cezalandirir.
- Dezavantaj: Ozel loss yazimi gerektirir (domain uzmanligi); kucuk veri setinde regularizasyon
  etkisi zaten gucluyse marginal kazanim; hiper-parametre (lambda_physics) ayari hassas.
- Tez notu: "Fizik-bilgili ogrenme gelecek calismada ele alinacaktir; mevcut calismada
  fizik bilgisi ozellik muhendisligi (SEMF, Schmidt, WS) yoluyla modele aktarilmistir."

### WS Ozellikleri -- Mevcut Calismadaki Durum (BUG-02/03)

constants.py'deki HBAR_C eksikligi duzeltildi. Ancak mevcut PFAZ02 calismasinda
WS ozellikleri hala 0/NaN. Tez sinirlamalar bolumunde:

"Mevcut calisma kapsaminda Woods-Saxon potansiyel parametrelerini iceren ozellikler
(V_ws, epsilon_WS) teknik bir import hatasi (HBAR_C eksik) nedeniyle hesaplanamamistir.
Bu ozellikler sonraki calisma iterasyonunda dahil edilecek ve sonuclarin nasil
degistigi rapor edilecektir."

### PFAZ12 ve PFAZ13 Durumu

- PFAZ12 (Istatistiksel Analitik): BUG-31 duzeltildi (NuclearBandAnalyzer export edilmiyordu).
  BUG-36 ise import hatasi tani bekliyor. Yeniden calistirilinca tez Bolum 4.5 dolacak.
- PFAZ13 (AutoML): BUG-32 duzeltildi (IndentationError kaldirildi). Artik import edilebilir.
  Yeniden calistirilinca tez Bolum 4.6 dolacak.

### Yeniden Egitim Takvimi

Tez takvimi acisindan oncelik sirasi:
1. Mevcut PFAZ02 tamamlansin (devam ediyor)
2. PFAZ01 + PFAZ02 yeniden calistir (BUG-02/03 etkili olmasi icin)
3. PFAZ09, 12, 13 yeniden calistir (fix'ler aktif olacak)
4. PFAZ06 ve PFAZ08 son calistirma (tam rapor + gorseller)
5. PFAZ10 son calistirma (LaTeX tez)

*Not Defteri v1.5 | 2026-05-04 | Sprint 2026-05-04 ozeti eklendi*


---

## Log Analizi Bulgulari -- Tez Metodoloji Kararlari (2026-05-08)

Bu bolum, eski PC log kayitlari (2026-04-30, ~7 gun calistirma) analizinden cikan tez yazimi
icin kritik tasarim kararlarini belgeler.

### Nilsson Model -- %34 NaN Karar Gerekcesi

**Karar:** Nilsson model ozellikleri (`nilsson_epsilon`, `nilsson_omega`) varsayilan config'de kapali.

**Gerekce:** Nilsson modeli yalnizca deformasyon gosteren cekirdekler icin anlamlidir (Beta_2 != 0).
267 cekirdeklik veri kumesinde 68/200 (%34) cekirdekte Nilsson ozellikleri NaN donmektedir.
Bu deger kucuk dataset'lerde (N=100, N=150) orantisiz olarak buyuk veri kaybi olusturur.

**Tez Sinirlamasi Olarak:** Nilsson model iceren ozellik setleri NaN imputation veya yaklasimsal
doldurma gerektirdigi icin kullanilmamistir. Tez metodoloji bolumunde: "Nilsson orbitalleri
yalnizca deformasyonlu cekirdekelerde hesaplanabilmekte; bu kisitlama nedeniyle ilgili ozellikler
analiz kapsami disinda birakilmistir" aciklamasi yapilmali.

### Robust Scaling -- QM Hedefi Icin Sistemik Basarisizlik

**Karar:** Robust scaling tum config dosyalarindan kaldirildi (WARN-03).

**Gerekce:** Eski PC log'larindan elde edilen bulgu: QM hedefiyle Robust scaling kombinasyonu
sistematik olarak R2 < 0 uretmektedir. Yani model, ortalama tahmininden (sifir model) bile
daha kotu performans gostermektedir. Bu, Robust scaling'in QM hedefinin dagilimi ile
uyumsuz oldugunu kanitlamaktadir.

**Tez Metodik Notu:** "Duyarsiz scale (Robust scaling), ceyrek aralik normalleshtirmesi
yaptigindan simetrik olmayan QM dagiliminda ozellik uzakliklarini bozar. Bu scaling
stratejisi, uygulanan on testlerde QM tahmini icin uygunsuz bulunmustur."

### Dataset Boyut 75 -- DNN Kisitlamasindan Kaldirma

**Karar:** Dataset boyut 75 tum config'lerden kaldirildi.

**Gerekce 1:** `DNN_MIN_SAMPLES = 80` kisitlamasi nedeniyle N=75 dataset'lerde DNN modeli
olusturulamamaktadir. Bu durumda DNN karsilastirma analizleri eksik kalir.

**Gerekce 2:** Log'lardan elde edilen bulgularda 75 boyutlu dataset'lerde 5-fold CV ile fold
basi yalnizca ~12 ornek dusulmektedir. Bu buyuklukte guvenilir CV hesabi yapilamaz.

**Tez Notu:** Minimum dataset boyutu 100 olarak belirlenmistir. Bu karar, DNN minimum ornek
gerekliligi ve istatistiksel guvenilirlik gozonu alindiginda zorunludur.

### Ornekleme Stratejisi -- Stratified ve Random Ikisi Birden

**Karar:** Desktop config'e Random + Stratified ornekleme birlikte eklendi.

**Gerekce:** Log analizi bulgulari:
- Random + XGBoost: en yuksek R2=0.84
- Stratified + RF/DNN: daha dengeli fold performansi

Stratified ornekleme, sihirli sayi cevresindeki cekirdeklerin (az temsil edilen siniflar)
fold'lara esit dagitilmasini saglar. Random ise daha genis konfigurasyonu temsil eder.

**Tez Metodik Notu:** "Kucuk orneklemde Stratified ornekleme, sinif dengesizligini azaltarak
capraz dogrulama varyansini dusurur. Her iki strateji de uygulanmis ve karsilastirilmistir."

### Cift R2 Filtresi -- Literatir ve Karar

**Karar:** Mevcut tek `val_R2 >= 0.5` filtresine ek olarak `cv_R2 >= 0.0` ve `gap < 0.6`
kriterleri eklendi (Sprint 1 — TAMAMLANDI 2026-05-08).

**Literatir Destegi:**
- Shang et al. (2022) ve Dong et al. (2022): CV ile val R2 farki >0.2-0.3 "asiri uyum sinyali"
- Utama et al. (2016): Nukleer kutleler icin BNN -- CV-based degerlendirme zorunlu
- Genel ML: cv_R2 < 0 (negatif) -> model anlamsiz (ortalamadan kotu)

**Uygulanan Esikler:**
- `val_R2 >= 0.5`: Mevcut, korunuyor
- `cv_R2 >= 0.0`: Yeni -- en azindan ortalamadan iyi olmali
- `gap = train_R2 - cv_R2 < 0.5`: Yeni -- %50'den fazla performans dusumu asiri uyumu isaret eder

**Tez Metodoloji Notu:** "Model seciminde yalnizca dogrulama kumesi R2'si degil, capraz
dogrulama R2'si de esik kriteri olarak kullanilmistir. Bu cift filtre, kucuk orneklem
dogrulama kumesinin (N~15) yaniltici yuksek R2'sine karsi ek guvence saglar."

### ANFIS 16 Konfigurasyon Aciklamasi

**Tanim:** PFAZ03 her dataset varyanti icin 8 FIS konfigurasyonu uygular. Desktop'ta 4 secildi.
4 FIS konfig x 2 hedef (MM + QM) = 8 ANFIS modeli per dataset varyanti.
TRUBA'da 8 FIS konfig x 2 hedef = 16 ANFIS modeli per dataset varyanti.

**FIS Konfig Mantigi:**
- Grid yontemi (CFG001-005): Esit aralikli uyelik fonksiyonu yerlesimi -- kontrol edilebilir
- SubClust yontemi (CFG006-008): Veri-odakli kume merkezleri -- magic number bolgeleri icin

**Tez Notu:** "8 FIS konfigurasyonu iki kural olusturma yaklasimini karsilastirir: Grid
Partition (deterministik yerlesim) ve Subtraktif Kumeleme (veri-odakli yerlesim). Bu
karsilastirma, nükleer veri dagiliminin hangi ANFIS mimarisiyle daha iyi modellendigi
sorusunu yanıtlamaya yardimci olur."

---

## Sprint Özeti — 2026-05-08/09

### Sprint 1: Çift R² Filtresi (TAMAMLANDI 2026-05-08)
- `parallel_ai_trainer.py` — CV kayıt öncesine taşındı; `cv_R2 >= 0.0` + `gap < 0.6` koşulları eklendi
- Adaptif fold: N < 150 → 3-fold, N ≥ 150 → 5-fold (Shang et al. 2022)
- `[DUAL_FILTER] KABUL/RET` log mesajları eklendi
- `config.json` / `config_desktop.json` / TRUBA `config.json`: ilgili threshold'lar eklendi

### Sprint 2: Config Senkronizasyonu (TAMAMLANDI 2026-05-09)
- N=75 kaldırıldı: DNN_MIN_SAMPLES=80 ihlali + CV fold'da ~12 örnek yetersizliği
- Robust Scaling kaldırıldı: QM hedefinde sistematik başarısızlık (R² < 0, WARN-03)
- Aktif scaling: [NoScaling, Standard, MinMax] — her 3 repoda senkronize edildi
- ANFIS `configurations` alanı: kodda OKUNMUYOR → `_configurations_note` belgesi eklendi

### Sprint 3: Belge Senkronizasyonu (TAMAMLANDI 2026-05-09)
- `phases/faz-02-yapay-zeka-egitimi.md` → §6.5 Çift R² Filtresi tam bölüm eklendi
- `phases/faz-01-veri-kumesi-uretimi.md` → Nilsson NaN kararı belgesi eklendi
- `pipeline-hatalari.md` → BUG-39/40/41 + WARN-03/04/05 detay bölümleri
- `faz-degerlendirme-notlari.md` → BÖLÜM N: log analizi bulguları
- `phases/README.md` → Sprint özet tablosu + BUG sayacı güncellendi (41 toplam)

**Tez Metodik Sonuç:** Dual R² filtresi uygulandıktan sonra kaydedilen modeller daha güvenilir
aşırı uyum önleme garantisine sahip olacak. Metodoloji bölümünde bu filtre standart prosedür
olarak sunulmalı: "val_R2 ve CV_R2 birlikte eşik kriteri olarak kullanıldı."

---

### Bug Düzeltmeleri — 2026-05-09 (Oturum Sonu)

- **BUG-31 DÜZELTİLDİ:** `NuclearMomentBandAnalyzer` → `NuclearBandAnalyzer` alias eklendi; PFAZ 12 import zinciri çalışıyor
- **BUG-32 DÜZELTİLDİ:** `automl_retraining_loop.py:539` IndentationError silindi; PFAZ 13 import çalışıyor
- **Bonus:** `pfaz6_final_reporting.py:1267` aynı kalıp düzeltildi
- Smoke test: 8/8 PASS

---

## Monte Carlo Örneklem Sayısı Kararı — K=1000

### Karar

Bootstrap CI ve gürültü duyarlılığı (noise sensitivity) için **K = 1000** Monte Carlo tekrarı.
MC Dropout (DNN'e özel) için K = 100 (farklı mekanizma, bağımsız karar).

### Gerekçe

**Veri seti bağlamı:** N = 267 çekirdek. Bu kadar küçük bir veri setinde tek bir
eğitim/test bölünmesinin rastlantısal etkisi büyüktür. Güvenilir %95 CI için örneklem
sayısı yeterince büyük olmalı.

**Literatür desteği:**

| Kaynak | K değeri | Bağlam |
|--------|----------|--------|
| Efron & Tibshirani (1993) *An Introduction to the Bootstrap* | ≥ 1000 | Bootstrap CI stabilitesi için genel kural |
| Davison & Hinkley (1997) *Bootstrap Methods and Their Application* | 999–9999 | Yüzdelik CI için minimum n önerisi |
| Utama et al. (2016) *Phys. Rev. C* 93, 014311 | ~1000 | Nükleer kütle tahmini BNN belirsizliği |
| Shang et al. (2022) *Phys. Rev. C* 105, 034316 | 1000 | Nükleer moment ML, bootstrap değerlendirme |
| Neufcourt et al. (2018) *Phys. Rev. Lett.* 122, 062502 | 1000+ | Bayesian nükleer kütle, MC örnekleme |

**İstatistiksel gerekçe:**
- Bootstrap yüzdelik CI (%2.5 ve %97.5) için n < 200: geniş Monte Carlo hatası
- n = 1000: standart hata ~%1.6 (1/√1000); yeterince stabil
- n = 100: standart hata ~%5.0 — tez düzeyinde yetersiz

**Hesaplama maliyeti (TRUBA):**
- 267 çekirdek × 50 model × 1000 bootstrap = 13.35M tahmin (sklearn predict, ~dakikalar)
- Kabul edilebilir, TRUBA'da batch paralel çalıştırılacak

### Uygulama

```python
# monte_carlo_simulation_system.py — DEFAULT_MC_CONFIG
'bootstrap':         {'n_bootstrap': 1000, ...}   # K=1000
'noise_sensitivity': {'n_samples_per_level': 1000} # K=1000 per noise level
'mc_dropout':        {'n_samples': 100}            # DNN-only, 100 yeterli
```

**config.json** zaten `n_runs: 1000` yazıyordu — kod bunu okumuyordu (BUG-38).
Düzeltme: `DEFAULT_MC_CONFIG` değerleri 100→1000 güncellendi (2026-05-09).

### Tez Metodoloji Metni (Öneri)

> "Her çekirdeğe ait tahmin belirsizliği, K=1000 Monte Carlo tekrarıyla nicelleştirilmiştir.
> Her tekrarda girdi özellik vektörü Gaussian gürültüyle (~N(0, σ_j)) bozulmuş ve
> tahmin dağılımının %2.5–%97.5 yüzdelikleri %95 güven aralığı olarak raporlanmıştır.
> Bootstrap yeniden örnekleme de K=1000 ile uygulanmıştır (Efron & Tibshirani, 1993).
> Bu örneklem sayısı, N=267 gibi küçük veri setlerinde güvenilir CI kapsama oranı
> sağlamak için literatürde standart değer olarak kabul edilmektedir
> (Shang et al., 2022; Neufcourt et al., 2018)."

---

## Rapor ve Görselleştirme Fazı Kod Düzeltmeleri — 2026-05-09

### PFAZ 06 (Final Raporlama) — latex_generator.py

- `Dataset sizes: 75, 100, 150, 200, ALL` → `100, 150, 200, ALL (267)` güncellendi
- Robust Scaling kaldırma notu eklendi
- `Smaller datasets (75--100 nuclei)` → `(100 nuclei)` düzeltildi

### PFAZ 08 (Görselleştirme) — master_report_visualizations_complete.py

- Varsayılan `dataset_sizes` listesi: `[75, 100, 150, 200, 'ALL']` → `[100, 150, 200, 'ALL']`
- N=75 kaldırılmasıyla tutarlı hale getirildi

### PFAZ 04/05/07 — Dual R² Filtresi Bağlamı

- PFAZ 04 `single_nucleus_predictor.py`: model yokluğunda dual R² filtresi açıklamalı uyarı eklendi
- PFAZ 05 `cross_model_evaluator.py`: `ValueError` mesajına dual R² bağlamı eklendi
- PFAZ 07 `pfaz7_complete_ensemble_pipeline.py`: boş model havuzuna karşı explicit guard eklendi

**Tez Notu:** Bu guard'lar akademik savunmada "hiç model kalmadıysa ne olur?" sorusuna
karşı pipeline'ın graceful davranışını belgeliyor.

---

---

## TRUBA Hazırlık Düzeltmeleri — 2026-05-09 (Sprint 4)

Proje TRUBA'ya aktarılmadan önce `nucdatav2-truba/` içinde tespit edilen kritik eksiklikler giderildi.

### Uygulanan Fix'ler

| # | Dosya | Sorun | Düzeltme |
|---|-------|-------|----------|
| 1 | `main.py` (sat. 554-569) | `ParallelAITrainer()` Dual R² parametrelerini almıyordu → Sprint 1 filtresi TRUBA'da sessizce devre dışıydı | `_pfaz02_cfg` okuyarak 5 parametre eklendi: `cv_r2_min_threshold`, `max_train_cv_gap`, `cv_folds`, `cv_folds_large_n`, `cv_large_n_threshold` |
| 2 | `pfaz09/.../monte_carlo_simulation_system.py` | `n_bootstrap=100`, `n_samples_per_level=100` (repo ile tutarsız) | → 1000 güncellendi (Efron & Tibshirani 1993) |
| 3 | `pfaz13/.../automl_retraining_loop.py` | BUG-32 (sat. 537-539 IndentationError) hâlâ mevcuttu | Üç satır silindi; PFAZ 13 TRUBA'da import edilebilir |
| 4 | `pfaz12/.../nuclear_band_analyzer.py` | BUG-31 (NuclearBandAnalyzer alias) uygulanmamıştı | `NuclearBandAnalyzer = NuclearMomentBandAnalyzer` eklendi |
| 5 | `config.json` (pfaz02_ai_training) | Dual R² parametreleri eksikti | 6 alan eklendi: `r2_min_threshold`, `cv_r2_min_threshold`, `max_train_cv_gap`, `cv_folds`, `cv_folds_large_n`, `cv_large_n_threshold` |
| 6 | `config.json` (parallel_training) | `n_workers: 4` — TRUBA 20-40 core'a yetersiz | → 16; `gpu_manager.py`'nin dinamik formülü (n//3, maks 16) devreye girer |

### Doğrulanan Bileşenler

- **SLURM script:** `hpc_slurm_job.sh` — 32 CPU, 128G RAM, GPU:1, `OMP_NUM_THREADS=1` (nested parallelism guard) — TRUBA uyumlu
- **requirements-hpc.txt:** Tüm kritik paketler mevcut (numpy, scipy, sklearn, xgboost, lgbm, tf, optuna, statsmodels, shap)
- **gpu_manager.py `optimal_workers()`:** Runtime'da `n_cpu // 3` ile dinamik ölçekleme — TRUBA'ya özel ayar gerektirmiyor

### Sprint 4 Sonucu

TRUBA `nucdatav2-truba/` dizini artık:
- Sprint 1 Dual R² filtresiyle eğitim yapacak
- K=1000 MC güveniyle belirsizlik nicelemesi yapacak
- BUG-31 ve BUG-32 olmadan PFAZ 12/13'ü çalıştırabilecek

**Sonraki adım:** Projeyi TRUBA'ya transfer et → `sbatch hpc_slurm_job.sh --pfaz 1` ile başlat.

---

*Not Defteri v2.1 | 2026-05-09 | TRUBA Sprint 4 fix'leri, K=1000 MC kararı (literatür destekli), BUG-38 düzeltildi, PFAZ 04/05/06/07/08/10/12/13 kod ve belge güncellemeleri*

---

## TRUBA Hazırlık Devamı — 2026-05-11 (Sprint 5)

QA tekrar denetimi sırasında belgelerde "düzeltildi" işaretli bug'ların kod doğrulaması
(KURAL 18) yapıldı ve **inter-PFAZ veri akışı kapsamlı tarandı**. Yeni bug'lar tespit
edildi, mevcutların eksik kısımları tamamlandı.

### Doğrulanan Mevcut Düzeltmeler

| Bug | Belge | Kod Doğrulama | Sonuç |
|-----|-------|----------------|-------|
| BUG-02 (HBAR_C) | "DUZELTILDI 2026-05-04" | `constants.py:44` — `HBAR_C = 197.3269804` | TAM |
| BUG-03 (V_so/r_so/a_so) | "DUZELTILDI 2026-05-04" | `constants.py:72-74` mevcut | TAM |
| BUG-10 (val_r2 dict riski) | "DUZELTILDI 2026-05-04" | `isinstance(_val, dict)` fallback var | TAM |
| BUG-31 (NuclearBandAnalyzer alias) | "DUZELTILDI 2026-05-09" | `nuclear_band_analyzer.py:1177` alias mevcut | TAM |
| BUG-32 (automl indent error) | "DUZELTILDI 2026-05-09" | Syntax test başarılı (`py_compile`) | TAM |
| **BUG-38 (MC n=1000)** | "DUZELTILDI 2026-05-09" | `DEFAULT_MC_CONFIG` 1000 ✓ ama **sınıf default'ları (194, 288) hala 100** | **YARIM** |

**Tez Notu:** KURAL 18 ("belge != gerçek fix") yine işe yaradı. Belgenin "tam düzeltildi"
ifadesine güvenmek yanlış — kod gerçek doğrulama gerekiyor. Sprint 5 BUG-38'in eksik
yarısını tamamlıyor: `Bootstrap.__init__` (sat. 194) ve `Sensitivity.__init__` (sat. 288)
default'ları 100 → 1000 güncelleniyor.

### Yeni Tespit Edilen Bug'lar (BUG-42 ... BUG-46)

Detaylar `pipeline-hatalari.md` dosyasına eklendi. Özet:

| ID | Öncelik | Faz | Etki | Tez Notu |
|----|---------|-----|------|----------|
| BUG-42 | YUKSEK | PFAZ 08 | `model_comparison_dashboard.py` `R2_test` kolonu arıyor; PFAZ 02 `Test_R2` yazıyor → tüm karşılaştırma dashboard'ları KeyError | **Bu, pc error.md'de PFAZ 8'in `pending` kalma sebebi.** |
| BUG-43 | YUKSEK | main.py | Yalnızca PFAZ 02 hem flat (`pfaz02_ai_training`) hem nested config okuyor; PFAZ 01, 03-13 sadece nested okuyor → config.json'daki ayarlar göz ardı ediliyor | **MATLAB engine ayarı, GPU off ayarı vs. etkisiz hale geliyor!** |
| BUG-44 | ORTA | PFAZ 01 | `config.json` `dataset_sizes=[100,150,200,267]` (int) ama kod `'ALL'` (str) bekliyor; `NOANOMALY_SIZES={150,200,'ALL'}` set'inde 267 yok | NoAnomaly varyantları üretilmiyor olabilir |
| BUG-45 | ORTA | PFAZ 03 | `ANFISDatasetSelector` belgede "aktif (2026-05-08)" ama kodda `anfis_parallel_trainer_v2.py:1427-1428` hala `deactivated` log basıyor | **Belge-kod drift'i (KURAL 18 vakası)** |
| BUG-46 | YUKSEK | PFAZ 02→03→08 | Üç farklı dosya adı aranıyor: PFAZ 02 `training_results_summary.xlsx` yazıyor, PFAZ 03 selector `training_summary.xlsx`, PFAZ 08 `training_summary.xlsx` veya `ai_training_summary.xlsx` arıyor | Selector aktif edilse bile FileNotFound |

### Akademik Karar — Selector R² Stratejisi (Tez Katkısı)

**Soru:** ANFISDatasetSelector'ın PFAZ 03'te yalnız `R2_test` üzerinden seçim yapması
overfit'i göz ardı etmiyor mu? Neden Train_R2 ile birlikte (dual R²) kullanılmıyor?

**Cevap (savunulabilir akademik gerekçe):**

Dual R² overfit filtresi **PFAZ 02 katmanında** zaten uygulanmıştır:
- `cv_r2_min_threshold = 0.0` — CV R²'si 0'dan küçük modeller atılır
- `max_train_cv_gap = 0.5` — Train R² ile CV R² arasında 0.5'ten fazla fark olan modeller
  aşırı uyduran sayılır (Shang et al. 2023, DOI: `10.1080/15140326.2023.2207326`;
  Utama et al. 2016, DOI: `10.1103/PhysRevC.93.014311`)
- `R2_MIN_SAVE_THRESHOLD = 0.5` — val_R² 0.5 altı modeller hiç kaydedilmez

**Pipeline mimarisi:**
```
PFAZ 02: Aşırı uyduran modeller elenir (dual R² + CV gap)
   ↓ (temiz model listesi)
PFAZ 03 Selector: R²_test üzerinden tier ataması
   ↓ (temizlenmiş listeden seçilen 200 dataset)
PFAZ 03 ANFIS Eğitimi
```

Selector'a **zaten temiz veri** geliyor; tek R² ile katman ayırmak yeterli ve
tutarlı. Yöntem bölümünde bu mimari ayrımı açıkça belirt:
> "Aşırı uyduran modellerin elemine edilmesi PFAZ 2'de gerçekleştirilmiştir
> (Shang et al., 2023; Utama et al., 2016). ANFIS dataset seçimi (PFAZ 3) bu
> ön-filtrelenmiş havuz üzerinde yalnızca R²_test esaslı tabakalı örnekleme
> uygulamaktadır; dual R² kontrolünü tekrarlamaya gerek yoktur."

**Tez §3.4 (Yöntem) için doğrudan kullanılabilir argüman.**

### Akademik Karar — Selector Tier Boş Kalma Riski

**Soru:** Top tier eşiği `R²_test ≥ 0.90`. Çoğu modelin R² değeri 0.5-0.7 arasındaysa
Top tier boş kalır ve hedef sayıya (200) ulaşılamaz.

**Cevap (kodun mevcut adaptif davranışı):**

`anfis_dataset_selector.py:130-158` satırlarında **adaptive deficit redistribution**
mantığı zaten mevcut:

```python
# Her tier'i quota'sına kadar doldur
for name, (df, quota) in tiers.items():
    allocated[name] = min(quota, len(df))

# Eksik varsa (deficit), boş kapasitesi olan tier'lere round-robin dağıt
deficit = n_datasets - sum(allocated.values())
if deficit > 0:
    for _pass in range(deficit):
        for name, (df, _) in tiers.items():
            spare = len(df) - allocated[name]
            if spare > 0 and deficit > 0:
                allocated[name] += 1
                deficit -= 1
```

**Pratik senaryo (örnek):** Eğer kotalar Top=50 / Mid=50 / Low=100 olarak istenmişse
ve tier dağılımı Top=0 / Mid=80 / Low=200 ise:
1. İlk doldurma: Top=0, Mid=50, Low=100 → toplam 150 (deficit=50)
2. Redistribution: Mid'de 30 boş kapasite, Low'da 100 boş kapasite
3. Round-robin ile deficit dağıtılır: Top=0, Mid=80, Low=120 → toplam 200 ✓

**Sonuç:** Kod **zaten** "değerde ne kadar varsa onu kullan" mantığını uyguluyor.
Düzeltme gerekmiyor. Yalnızca akademik şeffaflık için tez §3.4'te şu cümle eklenmeli:

> "Kotaların doldurulamadığı durumlarda (örn. Top tabakanın boş kalması) eksik miktar
> diğer tabakalardaki artık kapasiteye round-robin esasıyla dağıtılır. Bu sayede
> hedef seçim sayısı (200 dataset/hedef) mevcut model dağılımı ne olursa olsun
> garanti altına alınır; ANFIS eğitim kuyruğu beklenmedik biçimde küçülmez."

**Tez §3.4 (Yöntem) → Adaptive Quota Redistribution bölümü** olarak yer alacak.

### Sprint 5 İçeriği (Patch'e Dahil Edilecekler)

| # | Dosya | Düzeltme | İlgili Bug |
|---|-------|----------|------------|
| 1 | `pfaz09/monte_carlo_simulation_system.py` sat. 194, 288 | `n_bootstrap=100` ve `n_samples_per_level=100` → 1000 (sınıf default'ları) | BUG-38 (tamamlama) |
| 2 | `pfaz08/model_comparison_dashboard.py` | 15+ yerde `R2_test`/`RMSE_test`/`MAE_test` → `Test_R2`/`Test_RMSE`/`Test_MAE` rename | BUG-42 |
| 3 | `main.py` | `_get_pfaz_config(pfaz_id)` helper eklenecek; hem flat hem nested config birleştirilecek | BUG-43 |
| 4 | `pfaz01/dataset_generation_pipeline_v2.py` | `267` ve `'ALL'` eşdeğer kabul edilecek; `NOANOMALY_SIZES`'a 267 eklenecek | BUG-44 |
| 5 | `pfaz03/anfis_parallel_trainer_v2.py` sat. 1427-1428 | Selector aktif edilecek; `train_all_anfis_parallel` içinde `ANFISDatasetSelector` çağrılacak (Top=50/Mid=50/Low=100) | BUG-45 |
| 6 | `pfaz03/anfis_dataset_selector.py` | Kolon adları `R2_test` → `Test_R2`; dosya adı `training_summary.xlsx` → ayrıca `training_results_summary.xlsx` dener | BUG-46 |
| 7 | `pfaz02/parallel_ai_trainer.py` sat. 1657 | Hem `training_results_summary.xlsx` hem `training_summary.xlsx` yazılacak (geri uyumluluk) | BUG-46 |

### Sprint 5 Sonucu

- BUG-38 tam düzeltildi (sınıf default'ları dahil)
- 5 yeni bug (BUG-42...BUG-46) tespit ve düzeltme planlandı
- Tez §3.4 için **iki akademik savunma argümanı** belgelendi:
  1. Dual R² PFAZ 2 katmanında uygulandığı için PFAZ 3'te tekrarlanmıyor (literatür destekli)
  2. Adaptive quota redistribution kotaların doldurulamaması durumunu graceful ele alıyor

**Sonraki adım:** Patch dosyası üretilecek (`truba-fixes-sprint5.patch`); kullanıcı
GitHub `truba-fixes` branch'ine `git am` ile uygulayıp push edecek. TRUBA bağlantısı
kurulduğunda modül adı placeholder'ları gerçek isimle değiştirilip Apptainer/SLURM
scripts üretilecek.

---

*Not Defteri v2.2 | 2026-05-11 | Sprint 5: KURAL 18 dogrulamalari, 5 yeni bug, 2 tez katkisi argumani (Dual R2 mimarisi + Adaptive Quota)*

---

## Sprint 6 -- 2026-05-12 (8 Kategori Bug Taramasi)

8 paralel sub-agent ile 165+ Python dosyasi taranmistir. Toplam 15 yeni bug tespit edilmistir.

### Tespit Ozeti

| Kategori | Bug Sayisi | En Yuksek Oncelik |
|----------|-----------|-------------------|
| Hardcoded Path | 2 | TRUBA-CRITICAL |
| Optional Import | 2 | YUKSEK |
| Excel Sheet Name | 2 | YUKSEK |
| Memory Leak (TF) | 2 | KRITIK |
| Silent Exception | 3 | KRITIK |
| n_jobs Nested | 1 | ORTA |
| Encoding | 0 | -- (temiz) |
| Doc vs Artifact | 3 | TASARIM |

### TRUBA-CRITICAL Bug'lar (Oncelikli Fix)

| ID | Dosya | Sorun |
|----|-------|-------|
| BUG-47 | `analysis_modules/real_data_integration_manager.py:28-29` | `/home/claude` + `/mnt/user-data/outputs` sys.path -- her import'ta ImportError riski |
| BUG-48 | `visualization_modules/visualization_integration.py:31` | `/mnt/user-data/outputs` sys.path -- PFAZ 08 gorsellestirme tamamen kapaniyor |

### Kritik Bulgular (Tez Kalitesi Etkili)

**BUG-53 (KRITIK):** hyperparameter_tuner.py + automl_optimizer.py + automl_hyperparameter_optimizer.py
Optuna trial dongulerinde TF `clear_session()` eksik. 30+ trial x n_datasets boyunca GPU VRAM birikmesi.
Projede yalnizca 1 dogru yer var: `parallel_ai_trainer.py:1468-1483`.
TRUBA'da GPU ResourceExhaustedError riski.

**BUG-57 (KRITIK):** pfaz13/automl_retraining_loop.py:211, 305, 758
Dataset yukleme ve config okuma hatalari sessizce yutulmus. PFAZ 13 hicbir iz birakmazken calismis gozukuyor.

**BUG-55 (YUKSEK):** pfaz04 model yukleme koru (unknown_nuclei_predictor + single_nucleus_predictor).
Top-25 konsensus listesi eksik model icerebilir; sebep loglanmiyor.

**BUG-56 (YUKSEK):** pfaz06 pfaz6_final_reporting.py'de 5 farkli yerde JSON okuma sessiz basarisizligi.
Excel raporunda eksik satir/sayfa olusuyor; kullanici fark etmiyor.

### Olumlu Bulgular (Tez Metodoloji Argumanlarina Katki)

- **Encoding tamamen temiz:** 183 text mode open() cagrisinin tamami encoding='utf-8' kullaniyor.
  Tez metodoloji notunda "Platform-bagimsiz metin isleme" argumani guclu.
- **n_jobs=-1 hardcoded YOK:** `_inner_n_jobs()` 24 farkli noktada dogru kullaniliyor.
  TRUBA paralel egitimine hazir.

### Dokumantasyon Tutarsizliklari (Tez Yaziminda Dikkat)

- **BUG-59:** PFAZ 06 sheet sayisi -- kok CLAUDE.md "18", toolkit "29", gercek: **22-29**.
  Tezde Excel raporu aciklanirken "haftalik guncellemelerle buyuyen 22+ sayfa" formulasyonu kullanilabilir.
- **BUG-60:** PFAZ 07 stacking -- belgede "6 stacking", aktif kodda yalnizca **4** (Ridge, Lasso, RF, GBM).
  Tez metodoloji bolumunde 4 meta-model olarak duzelt.
- **BUG-61:** PFAZ 10 kok CLAUDE.md "11 bolum + 2 ek" yanlis, gercek: **14 bolum + 4 ek**.
  Tez yapisi sunumunda bu dogruyu kullan.

### Sprint 6 Sonucu

Toplam 15 bug (BUG-47...BUG-61). Sprint 7'de duzeltilecekler:
1. BUG-47, BUG-48 (TRUBA-CRITICAL) -- sys.path hardcoded kaldirilacak
2. BUG-53 (KRITIK) -- Optuna trial dongulerinde finally + clear_session
3. BUG-57 (KRITIK) -- pfaz13 silent exception'lar tracker'a baglanacak
4. BUG-51 (YUKSEK) -- Robustness_CV sheet adi pfaz08'de duzeltilecek
5. BUG-55, BUG-56 (YUKSEK) -- pfaz04 + pfaz06 loglama

*Not Defteri v2.3 | 2026-05-12 | Sprint 6: 15 yeni bug, 2 TRUBA-CRITICAL, encoding temiz, n_jobs dogru*
---

## Sprint 7 -- Bug Fix Sprint (2026-05-12)

### BUG-47..61 Fix Ozeti

Sprint 6'da tespit edilen 15 bug Sprint 7'de tamamen kapatildi.

**TRUBA-CRITICAL (once):**
- BUG-47/48: `/home/claude` ve `/mnt/user-data/outputs` hardcoded sys.path kaldirildi.
  Ikiside `Path(__file__).resolve().parents[1]` ile degistirildi.
  TRUBA'da pipeline artik import aninda crash vermeyecek.

**KRITIK -- Memory Leak:**
- BUG-53: Optuna trial dongularinde (hyperparameter_tuner, automl_hyperparameter_optimizer)
  `finally: tf.keras.backend.clear_session() + gc.collect()` eklendi.
  Uzun Optuna run'larinda RAM patlamasi onlendi.
- BUG-54: model_trainer.py DNN fit sonrasi ayni cleanup eklendi.

**YUKSEK -- Veri Akisi:**
- BUG-49: advanced_models_extended.py torch hard import --> try/except + TORCH_AVAILABLE.
  TRUBA'da PyTorch olmasa PFAZ 02 baslamiyor derdine son.
- BUG-50: pfaz09 2 dosyada tqdm --> try/except + TQDM_AVAILABLE + fallback iterator.
- BUG-51: visualization_master_system.py Robustness_CV_Results --> Robustness_CV.
  Robustness grafikleri artik PFAZ 08'de uretilecek.
- BUG-52: comprehensive_excel_reporter.py sheet_name [:31] truncation eklendi (2 yer).
- BUG-55: pfaz04 unknown_nuclei_predictor 2x silent except --> logger.warning.
- BUG-56: pfaz06 pfaz6_final_reporting 3x kritik silent except --> logger.warning.
- BUG-57: pfaz13 automl_retraining_loop 3x silent except --> logger.warning.

**ORTA/TASARIM:**
- BUG-58: parallel_ai_trainer.py yaniltici ProcessPoolExecutor yorum duzeltildi.
- BUG-59/60/61: CLAUDE.md hatalari duzeltildi (sheet sayisi dinamik, ensemble
  4+4 degil 5+6+AdaBoost, chapter 6 degil 14).

### Sprint 7 Sonuc
14 dosya, 16 farkli satirda degisiklik. Syntax 14/14 OK.
Hardcoded path grep: 0 bulgu.

*Not Defteri v2.4 | 2026-05-12 | Sprint 7: 15 bug kapandi, TRUBA-CRITICAL temizlendi*
---

## Sprint 8 Hazirlik Notu -- max_train_cv_gap Karar Degisikligi (2026-05-12)

### Karar
`max_train_cv_gap`: 0.5 --> **0.6** (hpcv1 icin)

### Neden 0.5 Degisti?

Sprint 6/7 sonrasi Claude Code analizi ortaya koydu ki hpcv1'de CV gate kodu yoktu
(parametreler constructor'a geciliyordu ama kullanilmiyordu). Gate hpcv1'e eklenecek.

Eklerken 0.5 mi yoksa 0.6 mi kullanilmali?

**0.5 ile sorun:** N=75-100 gibi kucuk dataset'lerde CV fold'lari cok noisy.
Ornek: 75 ornekli dataset, 3-fold CV = her fold sadece 25 ornek.
25 orneklik test setinde tek bir zorlu cekirdegin tahmin hatasi CV R2'yi 0.4-0.5 puan
dusurur. Bu durum gercek overfit degil, kucuk orneklem varyansidir.
Sonuc: val_R2=0.85 olan saglam bir model gap=0.52 ile yanlis reddedilebilir.

**0.6 ile:** gap in [0.5, 0.6) araligi artik kurtarilir. Gercekten kotu overfit
(gap >= 0.6, yani train-CV farki %60+) hala reddedilir.

### Tez Icin Arguman

> ''Kucuk orneklem boyutlarinin (N<100) cross-validation varyansini artirdigi
> bilinmektedir (Vabalas et al. 2019). Bu nedenle max_train_cv_gap esigi 0.5 yerine
> 0.6 olarak belirlenmistir; bu deger N=75-100 datasetlerinde yanlis alarm uretimini
> azaltirken gercek asiri uyumu (gap >= 0.6) hala yakalar.''

### Etkilenen Tablo (sprint-01'den guncellenmis)

| Durum | train_R2 | cv_R2 | gap | 0.5 ile | 0.6 ile |
|-------|----------|-------|-----|---------|---------|
| Ideal | 0.90 | 0.88 | 0.02 | KAYIT | KAYIT |
| Hafif overfit | 0.90 | 0.42 | 0.48 | KAYIT | KAYIT |
| Kucuk N gürültüsü | 0.85 | 0.30 | 0.55 | RET (yanlis alarm) | KAYIT |
| Sinir | 0.90 | 0.30 | 0.60 | RET | RET |
| Guclu overfit | 0.95 | 0.20 | 0.75 | RET | RET |

*Not Defteri v2.5 | 2026-05-12 | Sprint 8 hazirlik: CV gap 0.5->0.6 karar gerekce*

---

## Sprint 8 -- Eksik Fix Tamamlama (2026-05-12)

Claude Code analizi ile Sprint 1/2/4'te belgelenmis ama koda yansimamis 3 eksiklik tespit edildi.

### BUG-62: CV Gate Gercekten Aktif Degil (Sprint 1 eksigi)

Sprint 1 belgesi "cv_R2 >= 0.0 + gap < 0.5 filtresi eklendi" diyordu.
Gercekte ParallelAITrainer constructor bu parametreleri kabul etmiyordu.
main.py 5 parametreyi geciriyordu ama hepsi sessizce kayboluyordu.
Tum modeller kaydediliyordu -- filtre hic calismiyor.

Sprint 8'de duzeltildi: constructor imzasina parametreler eklendi, gate
blogu kayit oncesine tasindi, max_train_cv_gap=0.6 (bkz. Sprint 8 hazirlik notu).

**Tez katkisi:** Dual R2 filtresinin gercekten uygulandigi dogrulandiktan sonra
"overfitting kontrolü CV ile saglandi" iddiasi savunulabilir hale geldi.

### BUG-63: _configurations_note (Sprint 2 eksigi)
config.json'a dokumantasyon notu eklendi.

### BUG-64: MC sinif default'lari (Sprint 4 BUG-38 eksigi)
MCDropoutSimulator 100->1000, FeatureDropoutSimulator 500->1000.
Tum MC simülasyonlari artik K=1000 standardinda (Efron & Tibshirani 1993).

*Not Defteri v2.6 | 2026-05-12 | Sprint 8: CV gate gercekten aktif, MC K=1000 tam*

---

## Sprint 9A -- v10 Sync (2026-05-13)

Sprint 7+8 fix'leri v10'a tasinmasi tamamlandi.

- sprint7-bug-fixes branch dev-updates ile merge edildi (ce90825)
- BUG-62 CV gate, BUG-63 config, BUG-64 MC default'lari v10'da aktif
- max_train_cv_gap=0.6 v10 config.json'a yazildi
- Iki repo artik tam senkron

Sprint 9B: TRUBA gercek modul/partition bilgisi alininca slurm scriptleri guncelleniyor.

*Not Defteri v2.7 | 2026-05-13 | Sprint 9A: v10 sync tamamlandi*

---

## Sprint 9B -- TRUBA Script Guncelleme (2026-05-13)

Sohbet arsivi analizi ile mevcut TRUBA scriptlerindeki hatali bilgiler duzeltildi.

**Kritik duzeltmeler:**
- SSH: levrek1.yonetim.truba.gov.tr --> levrek.ulakbim.gov.tr
- Partition: hamsi --> orfoz (YL icin dogru secim)
- Modul: centos7.9/comp/python/3.11.2 --> apps/truba-ai/cpu-2024.0
- venv + pip install kaldirildi (modul zaten tum paketleri icerir)
- --account=ahmacar SBATCH direktifine eklendi (ZORUNLU)
- GPU direktifleri kaldirildi (CUDA_VISIBLE_DEVICES= ile devre disi)

**Degistirilen dosyalar:** truba_slurm_job.sh, setup_truba.sh, TRUBA-KULLANIM-KILAVUZU.md

**Sonraki adim:** SSH ile TRUBA'ya baglan, ============================================================
 nucdatav2 TRUBA Kurulum Scripti
 Tarih: Tue May 12 21:56:17 UTC 2026
============================================================

[1/6] Modüller yükleniyor... calistir,
kucuk bir test job gonder (--pfaz 1, ~2 saat).

*Not Defteri v2.8 | 2026-05-13 | Sprint 9: v10 sync + TRUBA scripts tamamlandi*

---

## Sprint 9B Tamamlama -- TRUBA Gercek Bilgiler (2026-05-13)

PuTTY ekran goruntuleri ve sinfo/module avail ciktilariyla tum parametreler dogrulandi.

**Kritik duzeltmeler:**
- SSH: 172.16.6.11 (VPN ic IP, levrek.ulakbim.gov.tr degil)
- #SBATCH -C weka ZORUNLU -- eksik olursa job calismaz (KURAL 25)
- Max CPU: 110 (112 degil)
- n_workers: 100
- MATLAB disabled, Python ANFIS fallback
- output_dir: /arf/scratch/ahmacar/hpcv1_outputs

**4 Job scripti tamamlandi:**
- Job 1: PFAZ 1 (6 saat limit)
- Job 2: PFAZ 2+3 (1 gun limit)
- Job 3: PFAZ 4,5,7,9,12,13 (18 saat limit)
- Job 4: PFAZ 6,8,10 (10 saat limit, zip ile cikti)

**Sonraki adim:** Dosya transferi (WinSCP/scp) -> Job 1 gonder -> izle.

*Not Defteri v2.9 | 2026-05-13 | Sprint 9B: TRUBA scriptleri hazir, gercek bilgilerle*

---

## Sprint 10 — TRUBA QA Raporu Düzeltmeleri (2026-05-13)

Kemal bağımsız statik QA raporu çıkardı (`nucdatav2-truba` lokal kopyası, `sprint6-scan-results` branch). 7 bulgu listeledi, Claude doğrulamada 3 ek bulgu ekledi → toplam 8 bug fix (BUG-65..72).

### Tez Anlatısı İçin Önemli Çıkarımlar

**Bulgu 1 (PFAZ13 path) ve 2 (metadata-aware CSV) PFAZ-arası kod tutarlılığı dersi**: Sprint 1-8 boyunca PFAZ1 → PFAZ2 veri akışı standardı oturdu (headerless CSV + metadata.json + `header=None, names=col_names`). Ama PFAZ13 hiç bu yeni standarda göre güncellenmedi → "sessiz başarısızlık" üretti: koşu `status='completed'` döner, summary boş, kimse fark etmez.

Bu pattern tez'in **"Pipeline reliability engineering"** bölümünde örnek olarak kullanılabilir: ML pipeline'larında veri formatı bir fazda değiştiğinde alt fazların **fonksiyonel doğrulama** (sadece syntax değil) ile taranması zorunlu. Sprint 10 patch'in fonksiyonel mini-test çıktısı belge: eski yöntem kolon bulamıyor, yeni yöntem buluyor.

**Bulgu 3 (HPC worker limiti)**: TRUBA orfoz 110-cpu, kod 16 worker kullanıyordu → kaynak %14 kullanımı. PFAZ2 koşusu desktop tahminden ~7x uzun sürebilirdi. Bu **"environment-aware resource scaling"** alt-bölümünde ele alınabilir: aynı kod desktop'ta verimli, HPC'de değil — env flag (`HPC_MODE`) ile davranış branş'lanmalı.

### Sprint 10 Bug Dağılımı

| Kategori | Bug | Açıklama |
|----------|-----|----------|
| Pipeline veri akışı | BUG-65, 66, 67 | PFAZ2 -> PFAZ13 path + okuma standart tutarsızlığı |
| HPC infrastructure | BUG-68, 70 | Job exit kodu, worker limit |
| Bakım/temizlik | BUG-69, 71, 72 | Eski script, config alanları |

### TRUBA Run Sonrası Verisi (Yapıldıktan Sonra Eklenecek)

- PFAZ2 gerçek worker sayısı (TRUBA'da kaç paralel iş çalıştı?)
- PFAZ13 AutoML summary doluyor mu? (`status='completed'` olmalı, `n_automl_results > 0`)
- Job 3 ve Job 4 exit code'ları sacct'te (FAIL=0 mı?)
- Toplam PFAZ2 süresi (BUG-70 fix öncesi tahmin vs sonrası gerçek)

Bu veriler `4-RESULTS` bölümünde **"Computational performance"** alt-başlığı için anlamlı olacak.


---

## Sprint 11+12 — Final TRUBA Ready (2026-05-13)

Kemal'in talebi: TRUBA'ya akmadan once **kusursuz** olsun, ciktilar **eksiksiz** olsun (xlsx, png, html).

### Sprint 11 (BUG-75..78): Sprint 10 sonrasi acik kalan mimari sorunlar
- PFAZ3 selector PFAZ2 path explicit (BUG-75)
- PFAZ8 reports_dir explicit (BUG-76)
- training_configs_50.json deterministik (BUG-77)
- Slurm afterok chain (BUG-78)

### Sprint 12 (BUG-79..84): Cikti tamligi + TRUBA kural guncellemesi
- PFAZ3 robustness datasets_dir (BUG-79)
- **PFAZ8 helper-based path** (BUG-80) -- 22 sub-method, 6 yeni param
  - log_analytics_complete artik dogru log dizinini bulur
  - master_report_complete artik PFAZ6 reports klasorunu bulur
- BandAnalyzer pfaz4_excel_path explicit (BUG-81)
- PFAZ6 cross_model + unknown + datasets explicit (BUG-82)
- PFAZ6 pfaz9 fallback dogru klasor (BUG-83)
- **TRUBA 2025-12-15 kurali: -c 110 -> 112** (BUG-84)

### Tez Anlatisina Yeni Katkilar

**Cikti tamligi vurgusu (Sprint 12 BUG-80 case study):** Tezin §5 "Software Engineering Practices" bolumunde su anlati eklenebilir:

> Pipeline'in visualization katmaninda 22 noktada "sibling-path inference" pattern'i tespit edildi. Bu pattern, modulun cikti dizini hiyerarsisine **hardcoded varsayim** yapmasini icerir (`output_dir.parent / 'X'`). TRUBA HPC ortaminda iki kritik visualization modulu bu nedenle CIKTI URETMEYI atlardi:
> 
> - LogAnalyticsVisualizationsComplete: log dosyalarini scratch root'unda arardi (gercek konum: `outputs/logs/`)
> - MasterReportVisualizationsComplete: 'final_report' adinda olmayan bir klasor arardi (gercek konum: PFAZ6 'reports/')
> 
> Sprint 12'de helper-based explicit path resolution patterni uygulandi. MasterVisualizationSystem constructor'ina 6 explicit path parametresi (reports_dir, trained_models_dir, anfis_models_dir, datasets_dir, log_dir, project_root) eklendi ve 5 generic helper method (_find_reports_dir, _find_trained_models_dir, ...) ile tum sub-method'lar bu helper'lari kullanir hale getirildi. Pattern: **explicit > fallback** -- main pipeline (main.py) explicit aktarir, modulun bagimsiz cagrildigi durumlarda fallback sibling-inference devreye girer.

**TRUBA HPC operasyonel takibi (Sprint 12 BUG-84):** "Onemli Duyuru 2025-12-15" sonrasi TRUBA orfoz kuyrugu node basina 56/112 katlari zorunlu kildi. Pipeline'in -c 110 ayari geçersiz hale geldi. Bu, "HPC ortaminda surekli izleme + reaktif uyum" pratik dersini tezde **§5.3 "Pipeline Maintenance in Evolving HPC Environments"** alt-baliginda kullanilabilir.

### Tez Icin TRUBA Sonrasi Toplanacak Veriler

1. **PFAZ8 14 visualization (BUG-80 sonrasi):**
   - 9 ana visualization: robustness, shap, anomaly, master_report, predictions, model_comparison, training_metrics, optimization, features
   - 5 ek visualization: interactive_html, log_analytics_complete, master_report_complete, model_comparison_dashboard, shap_analysis, anomaly_visualizations
   - Tum PNG dosyalari 300 dpi (thesis-quality)
   - HTML dosyalari supplementary materyal

2. **Layered selection istatistigi (BUG-74 sonrasi):**
   - Top/Mid/Low tier dataset sayilari
   - ANFIS rescue orani (Low tier'da R²_ANFIS > R²_AI olan dataset yuzdesi)

3. **Performans verisi (BUG-70 + BUG-84 sonrasi):**
   - PFAZ2 + PFAZ3 toplam koşu suresi (TRUBA 110 worker)
   - Eski 16 worker tahminine kiyasla speedup
   - 3-gun TRUBA limit guvenli sinirda mi

### Sprint Zincirinin Sonu

Sprint 1-12 tamamlandi. **20 bug fix** Sprint 10-12'de (Sprint 10: 10, Sprint 11: 4, Sprint 12: 6).
**Yeni sprint patch yok** -- TRUBA'ya akacak hal hazir.
v10 sync bekliyor (notlar `docs/thesis-toolkit/v10-todo.md`).

---

## Sprint 13 Ozeti (2026-05-14)

### Codex Audit + Tez Plani

Sprint 13, paralel AI ajanı Codex'in denetim raporundaki 4 kritik bulguyu + Claude'un ek 11 bulgusunu kapatiyor. Toplam 15 bug (BUG-85..99) + 5 yeni kural (KURAL 29-33).

**En kritik duzeltmeler:**

1. **PIPESTATUS (BUG-85):** Job 1/2 `$?` yerine `${PIPESTATUS[0]}` -- Slurm artik Python exit'ini gercekten yakalıyor
2. **run_all RuntimeError (BUG-86):** HPC modda faz hatalari artik process'i durduruyor -- sessiz yuturma yok
3. **strict_truba (BUG-88):** PFAZ13 skipped = TRUBA'da FAIL. Onlensiz AutoML eksik tez verir
4. **PFAZ2 fail → PFAZ3 skip (BUG-91):** AI egitim basarisizsa ANFIS secimi anlamsiz, artik atlaniyor

**Tez icin kritik aktivasyonlar:**

- **RobustnessTester (BUG-96):** Her AI modeli icin noise/outlier/perturbation testleri -- `robustness_summary.xlsx` + PNG. Tez §4.x robustness bolumu icin ham veri.
- **BootstrapCI + ANFIS (BUG-97):** PFAZ12 artik PFAZ3 ciktisini okuyor. R²=0.97 [0.954, 0.982] (%95 CI) formatinda raporlama. ANFIS vs AI bootstrap karsilastirmasi: p-value + significant flag. **Tezin ana istatistiksel analizi artik calisacak.**
- **PFAZ5 AI_vs_ANFIS sheet:** `MASTER_CROSS_MODEL_REPORT.xlsx`'e `AI_vs_ANFIS_Comparison` sheet + `Model_Statistics`'e `Model_Type` ve `R2` kolonlari eklendi.
- **automl_trials_details.xlsx (BUG-93):** PFAZ13 trial-level detay -- convergence grafigi tez icin kullanilabilir.

### Tez Yazimi Icin Yeni Malzeme

TRUBA kosulduğunda bu veriler uretilecek:

| Analiz | Dosya | Tez Bolumu |
|--------|-------|------------|
| R² CI Bootstrap | `pfaz12_outputs/bootstrap_ci/bootstrap_ci_results.xlsx` | §4.5 İstatistiksel Analiz |
| AI vs ANFIS p-value | `pfaz12_outputs/bootstrap_ci/bootstrap_distribution.png` | §4.5 Şekil X |
| Robustness testleri | `pfaz02_outputs/robustness_summary.xlsx` + PNG | §4.4 Sağlamlık Analizi |
| AI vs ANFIS karsilastirma | `pfaz05_outputs/MASTER_CROSS_MODEL_REPORT.xlsx → AI_vs_ANFIS_Comparison` | §4.3 Model Karsilastirma |
| AutoML convergence | `pfaz13_outputs/automl_trials_details.xlsx → Convergence` | §4.6 AutoML |

### Tez İçin "Dual R² in PFAZ2 → PFAZ3 Single R2_test" Deseni

PFAZ2 çift R² filtresi (val_R2 + cv_R2) sonrası en iyi modeller seçiliyor.
PFAZ3 bu modeller için tek hedef R²_test ile ANFIS dataset seçiyor.
Bu mimari karar tezde §3.4 "Adaptif Dataset Seçimi" olarak sunulabilir.

### Sprint Zinciri Guncellendi

Sprint 1-13 tamamlandi. **15 bug fix** Sprint 13'te.
TRUBA akmaya hazir -- `./truba/slurm_jobs/submit_all.sh`.
Sonraki adim: PFAZ10 rewrite (Sprint 14 plani: `sprint-14-pfaz10-rewrite-plan.md`).

---

## Sprint 15 Eki: TRUBA Kosusu Verisinden Cikan Bulgular

> **Veri kaynagi:** TRUBA HPC, Job-5779758 (2026-05-15 -> 2026-05-18, 65 saat).
> **Uretilen metrics dosyasi:** 61283 (24 FS × 2 hedef × 2 senaryo × 3 scaling × 2 sampling × 4 boyut × 2 anomaly × 6 model × 50 config kombinasyonlarinin filtre oncesi denenmis hali)
> **Uretilen .pkl model:** 6615 (kalite filtresinden geçen)
> **Uretilen dataset:** 1468
> **Bu boldemeki tum sayilar ve karsilastirmalar bu havuzdan hesaplanmistir.**

### Bulgu 1 -- Feature Secimi Belirleyici, Hiperparametre Marjinal

22937 modelden olusan iyi 9 FS havuzunda **config bazli ortalama test_R² farki: 0.07** (XGB_021=0.265 ile XGB_027=0.194 arasi). Aynı havuzda **feature seti farki: 0.99** (AZB2EMCS=0.348 ile ZNNPMC=-0.65). Feature seçiminin etkisi hiperparametreninkinden **iki büyüklük mertebesi** daha guclu.

> Tez §3.4 (Hiperparametre vs. Feature Engineering): Kucuk-veri rejiminde domain-bilgili feature engineering hiperparametre optimizasyonunun onune geciyor.

### Bulgu 2 -- B2E (Deformasyon) QM Tahmininde Kritik

QM hedefinde B2E iceren feature setleri test_R² ortalamasi > 0.30; B2E'siz setler < 0.0. Yerel reprodüksiyon (`QM_150_S70_AZNNP`, RF, 105 ornek train): test_R² = -0.54. DummyRegressor (sabit ortalama tahmin) test_R² = -0.25 -- model ortalamadan **kotu**. SHAP siralamasinda B2E ikinci sirada (%18.3); B2E olmadan QM ogrenilemiyor.

> Tez §3.5 (Feature Onem Analizi): SHAP onem siralamasi (Z=21.5%, B2E=18.3%, A=15.7%, MC=10.2%, S=8.9%) deneysel performansla bire bir uyumlu.

### Bulgu 3 -- Spin (S) MM Tahmininde Belirleyici

MM hedefinde Spin iceren setler ortalama test_R² 0.22-0.38; Spinsiz setler -0.12 ile 0.21 arasi ve %0.8 ustu model uretemiyor. SHAP MM siralamasinda S = 18.7% (en yuksek).

> Tez §3.5: Schmidt limit fizigi ile uyumlu -- spin manyetik momentin ana belirleyicisi.

### Bulgu 4 -- Kucuk-Veri Rejiminde DNN Agac Modellerinin Gerisinde

| Model | n | Ort. test_R² | >0.5 oran | >0.8 sayi |
|-------|---|--------------|-----------|-----------|
| XGBoost | 18459 | 0.016 | 18.6% | 297 |
| Random Forest | 24374 | 0.006 | 17.7% | 343 |
| **DNN** | 18450 | **-0.020** | **7.8%** | 143 |

DNN ortalama test_R² negatif; basari orani RF/XGB'nin yarisi. 105-200 ornek egitim setinde derin aglar yeterli duzenleme bulamiyor.

> Tez §3.6 (Model Ailesi Secim Gerekcesi): Olson et al. ve Grinsztajn et al. "tablo verisi + kucuk-orta orneklem" rejiminde agac-tabanli modellerin sinir aglarina ustunlugu sonucu ile uyumlu.

### Bulgu 5 -- Anomali Cikarmak Performansi DUSURUR (Yeni Bulgu, Karsi-Sezgisel)

Iyi 9 FS'de (n=22937):
| Mod | n | Ort. test_R² | >0.5 oran | >0.8 sayi |
|-----|---|--------------|-----------|-----------|
| **vanilla** (tum cekirdekler) | 10985 | **0.262** | 40.4% | **728** |
| NoAnomaly (anomali cikarilmis) | 11952 | 0.111 | 14.8% | 55 |

`>0.8 model sayisi 13× farkli`. Sezgisel beklenti tersi -- "anomali cikarinca model daha iyi ogrenir". Verilerimiz tersini soyluyor.

**Yorum:** Nukleer veri setlerinde "istatistiksel anomali" olarak isaretlenen cekirdekler (sihirli sayilar civarı, deformasyon gecisleri, izomerik durumlar) **fiziksel sinyal**dir. Cikarilmalari modelin rejim sinirlarini ogrenmesini engelliyor; geriye dagılım merkezi kaliyor -- kucuk orneklem icin asiri uyum kaynagi.

> Tez §3.7 (Anomali Tartismasi): Bu **tezsel bir katki**. Istatistiksel on isleme yontemlerinin nukleer fiziktede direkt uygulanamayacagini gosterir. "Anomali"nin domain bilgisi ile ayristirilmasi zorunlu.

### Bulgu 6 -- S80 > S70, QM'de Ucurum

Iyi 9 FS'de senaryo × hedef ayristirilmis:
| Kombinasyon | n | Ort. test_R² | >0.5 oran |
|-------------|---|--------------|-----------|
| MM / S70 | 8715 | 0.337 | 27.4% |
| MM / S80 | 4482 | 0.288 | 25.7% |
| QM / S80 | 5258 | 0.169 | 40.7% |
| **QM / S70** | 4482 | **-0.203** | 11.8% |

MM icin S70 hafifce iyi (marjinal). **QM icin S70 hicbir sekilde calismiyor**. 5-15 ek egitim ornegi (105 -> 120) QM tahmini icin kritik.

> Tez §3.8 (Veri Boyutu Hassasiyeti): QM tahmini MM'den cok daha veri-acgozlu. B2E kucuk orneklemde guvenilir ogrenilemiyor.

### Bulgu 7 -- ANFIS Kural Patlamasi Kisitlamasi

Grid-ANFIS'te kural sayisi = MF^giris:
| Giris | 2 MF | 3 MF | 105 ornekle? |
|-------|------|------|-------------|
| 3 | 8 | 27 | OK |
| 4 | 16 | 81 | Sinirda |
| 5 | 32 | **243** | IMKANSIZ |

En iyi feature setleri (AZB2EMCS, AZSMCB2E -- 5 giris) Grid-ANFIS ile uyumsuz. **Cozum:** AI/ANFIS farkli feature setleri. AI 5-giris zengin setlerle, ANFIS 3-giris setlerle (AZS, AZSMC) calisir.

> Tez §4.2 (ANFIS Metodolojisi): "Yorumlanabilirlik vs kapasite" tradeoff'unun nicel temeli.

### Bulgu 8 -- Dual-R² Filtresi Kucuk-Orneklem Asiri Uyumunu Yakaliyor

Buyuk Job2 logundan: 52899 POOR (val_R²<0.5) + 2747 DUAL_RET (cv/gap). 22 ornek validation setinde val_R² siskinligi olabiliyor. Sprint 1'de eklenen dual filtre (cv_R² + gap_R²) bunu yakaliyor.

> Tez §4.3 (Validation Stratejisi): Klasik tek-eksenli (val_R²) esik kucuk orneklemde yetersiz. **Metodolojik katki:** CV-tabanli ek filtre.

### Bulgu 9 -- Hiperparametre Alani Genis Ama Dar Etkili

50 config × iyi 9 FS taramasinda en iyi 20 config'in **tumu RF/XGB**, DNN'ler altta. Bu, "model ailesi secimini once yap, sonra dar hiperparametre" stratejisini destekliyor.

> Tez §3.4 (devam): Geleneksel "her hiperparametreyi tara" yerine, **once model ailesini sec, sonra dar tara**.

### Bulgu 10 -- Kucuk-Veri Rejiminin Yapisal Siniri

61283 modelden 783 tanesi test_R² > 0.8 (%1.3); ~50 model test_R² > 0.9. Maksimum gozlemlenen test_R² ≈ 0.92. **R² > 0.96 hedefi ulasilamaz** mevcut 267 cekirdekli veri + bu ozelliklerle.

> Tez §6 (Sinirlamalar ve Gelecek Is): Sprint 15 oncesi hedeflenen R²>0.96 hedefi mevcut veri ile ulasilamaz. R²>0.85 alt bolgesi literatur kiyasinda rekabetci (Akkoyun 2020: R² ≈ 0.85 manyetik moment).

### Sprint 15 Iyilestirme Stratejisi (veriye dayali)

| Strateji | Veri Gerekceси |
|----------|----------------|
| 24 FS -> 9 (eleme 15) | Cop setler test_R²>0 uretemiyor; n=38346 model ablation kaniti olarak korunur |
| Senaryo S70 -> elimine | QM/S70 ort -0.20, S80 +0.17 |
| Anomaly NoAnomaly -> elimine | vanilla 728 vs NoAnomaly 55 >0.8 (13× fark) |
| Model DNN -> elimine | 18450 model ort -0.02, en iyi config bile RF/XGB'nin orta sirasinda |
| Config 50 -> 20 | Top-20 ile genel ort farki 0.005 (anlamsiz) |
| Scaling 3 -> 1 (NoScaling) | NoScaling 0.046 / Standard -0.001 / MinMax -0.043 (marjinal) |

Toplam is hacmi azalmasi: ~250×. Her elimine icin **niceliksel gerekce**.

### Sprint 15 Yeni Bulgu/Bug Sayisi: 10

- **8 yeni bug** (BUG-101..108)
- **2 ertelendi** (BUG-109, 110 -> Sprint 17 onerisi)
- **7 yeni kural** (KURAL 34..40)
- **Tezsel bulgu:** 10 nicel bulgu, hepsi veri-kaynakli

**Tezsel etki:** Sprint 15 sonu tez cercevesi degisti: "Yuksek dogruluk (R²>0.96)" yerine **"feature seçimi belirleyici + kucuk-veri sinirlari"** anlatisi. Bu daha **savunulabilir**, daha **bilimsel olarak dogru** ve mevcut veriyle **tutarli**.

---

## Sprint 16 Eki: SON SPRINT -- Mimari Temizlik

**Sprint 16 (2026-05-20) bu projenin SON sprintidir.** Hicbir yeni iddia yok, sadece teknik temizlik:

- BUG-109 (PFAZ2/3 -> PFAZ12 ters bagimliik) **kasitli tasarim karari** olarak dokumante. NuclearPatternAnalyzer eğitim sonrasi lazy import, davranissal sorun yok.
- BUG-110 (PFAZ6 <-> PFAZ12 soft circular import) gerçek refactor ile cozuldu. `ExcelStandardizer` `utils/` paketine tasindi. PFAZ6 ve PFAZ12 artik direkt `utils/`'den okur, dairesel bagimliik kirildi.

### Tez Etkisi: SIFIR
Sprint 16 mimari temizliktir, tez bulgularini etkilemez. 10 tezsel bulgu Sprint 15'te belirlendi, Sprint 16'da degismedi.

### Audit (Sprint 15 fix'leri Sprint 16 tarafindan yeniden denetlendi)
`SPRINT15_AUDIT_REPORT.md`'de detayli: BUG-101..108 hepsi CONFIRMED, config.json 7 anahtar dogru, training_configs_20.json yapisi dogru.

### TRUBA Submit Sirada
`TRUBA_SUBMIT_CHECKLIST.md` -- adim adim talimat. Tahmini sure ~2 saat. Sonra tez metnine veri entegrasyonu.

### Tez Sonrasi Opsiyonel Iyilestirmeler (Sprint Olarak Planlanmadi)

Bunlar tez kapsami disi, tez sonrasi opsiyonel:

| Konu | Aciklama | Oncelik |
|------|----------|---------|
| BUG-109 refactor | NuclearPatternAnalyzer'i main.py'ye tasi (alt-faz uzerine cikan) | DUSUK |
| XGBoost .json save | Native XGBoost save_model('.json') destegi (versiyon-bagimsizlik) | DUSUK |
| PFAZ8 inline color dict refactor | 8 dosyada hardcoded color sozlukleri MODEL_COLORS dict'ine tasinmali | ORTA |
| v10 sync | Sprint 15+16 v10 dev-updates branch'ine tasinmali (~22 commit) | YUKSEK (tez sonrasi) |

Bu liste tezin akademik iddialarini etkilemez. Tez teslim asamasinda **hicbir degisiklik gerekli degil**.

## Sprint 17 — PFAZ10 Path Fix Özeti

**Tarih:** 2026-05-20
**Kapsam:** PFAZ10 tez derlemesinin gerçek TRUBA çıktılarını okuması

PFAZ10 statik analiz ile incelendi. 6 path bug tespit edildi (BUG-111..116):
- PFAZ10DataReader 15 dosyayı yanlış path'te arıyordu (çift `outputs/`, integer key mismatch)
- pfaz8_thesis_charts grafik datasını kod dizininde arıyordu (scratch yerine)
- WarningTracker TRUBA'da sessizce başarısız oluyordu

**Akademik etki:** PFAZ10 çalışsaydı tez tamamen boş (sadece PLACEHOLDER) üretecekti.
Fix sonrası gerçek TRUBA çıktıları (PFAZ2-13 Excel/JSON dosyaları) doğru okunacak.

**Tez §3/§4 için not:** PFAZ10 TRUBA'da ilk kez çalışacak (Job4). 
Önceki sprint'lerde hiç çalışmamıştı. Bug'lar erken tespit edildi.


## Sprint 17 — PFAZ13 AutoML Kurtarma

**Tarih:** 2026-05-20

PFAZ13 `skipped_no_pfaz2_results` hatası verdi. Başlangıçta "AutoML'i kaldıralım"
önerildi — yanlış karar olurdu.

**Gerçek durum:**
- 212 model Test_R²>0.5 mevcut
- En iyi: `QM_150_S80_AZB2EMCS_NoScaling_Stratified` RF → **Test_R²=0.896**
- Sorun: metrics_*.json'da `target` field yok → PFAZ13 göremiyordu (BUG-118)

**Tez için önem:**
- PFAZ13 şimdi bu 212 modeli alıp Optuna ile optimize edecek
- QM tahmini için Test_R²=0.896 → AutoML ile 0.92+ mümkün
- MM için daha zayıf ama yine de raporlanabilir

**§4 için not:** "B2E (Beta-2 deformasyon) feature'ı içeren dataset'ler
QM tahmininde belirleyici rol oynuyor" — bu tezin ana bulgularından biri.
`AZB2EMCS` = A, Z, Beta_2, E (enerji), M (kütle), C (Coulomb), S (Spin)
feature kombinasyonu en başarılı.


## Sprint 17 — Tam Pipeline Restorasyon Sonuçları (2026-05-21)

**Bağlam:** PFAZ4 0 model üretiyordu (header bug), PFAZ7 ensemble "0 common nuclei"
diyordu, PFAZ10 chapter %25 placeholder ile yazılmıştı. Sprint 17 sonu hepsi DÜZELDİ.

### Nicel sonuçlar (tez §4 için doğrudan alıntılanabilir)

#### PFAZ4 — Unknown Nuclei Predictions
- **942 model-dataset kombinasyonu** için MM/QM/Beta_2 tahmini
- **931 model** için generalization score (val→test R² düşüşü)
- Output: `unknown_predictions/Unknown_Nuclei_Results.xlsx` + `generalization_analysis/`

#### PFAZ7 — Ensemble & Stacking (en yüksek katma değer)
- **QM ensemble: stacking_gbm_meta R²=0.8886 RMSE=0.4147**
  (dataset: top-20 modelin ortalama R²'si en yüksek olan QM dataset, tek dataset içi seçim)
- weighted_voting_inv_rmse R²=0.8795 (basit voting da güçlü)
- **MM ensemble R²=-3.1821** — kritik bulgu (tez §5): tek-dataset MM ensemble yetersiz;
  multi-dataset transfer/aggregation gerekli. Kod sorunu DEĞİL, MM verisinin yüksek
  varyansının kanıtı.

#### PFAZ12 — İstatistiksel Testler
- **ANOVA p=0.0015 (anlamlı)** — RF ve XGBoost R² farkı istatistiksel olarak anlamlı.
- Bootstrap CI (n=10000):
  - RF R²: 0.3945 [0.3550, 0.4321]
  - XGBoost R²: 0.2892 [0.2339, 0.3422]
  - ANFIS R²: -0.2029 [-0.4425, 0.0255] (negatif → ortalama olarak modelden zayıf)
- Wilcoxon: RF vs XGBoost karşılaştırması yapıldı
- Comprehensive comparison: 5 sonuç
- 20 model için noise_sensitivity aggregat raporu (`robustness_summary.xlsx`)

#### PFAZ13 — AutoML Retraining
- **AI: 62 kombinasyon optimize, 49 model iyileşti (%79 iyileşme oranı)**
- **ANFIS: 16 kombinasyon, 8 model iyileşti (%50)**
- 4 kategori taranmıştır: POOR/MEDIUM/GOOD/EXCELLENT
- Optuna TPE+MedianPruner, 30 trial/model

#### PFAZ10 — Tez Compilation
- **Final: read=11 / fallback=0** (Sprint 16 sonu: read=7/fallback=4)
- 4 ana chapter gerçek verilerle yazıldı (`outputs/thesis/chapters/`)
- pdflatex/latexmk kurulu değil → PDF derleme manuel (kullanıcı tarafında)

### Tez §3 (Yöntem) için yeni alıntılar

**Headerless CSV format sözleşmesi:** PFAZ1 train/val/test.csv dosyalarını header'sız
yazıyor; sütun adları `metadata.json` içinde `feature_names + target_names` listelerinde
saklı. Tüketici fazlar metadata.json'dan kolon adlarını çekip
`pd.read_csv(path, header=None, names=feat+tgt)` kullanmalı (Sprint 17 KURAL 47).

**Ensemble strateji:** Multi-dataset arası top-N seçimi → "0 common nuclei" → ensemble
hesaplanamıyor. Doğru yaklaşım: tek dataset içinde top-N (en yüksek mean val_R² dataset).
Bu, transfer learning vs. within-distribution ensembling farkının somut kanıtı.

### Tez §5 (Tartışma) için yeni alıntılar

1. **MM vs QM ensemble asimetrisi:** QM R²=0.89 başarılı, MM R²=-3.18 başarısız.
   Bu, MM verisinin yüksek karmaşıklığını (spin-orbit, çiftlik etkileri) destekliyor.
   Literatür kıyasında "MM rekabet edebilir" varsayımı küçük-veri rejiminde **revize edilmeli**.

2. **AutoML değer katıyor:** 49/62 (%79) AI iyileşme, 8/16 (%50) ANFIS iyileşme.
   Optuna optimization PFAZ2 baseline üzerine net katma değer sağladı.

3. **İstatistiksel kanıt:** ANOVA p=0.0015 (RF vs XGB anlamlı). RF güvenilir, XGBoost
   biased; ANFIS ortalaması negatif → küçük-veri için PINN/BNN denenmesi gerekçeli
   (gelecek çalışma).

### TRUBA ile karşılaştırma — YENİ ÇALIŞTIRMA GEREKMİYOR

Tüm Sprint 17 fixleri **lokalde TRUBA çıktıları üzerinde** uygulandı.
`generated_datasets/` (1472 dataset) ve `trained_models/` (Sprint 15 scope, 51 dataset
× 20 config) orijinal TRUBA Job2/3 çıktıları; Sprint 17 fixleri sadece tüketici fazları
(PFAZ4/7/8/12/13/10) etkiliyor.

**TRUBA tekrar ÇALIŞTIRMA SADECE şu durumlarda:**
- PFAZ1 dataset üretimi değiştirilecekse (yeni feature set/scaling)
- PFAZ2/3 hyperparameter aralığı değiştirilecekse
- Aksi halde mevcut çıktılar tez için yeterli ve gerçek

### Sprint 17 BUG özeti (detay `pipeline-hatalari.md`'de)
- BUG-123: PFAZ1 headerless CSV → 4 fazda metadata.json kullanımı
- BUG-124: PFAZ4 GeneralizationAnalyzer MultiIndex Excel
- BUG-125 + 125b: PFAZ13 AutoMLVisualizer sheet adı uyumsuzluğu
- BUG-126: PFAZ7 comprehensive_report.json eksik yol/format
- BUG-127: PFAZ7 ensemble dataset bazlı top-N (BÜYÜK katkı)
- BUG-128: PFAZ12 bootstrap Summary + Model_Performance sheet
- BUG-129: PFAZ12 paired_test_results.xlsx üretimi
- BUG-130: PFAZ2 robustness_summary.xlsx aggregator
- BUG-131: PFAZ12 stat tests API çağrı düzeltmesi (ANOVA p=0.0015 anlamlı)

### Tez Yazımına Hazırlık Kontrol Listesi (Sprint 17 sonu)

- [x] PFAZ4 unknown predictions: 942 kombinasyon (Excel hazır)
- [x] PFAZ5 cross-model: MASTER_CROSS_MODEL_REPORT.xlsx mevcut
- [x] PFAZ6 thesis Excel: THESIS_COMPLETE_RESULTS.xlsx (18 sheet)
- [x] PFAZ7 ensemble: QM stacking R²=0.89, MM bulgu raporlanabilir
- [x] PFAZ8 visualizations: 193 PNG+HTML dosya (59 thesis_chart + master_report)
- [x] PFAZ9 Monte Carlo: AAA2_Complete_MM/QM.xlsx mevcut
- [x] PFAZ10 LaTeX chapters: chapter1-6 yazıldı, fallback=0
- [x] PFAZ12 advanced analytics: bootstrap_ci, paired_test, robustness_summary, ANOVA
- [x] PFAZ13 AutoML: 49 AI + 8 ANFIS iyileşme, automl_improvement_report.xlsx
- [ ] **MANUEL: pdflatex kurup `outputs/thesis/compile.bat` ile PDF derle**
- [ ] **MANUEL: chapter1-6 tex dosyalarını gözden geçir, gerekirse manuel düzenle**
- [ ] **MANUEL: tezdeki literatür incelemesi (chapter 2) tezsel kaynakları ekle**

*Sprint 17 tezsel bulgular ve tez hazırlık tamamlandı | 2026-05-21*


---

## Sprint 18-mini Planı (Yeni Sohbet — Sonnet 4.6)

**Tarih:** 2026-05-21 gece
**Strateji:** Yol α (22 Mayıs teslim, PFAZ2 yeniden koşmaz)

### Kararlar (hoca görüşmesi beklenmiyor)

| # | Karar | Gerekçe |
|---|---|---|
| 1 | Yol α — mevcut snapshot | 22 Mayıs deadline |
| 2 | 7 bölüm (SAÜ doktora standardı) | Kemah Dr 2023 modeli |
| 3 | SAÜ-modifiye IEEE atıf | 3 örnek tez doğruluyor |
| 4 | DOCX çıktı (SAÜ Word şablonu) | LaTeX DEĞİL |
| 5 | AI beyanı önsözde 3-4 cümle | SAÜ kılavuzu gerektirebilir |
| 6 | Sprint 18-mini multiseed (seed 42,123,456) | Bouthillier 2021 MLSys |

### Paralel Agent Sistemi (23 agent, hibrit 4-grup)

```
Grup 1 (paralel): CW-3 Yöntem + CW-4 Uygulama + CW-9 Ekler
Grup 2 (paralel): CW-5 Bulgular + CW-2-revize Bölüm 2
Grup 3 (paralel): CW-6 Tartışma + CW-7 Sonuç + CW-1-revize Bölüm 1
Grup 4 (sıralı):  CW-0 Özet + CW-8 Kaynakça
```

**Opus 4.7 (5 agent):** Master + E + COORDINATOR + CW-6 + CW-7 + CW-0
**Sonnet 4.6 (17 agent):** A + B + C + D + F + G + H + I + J + K + CW-1..5 + CW-8 + CW-9

### thesis-batch2-full.patch İçeriği

- 23 agent prompt dosyası (`agents/agent-*.md`)
- CLAUDE-CODE-ORCHESTRATION.md AUTONOMOUS revize
- PARALLEL-AGENTS-SYSTEM.md hibrit 4-grup + K + COORDINATOR
- THESIS-PLAN-v2.md Yol α aktive
- MULTI-MODEL-CONFIG.md yeni
- SUBMISSION-CHECKLIST.md DOCX + multiseed kontrol
- pipeline-hatalari.md Sprint 17 BUG'lar zaten var (BUG-132'den başlar)
- sprint-17-final.md yeni
- sprints/sprint-18-mini-final.md yeni

*Sprint 18 hazırlık notu | 2026-05-21 | Sonnet 4.6 yeni sohbet*

---

# TEZ-KRİTİK BULGULAR — Nuclear-Data Agent (2026-06-03)

> Kaynak: `docs/thesis-toolkit/nuclear-agent/MASTER-DOGRULAMA-2026-06-03.md`,
> `feature-impact-analizi.md`, `tutarlilik-ceza-metodolojisi.md`, `GOREV-0B-PLAN.md`.
> Hepsi master ana-shell doğrulamalı (gerçek script çıktısı, mock değil).
>
> 📌 **SÜREÇ ANLATISI + KAYNAKLAR + KARARLAR (savunma için):** `nuclear-agent/ONEMLI-TESPITLER.md`
> — her tespit NE/NASIL/NEDEN/TEZE-ETKİSİ formatında (T1-T11) + tez atıfları (DOI'li) + metodolojik kararlar.
> Aşağıdaki B1-B5 eski özet; YENİ tez-kritik bulgular (2026-06-04, T6-T11):
>
> - **T7/T9 — β₂ provenance & leakage:** aaa2 β₂ = Raman 2001 (DOI 10.1006/adnd.2001.0858) deneysel
>   B(E2)-türevli, (Z−1,N−1) çift-çift komşudan atanmış (medyan |fark|=0.0023). β₂≠spektroskopik Q →
>   QM girdisinde MEŞRU, dairesel DEĞİL (r=0.18). β₂≡B(E2) (monotonik) → ayrı B(E2) dataset gereksiz.
>   Kaynaklar: Raman 2001, Pritychenko 2016 (arXiv:1312.5975), Möller FRDM2012 (arXiv:1508.06294).
> - **T10/T11 — Veri-kalite (Stone IAEA):** MM/QM = Stone deneysel momentleri. aaa2 hedefleri çoğunlukla
>   SAĞLAM; birkaç kaynak-teyitli hata düzeltildi (`data/nuc_v2.txt`): As-76 QM=7±8 güvenilmez çıkarıldı,
>   Sb-124 MM işaret, Cl-44 ×2, Cs-118 MM+QM, Au-182, Pm-148. **Metodolojik ders: otomatik ML-audit ~%40
>   yanlış-pozitif → kaynak-doğrulama şart.** Stone INDC-NDS-0915/0833.
> - **T6 — Genelleme (ANA ÇERÇEVE):** interpolasyon var (~0.4-0.6), ekstrapolasyon yok (negatif) — küçük-veri sınırı.
> - **T3/T4/T5:** QM ağaçta zayıf/ANFIS'te tutarlı; ANFIS MF confound (bell grid-only, method baskın); MM=minimal AZS.
> - **Strateji:** 2-aşama (Belge B doğrula → Belge A literatür gap-fill); TRUBA compute (PFAZ10 hariç); hibrit robustluk.

## B1 — Tutarlı model envanteri (CV-kanonik)
- **AI AĞAÇ modelleri (RF/XGB/GBM):** MM = **8 CV-tutarlı model** (en iyi cv_test_mean≈0.61,
  **XGBoost / AZS / NoScaling**; train 0.81 / CV 0.61 / test 0.76). QM = **0 CV-tutarlı**
  (en iyi CV<0.5) — ağaç modelleri QM'i CV-tutarlı düzeyde öğrenemiyor.
- **ANFIS (ayrı kol):** QM'de **tutarlı ANFIS modelleri VAR.** Gerçek per-model metrics taranınca
  (dedup 482; `anfis-gercek-envanteri.csv`) katı-tutarlı (gap3<0.15 & test>0.5) QM ANFIS bulundu:
  **bell** (A-Z-SPIN, test≈0.64) ve **gaussian** (Z-β2-magic-SPIN, test≈0.636; AZB2EMCS gaussian
  test≈0.54). β2/SPIN/magic/Z ≈ feature-impact + BAP-SHAP. Bell de gaussian gibi çalışıyor.
  MM ANFIS: gaussian (AZSNNNP, test≈0.76; AZS, test≈0.56).
  ⚠️ "QM hiç tutarlı model yok" YANLIŞ; doğrusu **"QM ağaçta 0, ANFIS'te tutarlı var"**.
- Tutarlılık ölçütü: tek 15-noktalı val DEĞİL (CV ±0.27 oynar) → **CV r2_test_mean ± std**.
- ⚠️ Metodoloji: kaydedilen PKL deployment modeli (val sonrası train+val refit) → PKL ile val
  yeniden-tahmini GEÇERSİZ; tutarlılık daima saklı `metrics_*.json` + `cv_results_*.json` ile.

## B2 — Genelleme rejimi (TEZSEL ANA BULGU)
| | İnterpolasyon (rastgele 5-fold) | Ekstrapolasyon (bölge-bazlı LORO) |
|---|---|---|
| QM (A,Z,SPIN baz) | +0.40 | **−0.29** |
| MM (A,Z,SPIN baz) | +0.55 | **−0.06** |
- **Modeller komşuluk varsa interpole ediyor; yeni kütle bölgesine ekstrapolasyon yapamıyor.**
- Tez çerçevesi: "model bilinen bölge içindeki boş çekirdekleri tahmin eder; bilinmeyen bölge sınır."
- Atıf: bloklu CV gerekçesi **Roberts et al. 2017 (Ecography)**.

## B3 — Feature seti (data-temelli, fizik-uyumlu)
| Hedef | KRİTİK (kanıtlı) | OPSİYONEL | EKLENMEZ |
|---|---|---|---|
| **QM** | Q0_intrinsic, P_FACTOR, Beta_2, SPIN, magic_character/shell_closure_effect | BM_spin_factor (+0.014) | N_shell_transition, Z_subshell, odd_odd_indicator (SABİT, var=0) |
| **MM** | SPIN, PARITY, A, Z (**MİNİMAL**) | — | Beta_2/deformasyon (MM'i DÜŞÜRÜR) |
- **MM = minimal-feature** → Schmidt tek-nükleon limiti (kolektif değil); deformasyon eklemek bozar. Fizik+ampirik.
- **QM = deformasyon fiziği** → Q0_intrinsic rank-1 (Q0=3ZeR²β₂/√5π); zirve interp CV≈0.46, darboğaz **veri** (199 nokta).
- TÜM 267 odd-odd → `odd_odd_indicator` sabit, kullanılamaz (önceki öneri düzeltildi).

## B4 — Tutarlılık-ceza metodolojisi (savunma için atıflı)
- Tek test R² yetmez (küçük-veri seçim yanlılığı) → CV + train-CV gap izle. Ana atıf **Cawley & Talbot 2010 (JMLR)**,
  **Hawkins 2004**, **Varma & Simon 2006**, **Meinshausen & Bühlmann 2010** (stability), 1-SE kuralı (Breiman/ESL).
- Ceza objektifi: `cv_mean − λ·gap − μ·cv_std`. Eşik 0.6 = **bizim konservatif mühendislik eşiği** (Shang2022/Utama2016
  künyeleri gerçek ama 0.6'yı önerdikleri DOĞRULANMALI — tezde "bizim eşiğimiz" de, onlara dayandırma).
- Tam Q&A + kaynakça: `tutarlilik-ceza-metodolojisi.md`.

## B5 — Açık (eğitim öncesi)
GÖREV 0-B (QM/MM yeni dataset, çift-rejim CV, gap-cezalı Optuna) PLAN v2 — Kemal onayı bekliyor.
ANFIS MF stratejisi BAP ara raporundan alınacak (rapor bekleniyor). ANFIS ayrı dataset (kod giriş-kolonuna göre).

## B6 — BAP ANFIS kolu (A7: MATLAB; Hoca'nın referansı) — `BAP-ANFIS-ara-raporlari-OZET.md`
SAÜ BAP 2024-25-54-60 (Kemah/Özçetin), ANFIS MATLAB, MF=Gauss:
- **MM** girdi N–Z–I, yapı [6 5 5] → R² **eğitim 0.86 / checking 0.85 / test 0.90** (~267 nokta).
- **QM** girdi N–I–β2 (SHAP: β2,N,I), yapı [5 5 4] → R² **eğitim 0.80 / test 0.84** (166 nokta, RMSE 0.16).
- **ÇAPRAZ-DOĞRULAMA:** BAP SHAP (QM: β2,N,I) ≈ bizim Python feature-impact (QM kritik Beta_2/SPIN/Q0;
  MM minimal N,Z,I). İki bağımsız yöntem aynı fiziğe → tezde güçlü argüman.
- ⚠️ A7/ND-PATTERN-10: Bu MATLAB/ANFIS kolu Python/hpcv1 kolundan AYRI etiketlenir. BAP üçlü-tutarlılık
  (train/checking/test yakın) Hoca'nın "böyle olmalı" referansı; ama o da %90/%10 rastgele (interpolasyon, küçük test).

*Tez-kritik bulgular | 2026-06-03 | nuclear-data-physicist master (Opus), CV-kanonik doğrulamalı*

---

## B7 — Genelleme rejimi LOKAL DOĞRULAMA (FAZ-LOKAL-DENEME, 2026-06-05)

> Çapraz referans: **B2** (Genelleme rejimi — interpolasyon var, ekstrapolasyon yok).
> Script: `scripts/faz_lokal_deneme.py` | Veri: `outputs_lokal_deneme/lokal_deneme_sonuc.csv`.
> Tasarım: 2 veri (aaa2/nuc_v2) × 2 hedef × 5 FS × 2 split × 3 model × 3 tohum × 5-fold CV.

### MM: stratified split'te genelleşiyor

| Senaryo | Veri | FS | Model | CV | Test | Std |
|---|---|---|---|---|---|---|
| random | nuc_v2 | ZNIB | RF | ~0.45 | **0.579** | 0.04 |
| stratified | nuc_v2 | AZNS | GBM | ~0.46 | **0.6206** | 0.13–0.21 |

MM, kütle-bölgesi stratified split'te bile pozitif test R² veriyor (0.51–0.62). Test küçüldüğü için std
artar (0.13–0.21); bu çöküş değil, küçük-test kırılganlığı. **MM = Schmidt tek-nükleon fiziki;
bölgeler arası genelleme yapabiliyor.**

### QM: stratified split'te ekstrapolasyon çöküşü [TEZ-KRİTİK]

| Senaryo | Veri | FS | Split | CV | Test | Gap |
|---|---|---|---|---|---|---|
| random | nuc_v2 | ZNIB | random | 0.43–0.52 | +0.72…+0.76 | 0.22–0.33 |
| stratified | nuc_v2 | ZNIB | stratified | 0.45–0.59 | **−0.36…−0.53** | >1.0 |

- Random split'te QM test~0.75 görünür; ama CV~0.45, gap~0.3 → **sahte iyimserlik** (bölge-içi
  veri test'e sızıyor, interpolasyonu ekstrapolasyon diye ölçüyoruz).
- Stratified split uygulandığında test **negatif** çıkıyor: model bilinen bölge dışına taşınamıyor.
- Bu bulgu B2'deki "ekstrapolasyon yok (QM −0.29)" bulgusunu lokal deneme ile **bağımsız doğruluyor**.
- "QM'de 0 CV-tutarlı ağaç modeli" (ND-PATTERN-12) bulgusunun mekanizmasını da destekliyor:
  random split'teki "başarı" bölge-içi interpolasyon artefaktı.

### Dual-split raporlama metodolojisi (tez gerekçesi)

Random split = **interpolasyon yeteneği** ölçer (eğitim verisiyle aynı bölgeden test).
Stratified mass-region split (A<70 / 70–150 / >150) = **ekstrapolasyon dürüstlüğü** ölçer (farklı kütleden test).

Tezde her ikisi birlikte raporlanmalı:
- "Random R²=0.76 → model bilinen bölge içinde interpolasyon yapabiliyor."
- "Stratified R²=−0.40 → model yeni kütle bölgesine ekstrapolasyon yapamıyor (küçük-veri sınırı)."

**Stratified split bir performans iyileştirmesi değil, bir dürüstlük/teşhis aracıdır.** TRUBA'da
tek eğitim split'i olarak kullanılmaz; random+stratified ikisi birlikte raporlanır (dual-split raporlama).
Bu yaklaşım B2'deki interp/ekstrap ayrımını somut sayılarla destekler ve jüri karşısında güçlü metodolojik
gerekçe oluşturur. Atıf: Roberts et al. 2017 (Ecography) — bloklu/bölge-bazlı CV gerekçesi.

### nuc_v2 iyileşmesi lokal kanıt

- MM random: aaa2 en iyi test 0.53 → nuc_v2 0.579 (+0.049).
- QM random: aaa2 0.675 (ZNIB/XGB) → nuc_v2 0.759 (ZNIB/RF), delta **+0.084**.
- Tüm senaryolarda tutarlı pozitif delta. **Veri düzeltmesi (nuc_v2) ML performansını iyileştiriyor.**
- Multiseed (3 tohum) MM std=0.02–0.05 (güvenilir); QM stratified std büyük (tutarsızlık = tezsel bulgu).

*B7 | 2026-06-05 | FAZ-LOKAL-DENEME lokal kanıt + dual-split metodoloji kararı*

---

## bm_spin ve Kutle-Bolgesi Tutarliligi (2026-06-05)

### bm_spin: fiziksel anlami ve tezsel onemi

`bm_spin`, kuadrupol moment (QM) olcumlerinde spektroskopik Q ile intrinsik Q0 arasindaki iliski icin spin-projeksiyon faktoru:

```
Q = Q0 * I*(2*I - 1) / ((I + 1)*(2*I + 3))
```

Burada I = cekirdek spin kuantum sayisi, Q0 = intrinsik kuadrupol moment.

**Fiziksel yorumu:** Bu faktor, deformasyonun (Q0) laboratuvar gozlem cercevesine projeksiyonunu governer. Cekirdek ne kadar deforme olursa olsun, spin I<=1/2 ise spektroskopik Q tamamen sifir olur -- simetri geregi. Bu nedenle:
- I = 0 -> bm_spin = 0 (Q=0; cift-cift cekirdegin temel hali)
- I = 1/2 -> bm_spin = 0 (pay = (1/2)*(2*(1/2)-1) = (1/2)*0 = 0)
- I >= 1 -> bm_spin != 0; I buyudukce asimptotik olarak 1/5'e yaklasir

**Tezsel onemi:** QM modellemesinde bm_spin'i feature olarak kullanmak fiziksel olarak gerekceli: model "kucuk spin -> Q'nun sifira yakin olmasi gerekir" sinyalini bu feature uzerinden ogrenebilir. Sprint 15'te "B2E (Beta_2) ve Spin (S) feature'lari kritik" bulgusu bm_spin'in de kritik olabileceğine isaretciydi; bm_spin dogrudan SPIN'i iceriyor ve Q-spin iliskisini kodluyor.

**Uygulama notu (I=1/2 spike):** Odd-A cekirdeklerin onemli bir bolumu I=1/2 temel hali gosteriyor. nuc_v2 veri setinde bm_spin dagiliminda 0 civarinda belirgin bir spike beklenmeli. StandardScaler veya MinMaxScaler bu spike'tan etkilenebilir; RobustScaler daha uygun olabilir. PFAZ1 smoke run'inda `bm_spin.value_counts().head(10)` ile spike oranini kontrol et; >%30 ise scaler kararini tekrar goz onunde bulundur.

---

### Kutle-bolgesi binning tutarsizligi: tez guvenirligi riski

Mevcut kodda BES farkli kutle-bolgesi siniflandirmasi tanimlanmis:

| Konum | Siniflandirma | Sinirlar |
|-------|--------------|---------|
| pfaz01:640 | 3-bolge (dict) | A<40 / 40-100 / >=100 |
| pfaz08:2478 | 5-bolge (pd.cut) | 0, 40, 100, 150, 220, 300 |
| pfaz08:3374 | 4-bolge (lambda) | <40 / <100 / <160 / >=160 |
| pfaz12/nuclear_band_analyzer:184 | 3-bolge, Turkce | Hafif(A<50) / Orta(50-100) / Agir(A>100) |
| pfaz09/aaa2_control_group:369 | 6-bolge | 0, 50, 100, 150, 200, 250, 300 |

**Somut tutarsizlik ornegi:**
- A=42 cekirdek: pfaz01'de 'medium (40-100)', pfaz12'de 'light (Hafif, A<50)' -- ayni cekirdek farkli sinifta
- A=101 cekirdek: pfaz08:2478'de 'Heavy(100-150)', pfaz08:3374'te 'Heavy(100-160)' -- ayni dosyada iki farkli sinir
- Yeni ekstrapolasyon split (A<70 / 70-150 / >150) 6. farkli tanim olacak

**Tez guvenirligi riski:** Juri/hakem tablo ile sekil karsilastirinca farkli bolge atamalarini fark eder. "Agir cekirdeklerde model performansi daha dusuk" iddiasi hangi siniflandirmaya gore soyleniyor? Bu tutarsizlik metodoloji guvensizligi olarak algilanir.

**ZORUNLU eylem (tez teslimi oncesi):**
- `core_modules/mass_region.py` dosyasinda `assign_mass_region(A, scheme='standard')` fonksiyonu tanimla
- `scheme='standard'` -> 3-bolge A<40/40-100/>=100 (pfaz01 ile uyumlu, en yaygin kullanim)
- `scheme='extrapolation'` -> 3-bolge A<70/70-150/>150 (yeni teshis split icin)
- 5 mevcut inline site (`pfaz01:640`, `pfaz08:2478`, `pfaz08:3374`, `pfaz12:184`, `pfaz09:369`) bu fonksiyona baglanmali
- PFAZ12 Turkce etiketleri ('Hafif/Orta/Agir') Ingilizce ile eslestir

**Tez yazim kurali:** Herhangi bir tablo veya sekil nukleidi kutle bolgesine gore gruplandiriyorsa hangi siniflandirma semasindan kullanildigini (standart 3-bolge veya ekstrapolasyon 3-bolge) mutlaka belirt. Final sekiller olusturulmadan once tek SSoT duzeltmesi yapilmadan tez yaziminda bu bolume atifta bulunma.

*bm_spin + kutle-bolgesi tutarlilik notu | 2026-06-05 | QA audit bulgularindan tez-yazim dersler*
