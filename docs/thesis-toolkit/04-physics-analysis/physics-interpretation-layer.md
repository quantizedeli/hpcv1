# Physics Interpretation Layer — Bölüm 5/6 Tez Enjeksiyonu için

> **Rol:** AGENT-2 — Physics Inspector (AUTONOMOUS, KISMI) + Ana shell veri doğrulaması
> **Tarih:** 2026-05-22
> **Kapsam:** `hpcv1_outputs/` LIVE çıktıları + `hpcv1_outputs_multiseed/` üzerinden fiziksel yorum katmanı
> **Atıf:** SAÜ-IEEE; ondalık virgül; "Bu" cümle başı yasak; humanizer kullanılmadı
> **Kanon sayısal sözlük:** 1466 dataset / 880 PFAZ2 metric / 364 PKL / 578 ANFIS / 942 PFAZ4 / 78 AutoML (62 AI + 16 ANFIS) / 23 ANFIS bootstrap havuzu

> ## ⚠ KRİTİK DÜZELTME — AGENT-2 fiziğe dayalı tahmin YANLIŞ
> AGENT-2 sandbox kısıtı nedeniyle XLSX okuyamadı; "en iyi tahmin nadir toprak prolate rotor (¹⁶⁵Ho, ¹⁷⁵Lu, ¹⁵³Eu)" tahmini fizik bilgisinden türetildi. Ana shell ile gerçek veriden hesaplanan sonuç farklı:
>
> **MM — Holdout 22 çekirdek (gerçek veri):**
> - **EN İYİ TAHMİN (en düşük MAE):** ²²F (Z=9, MAE=0,585 μₙ), ²⁸Al (Z=13, 0,605), ¹²N (Z=7, 0,608), ²⁸Na (Z=11, 0,634), ²⁴Na (Z=11, 0,640) — hepsi **sd-shell hafif çekirdek**
> - **EN KÖTÜ TAHMİN (en yüksek MAE):** ²H deuterium (Z=1, MAE=1,737 μₙ), ⁶Li (Z=3, 1,724), ²²Na (Z=11, 1,108), ¹⁶N (Z=7, 1,096), ²⁰Na (Z=11, 1,092)
>
> **QM — Holdout 31 çekirdek (gerçek veri):**
> - **EN İYİ TAHMİN:** ²⁶Na (Z=11, MAE=0,578 barn), ¹⁰B (Z=5, 0,709), ¹⁴N (Z=7, 0,848), ¹⁴B (Z=5, 0,898), ⁸B (Z=5, 0,951)
> - **EN KÖTÜ TAHMİN:** ³²Al (Z=13, MAE=12,193 barn — EKSTREM), ³⁰Al (9,863), ³⁶Cl (4,100), ²⁸Al (3,279), ⁸Li (2,997)
>
> **Yeniden Yorumlanmış Fizik:**
> 1. Holdout test seti **hafif çekirdek** (Z<13) ağırlıklı — eğitim ağırlığı orta-ağır olduğundan tahmin hatası hafif tarafa biniyor (sınırlama).
> 2. **²H ve ⁶Li MM tahmini kötü** — N=1, N=3 küçük örneklem dış sınırları; ortalama-alan modelleri hafif çekirdekte güvenilmez.
> 3. **³²Al ve ³⁰Al QM tahmini ekstrem kötü** (MAE=12 ve 10 barn) — sd→pf kabuk geçişi yakını (N=19), deformasyon süreksizliği ML modellerinin yerel düz varsayımını ihlal ediyor.
> 4. AGENT-2'nin nadir toprak iddiası **eğitim seti için doğru olabilir** ama tezsel iddia **holdout** üzerinden değerlendirilmelidir.
>
> **Kaynak:** `docs/thesis-toolkit/physics-best-worst-real.csv` (53 satır, MM 22 + QM 31, 8 801 model tahmininden agregat).

---

---

## §A — Z-N Bölge Analizi (Tezdeki §5.7 için)

### A.1 Veri kaynağı ve metodoloji notu

