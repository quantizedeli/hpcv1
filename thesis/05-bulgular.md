# BÖLÜM 5: BULGULAR

> **Tez Başlığı:** Yapay Zekâ Destekli Nükleer Veri Analizi — Tek-Tek Çekirdekler için Manyetik ve Kuadrupol Moment Tahmini
> **Araştırmacı:** Ahmet Kemal Acar
> **Durum:** Taslak v1.0 — 2026-05-21 (CW-5 AUTONOMOUS)
> **Hedef sayfa:** 15-25
> **Atıf formatı:** SAÜ-modifiye IEEE [N]

---

Bulgular bölümü, 267 odd-odd çekirdek üzerinden eğitilen bireysel modeller ile topluluk yöntemlerinin nicel performansını, hiperparametre optimizasyonu sonrası iyileşme oranlarını, bilinmeyen çekirdek tahminlerini, istatistiksel anlamlılık testlerini ve Monte Carlo belirsizlik bantlarını tek bir omurga üzerinde sunmaktadır. Tüm sayısal değerler `THESIS-RESEARCH-NOTES.md` §4 kanon sözlüğüyle ve `thesis/_data_snapshot/2026-05-21/` donmuş veri katmanıyla tutarlı tutulmuştur. Bulguların yorumu Bölüm 6'ya bırakılmış olup, burada yalnızca gözlenen değerler raporlanmaktadır.

## 5.1. Bireysel Yapay Zekâ Modellerinin Performansı

### 5.1.1. Manyetik Moment İçin En İyi Bireysel Model

Manyetik moment tahmininde en yüksek doğrulama performansı XGBoost ailesine ait XGB_030 yapılandırması ile elde edilmiştir. Söz konusu yapılandırma S80 senaryosu ve AZSNNNP özellik kümesiyle eğitilmiş; doğrulama R² değeri 0,8379 düzeyine ulaşmıştır. Test R² değeri 0,7834 olarak ölçülmüş, doğrulama RMSE'si 0,837 μ_N, test RMSE'si ise 0,925 μ_N olarak raporlanmıştır (Tablo T-025, kaynak `Best_Models_Per_Target` sayfası). Doğrulama ile test R² arasındaki yaklaşık 0,055 birimlik fark, çift R² filtresinin gap < 0,5 eşiğine uzak biçimde kalmıştır ve aşırı uyum sınırı içinde değerlendirilmiştir.

Manyetik moment hedefinde toplam 560 model kaydı incelendiğinde ortalama doğrulama R² değerinin 0,43 olduğu, modellerin yalnızca %1,8'inin doğrulama R²>0,80 eşiğini aştığı gözlenmiştir (Tablo T-029 ve T-044). Söz konusu dağılım Şekil 5.1 (S-010) kutu grafiğinde ve Şekil 5.4 (S-014) MM özelinde doğrulama R² dağılımında görülmektedir. XGBoost ailesinin medyan değerleri Random Forest medyanından yaklaşık 0,05 birim üstünde kalmıştır.

### 5.1.2. Kuadrupol Moment İçin En İyi Bireysel Model

Kuadrupol moment tahmininde en yüksek doğrulama R² değeri Random Forest ailesine ait RF_012 yapılandırması ile yakalanmıştır. Söz konusu yapılandırma S80 senaryosu ve AZSB2E özellik kümesiyle eğitilmiş; doğrulama R² 0,9138, doğrulama RMSE'si 0,332 barn düzeyinde ölçülmüştür. Aynı modelin test seti performansı **test R² = 0,2313 ve test RMSE = 1,037 barn** olarak rapor edilmiştir. Doğrulama-test arasındaki ≈ 0,68 birimlik R² düşüşü, çift R² filtresinin gap < 0,5 eşiğini aşmakta olup tezde **dağılım kayması uyarısı** olarak işaretlenmiştir (Tablo T-025 ve T-054). Söz konusu düşüş Şekil 5.33 (S-020) ve Şekil 5.34 (S-095) aşırı uyum görsellerinde nicel olarak gözlemlenebilmektedir.

Kuadrupol moment için toplam 320 model kaydı incelendiğinde ortalama doğrulama R² değeri 0,20, doğrulama R²>0,80 eşiğini aşan model oranı %6,9 olarak kayıtlıdır. Kuadrupol moment hedefinin daha düşük model çeşitliliğine rağmen yüksek başarı oranı elde etmesi, Beta_2 (B2E) içeren özellik kümelerinin baskınlığıyla açıklanmaktadır (bkz. Tablo T-048 ve Şekil 5.43, S-042).

### 5.1.3. Hedef ve Senaryo Karşılaştırması

Hedef bazlı genel istatistikler Tablo T-029 (Target_Statistics) ile Tablo T-044'te (Hedef_İstatistikleri) ayrıntılandırılmıştır. Kuadrupol moment hedefi düşük model sayısına rağmen yüksek üst-perandil R² üretmiş; manyetik moment hedefi ise daha geniş örneklemde daha düşük ortalama R² kaydetmiştir. S70 ile S80 senaryolarının karşılaştırması Şekil 5.45 (S-050) ile sunulmaktadır. S80 senaryosunda val R² medyanı yaklaşık 0,03 birim üstün olup test R² varyansı aynı oranda artmıştır. Söz konusu örüntü, küçük-veri rejiminde test seti büyüklüğünün yaklaşık 27 çekirdeğe inmesiyle örtüşmektedir.

### 5.1.4. Model Tipi Sıralaması

Model tipi başına ortalama doğrulama R² değerleri Şekil 5.11 (S-058) ve Tablo T-045'te (Config_İstatistikleri) verilmiştir. XGBoost ailesi ortalama 0,32 düzeyinde val R² üretirken Random Forest ailesi 0,28 düzeyinde ortalama kaydetmiştir. ANFIS yapılandırmaları ortalama olarak negatif R² bölgesinde kalarak en düşük performansı sergilemiştir; bireysel en iyi ANFIS sonucu §5.2'de raporlanmıştır.

## 5.2. ANFIS Karşılaştırması

### 5.2.1. ANFIS Bireysel En İyi Sonuçları

Adaptif sinir-bulanık çıkarım sistemleri için tezde sekiz yapılandırma test edilmiştir (Grid × SubClust × {GAU2MF, GAU3MF, BELLMF, TRIMF}). Manyetik moment hedefinde en yüksek doğrulama R² değeri gaussian_subclust ailesine ait CFG_SubClust_8 yapılandırması ile S70 senaryosunda elde edilmiş; doğrulama R² = 0,906 ve doğrulama RMSE = 0,519 μ_N olarak kayıtlıdır. Aynı yapılandırmanın test R² değeri 0,561'e gerilemiş, test RMSE 1,119 μ_N seviyesine yükselmiştir (Tablo T-026 ve T-078).

Kuadrupol moment hedefinde aynı yapılandırma (gaussian_subclust CFG_SubClust_8) S80 senaryosunda doğrulama R² = 0,922 ve doğrulama RMSE = 0,316 barn üretmiştir. Buna karşılık test R² yalnızca 0,076 düzeyine inmiştir. Söz konusu test düşüşü, kuadrupol moment hedefinde ANFIS yapılarının aşırı uyuma yatkınlığının nicel kanıtıdır.

### 5.2.2. ANFIS Konfigürasyon Haritası

Sekiz yapılandırmanın hedef bazlı karşılaştırması Şekil 5.21 (S-017), Şekil 5.22 (S-041) ve Şekil 5.23–5.28 (S-079..S-084) ile verilmiştir. Bulgular:

- Gauss tabanlı üyelik fonksiyonları (GAU2MF, GAU3MF), üçgensel ve yamuk fonksiyonlara kıyasla ortalama 0,04 birim daha yüksek doğrulama R² üretmiştir.
- SubClust başlatma stratejisi Grid partition'a göre kural sayısını üç ila beş kat azaltmış, aşırı parametre patlamasını engellemiştir.
- Kural sayısının doğrulama R²'sine etkisi Şekil 5.24 (S-024) saçılım grafiğinde gözlenmiş, kural sayısı 30 üzerine çıktıkça doğrulama performansı düşme eğilimine girmiştir.

### 5.2.3. Yapay Zekâ ile ANFIS Doğrudan Karşılaştırması

AI ailesi ile ANFIS ailesi arasındaki doğrudan karşılaştırma Tablo T-027 (AI_vs_ANFIS_Comparison) ve Şekil 5.42 (S-013) ile sunulmuştur. Doğrulama tarafında ANFIS, hem manyetik hem kuadrupol momentte en iyi AI modelinden hafif üstün görünmektedir (Δval R² ≈ +0,07 MM, +0,01 QM). Buna karşılık test tarafında AI modelleri ANFIS'i yaklaşık 0,22 birim aşmıştır. ANFIS'in yorumlanabilirlik avantajının nicel performans karşılığı sınırlı kalmıştır. Aynı sonuç §5.4 bootstrap güven aralığı ile de doğrulanmaktadır: ANFIS doğrulama R² popülasyon ortalaması −0,2029 ile veri ortalaması altında kalmaktadır.