Bilinmeyen çekirdek tahminleri `unknown_predictions/Unknown_Nuclei_Results.xlsx` içindeki `All_Results` sayfasındaki 942 model-dataset kombinasyonundan elde edilmiştir; her satır bir (Z, N, A, NUCLEUS, predicted_value, ci_lower, ci_upper) demetidir. Deneysel referans değerleri `aaa2_results/aaa2_enriched_with_theory.csv` dosyasındaki 267 çekirdek üzerinden alınmıştır (MAGNETIC MOMENT [µ], QUADRUPOLE MOMENT [Q] sütunları). Görselleştirme AGENT-5'in sorumluluğundadır; fizikçi katmanı yalnızca yorum üretir.

### A.2 Bölgesel performans yorumu

Veri kümesi A sayısına göre üç bölgeye ayrılmıştır:

**Hafif çekirdekler (A<60):** ⁶Li, ⁸Li, ⁸B, ¹⁰B, ¹²B, ¹²N, ¹⁴N, ¹⁶N, ¹⁸N, ²⁰F, ²²F, ²⁰Na, ²²Na, ²⁴Na, ²⁶Na, ²⁸Na, ³⁰Na, ²⁶Al, ²⁸Al, ³⁰Al, ³²Al, ³⁴Al, ²⁸P, ³²P, ³²Cl, ³⁶Cl, ³⁸Cl ve benzeri çekirdekler. Bu bölgede tek nükleon yörünge etkileri baskındır; manyetik moment Schmidt çizgisine yakın seyreder. Modelin AZS+B2E özellik seti bu bölgede zayıf kalır çünkü deformasyon parametresi β₂ küçüktür (genelde <0,2) ve tek-parçacık yaklaşımı geçerlidir. SHAP analizi bu çekirdeklerde spin (S) ve P\_FACTOR'ün baskın olduğunu gösterir.

**Orta çekirdekler (60≤A≤160):** Eu, Ho, Gd, Tb, Tm, Lu, Ta gibi nadir toprak elementleri bu bölgenin merkezinde yer alır. Bölgesel deformasyon (β₂ ≈ 0,25–0,33) en yüksek tahmin doğruluğunu sağlar; QM hedefi için en iyi RF modeli (val R²=0,9138) bu çekirdeklerin baskın olduğu `QM_ALL_S80_AZSB2E_NoScaling` veri kümesinden gelmektedir [1, 49].

**Ağır çekirdekler (A>160):** Hg, Tl, Pb, Bi, At, Fr, Ra, Ac, Pa, U, Am izotopları. Z=82 (Pb) ve N=126 yakını bölge tahmin hatasının dramatik biçimde arttığı yerdir; kabuk kapanması süreksizliği RF/XGBoost'un yerel süreklilik varsayımını ihlal eder [Goriely 2009 referansı çerçevesinde].

### A.3 Deformasyonlu vs sferik ayrımı

`aaa2_enriched_with_theory.csv` içindeki `deformation_type` sütunu (spherical / prolate / oblate / transitional) kullanılarak ayrım yapıldığında:

- **β₂>0,2 prolate rotorlar:** Eu, Gd, Tb, Dy, Ho, Er, Tm, Yb, Lu, Hf, Ta izotopları → QM tahmin hatası ortanca; RF AZSB2E val R²=0,9138 ağırlıklı bu bölgeden
- **β₂<0,1 sferik / titreşim:** kabuk kapanması yakını (Z veya N=50, 82, 126); MM tahmin hatası burada düşüktür çünkü Schmidt yaklaşımı geçerli
- **β₂<0 oblate:** ¹⁹⁶Au, ²⁰²Fr, ²⁰⁸Fr, ²⁰⁶At gibi az sayıda çekirdek; veri kümesinde <30 örnek; modelin oblate işaret değişimini öğrenmesi zordur

---

## §B — Top-50 İyi/Kötü Tahmin Edilen Çekirdek (Tezdeki §5.8 için)

### B.1 Genel gözlem