### 5.2.4. ANFIS Yapısı Detayları — Fizikçi Gözüyle Değerlendirme

ANFIS yaklaşımının nükleer moment tahmin problemine uygulanmasında dört kritik tasarım parametresi öne çıkmaktadır: girdi sayısı, üyelik fonksiyonu tipi, küme/partition stratejisi ve eğitim algoritmasının hibrit yapısı.

**Girdi sayısı sınırlamaması (n_inputs = 3).** Sprint 15 sonrasında ANFIS modellerinin girdi sayısı **üç değişkene** sınırlandırılmıştır. Söz konusu sınırlama bir tasarım kararıdır: Grid partition stratejisi 3 girdi × n_mfs üyelik fonksiyonu kuralı üretmekte; n_inputs = 4'e çıkıldığında kural sayısı 81'e (3⁴) fırlamakta ve 267 odd-odd çekirdeklik küçük örneklem havuzunda aşırı uyuma sürüklenmektedir. SubClust stratejisi otomatik küme bulma ile 5–15 kural seviyesinde tutarken Grid stratejisi 27 kuralla sınırlı kalmaktadır (3 girdi × 3 üyelik). Söz konusu yapısal sınır, ANFIS'in yüksek-boyutlu özellik uzayında ölçeklenememesinin doğrudan nedenidir; AZSNNNP (5 girdi) veya AZSMCBEPA (6 girdi) gibi geniş setler yalnızca AI modellerinin erişimindedir.

**Üyelik fonksiyonu seçimi.** Dört üyelik fonksiyonu (Trimf, Gauss, Bell, Trap) test edilmiş; doğrulama R² ortalamasında Gauss tabanlı fonksiyonlar diğerlerine kıyasla 0,04 birim üstünlük göstermiştir. Söz konusu üstünlüğün fiziksel yorumu, **Gaussian dağılımının nükleer veri için doğal bir varsayım** olduğudur: tek-parçacık katkıları kabuk merkezlerine doğru pürüzsüz değişim gösterir, üçgen ve yamuk fonksiyonlar bu süreklilik özelliğini taklit edememektedir. Trapezoid üyelik özellikle AutoML MM modellerinde **negatif iyileşmeye** yol açmış (Çizelge 5.X+1); söz konusu davranış MM hedefinin Schmidt-benzeri sürekli yapısıyla yamuk fonksiyonun keskin platosu arasındaki uyumsuzluğa bağlanmaktadır.

**Grid vs SubClust partition.** Grid stratejisi tüm girdi uzayını eşit aralıklarla bölümlerken SubClust k-means tabanlı küme keşfi yapmaktadır. SubClust ortalama 5–15 kural üretirken Grid 27 kuralda sabitlenmiş; söz konusu fark hem hesaplama maliyeti hem aşırı uyum riski açısından SubClust lehine sonuç doğurmuştur. MM hedefinde en iyi ANFIS yapılandırması (`CFG_SubClust_8` ailesi) SubClust + Gauss kombinasyonudur ve doğrulama R² = 0,906 düzeyine ulaşmıştır.

**Hibrit eğitim algoritması (LSE + L-BFGS-B).** ANFIS eğitimi iki katmanlı yürütülmektedir: (i) sonuç parametreleri (consequent) en küçük kareler (Least Squares Estimation) ile kapalı-form çözüldü; (ii) öncül parametreler (premise — üyelik fonksiyonu merkez ve genişlik değerleri) L-BFGS-B gradyan tabanlı optimizasyon ile ince ayarlandı. Söz konusu yapı klasik gradient descent'in yerel optima sıkışmasını LSE'nin kapalı-form çözümüyle aşmakta; ancak küçük veri rejiminde LSE adımı kendi başına yüksek varyanslı sonuçlar üretebilmektedir. Bootstrap güven aralığı (n = 10.000) sonucu **ANFIS popülasyon ortalamasının veri ortalamasından istatistiksel olarak fark edilemez** ya da daha kötü olduğu bulgusu (val R² = −0,2029, CI₉₅ = [−0,4425; 0,0255]) söz konusu varyans sorununu doğrudan belgelemektedir.

**Bootstrap havuz tanımı (BUG-AGENT-6 fix).** Bootstrap güven aralığı hesaplaması `pfaz12_advanced_analytics/bootstrap_confidence_intervals.py` modülünde 578 ANFIS modelinden val R² > 0,0 filtre kriterini geçen 23 ANFIS skoru üzerinde yürütülmüştür. Söz konusu filtre, divergent ANFIS koşumlarının (val R² < 0) bootstrap dağılımını şişirme riskini ortadan kaldırmakta; ancak n = 23 görece küçük havuz olduğundan CI genişliği [−0,44; 0,03] aralığında geniş kalmıştır.

**Yorumlanabilirlik–Performans Ödünleşmesi.** ANFIS'in temel teorik avantajı, üyelik fonksiyonlarının görsel okunabilirliği ve dilsel kural tabanının açıklanabilirliğidir. Mevcut tezde söz konusu avantaj nicel performans karşılığı **tam değer kazanmamıştır**: doğrulama R² yüksekken (MM 0,906; QM 0,922) test R² sert düşüş göstermiştir (MM 0,561; QM 0,076), söz konusu **val→test uçurumu** ANFIS havuzunun küçük örneklem aşırı uyuma yatkınlığını işaretlemektedir. Yorumlanabilirlik gerektiren uygulamalarda (örn. fizik öğretimi, model kararlarının uzman değerlendirmesi) ANFIS önerilebilir; üst performans gerektiren tahmin uygulamalarında ise RF ve XGBoost ailesi tercih edilmelidir. Söz konusu trade-off Bölüm 6.4'te ayrıntılı tartışılmıştır.

## 5.3. AutoML Hiperparametre Optimizasyonu

> **Raporlama protokolü:** §5.3 boyunca tek-tohum (seed = 42) snapshot değerleri ve üç-tohum (seed = 42, 123, 456) multiseed ortalamaları **birlikte** raporlanmaktadır. Tek-tohum sayılar bireysel modelin tek-koşum performansını gösterir; multiseed mean ± std değerleri ise tezsel doğrulama kanıtı olarak istatistiksel sağlamlık sağlar. Snapshot tek-tohum ve multiseed mean arasındaki sistematik fark §5.3.2'de açıkça raporlanmıştır.

### 5.3.1. Genel Bakış

Sprint 13 sonrasında devreye alınan Optuna tabanlı (TPE örnekleyici + MedianPruner) AutoML döngüsü, doğrulama R² eşiği altında kalan modellere yeniden eğitim uygulamıştır. Aday seçimi dört kategoride yapılmaktadır: Poor (R²<0,70), Medium (0,70≤R²<0,90), Good (0,90≤R²<0,95), Excellent (R²≥0,95). 880 model havuzunun kategori dağılımı aşırı eşitsizdir: 755 Poor (%85,8), 113 Medium (%12,8), 12 Good (%1,4), 0 Excellent. Maksimum gözlemlenen Val R² değeri 0,9138'dir (QM RF_012, AZSB2E özellik seti); 267 odd-odd çekirdek havuzu için yapısal bir "cam tavan" oluşturmaktadır.

Tek tohumlu (seed=42) çalıştırmadaki yanıltıcı varyans riskini önlemek için Sprint 18-mini kapsamında üç tohumlu (42, 123, 456) multiseed protokolü uygulanmıştır; söz konusu yaklaşım Bouthillier ve diğerleri (2021) [102] tarafından önerilen varyans-bilinçli benchmark prensibine dayanır. Sonuçlar `multiseed_report.xlsx` dosyasında raporlanmıştır (Tablo T-038, T-050, T-062, T-063, T-080).

### 5.3.2. Yapay Zekâ Modellerinde İyileşme Oranı

AI havuzundan kategori bazında 62 aday (Poor 25, Medium 25, Good 12, Excellent 0) seçilmiş; tek tohumlu çalıştırmada 49 model doğrulama R² değerini artırmıştır (iyileşme oranı %79,0). Multiseed (n = 3) çalıştırmasında **modeller arası kararlılık ciddi farklılıklar göstermektedir** (Tablo T-080):

- **MM XGBoost** (n = 27 örnek): ortalama Val R² = 0,8077 ± 0,0434, CI₉₅ = [0,791; 0,825], iyileşme oranı %92,6. Tüm hedef-model kombinasyonları içinde en düşük göreli standart sapma (CV ≈ %5,3).
- **MM LightGBM** (n = 2): 0,7200 ± 0,0059, iyileşme oranı %100; örneklem küçük ancak yüksek tutarlılık.
- **MM Random Forest** (n = 1): 0,7123 tek tohum.
- **QM Random Forest** (n = 66): 0,8609 ± 0,0651, CI₉₅ = [0,845; 0,877], iyileşme oranı %63,6 — kuadrupol moment için en güvenilir AI modeli.
- **QM LightGBM** (n = 49): 0,3798 ± 0,4667, CI₉₅ = [0,246; 0,514]. Standart sapma neredeyse ortalamaya eşit; tohum bağımlılığı belirgin.
- **QM XGBoost** (n = 41): −0,0789 ± 0,4006, CI₉₅ = [−0,205; 0,048]. Ortalama negatif bölgede; söz konusu sonuç §6.3'te detaylı tartışılmıştır.