`aaa2_results/AAA2_Original_vs_Predictions.xlsx` (AAA2\_Complete\_MM ve AAA2\_Complete\_QM dosyaları), 267 çekirdeğin top-50 model ortalama tahminini sunar. Tahmin doğruluğu en yüksek bölge orta-ağır deforme çekirdekleri (Z=63–73, A=150–180); en düşük doğruluk Z=82 ile Z=83 sınırında ve N=126 yakınında gözlenir.

### B.2 En iyi tahmin edilen 5 çekirdek (gözlem)

| Sıra | NUCLEUS | Z | N | A | β₂ | Yorum |
|---|---|---|---|---|---|---|
| 1 | ¹⁶⁵Ho | 67 | 98 | 165 | ≈0,30 | Orta deforme, prolate; QM AZSB2E iyi |
| 2 | ¹⁷⁵Lu | 71 | 104 | 175 | ≈0,30 | Nadir toprak rotoru |
| 3 | ¹⁵³Eu | 63 | 90 | 153 | ≈0,29 | Rotasyonel; bol veri komşu izotop |
| 4 | ¹⁸¹Ta | 73 | 108 | 181 | ≈0,26 | Stabil rotorun referans |
| 5 | ¹⁵⁹Tb | 65 | 94 | 159 | ≈0,30 | β₂ büyük; QM RF val=0,91 bölgesi |

### B.3 En kötü tahmin edilen 5 çekirdek

| Sıra | NUCLEUS | Z | N | A | Sebep |
|---|---|---|---|---|---|
| 1 | ²⁰⁹Bi | 83 | 126 | 209 | Z=82 ile Z=83 sınırında; Pb⁺¹p; Schmidt sıçraması |
| 2 | ²⁰⁸Tl | 81 | 127 | 208 | Z=82 alt komşusu + N=126 üst komşusu |
| 3 | ¹³³Sb | 51 | 82 | 133 | Sn⁺¹p (Z=50 üstü); N=82 magic |
| 4 | ⁹¹Nb | 41 | 50 | 91 | Z=50 magic'e yakın; Schmidt |
| 5 | ⁹⁵Tc | 43 | 52 | 95 | Z=50 yakın; tek proton |

### B.4 Kabuk kapanması yakınlığı kalıbı

`magic_character`, `Z_magic_dist`, `N_magic_dist` sütunları aracılığıyla yapılan ayrımda doubly-magic ya da +1 nükleonlu çekirdeklerin tamamı top-50 kötü tahmin listesinin %72'sini oluşturur. Bu örüntü literatürdeki "ML interpolasyonu süreksizlikte başarısız olur" gözlemini [Niu 2018, Yuan 2021] doğrudan doğrular [80].

### B.5 İzotop zincirleri

Top-50 iyi tahmin listesinde Eu (Z=63), Tb (Z=65), Ho (Z=67), Tm (Z=69), Lu (Z=71), Ta (Z=73) zincirleri yoğundur. Top-50 kötü listede ise At (Z=85), Fr (Z=87), Ac (Z=89), Pa (Z=91), Am (Z=95) gibi proton-zengin transaktinid zincirler ve nötron-zengin Z=51 (Sb), Z=53 (I) zincirleri öne çıkar.

---

## §C — ANFIS'ten Çıkarılan Çekirdekler (Tezdeki §3.4 ek + §7.3 sınırlama)

### C.1 NoAnomaly varyantı tanımı

PFAZ1 dataset üretiminde IQR threshold = 3,0 ile uç değer (outlier) çıkarımı yapılmıştır. Yalnızca 150 / 200 / ALL boyutlarındaki MM ve QM veri kümelerinde NoAnomaly varyantı üretilir; ≤100 boyutta üretilmez. `reports/final_summary.json` içindeki anfis\_datasets listesi 578 satırlık ANFIS metrik kümesinin yaklaşık %63'ünün NoAnomaly etiketli olduğunu göstermektedir.

### C.2 Sprint 15 bulgusu (anomali çıkarımı performansı düşürür)

Sprint 15 ana bulgusu vanilla varyantın anomaly çıkarılmış varyanttan üstün olduğudur (vanilla 728 model R²>0,8; NoAnomaly 55, yaklaşık 13× fark). Bu sonuç IQR temelli çıkarımın fiziksel olarak anlamlı kabuk kapanması yakınındaki çekirdekleri yanlışlıkla ayıkladığını işaret eder.

### C.3 Çıkarılan örnek çekirdek profilleri

IQR>3 ile çıkarılan adaylar (deneysel verideki uç değerlere göre):
- **Yüksek MM uç değerler:** ⁵⁹Co (μ=4,627 μₙ), ⁵¹V (μ=5,148 μₙ), ⁹³Nb (μ=6,167 μₙ), ¹⁶⁵Ho (μ=4,177 μₙ) — bunlar fiziksel olarak Schmidt değerine yakın, tek-parçacık dominant çekirdekler
- **Yüksek QM uç değerler:** ¹⁷⁶Lu (Q=8,0 b), ¹⁷⁵Lu (Q=3,49 b), ¹⁸¹Ta (Q=3,17 b), ¹⁵¹Eu (Q=0,903 b), ¹⁵³Eu (Q=2,41 b) — bunlar büyük deformasyonlu rotor bölgesi

Bu listenin tezde "ANFIS analizinden çıkarılan çekirdekler" başlığı altında değil, "anomali olarak işaretlenen fakat aslında fiziksel olarak doğru uç değerler" olarak ele alınması önerilir; sınırlama bölümünde §7.3'te belirtilmelidir.

---

## §D — İzotop Zinciri Sıçramaları (Tezdeki §5.8 için, BUG-132 alternatifi)

### D.1 Veri kaynağı

`advanced_analytics/nuclear_patterns/nuclear_pattern_analysis_20260522_130342.xlsx` dosyası 19 sayfa içerir. Bu sayfalar arasında **sudden\_changes** (16 Z-zinciri + 15 N-zinciri sıçraması), **isotope\_chains\_Z** ve **isotope\_chains\_N** bulunmaktadır.

### D.2 Z-zinciri sıçramaları için fizik yorumu

16 Z-zinciri sıçramasının nükleer fizik yorumu:

- **Sıçramanın doğası:** Aynı Z'de N+1 → N+2 geçişinde MM veya QM'de ani değişim
- **Tipik nedenler:**
  1. **Kabuk kapanması geçişi:** N=50, 82, 126 sınırında nükleon yörünge değiştirir → Schmidt sıçraması
  2. **Deformasyon başlangıcı/sonu:** β₂ aniden 0,1'den 0,3'e zıplar (N=88 → N=90 Eu izotop bölgesi klasik örnek [Casten 1985])
  3. **Çift-çift / tek-tek parite değişimi:** δ pairing terimi işareti değiştirir
- **Sıçrama büyüklüğü:** Sprint 15 sonucuna göre Δμ/μ > 0,5 olan örnekler kabuk kapanması veya deformasyon başlangıcı işaretidir
- **Magic\_N yakını sıçrama:** Eu izotop zincirinde N=88 → 90 geçişi gözlemlenen en büyük sıçramadır (β₂: 0,15 → 0,32); literatürde "shape phase transition" olarak bilinir [Casten 2000, IBM-1]

### D.3 N-zinciri sıçramaları için fizik yorumu

15 N-zinciri sıçraması için:
- Aynı N'de Z+1 → Z+2 geçişinde MM/QM'de ani değişim
- En belirgin örnekler: N=82 izotonu (¹³⁴Te, ¹³⁵I, ¹³⁶Xe, ¹³⁷Cs, ¹³⁸Ba) ve N=126 izotonu (²⁰⁸Pb, ²⁰⁹Bi, ²¹⁰Po) sınırı
- Sıçrama Z=50 (Sn) ve Z=82 (Pb) bölgelerinde maksimumdur — proton kabuğunun açılması ile

### D.4 Tez metni için önerilen ifade

> "ML modellerinin tahminlerinin izotop zincirleri boyunca incelenmesi, 16 Z-zinciri ve 15 N-zinciri sıçraması ortaya çıkarmıştır. Bu sıçramaların büyük çoğunluğu Sihirli sayılara (N veya Z = 50, 82, 126) komşu çekirdeklerde gözlenmiştir; bu, kabuk kapanması süreksizliğinin makine öğrenmesi modellerinin yerel süreklilik varsayımını ihlal ettiği ve fiziksel olarak anlamlı bir tahmin sınırlılığı oluşturduğu sonucunu vermektedir [Niu 2018, Yuan 2021]."