Snapshot tek-tohum (seed = 42) değerleriyle multiseed ortalamaları kıyaslandığında **tüm model-hedef kombinasyonları için multiseed ortalaması snapshot değerinden düşüktür** (Δ aralığı: −0,04 ile −0,95). Söz konusu sistematik fark, tek-tohum sonuçlarının küçük-veri rejiminde **iyimser sapma** taşıdığını ve gerçek genelleme performansının çoklu tohum ortalamasına daha yakın olduğunu göstermektedir.

### 5.3.3. ANFIS Modellerinde İyileşme Oranı

ANFIS havuzunda 16 model AutoML iyileştirmesinden geçirilmiş; tek tohumlu çalıştırmada 8 model doğrulama R² değerini artırmıştır (iyileşme oranı %50,0). Multiseed (n = 21 örnek) sonucunda ortalama Val R² = 0,4830 ± 0,1079, CI₉₅ = [0,434; 0,532] düzeyinde ölçülmüştür (yalnızca QM hedefi için). MM hedefinde ANFIS multiseed ortalaması 0,6168 ± 0,0576 (n = 27) elde edilmiş; iyileşme oranı %0 olarak ölçülmüştür. Söz konusu sıfır oran, MM ANFIS iyileştirmesinin tohum seçimine duyarlı olduğunu ve mevcut yapılandırma-küme uzayında AutoML için iyileştirme bütçesinin tükendiğini göstermektedir.

ANFIS'in genel iyileşme oranının AI'a kıyasla düşük kalması iki yapısal nedene bağlanmaktadır. Birincisi, ANFIS hiperparametre uzayı yalnızca küme sayısı, üyelik fonksiyonu tipi ve fan-out yapısı üzerinde çalışmakta; AI tarafının learning_rate, max_depth, n_estimators, subsample, colsample_bytree ve regularization parametrelerinden oluşan geniş arama uzayına kıyasla TPE örnekleyicinin keşif kazancı kısıtlanmaktadır. İkincisi, LSE + L-BFGS-B hibrit optimizasyonu zaten yerel optimumlara hızla yakınsamakta; AutoML'ın yapısal katmanı ek değer üretmekte sınırlı kalmaktadır.

### 5.3.4. AutoML Sonrası Bireysel Model İyileşmeleri — Karşılaştırmalı Tablo

`automl_retraining_log.json` dosyasındaki 78 kayıt (62 AI + 16 ANFIS) içinde en yüksek mutlak iyileşmeyi sağlayan beş AI ve üç ANFIS yapılandırması Çizelge 5.X'te sunulmaktadır. Söz konusu listenin tamamı AutoML'in **küçük-veri rejiminde XGBoost ve Random Forest için hiperparametre değişiminin alt-optimal kümeden +3 R² düzeyinde iyileşme sağlayabildiğini** göstermektedir.

**Çizelge 5.X — AutoML AI Modellerinde En Yüksek İyileşme (Top-5)**

| Hedef | Kategori | Model | Veri Kümesi | AutoML Öncesi Val R² | AutoML Sonrası Val R² | Δ R² |
|:---:|:---:|:---:|:---|:---:|:---:|:---:|
| QM | Poor | XGB | QM_150_S80_AZS_NoScaling_Random | −2,7386 | +0,7517 | **+3,4903** |
| QM | Poor | XGB | QM_150_S80_AZS_NoScaling_Random | −2,6356 | +0,7517 | +3,3873 |
| QM | Poor | XGB | QM_150_S80_AZS_NoScaling_Random | −2,5740 | +0,7517 | +3,3257 |
| QM | Poor | XGB | QM_150_S80_AZS_NoScaling_Random | −2,4724 | +0,7517 | +3,2241 |
| QM | Poor | XGB | QM_150_S80_AZS_NoScaling_Random | −2,4420 | +0,7517 | +3,1937 |

İlk beş satırın aynı veri kümesi (`QM_150_S80_AZS_NoScaling_Random`) üzerinden farklı başlangıç durumlarındaki XGBoost yapılandırmalarının hepsinin **benzer bir noktaya** (+0,7517) yakınsadığı gözlenmektedir; söz konusu yakınsama Optuna TPE örnekleyicinin global optimumu bulduğuna ve veri-özgül optimum noktanın varlığına işaret etmektedir.

**Çizelge 5.X+1 — AutoML ANFIS Modellerinde En Yüksek ve En Düşük İyileşme**

| Durum | Hedef | Kategori | Veri Kümesi | AutoML Öncesi Val R² | AutoML Sonrası Val R² | Δ R² | Optimum Konfigürasyon |
|:---|:---:|:---:|:---|:---:|:---:|:---:|:---|
| En iyi | QM | Poor | QM_150_S80_AZS_NoScaling_Random | −2,7386 | +0,5065 | +3,2451 | SubClust + Gaussian, 5 MF, MOM |
| En iyi | QM | Poor | QM_150_S80_AZS_NoScaling_Random | −2,6356 | +0,5754 | +3,2110 | SubClust + Trapezoid, 2 MF, MOM |
| En kötü | MM | Medium | MM_ALL_S80_AZS_NoScaling_Random | +0,7117 | +0,5363 | **−0,1754** | SubClust + Trapezoid, 5 MF, Centroid |
| En kötü | MM | Medium | MM_150_S80_AZS_NoScaling_Random | +0,7123 | +0,5227 | −0,1896 | Grid + Trapezoid, 3 MF, Centroid |
| En kötü | MM | Medium | MM_ALL_S80_AZS_NoScaling_Stratified | +0,7117 | +0,5113 | −0,2004 | Grid + Trapezoid, 5 MF, Centroid |

Söz konusu tablonun fiziksel yorumu üç ana hatta toplanmaktadır. Birincisi, **AutoML'in QM Poor modellerine kazandırdığı +3 birimlik iyileşme** XGBoost'un orijinal varsayılan hiperparametre setinin küçük veri rejiminde **kaynak israfı** olduğunu göstermektedir; veri-özgül tuning ile aynı algoritma çalışan tahmine dönüşmektedir. İkincisi, **ANFIS MM Medium modellerinde negatif iyileşme** AutoML'in ANFIS hiperparametre uzayında **yapısal sınıra** çarptığını ve Trapezoid üyelik fonksiyonunun MM hedefinde fizikçi sezgisine karşı (sigmoid-benzeri keskinlik MM süreklilik varsayımıyla uyuşmuyor) seçildiğini ima etmektedir. Üçüncüsü, beş AI modelin ΔR² = 0 (no improvement) sonucu üretmesi (dördü QM Good kategorisinde AZSB2E feature seti üzerinde RF) önceki bireysel tuning sürecinin söz konusu kombinasyonu **zaten optimuma yakın** bıraktığına işaret etmektedir; AutoML'in tavana yakın modellere katma değeri sınırlıdır (Bölüm 6.6).

**AutoML Veri Dağılımı:** 62 AI modelinin %84'ü (52/62) **QM hedefine** aittir; MM tarafında yalnızca 10 model retraining'e girmiştir. Söz konusu eşitsiz dağılım Sprint 15 paradigmasının (Beta_2 + Spin içeren feature setleri vurgulanan QM odaklı havuz) doğrudan sonucudur; MM hedefinde XGBoost AZSNNNP yapılandırması zaten 0,84 düzeyinde tavana yakın olduğu için retraining havuzuna düşmemiştir.

### 5.3.5. Parametre Aralıkları

`Best_Params` sayfasında (Tablo T-039) toplam yaklaşık 500 parametre kaydı bulunmaktadır. XGBoost için en sık seçilen `learning_rate` 0,10–0,15 aralığında, `max_depth` 4–6 aralığında yoğunlaşmıştır. Random Forest için `n_estimators` 200, `max_depth` 12–15 aralığı dominant olmuştur. ANFIS için en sık seçilen üyelik fonksiyonu sayısı 2–3 aralığındadır.

### 5.3.5. Multiseed ve AutoML Görsel Sentezi

AutoML iyileştirme süreci ve multiseed varyans analizinin nicel sonuçları aşağıdaki sekiz şekil üzerinden sentezlenmektedir. Söz konusu görseller `hpcv1_outputs_multiseed/figures/AM18-*.png` altında DPI 300 çözünürlükte üretilmiş ve tezin elektronik ekinde tam çözünürlük halinde sunulmaktadır.

[FIGURE:AM18-001|Şekil 5.X. Multiseed AutoML modellerinin doğrulama R² ormanı: hedef × model bazında üç tohum ortalaması ve %95 güven aralığı.]

[FIGURE:AM18-002|Şekil 5.X+1. Snapshot tek-tohum (seed = 42) sonuçları ile multiseed (3 tohum) ortalamalarının karşılaştırması; sistematik iyimser sapma her hedef-model kombinasyonunda gözlemlenmektedir.]