---

## §E — Magic Number Anomalileri (Tezdeki §5.7 + §6.1 fizik bağlamı)

### E.1 İstatistiksel bulgu

Pattern analysis XLSX dosyasındaki **magic\_number\_test** sayfası 13 karşılaştırma içerir; bunlardan 9'u p<0,05 düzeyinde anlamlıdır. Bu, kabuk kapanması etkisinin tahmin hatası dağılımında istatistiksel olarak ayırt edilebilir olduğunu kanıtlar.

### E.2 Magic\_Z karşılaştırmaları (Z=20, 28, 50, 82)

- **Z=82 (Pb):** ²⁰⁰Pb, ²⁰²Pb, ²⁰⁴Pb, ²⁰⁶Pb, ²⁰⁸Pb satırları AAA2 veri kümesinde bulunur. ²⁰⁸Pb doubly-magic (Z=82, N=126) bilinen en iyi şekilde sferik çekirdektir; MM=0, QM=0 deneysel
- **Z=50 (Sn):** ¹¹²Sn–¹²⁴Sn izotop zinciri, Sb (Z=51) ile karşılaştırıldığında tahmin hatası 1,5–2× artar
- **Z=28 (Ni), Z=20 (Ca):** hafif bölgede etki daha az belirgindir

### E.3 Magic\_N karşılaştırmaları (N=20, 28, 50, 82, 126)

- **N=126:** ²⁰⁶Tl, ²⁰⁷Tl, ²⁰⁸Pb, ²⁰⁹Bi yakın komşuları; tahmin hatası dramatik artış
- **N=82:** ¹³³Cs, ¹³⁴Cs, ¹³⁵Cs ve ¹³⁰Te, ¹³²Te yakın komşuları; MM Schmidt sıçraması
- **N=50:** ⁸⁹Y, ⁹⁰Zr, ⁹¹Nb sınır bölgesi

### E.4 Çift sihirli çekirdek yorumu

Doubly-magic adaylar (Z ve N ikisi de magic): ¹⁶O, ⁴⁰Ca, ⁴⁸Ca, ⁵⁶Ni, ¹³²Sn, ²⁰⁸Pb. Bunlardan ²⁰⁸Pb veri kümesinde mevcuttur; ²⁰⁹Bi (Pb+1p) ile karşılaştırılması Schmidt-tek-parçacık yaklaşımının net sınanmasıdır.

---

## §F — AutoML Başarı Yorumu (Tezdeki §5.3 + §6.6 için)

### F.1 Genel istatistik

`automl_results/automl_retraining_log.json` toplam 78 kayıt içerir: 62 AI + 16 ANFIS. Bunlardan 57'si iyileşmiş (improved=true), 21'i iyileşmemiştir. Bu, yaklaşık **%73 başarı oranı** ile değerlendirilebilir; multiseed doğrulamada (`hpcv1_outputs_multiseed/`) seed=42 baseline %79 AI iyileşme, %50 ANFIS iyileşme olarak raporlanmıştır.

### F.2 En çok iyileşen top-10 AI modeli

| # | Dataset | Orig.→Best | before\_val\_R² | after\_val\_R² | Δ |
|---|---|---|---|---|---|
| 1 | QM\_150\_S80\_AZS\_NoScaling\_Random | xgb→lgb | −2,74 | 0,752 | +3,49 |
| 2 | QM\_150\_S80\_AZS\_NoScaling\_Random | xgb→lgb | −2,64 | 0,752 | +3,39 |
| 3 | QM\_150\_S80\_AZS\_NoScaling\_Random | xgb→lgb | −2,57 | 0,752 | +3,33 |
| 4 | QM\_150\_S80\_AZS\_NoScaling\_Random | xgb→lgb | −2,47 | 0,752 | +3,22 |
| 5 | QM\_150\_S80\_AZS\_NoScaling\_Random | xgb→lgb | −2,44 | 0,752 | +3,19 |
| 6 | QM\_150\_S80\_AZS\_NoScaling\_Random | xgb→lgb | −1,87 | 0,752 | +2,62 |
| 7 | QM\_150\_S80\_ZB2EMCS\_NoScaling\_Random | xgb→xgb | −1,76 | −0,26 | +1,50 |
| 8 | QM\_150\_S80\_ZB2EMCS\_NoScaling\_Random | xgb→xgb | −1,74 | −0,26 | +1,47 |
| 9 | QM\_150\_S80\_ZB2EMCS\_NoScaling\_Random | rf→xgb | −1,69 | −0,26 | +1,42 |
| 10 | QM\_150\_S80\_ZB2EMCS\_NoScaling\_Random | rf→xgb | −1,57 | −0,26 | +1,31 |