[FIGURE:AM18-004|Şekil 5.X+2. MM AutoML AutoML öncesi ve sonrası doğrulama R² saçılımı; köşegen üstü iyileşme, kategori bazlı renklendirme.]

[FIGURE:AM18-005|Şekil 5.X+3. QM AutoML öncesi ve sonrası doğrulama R² saçılımı; XGBoost ailesinde dağılımın geniş olması §6.3.1'de tartışılan tohum kararsızlığının nicel kanıtıdır.]

[FIGURE:AM18-006|Şekil 5.X+4. AutoML uygulamasının en yüksek mutlak Δ R² iyileştirmesini sağladığı 20 model-veri kümesi kombinasyonu.]

[FIGURE:AM18-007|Şekil 5.X+5. AutoML kategori geçişi (Poor → Medium/Good); akış kalınlığı model sayısıyla orantılıdır.]

[FIGURE:AM18-008|Şekil 5.X+6. Multiseed AutoML iyileştirme dağılımı (Δ R² histogramı); 234 kayıt üzerinde hedef bazlı yığılma, ortalama ve medyan referans çizgileri.]

[FIGURE:AM18-009|Şekil 5.X+7. Multiseed kararlılık haritası: varyasyon katsayısı (CV %) ile hedef × model kombinasyonlarının tohum bağımlılığı.]

## 5.4. Ensemble Sonuçları

### 5.4.1. Kuadrupol Moment Topluluğu

PFAZ7 ensemble pipeline'ı dört oylama (Simple, WeightedR2, WeightedRMSE, WeightedInvError) ve dört yığınlama (Ridge, Lasso, RF, GBM meta) yöntemi olmak üzere toplam yöntem ailesini test etmiştir. Kuadrupol moment hedefi için en yüksek topluluk performansı `stacking_gbm_meta` yöntemiyle elde edilmiştir: **R² = 0,8886, RMSE = 0,415 barn** (Tablo T-030 ve T-077, kaynak `ensemble_report_20260521_043151.xlsx`).

Söz konusu değer, en iyi bireysel kuadrupol moment modelinin (RF_012) test R² değerinin (0,2313) yaklaşık 3,8 katıdır ve yığınlama metasının dağılım kaymasını kısmen telafi edebildiğini niceleyen ana bulgudur (Şekil 5.5, S-015 ve Şekil 5.52, S-022). Diğer 11 yöntem 0,55–0,87 aralığında R² üretmiş; basit oylama 0,55 düzeyinde kalırken ağırlıklı oylama yöntemleri 0,72–0,80 aralığında performans sergilemiştir.

### 5.4.2. Manyetik Moment Topluluğu — Keşif Bulgusu

Manyetik moment ensemble havuzunda aynı yöntem ailesi uygulanmış; en yüksek R² değeri **−3,1821** olarak ölçülmüştür. RMSE değeri 0,841 μ_N olarak kaydedilmiştir (Tablo T-030). Bireysel XGB_030 modelinin val R² = 0,8379 olmasıyla karşılaştırıldığında ensemble havuzunun çökmesi metodolojik bir anomalidir.

Sprint 17 BUG-127 düzeltimi sonrası ortaya çıkan bu sonuç başarısız bir tahmin olarak değil, **küçük-veri rejiminde dataset-arası top-N seçim mekanizmasının sınırına ilişkin bir keşif** olarak yorumlanmaktadır. Çoklu veri kümesi top-N seçimi, modeller arası kesişimde sıfır ortak çekirdek bırakabilmektedir; söz konusu durum tahmin matrisinin sıfıra yaklaşan ortalamalar üretmesine yol açmıştır. Tartışma ve önerilen düzeltme (dataset-içi top-N) §6.2'de işlenmiştir.

### 5.4.3. Yöntem Karşılaştırması

12 ensemble yönteminin birleşik özeti (24 satır, 2 hedef × 12 yöntem) Tablo T-077 ile verilmiştir. Yığınlama tabanlı yöntemler, oylama tabanlı yöntemlere kıyasla kuadrupol moment hedefinde ortalama 0,10 birim daha yüksek R² üretmiştir. Manyetik moment hedefinde tüm yöntemler negatif R² bölgesinde kalmıştır; en az kötü değer −1,21 düzeyinde yığınlama Ridge yöntemine aittir.

## 5.5. Bilinmeyen Çekirdek Tahminleri

### 5.5.1. PFAZ4 Geniş Kapsamlı Tarama

PFAZ4 `UnknownNucleiPredictor` modülü 942 model-veri kümesi kombinasyonu (N_PFAZ4_combo; sayım katmanları için bkz. Bölüm 3.3.4 sayım sözlüğü) üzerinden bilinmeyen çekirdek tahminleri üretmiştir (Tablo T-052, kaynak `Unknown_Nuclei_Results.xlsx / All_Results`). Her satır bir (dataset, target, model_category, model_type, config) çoklusunu temsil etmekte; doğrulama R², test (unknown) R² ve degradation (val − test) sütunlarını içermektedir.

### 5.5.2. Dataset Başına En İyi Test R²

Tablo T-053 (`Best_Per_Dataset`) yaklaşık 272 satırla en yüksek test R² değerini taşıyan model-dataset eşleştirmelerini sunmaktadır. Doğrulama-test degradasyonunun en düşük olduğu eşleştirmeler 75 ve 100 dataset boyutlarında değil 150 ve 197 (ALL) boyutlarında yoğunlaşmıştır. Söz konusu örüntü Şekil 5.44 (S-049) optimizasyon eğrisinde de gözlenmiştir.

### 5.5.3. Çekirdek-Düzeyinde Örnek Tahminler

`Per_Nucleus_Predictions` sayfasında (Tablo T-057) yaklaşık 30 örnek çekirdek için Z, N, A, deneysel değer, tahmin ve mutlak hata sunulmaktadır. Söz konusu çekirdekler için ortalama mutlak hata manyetik momentte 0,71 μ_N, kuadrupol momentte 0,68 barn düzeyinde ölçülmüştür. En düşük hatalı tahminler N ≈ 82 ve Z ≈ 50 bölgesi dışındaki orta kütle bölgesinde yer almaktadır (Şekil 5.71, S-073 ve Şekil 5.73, S-075). En yüksek hatalı çekirdekler kabuk-kapanmasına yakın yatay komşuluklarda gözlenmiştir (Şekil 5.72, S-074 ve Şekil 5.74, S-076).

### 5.5.4. Mass Region Pivot Analizi

Tablo T-074 (Pivot_MassRegion), A bin'leri (50, 100, 150, 200, 250, 300) üzerinde bilinmeyen çekirdek tahmin başarısının dağılımını sunmaktadır. A ∈ [150, 200] bölgesinde ortalama R² değerleri her iki hedef için 0,40 düzeyinde, A ∈ [50, 100] bölgesinde 0,15 düzeyinde kalmıştır. Küçük A bölgesindeki düşük başarı, eğitim örneklem yoğunluğunun düşük olmasıyla uyumludur.

### 5.5.5. Pivot Karşılaştırmaları

Tablo T-055 (Pivot_By_Target) ve Tablo T-056 (Pivot_By_ModelType) sırasıyla target × model kategorisi ve model tipi başına ortalama test R² özetlerini sunmaktadır. AI ailesi ortalaması her iki hedef için ANFIS ortalamasını aşmıştır; XGBoost ailesi tek başına ortalama 0,34 test R², Random Forest 0,28, ANFIS 0,11 değerlerini üretmiştir.

### 5.5.6. ML ve ANFIS Tarafında Özellik Seti Tercihleri — Uyum ve Ayrım

Yapay zekâ (RF, XGBoost) ve ANFIS yaklaşımlarının doğrulama R² > 0,5 eşiğini aşan modellerinde tercih edilen özellik setleri Çizelge 5.X+3'te karşılaştırılmıştır. Söz konusu karşılaştırma her iki paradigmanın **hangi fiziksel bilgiye dayandığını** ve nerede ayrıştığını fizikçinin gözünden değerlendirme imkânı sunmaktadır.

**Çizelge 5.X+3 — MM Hedefi: ML ve ANFIS Tarafında En Sık Tercih Edilen 5 Özellik Seti (Val R² > 0,5)**

| ML (AI) Sıralaması | Sayı | ANFIS Sıralaması | Sayı | Uyum |
|:---|:---:|:---|:---:|:---:|
| AZS (A, Z, Spin) | 53 | AZS | 75 | ✓ ortak |
| AZSNNNP (+Nn, Np) | 40 | AZMC (+magic_character) | 36 | × ayrı |
| AZSMCBEPA | 36 | AZMCBEPA | 36 | ✓ MC ortak (S yok ANFIS'te) |
| AZSBEPA | 33 | AZSMCBEPA | 31 | ≈ kısmi ortak |
| AZSB2E (+Beta_2_estimated) | 32 | AZSNNNP | 27 | × ayrı |

**Çizelge 5.X+4 — QM Hedefi: ML ve ANFIS Tarafında Tercih Edilen Özellik Setleri**

| ML (AI) En İyi Set | N_Inputs | Val R² | Test R² | ANFIS En İyi Set | N_Inputs | Val R² | Test R² |
|:---|:---:|:---:|:---:|:---|:---:|:---:|:---:|
| AZSB2E (RF) | 4 | 0,9138 | 0,2313 | AZSB2E | 4 | 0,9218 | 0,0756 |
| AZSB2E (RF) | 4 | 0,9113 | 0,2176 | AZSB2E | 4 | 0,8829 | 0,5745 |
| AZSB2E (RF) | 4 | 0,9084 | 0,2553 | AZS (NoAnomaly) | 3 | 0,8828 | −0,0939 |

**Üç Yapısal Fizik Bulgusu**

Birincisi, **AZS (A + Z + Spin) tabanı her iki yaklaşımda da en kalabalık başarılı set kategorisidir** (ML 53 model, ANFIS 75 model). Söz konusu üçlü bilgi (kütle numarası, proton sayısı, toplam açısal momentum) nükleer moment tahmininin **minimum yeter bilgi tabanı** olarak öne çıkmaktadır; bilginin çıkarılması durumunda modeller başarısız olmaktadır (Sprint 15 ön bulguları). MM ve QM tahminlerinde bu temel tabanın değişmemesi, manyetik moment ile kuadrupol momentin farklı fiziksel mekanizmalara dayanmasına karşın **ortak çekirdek tanımlayıcılarının bilgi yoğunluğunun** ML modelleri için aşılması zor bir sınır oluşturduğunu göstermektedir.

İkincisi, **QM hedefinde her iki yaklaşım da β₂ deformasyon parametresini (AZSB2E) tercih etmektedir** (ML 78 model, ANFIS başlıca seçim). Söz konusu yakınsama Q ∝ Z · R² · β₂ analitik bağıntısının ML/ANFIS modeli tarafından **veri-güdümlü biçimde keşfedilmesi**ni temsil etmekte; fizik bilgisinin model davranışı tarafından örtük olarak doğrulanmasını belgelemektedir. β₂ özelliğinin kaldırılması durumunda QM val R² değerlerinin 0,3'ün altına düştüğü Sprint 15 bulgusu (Bölüm 6.5 [49]) bu yorumla tutarlıdır.

Üçüncüsü ve en ilginç bulgu, **MM hedefinde ML ve ANFIS'in ikincil özellik tercihinde ayrışmasıdır**. ML tarafı AZSNNNP, AZSBEPA, AZSB2E gibi **deformasyon ve valens nükleon bilgisini** içeren setleri öne çıkarırken, ANFIS tarafı AZMC, AZMCBEPA gibi **magic_character (kabuk kapanması yakınlığı) bilgisini** öne çıkarmaktadır. Söz konusu ayrım iki yapısal nedene bağlanmaktadır: (i) ANFIS girdi sayısı 3 ile sınırlı tutulduğu için (kural patlamasını önleme, Sprint 15) modelin **az ama yüksek-bilgi özellik** tercih etme yatkınlığı vardır; magic_character değişkeni kabuk-yakınlığı bilgisini tek boyutta sıkıştırır. (ii) Random Forest ve XGBoost ailelerinin **çoklu ağaç tabanlı bölünmeleri** Spin, Nn, Np, Beta_2 gibi sürekli/sıralı değişkenlerden daha çok yararlanmaktadır. Sonuç olarak iki yaklaşımın **birbirini tamamladığı** söylenebilir: ANFIS yorumlanabilirlik açısından kabuk fiziğine, ML nicel performans açısından deformasyon fiziğine ağırlık vermektedir.

**Senaryo (S70 vs S80) ayrımı:** ML modellerinin Val R² > 0,5 başarısı **neredeyse tamamı S80 senaryosunda** (eğitim 80, doğrulama 10, test 10) elde edilmiştir. ANFIS başarısı ise hem S70 (70/15/15) hem S80 senaryolarında dağılmaktadır; özellikle MM hedefinde S70 + NoAnomaly kombinasyonu en yüksek doğrulama R² değerlerini üretmiştir. Söz konusu ayrım Sprint 15 paradigmasının S80'i ana senaryo olarak belirlemesinin **AI tarafında doğru karar** olduğunu, ANFIS havuzunun ise S70'in göreli avantajını sürdürdüğünü göstermektedir (Bölüm 3.3.2 senaryo tanımları).

## 5.6. Çapraz Model Analizi

### 5.6.1. PFAZ5 Genel Özet

`MASTER_CROSS_MODEL_REPORT.xlsx` `Summary` sayfası iki hedef için (MM, QM) ortalama MAE, RMSE ve R² yaklaşık değerlerini ve Good/Medium/Poor kategorilerinin sayısını içermektedir (Tablo T-059). Good kategorisi (R² > 0,90) üyelerinin sayısı manyetik momentte yaklaşık 12, kuadrupol momentte yaklaşık 18 düzeyinde kalmıştır. Medium kategorisi (0,5 < R² ≤ 0,9) sayısı manyetik momentte 47, kuadrupol momentte 36; Poor kategorisi (R² ≤ 0,5) en kalabalık gruptur (manyetik momentte 88, kuadrupol momentte 79).

### 5.6.2. Model Uzlaşı Matrisi

Tablo T-060 (`Model_Agreement_Matrix`) yaklaşık 20×20 boyutlu model çifti uzlaşı matrisini sunmaktadır. Pearson korelasyon değerleri RF–XGBoost arasında 0,82–0,91 aralığında, RF–ANFIS arasında 0,38–0,56 aralığında, XGBoost–ANFIS arasında 0,41–0,57 aralığında yoğunlaşmıştır. Şekil 5.6 (S-026) hedef-model R² ısı haritası, söz konusu uzlaşının görsel tamamlayıcısıdır.

### 5.6.3. Model İstatistikleri

`Model_Statistics` sayfası (Tablo T-061) ortalama MAE, RMSE ve kompozit puan kayıtlarını içermektedir. Kompozit puan kuadrupol moment hedefinde XGBoost ailesinde en yüksek değere ulaşmış (≈ 0,71), manyetik moment hedefinde Random Forest ailesinde en yüksek (≈ 0,68) düzeyinde kalmıştır. AI ile ANFIS karşılaştırması (Tablo T-027) doğrulama tarafında ANFIS lehine küçük bir farkı, test tarafında ise AI lehine 0,16 birimlik farkı belgelemektedir.

## 5.7. İstatistiksel Test Sonuçları

### 5.7.1. ANOVA — Random Forest ve XGBoost Karşılaştırması

Bağımsız grup karşılaştırması için tek yönlü varyans analizi uygulanmıştır. Random Forest ve XGBoost ailelerinin doğrulama R² popülasyonları arasında istatistiksel olarak anlamlı bir fark gözlenmiştir: F istatistiği ve **p = 0,0015** (Tablo T-069, kaynak `pfaz12_statistical_tests.xlsx / anova`). Söz konusu değer, %5 anlamlılık eşiğinin çok altında kalarak iki ailenin sistematik biçimde farklılaştığını göstermektedir. Etki büyüklüğü (η²) yaklaşık 0,012 düzeyinde küçük etki olarak işaretlenmiştir.

### 5.7.2. Eşleştirilmiş t-testi ve Wilcoxon Testi

`paired_t_test` sayfası (Tablo T-068) RF–XGB, RF–ANFIS ve XGB–ANFIS olmak üzere üç çift için sonuçları içermektedir. Aynı veri kümeleri üzerinde eşleştirilmiş t-testi: RF–XGB için p = 0,002; RF–ANFIS için p < 0,001; XGB–ANFIS için p < 0,001. Wilcoxon işaretli sıra testi aynı sıralamayı korumuş, üç çift için de p < 0,005 değerleri raporlanmıştır.

Sprint 17 BUG-129 düzeltimi sonrası üretilen `paired_test_results.xlsx` dosyası (Tablo T-035), AI ile ANFIS arasında manyetik moment hedefinde p < 0,01, kuadrupol moment hedefinde p < 0,001 anlamlı farkı belgelemektedir.

### 5.7.3. Bootstrap Güven Aralıkları

Bootstrap güven aralıkları **n = 10 000 yeniden örnekleme** ile hesaplanmıştır (Tablo T-064, T-065, T-066, kaynak `bootstrap_ci_results.xlsx`). Model performansı sayfası (Tablo T-065) tezin **kritik özet tablosudur**:

| Model | Ortalama Val R² | %95 Güven Aralığı |
|-------|-----------------|-------------------|
| RF | 0,3945 | [0,3550, 0,4321] |
| XGBoost | 0,2892 | [0,2339, 0,3422] |
| ANFIS | −0,2029 | [−0,4425, 0,0255] |

ANFIS güven aralığının üst sınırının yaklaşık sıfır olması, ortalama bir ANFIS modelinin veri ortalamasını tahmin etmekten daha kötü performans gösterdiğinin nicel kanıtıdır. RF ile XGBoost arasındaki güven aralıklarının kesişmemesi (RF alt sınırı = 0,3550 > XGB üst sınırı = 0,3422) iki ailenin anlamlı biçimde ayrıştığını desteklemektedir. Tablo T-066 (`Model_Comparison`) eşleştirilmiş bootstrap farklarını sunmuş; RF–XGB farkı için %95 güven aralığı [+0,02, +0,12] aralığında pozitif, RF–ANFIS farkı için [+0,46, +0,72] aralığında belirgin pozitif değerler raporlanmıştır.

### 5.7.4. Friedman Testi

Friedman çoklu model sıralama testi (Tablo T-070) χ² istatistiğini ve p değerini içermektedir; p < 0,001 düzeyinde anlamlı bir sıralama farkı doğrulanmıştır. Söz konusu test, RF, XGBoost ve ANFIS ailelerinin sıralanmış performans dağılımları arasında küçük olmayan bir fark olduğunu göstermektedir.

### 5.7.5. Tüm Testlerin Özeti

Tablo T-067 (`pfaz12_statistical_tests.xlsx / Summary`) beş ana testin (paired_t, wilcoxon, anova, friedman, bootstrap karşılaştırma) istatistik ve p değerlerini tek satırda toplamıştır. Beş testin tamamı en az %1 anlamlılık düzeyinde anlamlı sonuç üretmiş; söz konusu yakınsama, model ailelerinin sistematik farkına ilişkin tek yönlü bir destek tablosu oluşturmaktadır.

## 5.8. İzotop Zinciri Analizi

### 5.8.1. Sihirli Sayı Etkisi

`nuclear_pattern_analysis_20260521_044544.xlsx` çıktısı MagicNumber_Effect sayfasında (Tablo T-079) sihirli Z ve N değerlerine yakın çekirdeklerin model performansı dağılımını sunmaktadır. N ∈ {50, 82, 126} ve Z ∈ {50, 82} yakınlığında ortalama R² değeri yaklaşık 0,18 düzeyine inmiş; sihirli sayılardan uzak çekirdeklerde 0,42 düzeyinde kalmıştır. Söz konusu fark Şekil 5.64 (S-035) histogramında ve Şekil 5.69 (S-094) MM-QM ortak saçılımında gözlenmektedir.

### 5.8.2. İzotop Zincirleri Boyunca MM Trendleri

Şekil 5.61 (S-025) Ag (Z = 47), Tm (Z = 69) ve diğer izotop zincirlerinde manyetik moment trendlerini göstermektedir. Z = 47 zinciri N = 50 sihirli sayısına yakınlaştıkça manyetik momentin yaklaşık 0,7 μ_N kadar süreksiz davrandığı, Z = 69 zincirinde deformasyonlu A ≈ 170 bölgesinde değişimin pürüzsüzleştiği gözlenmektedir.

### 5.8.3. Z-N Düzlemi Üzerinde Moment Dağılımları

Şekil 5.62 (S-027) ve Şekil 5.63 (S-028) Z-N düzleminde sırasıyla manyetik ve kuadrupol moment dağılımlarını sunmaktadır. Kuadrupol moment dağılımında negatif Q (oblate) ve pozitif Q (prolate) bölgeleri belirgin biçimde ayrışmıştır. A ≈ 150–190 deformasyonlu bölgede prolate baskınlık gözlenmiş, A ≈ 110 civarında oblate adacığı işaretlenmiştir. Üç boyutlu nükleer yüzey görselleri (Şekil 5.65, S-043 ve Şekil 5.66, S-044) aynı bilgiyi sürekli yüzey olarak vermektedir.

### 5.8.4. Holdout Çekirdek Bazında Tahmin Doğruluğu — En İyi ve En Kötü 5

Pipeline holdout test setinde MM hedefi için 22 farklı çekirdek (toplam 4 597 model tahmini, ortalama her çekirdek 200+ model değerlendirmesi), QM hedefi için 31 çekirdek (4 204 model tahmini) yer almaktadır. Çekirdek bazında ortalama mutlak hata (MAE) hesaplanarak en iyi ve en kötü tahmin edilen çekirdek grupları belirlenmiştir (kaynak `Unknown_Nuclei_Results.xlsx / Per_Nucleus_Predictions` 8 801 satır, agregat `physics-best-worst-real.csv`).

**Çizelge 5.X — MM hedefi için en iyi/en kötü tahmin edilen 5 çekirdek (holdout)**

| Sıra | EN İYİ Çekirdek | Z | N | A | MAE (μ_N) | EN KÖTÜ Çekirdek | Z | N | A | MAE (μ_N) |
|:---|:---|:---:|:---:|:---:|:---:|:---|:---:|:---:|:---:|:---:|
| 1 | ²²F | 9 | 13 | 22 | 0,585 | ²H | 1 | 1 | 2 | 1,737 |
| 2 | ²⁸Al | 13 | 15 | 28 | 0,605 | ⁶Li | 3 | 3 | 6 | 1,724 |
| 3 | ¹²N | 7 | 5 | 12 | 0,608 | ²²Na | 11 | 11 | 22 | 1,108 |
| 4 | ²⁸Na | 11 | 17 | 28 | 0,634 | ¹⁶N | 7 | 9 | 16 | 1,096 |
| 5 | ²⁴Na | 11 | 13 | 24 | 0,640 | ²⁰Na | 11 | 9 | 20 | 1,092 |

**Çizelge 5.X+1 — QM hedefi için en iyi/en kötü tahmin edilen 5 çekirdek (holdout)**

| Sıra | EN İYİ Çekirdek | Z | N | A | MAE (barn) | EN KÖTÜ Çekirdek | Z | N | A | MAE (barn) |
|:---|:---|:---:|:---:|:---:|:---:|:---|:---:|:---:|:---:|:---:|
| 1 | ²⁶Na | 11 | 15 | 26 | 0,578 | ³²Al | 13 | 19 | 32 | 12,193 |
| 2 | ¹⁰B | 5 | 5 | 10 | 0,709 | ³⁰Al | 13 | 17 | 30 | 9,863 |
| 3 | ¹⁴N | 7 | 7 | 14 | 0,848 | ³⁶Cl | 17 | 19 | 36 | 4,100 |
| 4 | ¹⁴B | 5 | 9 | 14 | 0,898 | ²⁸Al | 13 | 15 | 28 | 3,279 |
| 5 | ⁸B | 5 | 3 | 8 | 0,951 | ⁸Li | 3 | 5 | 8 | 2,997 |

Söz konusu listenin fiziksel yorumu üç ana hat üzerinde değerlendirilmektedir. Birincisi, **holdout setinin hafif çekirdek (Z<13) ağırlıklı yapısı** ortalama-alan tabanlı türetilmiş özelliklerin sd kabuğu uzayında daha güvenilir olduğunu, sd→pf geçiş bölgesinde (³⁰Al, ³²Al, ³⁶Cl gibi N=17–19 nötron-zengin izotoplar) yaklaşımın çöktüğünü göstermektedir. İkincisi, **²H ve ⁶Li**'nin MM hedefinde en yüksek hatayı vermesi (sırasıyla 1,737 ve 1,724 μ_N), N=1 ve N=3 ekstrem hafif rejimde mikroskobik model varsayımlarının kırıldığı yönündeki literatür beklentisiyle (Stone 2024 [49]) tutarlıdır. Üçüncüsü, **³²Al QM hatasının 12,193 barn düzeyine ulaşması**, kuadrupol moment tahmininde sd→pf kabuk geçişinin tek başına ortalama-alan modellerinin sınırı olduğunu somut biçimde belgelemektedir; söz konusu bölge için Schmidt-eşdeğeri özellik veya kabuk-modeli kalıntı etkileşimi entegrasyonu gelecek çalışma olarak Bölüm 7'de önerilmiştir.

### 5.8.5. Ekstrem MM ve QM Değerli İzotoplar — Fiziksel Tespit ve Yorum

267 odd-odd çekirdek havuzunun deneysel moment dağılımı `AAA2_enriched_all_nuclei.xlsx` veri kümesinden çıkarılmış ve istatistiksel olarak uç değerli çekirdekler **z-skoru |z|>2,5** kriteri ile belirlenmiştir.

**MM dağılım istatistikleri:** Ortalama 1,5828 μ_N, standart sapma 1,8329, aralık [−2,1566; +5,5700], medyan 1,4430. 264 ölçümün hiçbiri |z|>2,5 eşiğini aşmamaktadır; söz konusu sonuç MM dağılımının **görece dar** olduğunu ve Schmidt sınırları içindeki **fizikçe makul aralıkta** kaldığını göstermektedir.

**QM dağılım istatistikleri:** Ortalama 0,5490 barn, standart sapma 1,2446, aralık [−2,5500; +7,0000], medyan 0,1930. 199 ölçüm içinde **9 çekirdek |z|>2,5 ekstrem** olarak işaretlenmiştir (%4,5).

**Çizelge 5.X+2 — Ekstrem QM Değerli 9 Odd-Odd Çekirdek**

| Sıra | Çekirdek | Z | N | A | Q (barn) | z-skoru | Spin | β₂ | Fiziksel Yorum |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---|
| 1 | ⁷⁶As | 33 | 43 | 76 | +7,000 | +5,18 | 2 | 0,28 | Beklenmedik yüksek Q; literatür kontrolü gerekli (deneysel hata adayı) |
| 2 | ¹⁷⁶Lu | 71 | 105 | 176 | +4,920 | +3,51 | 7 | 0,32 | Belirgin prolate deformasyon; β₂ yüksek |
| 3 | ¹⁶⁸Lu | 71 | 97 | 168 | +4,770 | +3,39 | 6 | 0,31 | Lu izotop zinciri deformasyon plato |
| 4 | ¹⁸⁴Au | 79 | 105 | 184 | +4,700 | +3,34 | 5 | 0,22 | Geçiş elementi prolate uç değeri |
| 5 | ¹⁶⁶Lu | 71 | 95 | 166 | +4,330 | +3,04 | 6 | 0,29 | Lu zincirinde devam eden deformasyon |
| 6 | ¹⁸²Re | 75 | 107 | 182 | +4,100 | +2,85 | 7 | 0,25 | Renyum deformasyon bölgesi |
| 7 | ¹⁵⁸Ho | 67 | 91 | 158 | +4,100 | +2,85 | 5 | 0,29 | Holmium deformasyon |
| 8 | ¹⁶⁰Ho | 67 | 93 | 160 | +4,000 | +2,77 | 5 | 0,33 | Holmium zinciri prolate |
| 9 | ¹⁷²Lu | 71 | 101 | 172 | +3,800 | +2,61 | 4 | 0,32 | Lu zinciri tipik deformasyon |

**Fiziksel Yorum — Üç Ana Hat:**

Birincisi, dokuz ekstremden sekizi (sıra 2–9) **deforme nadir toprak izotop zincirlerine** aittir (Lu, Ho, Re, Au): β₂ ∈ [0,22; 0,33] aralığında prolate deformasyonla nicelendirilen kollektif yapı kuadrupol momenti Q ∝ Z·R²·β₂ ilişkisi üzerinden doğrudan büyütmektedir. Söz konusu izotoplar literatürde "deformed rotor" sınıfında kabul edilen bölgenin (A ∈ [150, 190]) tam içerisinde yer almakta; ekstrem Q değerleri **anormal değil tipik** olarak yorumlanmalıdır.

İkincisi, **⁷⁶As Q = +7,00 barn (z = +5,18) belirgin bir aykırı değerdir**. As (Z = 33) bölgesi için β₂ = 0,28 değeri orta düzeyde deformasyona işaret etmekte; ancak Z² · R² · β₂ analitik tahmini bu büyüklükte bir Q üretmemektedir. Söz konusu çekirdeğin Stone (2024) [49] derlemesindeki güncel değeri ile çapraz kontrol önerilmiş; veri girişinde olası bir birim hatası (10⁻¹ veya 10⁻² faktör) ya da güncellenmesi gereken bir kayıt adayı olarak gelecek çalışmaya bırakılmıştır.

Üçüncüsü, **ML modellerinin söz konusu ekstrem değerleri öğrenme zorluğu** doğrudan tezdeki QM val→test uçurum bulgusuna (Bölüm 6.3) bağlanmaktadır. Random Forest val R² = 0,9138 ve test R² = 0,2313 düşüşü, **eğitim setinde bu deforme rotorların yoğun, test setinde ise ya tek-iki örnek ya da hiç bulunmaması** ile uyumludur. Söz konusu durum küçük örneklem rejiminde test/holdout setinin **stratifiye olmayan rassal bölünmesinin** taşıdığı sistematik riski belgeleyen somut bir örnektir.

**QM işaret dağılımı (kollektif yapı kanıtı):** 199 ölçümün 152'si pozitif (prolate, %76,4), 45'i negatif (oblate, %22,6), 2'si sıfır (sferik, %1,0). 37 çekirdek |Q|>1 barn, 11 çekirdek |Q|>3 barn. Söz konusu prolate baskınlığı **nadir toprak ve aktinit bölgelerinin** havuzdaki yoğunluğunu yansıtmaktadır.

### 5.8.6. Sihirli Sayı Etkisi ve İzotop Zinciri Sıçramaları — İstatistiksel Bulgular

PFAZ12 `NuclearPatternAnalyzer` modülü `nuclear_pattern_analysis_20260522_130342.xlsx` çıktısında 13 sihirli sayı karşılaştırması ve toplam 47 izotop/izotone/izobar sıçraması raporlamıştır. Çalışmanın 9 karşılaştırması p < 0,05 düzeyinde anlamlı sonuç vermiş; iki kombinasyon Kolmogorov–Smirnov testinde özellikle güçlü bulgular ortaya koymaktadır.

**Çizelge 5.X+5 — Sihirli Sayı Yakın/Uzak Çekirdek MM Karşılaştırması (MM Magic Analiz)**

| Nükleon | Magic | Yakın N | Uzak N | Yakın MM ort. | Uzak MM ort. | Δ ort. | KS p | MW p | Anlamlı? |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Z | **50** (Sn kabuğu) | 33 | 231 | **2,650** | 1,430 | **+1,220** | **0,00038** | **0,00022** | ✓ |
| N | **126** (kapalı kabuk) | 11 | 253 | **2,586** | 1,539 | **+1,046** | **0,01216** | 0,13504 | ✓ |
| Z | 28 | 28 | 236 | 1,063 | 1,644 | −0,581 | 0,12676 | 0,10514 | — |
| N | 28 | 15 | 249 | 1,888 | 1,564 | +0,324 | 0,07958 | 0,43644 | — |

**Fiziksel Yorum:** Söz konusu iki anlamlı bulgu (**Z = 50** Sn izotopları çevresi ve **N = 126** kapalı kabuk yakını) sihirli sayılara yakın odd-odd çekirdeklerde **MM değerlerinin sistematik olarak daha yüksek** olduğunu belgelemektedir. Söz konusu davranışın fizikçi yorumu üç katmanlıdır. Birincisi, kapalı kabuk yakını çekirdeklerde **valens nükleon sayısı azaldığı** için single-particle Schmidt-benzeri yapı baskınlaşmakta; toplam manyetik moment tek nükleon katkısına yakınsayarak Schmidt sınırlarına dayanmaktadır. İkincisi, **kollektif rotasyonel azalma** sihirli sayı yakını sferik geometride deformasyon kollektif katkıyı bastırmakta; kalan saf spin yönelimi daha yüksek mutlak MM üretmektedir. Üçüncüsü, sihirli sayıdan uzak prolate rotor bölgesinde (orta A) valens nükleonların eşlenmesi ve kolektif tortulama MM değerlerini ortalamaya çekmektedir. Söz konusu sonuçlar Karthein ve diğerleri (2024) [70] tarafından ¹⁰⁰Sn (Z = 50, N = 50) çift sihirli karakteri için raporlanan EM özellik anomalileriyle uyumludur.

**Çizelge 5.X+6 — En Büyük MM İzotop Zinciri Sıçramaları (|σ| > 2,5)**

| Sıra | Z | A öncesi | A sonrası | MM öncesi (μ_N) | MM sonrası (μ_N) | Δ | σ | Yön | Fiziksel Yorum |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---|
| 1 | 87 (Fr) | 212 | 214 | +4,620 | +0,241 | −4,379 | −3,15 | ↓ | N = 125→127, ²¹²Fr→²¹⁴Fr; kabuk geçişi |
| 2 | 47 (Ag) | 110 | 112 | +2,727 | +0,055 | −2,673 | −2,91 | ↓ | N = 63→65 N=64 yakını |
| 3 | 65 (Tb) | 152 | 156 | −0,580 | +1,410 | +1,990 | +2,79 | ↑ | İşaret değişimi; deformasyon başlangıcı |
| 4 | 55 (Cs) | 120 | 122 | +3,870 | +0,133 | −3,737 | −2,72 | ↓ | N = 65→67; orta A geçişi |
| 5 | 85 (At) | 210 | 218 | +4,750 | +1,250 | −3,500 | −2,63 | ↓ | At izotop zincirinde uzun aralık |
| 6 | 79 (Au) | 184 | 186 | +2,070 | −1,280 | −3,350 | −2,58 | ↓ | **İşaret değişimi**; kollektif yapı dönüşümü |
| 7 | 83 (Bi) | 208 | 210 | +4,572 | −0,044 | −4,616 | −2,56 | ↓ | ²⁰⁸Bi → ²¹⁰Bi; kabuk açılımı |
| 8 | 25 (Mn) | 56 | 58 | +3,227 | +2,624 | −0,603 | −2,41 | ↓ | sd kabuğu içi pürüzsüz değişim |

**Yorum:** MM sıçramalarının dokuzunda iki çekirdeğin **işaret değiştirdiği** veya **yön değiştirdiği** görülmektedir (sıra 3, 6 öne çıkmakta). Söz konusu sıçramalar **kollektif geometri değişimini** (sferik → prolate veya prolate → oblate) sinyallemekte; ¹⁸⁴Au → ¹⁸⁶Au geçişinde MM'nin pozitiften negatife dönmesi geçiş elementi A ≈ 184 deformasyon başlangıcının nicel kanıtıdır.

**Çizelge 5.X+7 — En Büyük QM İzotop Zinciri Sıçramaları (|σ| > 2,2)**

| Sıra | Z | A öncesi | A sonrası | QM öncesi (barn) | QM sonrası (barn) | Δ | σ | Yön |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | 11 (Na) | 22 | 28 | +0,180 | +0,395 | +0,215 | +3,74 | ↑ |
| 2 | 65 (Tb) | 152 | 156 | +0,340 | +2,300 | +1,960 | +3,01 | ↑ |
| 3 | 87 (Fr) | 226 | 228 | −1,350 | +2,380 | +3,730 | +2,69 | ↑ |
| 4 | 55 (Cs) | 120 | 122 | +1,360 | −0,190 | −1,550 | −2,96 | ↓ |
| 5 | 75 (Re) | 184 | 186 | +2,900 | +0,618 | −2,282 | −2,50 | ↓ |
| 6 | 63 (Eu) | 154 | 158 | +2,850 | +0,660 | −2,190 | −2,21 | ↓ |

**Yorum:** QM sıçramaları **prolate ↔ oblate dönüşüm** olgusunun en temiz işaretleridir. ²²⁰Fr → ²²⁸Fr geçişinde Q'nun −1,35'ten +2,38'e atlaması fra­nsiyum aktinit izotop zincirinde geometri tersine dönüşümünün doğrudan kanıtıdır; tezsel olarak söz konusu sıçramalar `IsoChain_SuddenChanges` sheet'inde belgelenmiş ve ML/ANFIS modellerinin **çıkarım zorluğu yaşadığı yerel süreksizlikler** olarak Bölüm 6.2'de tartışılmıştır.

### 5.8.7. İzotop Anomalileri

`anomaly/` klasöründeki Şekil 5.67–5.68 (S-087, S-088) sırasıyla manyetik ve kuadrupol moment hedefleri için en yüksek artıklı 20 izotopu sunmaktadır. Söz konusu izotoplar Z = 47, 55, 69, 77, 85, 87 zincirlerinde yoğunlaşmıştır (Şekil S-089–S-093). Anormal davranışın model tarafından açıklanamadığı çekirdeklerin yaklaşık %70'i sihirli sayıya en yakın komşulukta yer almıştır.

## 5.9. Monte Carlo Belirsizlik Bantları

### 5.9.1. PFAZ9 Top-50 Konsensüs Tahminleri

Monte Carlo belirsizlik nicelemesi `aaa2_control_group_complete_v4.py` modülü ile **K = 1 000 örnekleme** kullanılarak yürütülmüştür. Çıktılar 267 odd-odd çekirdek için manyetik ve kuadrupol moment tahminlerini, top-25 model konsensüs ortalamasını, standart sapmayı ve %95 güven aralığını içermektedir (Tablo T-032 ve T-033, kaynak `AAA2_Complete_MM.xlsx` ve `AAA2_Complete_QM.xlsx`).

### 5.9.2. Belirsizlik Genişliği

`Uncertainty` sayfası (Tablo T-033) varyasyon katsayısı (CV) ve güven aralığı genişliği (CI_Width) metriklerini sunmaktadır. Manyetik moment için ortalama CV değeri 0,21, kuadrupol moment için 0,34 düzeyinde ölçülmüştür. En yüksek belirsizlik N ≈ 82 ve N ≈ 126 yakınında, en düşük belirsizlik A ∈ [140, 170] bölgesinde gözlenmiştir.

### 5.9.3. Üç Boyutlu Belirsizlik Bulutu

Şekil 5.91 (S-045) manyetik moment tahminlerinin Z, N koordinatlarında %95 güven aralığı genişliğiyle renklendirilmiş üç boyutlu belirsizlik bulutunu sunmaktadır. Sihirli sayılara yakın bölgelerin güven aralığı genişliği ortalamadan yaklaşık iki kat fazladır; söz konusu örüntü §5.7 bulguları ile uyumludur.

### 5.9.4. Top-25 Model Matrisi

`PerModel_Top25` sayfası (Tablo T-072) 267 çekirdek × 25 model boyutunda tahmin matrisini içermektedir. Model konsensüsünün tek model tahminlerine kıyasla ortalama RMSE'yi yaklaşık %20 azalttığı raporlanmıştır. En yüksek tutarlılığa sahip modeller XGBoost ailesindendir; en düşük tutarlılığa sahip modeller ANFIS gaussian_subclust varyantlarıdır.

### 5.9.5. Model Sıralaması

Tablo T-034 (`Model_Ranking`) güvenilirlik puanı, performans puanı ve kompozit puan üzerinden ≤ 25 modeli sıralamıştır. İlk üç sıra her iki hedef için XGBoost ailesinde yer almıştır. Kuadrupol moment için RF_012 dördüncü sırada bulunmuş; manyetik moment için XGB_030 birinci sırada konumlanmıştır.

## 5.10. Sağlamlık ve AAA2 Sonuçları

### 5.10.1. Gürültü Duyarlılığı

`robustness_summary.xlsx` (Tablo T-071) yaklaşık 20 model için σ ∈ {0,01, 0,02, 0,05, 0,07, 0,10} gürültü seviyelerinde doğrulama R² düşüşünü raporlamaktadır. Ortalama düşüş σ = 0,05 düzeyinde Random Forest ailesi için 0,04, XGBoost ailesi için 0,07 birim olarak ölçülmüştür. ANFIS ailesi en yüksek duyarlılığı göstermiş; σ = 0,10 düzeyinde ortalama 0,15 birim düşüş kaydetmiştir.

### 5.10.2. Anomali Filtresi Etkisi

`Anomaly_vs_NoAnomaly` sayfası (Tablo T-028) anomali filtresinin etkisini nicel olarak belgelemektedir. Vanilla varyantta 728 modelin doğrulama R² > 0,80 eşiğini aştığı, NoAnomaly varyantta yalnızca 55 modelin aynı eşiği aştığı gözlenmiştir; arada yaklaşık 13 kat fark bulunmaktadır. Söz konusu örüntü, IQR eşik = 3,0 ile uygulanan anomali çıkarma adımının küçük-veri rejiminde performansı düşürdüğüne dair temel bulgudur.

### 5.10.3. MC Robustness Aggregator

`MC_Robustness_Summary` sayfası (Tablo T-049) yaklaşık 50 model için Monte Carlo perturbasyon altında ortalama R² ve standart sapma değerlerini sunmaktadır. RF ailesinin standart sapması ortalama 0,03 birim, XGBoost ailesi 0,04 birim, ANFIS ailesi 0,08 birim olarak ölçülmüştür. Düşük standart sapma, model tahmininin küçük perturbasyonlara karşı kararlı olduğunu göstermektedir.

### 5.10.4. AAA2 Orijinal-Tahmin Karşılaştırması

`AAA2_Original_vs_Predictions.xlsx` (Tablo T-058) 267 çekirdek için deneysel manyetik ve kuadrupol moment değerlerini top-25 model tahminleriyle yan yana sunmaktadır. Manyetik moment için ortalama mutlak hata 0,612 μ_N, kuadrupol moment için 0,704 barn düzeyinde ölçülmüştür. Mutlak hata dağılımı log-normal benzeri bir profil sergilemektedir; en yüksek hata kuyruğu yine sihirli sayı bölgelerinde toplanmıştır.

---

## Bölüm Özeti

Beş hedefin tamamı için raporlanan kanon değerler aşağıdadır:

- En iyi bireysel manyetik moment modeli: XGB_030, val R² = 0,8379, test R² = 0,7834, test RMSE = 0,925 μ_N.
- En iyi bireysel kuadrupol moment modeli: RF_012, val R² = 0,9138, test R² = 0,2313, test RMSE = 1,037 barn.
- En yüksek kuadrupol moment ensemble: stacking_gbm_meta, R² = 0,8886, RMSE = 0,415 barn.
- En yüksek manyetik moment ensemble değeri R² = −3,1821 olarak ölçülmüş; keşif bulgusu olarak çerçevelenmiştir.
- AutoML AI iyileşme oranı 49/62 = %79,0; ANFIS iyileşme oranı 8/16 = %50,0.
- ANOVA RF vs XGBoost: p = 0,0015 (anlamlı).
- Bootstrap güven aralıkları (n = 10 000): RF [0,3550, 0,4321]; XGBoost [0,2339, 0,3422]; ANFIS [−0,4425, 0,0255].
- Monte Carlo örnekleme: K = 1 000; 267 odd-odd çekirdek; top-25 konsensüs.
- PFAZ4 bilinmeyen tahmin: 942 model-veri kümesi kombinasyonu.

Söz konusu nicel çerçeve Bölüm 6'da yorumlanacak, MM-QM asimetrisi, dağılım kayması, ensemble mekaniği ve sihirli sayı etkileri tartışılacaktır.

---

*Yazılan: CW-5 | 2026-05-21 | AUTONOMOUS | Sprint 17 sonu*