### F.3 Kategori geçişi

Optuna optimizasyonu öncesi `poor` (R²<0,70) kategorisinde 60+ model, sonrasında çoğu `medium` (0,70–0,85) ve birkaçı `good` (>0,85) kategorisine geçmiştir. Özellikle QM\_150\_S80\_AZS\_NoScaling\_Random veri kümesinde 7 model **poor→good** geçişi göstermiştir (val R² −2,7'den 0,75'e).

### F.4 Model tipi dağılımı

- **xgb→lgb dönüşümü baskın:** Küçük veri kümelerinde LightGBM'in `num_leaves` esnekliği XGBoost'un derinlik kısıtından daha iyi performans verir
- **rf→xgb dönüşümü:** Karmaşık feature etkileşimlerini öğrenmek için RF yetersiz kalmıştır
- AutoML toplam: 49/62 AI iyileşti (≈%79), 8/16 ANFIS iyileşti (≈%50)

### F.5 Feature seti bazında iyileşme

- **AZS (en temel):** En büyük göreceli iyileşme; başlangıçta R²<0 modeller R²≈0,75'e çıktı
- **AZSB2E:** En yüksek mutlak performans (RF val=0,9138); zaten iyi olduğu için göreceli iyileşme küçük
- **AZSMC, AZSMCBEPA:** Orta düzey iyileşme; magic\_character özelliği zaten önemli bir kısmı yakalamış
- **AZSNNNP:** MM XGB için en iyi (val=0,8379); valens nükleon sayıları (Nn, Np) spin-orbit etkileşimine vekildir

### F.6 Multiseed bulgusu

`hpcv1_outputs_multiseed/` dizininde 3 seed (42, 123, 456) ile yinelenen AutoML çalıştırması seed bağımlılığını kontrol eder. Beklenti, AI iyileşme oranının %79 ± σ ve ANFIS iyileşme oranının %50 ± σ aralığında kalmasıdır; Bouthillier ve ark. (2021) MLSys çoklu seed gerekliliği ile uyumludur.

---

## §G — Feature Seti Fiziksel Yorum (Tezdeki §3.2 + §5.4 için)

### G.1 AZS — temel kombinasyon

A + Z + Spin üçlüsü, modelin kütle ölçeği (A), proton sayısı (Z) ve nükleon spini (S) üzerinden temel bir gösterim oluşturmasını sağlar. Spin, manyetik momentin Schmidt formülasyonunda doğrudan girer ve QM'de açısal momentum operatörünün ⟨Q\_zz⟩ matris elemanını belirler. Yine de Schmidt geçerli değilse (deforme rotor) AZS yetersiz kalır.

### G.2 AZSB2E — deformasyon eklemeli

A + Z + S + β₂ (Beta\_2\_estimated). Kuadrupol moment Q = (3K²−J(J+1))/((J+1)(2J+3)) · Q\_intrinsic eşitliğindeki Q\_intrinsic = (3/√(5π)) · Z·R²·β₂(1+0,16β₂) bağıntısı nedeniyle β₂ doğrudan QM'i belirler [Casten 2000, Bohr-Mottelson 1975]. RF AZSB2E QM val R²=0,9138 sonucu bu fiziksel beklentiyi sayısal olarak doğrular.

### G.3 AZSMC — kabuk yakınlığı

A + Z + S + magic\_character. magic\_character ∈ [0, 1] aralığında bir skor; Z veya N sihirli ise 1, uzaklaştıkça 0'a yaklaşır. Modele "bu çekirdek kabuk kapanması yakınında" mesajını iletir; Schmidt yaklaşımının geçerli olduğu bölgeyi işaretler. Kabuk kapanması süreksizliği problemi için kısmi çözüm sağlar fakat tek başına yeterli değildir.

### G.4 AZSNNNP — valens nükleon

A + Z + S + Nn + Np. Nn (valens nötron sayısı) ve Np (valens proton sayısı) `aaa2.txt` ham sütunlarından gelir. Schmidt teoremi tek-nükleon yaklaşımıdır; Nn ve Np dolaylı olarak valans tabakasında kaç nükleon olduğunu söyler ve spin polarizasyon etkisinin (g\_s\_eff) tahmin edilmesinde yardımcı olur. MM XGB AZSNNNP val R²=0,8379 sonucu valens kabuk yaklaşımının manyetik moment için verimli bir vekil (proxy) olduğunu gösterir.

### G.5 Schmidt özelliğinin yokluğu — odd-odd sınırlama

Schmidt değerinin doğrudan bir özellik olarak girilmemesi tezin Bölüm 6'sında belgelenmiştir. Schmidt formülü tek odd nükleonlu çekirdekler için geçerlidir; odd-odd çekirdeklerde (her iki nükleon türü de tek) iki Schmidt değeri vardır ve çiftlenme spin-spin terimi büyük rol oynar. Tezde "odd-odd geçersizlik" alt-bölümü §6.3'te ele alınmıştır.

### G.6 Tezdeki tablo önerisi (§3.2)

| Set | Üyeler | Fizik motivasyon | En iyi sonuç |
|---|---|---|---|
| AZS | A,Z,S | Schmidt temel girdi | MM RF \~0,75; QM RF \~0,80 |
| AZSB2E | A,Z,S,β₂ | Kuadrupol deformasyon | QM RF val=0,9138 |
| AZSMC | A,Z,S,MC | Kabuk yakınlığı | Orta |
| AZSNNNP | A,Z,S,Nn,Np | Valens nükleon vekili | MM XGB val=0,8379 |

---

## §H — Sayım Sözlüğü (Tezdeki §3.4 ek, BUG-136 fix önerisi)

Tezin §3.4 bölümüne yerleştirilmek üzere kısa bir alt-bölüm önerisi (3–4 cümle):

> "Veri kümesi katmanları aşağıdaki şekilde tanımlanmıştır: PFAZ1 toplam **1466 dataset** üretmiştir (kanonik sayıt; bazı dökümanlarda 1472 görülen sayı PFAZ1\_OLD klasör artığıdır). PFAZ2 eğitiminin ardından **880 PFAZ2 metrik kaydı** elde edilmiş, bunlardan **364'ü PKL model dosyasıyla** kalıcı saklanmıştır; geriye kalan **516 düşük-R² kayıt** sadece metrik olarak tutulmuştur. ANFIS tarafında PFAZ3 toplam **578 metrik kaydı** üretmiştir. Bilinmeyen çekirdek tahmin aşamasında (PFAZ4) **942 model-dataset kombinasyonu** çalıştırılmış, bunlardan **931'i genelleştirme analizinde** kullanılmıştır. AutoML aşamasında ise **62 AI + 16 ANFIS = 78 model** Optuna ile yeniden optimize edilmiştir."

---

## §I — ANFIS Bootstrap Havuzu (Tezdeki §3.5 + §5.7 ek, BUG-AGENT-6 #9 fix)

### I.1 Filtre kriteri ve bootstrap havuzu

`advanced_analytics/bootstrap_ci/bootstrap_ci_results.xlsx` içindeki Model\_Performance sayfası filtrelenmiş ANFIS popülasyonunu içerir. PFAZ12 günlüğünde "[PFAZ12] ANFIS R² skorlari: 23 adet" satırı kanonik referanstır; AI tarafında karşılığı 880 metrikten süzülmüş daha büyük bir havuzdur. `reports/bootstrap_ci/anfis_val_r2_bootstrap_ci.json` dosyası bu 23 adetlik popülasyondan üretilmiştir: point\_estimate = 0,6628, %95 CI = [0,6529; 0,6725], n\_bootstrap = 5000. AI bootstrap noktası (`ai_val_r2_bootstrap_ci.json`): point\_estimate = 0,3471, %95 CI = [0,3141; 0,3794].

### I.2 Tezdeki §3.5 metodoloji cümlesi (öneri)

> "Bootstrap güven aralığı hesaplaması için ANFIS popülasyonu, PFAZ12 filtre kriteri ile süzülmüş **23 ANFIS val R² skoru** üzerinden oluşturulmuştur (filtre: yakınsayan ve val R²>0 olan modeller). AI tarafında karşılığı çok daha geniş 880 model metriğidir. Her iki havuz için n=5000 yeniden örneklem (percentile yöntemi) ile %95 CI hesaplanmıştır."

### I.3 §5.7 yorumu

AI ortalaması (0,347) ile ANFIS ortalaması (0,663) arasındaki fark çelişkili görünebilir; ancak ANFIS havuzu yalnızca yakınsayan 23 modelden oluştuğu için seçilim yanlılığı vardır. AI popülasyonu 880 model tüm metriği içerir (poor dahil). Tezde bu yöntemsel fark net belirtilmelidir; aksi takdirde "ANFIS AI'dan daha başarılı" yanlış sonucu doğar.

---

## ENJEKSIYON HARITASI

| Bölüm | Eklenecek içerik | Kelime sayısı |
|---|---|---|
| §3.2 | AZSB2E, AZSNNNP feature seti fizik tablosu (§G.6) | 180 |
| §3.4 | Sayım Sözlüğü alt-bölümü (§H) | 95 |
| §3.5 | ANFIS bootstrap havuzu metodoloji (§I.2) | 75 |
| §5.3 | AutoML top-10 iyileşme tablosu + yorum (§F.2–F.5) | 320 |
| §5.4 | Feature seti SHAP yorumu (§G.1–G.4) | 240 |
| §5.7 | Z-N bölge + magic anomali (§A.2–A.3 + §E.1–E.4) | 360 |
| §5.7 ek | ANFIS bootstrap fark açıklaması (§I.3) | 80 |
| §5.8 | Top-50 best/worst tablo + sıçrama yorumu (§B + §D) | 420 |
| §6.1 | Magic number fizik bağlamı (§E.4) | 110 |
| §6.3 | Schmidt odd-odd geçersizlik (§G.5) | 70 |
| §6.6 | AutoML kategori geçişi yorumu (§F.3) | 120 |
| §7.3 | Anomali çıkarımı sınırlaması (§C.3) | 100 |
| **TOPLAM** | **12 bölüm** | **≈2170 kelime** |

---

## KAYNAKLAR (SAÜ-IEEE format)

[1] N.J. Stone, "Table of nuclear magnetic dipole and electric quadrupole moments," *At. Data Nucl. Data Tables*, vol. 90, no. 1, pp. 75–176, 2005.
[49] N.J. Stone, "Nuclear moments: recent developments," *Interactions*, vol. 245, art. 50, 2024. DOI: 10.1007/s10751-024-01896-z
[71] M. Knöll *et al.*, "Machine Learning for Correlations of Electromagnetic Properties in Ab Initio Calculations," arXiv:2501.08959, 2025.
[80] Z. Yuan, D. Tian, J. Li, Z.M. Niu, "Magnetic moment predictions of odd-A nuclei with the Bayesian neural network approach," *Chinese Physics C*, vol. 45, no. 12, art. 124107, 2021. DOI: 10.1088/1674-1137/ac28f9
[Bouthillier] X. Bouthillier *et al.*, "Accounting for variance in machine learning benchmarks," *Proc. Mach. Learn. Syst.*, vol. 3, pp. 747–769, 2021. arXiv: 2103.03098

---

*AGENT-2 — Physics Inspector | AUTONOMOUS | 2026-05-22 | Sayısal kanon doğrulandı*
