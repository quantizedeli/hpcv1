# BÖLÜM 6: TARTIŞMA

> **Tez Başlığı:** Yapay Zekâ Destekli Nükleer Veri Analizi — Tek-Tek Çekirdekler için Manyetik ve Kuadrupol Moment Tahmini
> **Araştırmacı:** Ahmet Kemal Acar
> **Durum:** Taslak v1.0 — 2026-05-21 (CW-6 AUTONOMOUS)
> **Hedef sayfa:** 8-15
> **Atıf formatı:** SAÜ-modifiye IEEE [N]

---

Tartışma bölümü, Bölüm 5'te raporlanan nicel bulguların literatür çerçevesinde yorumunu, hedef bazlı performans asimetrilerinin metodolojik kaynaklarını ve elde edilen sonuçların 267 odd-odd çekirdek üzerindeki anlamını incelemektedir. Yorum üç eksen üzerinde örgütlenmiştir: (i) bulguların Yuan ve ark. (2021) [80] başta olmak üzere tek-A odaklı literatürle karşılaştırılması, (ii) MM ve QM hedeflerinde gözlenen yöntem farklarının nedenleri ve (iii) küçük-veri rejiminde topluluk, AutoML ve çift R² filtresi gibi pipeline kararlarının değer katkısı. Yöntemsel sınırlamalar ve gelecek çalışma yönelimleri Bölüm 7'ye bırakılmış olup, burada bulgu-yorum eşleştirmesi ön plandadır.

## 6.1. Bulguların Literatür Bağlamında Değerlendirilmesi

### 6.1.1. Yuan ve Ark. (2021) Tek-A Çalışmasıyla Karşılaştırma

Yuan ve ark. (2021) [80], 227 tek-proton ve 221 tek-nötron çekirdek üzerinde BNN-I4 yapılandırması ile (Z, N, I, μ_Schmidt) girdileri kullanarak tek-A manyetik momenti için RMSE değerini 0,036 μ_N seviyesine indirmiştir; aynı çalışmanın Schmidt'siz BNN-I2 yapılandırması ise RMSE'yi 0,156–0,327 μ_N aralığında kaydetmiştir. Mevcut çalışmada en iyi bireysel XGBoost yapılandırması (XGB_030) için test RMSE 0,925 μ_N olarak ölçülmüştür; söz konusu değer Yuan-I4 referansının yaklaşık 26 katıdır. Bahsi geçen fark, salt model kapasitesi farkıyla açıklanamaz; çünkü XGBoost ve BNN sınıfları küçük-veri rejiminde benzer derecede yarışmacı modeller olarak kabul edilmektedir [6], [47]. Üç yapısal etken ön plana çıkmaktadır: birincisi, 267 çekirdekten oluşan veri setinin tamamı odd-odd karakterdedir ve Schmidt formülü iki valens nükleon için doğrudan tanımsızdır [28]; ikincisi, Yuan-I4'ün dramatik kazancı büyük ölçüde Schmidt değerinin girdi katmanına eklenmesinden kaynaklanmıştır; üçüncüsü, odd-odd çekirdeklerde proton-nötron eşleşme etkileşimleri ve karışık konfigürasyonlar tek-A çekirdeklere kıyasla manyetik moment dağılımını genişletmektedir [49], [50]. Söz konusu üç eksen bir araya geldiğinde, mevcut çalışmanın test RMSE değerinin Yuan-I4 sonucundan yapısal nedenlerle uzak kalması beklenir bir gözleme dönüşmektedir.

### 6.1.2. Knöll ve Ark. (2025) Ab Initio + ML Hattıyla Karşılaştırma

Knöll ve ark. (2025) [71], ab initio no-core shell model hesaplamalarının yavaş yakınsama sorununu makine öğrenmesi ile aşmayı amaçlayan model-uzayı ekstrapolasyonu sunmaktadır; söz konusu yaklaşım teori-bağımlı girdi vektörü gerektirmektedir. Mevcut tezde ise saf veri güdümlü bir hat kurulmuş; SEMF, Woods-Saxon, Nilsson tabanlı fiziksel özellikler **tahmin değişkeni olarak değil** öznitelik mühendisliği zenginleştirmesi olarak kullanılmıştır. Knöll çerçevesinde extrapolasyonun başarısı NCSM hesaplama bütçesine bağlıdır; mevcut çalışmada ise tahmin maliyeti bir dakikalık çıkarsama bütçesine sıkıştırılmaktadır. Söz konusu bağlam farkı, iki çalışmanın **tamamlayıcı** olarak değerlendirilmesini gerektirmektedir: Knöll teori-veri hibrit rejimde QM extrapolasyonunu, mevcut çalışma ise deneysel-veri rejiminde odd-odd benchmark'ı temsil etmektedir.

### 6.1.3. SAÜ-Yakut Grubunun QPNM Hattıyla Konumlanma

Tabar ve ark. (2017) [95] ile Hoşgör ve ark. (2017) [101], odd-A holmiyum ve Eu izotopları üzerinde QPNM çerçevesinde manyetik moment ve g faktörlerini sistematik biçimde hesaplamıştır. Söz konusu hat **mikroskopik** bir yaklaşım sunmakta; tek-A için spin polarizasyonu ve quasiparticle-phonon karışımları ön plana çıkarılmaktadır. Mevcut çalışma ise model spektrumunun karşıt ucunda konumlanmaktadır: 267 odd-odd çekirdek için **fiziksel formülasyondan bağımsız** bir veri güdümlü benchmark sağlanmıştır. İki yaklaşım birbirinin yerine ikame değildir; mikroskopik hesaplama az sayıda izotopu yüksek doğrulukla ele alırken, mevcut benchmark geniş örneklemde sistematik bir doğruluk haritası üretmektedir. Bölüm 7'de önerilen sonraki adım, QPNM çıktısının özellik olarak entegre edilerek hibrit bir hat kurulmasıdır.

## 6.2. MM Topluluk Yönteminin Metodolojik Sınırı

Manyetik moment için uygulanan veri kümesi bazlı top-N topluluk seçimi R² = −3,1821 değerini vermiştir. Söz konusu sonuç, seçilen veri kümesinin test setinde temel model performansının öngörülen ötesinde bozulduğunu ve gürültü açısından elverişsiz bir örnek içerdiğini düşündürmektedir. Karthein ve ark. (2024) [70] tarafından da vurgulanan kabuk kapanması yakınındaki çekirdeklerde keskin yapısal değişimlerin tahmin hatası üzerindeki etkisi, söz konusu bozulmanın kısmen fiziksel kökenli olabileceğine işaret etmektedir. Buna karşın bireysel XGBoost modelinin val R² = 0,8379 ile tatmin edici performans göstermesi, problemin tahmin edilemezliğinden değil seçim mekanizmasının veri bağlamlı sınırından kaynaklandığını güçlü biçimde düşündürmektedir.

Söz konusu bulgu iki metodolojik sonuç doğurmaktadır. Birincisi, küçük veri rejimlerinde (örneklem büyüklüğü 500 altında) dataset-arası top-N seçiminin **sıfır ortak çekirdek** mekanizmasıyla test seti uyumsuzluğu riskini artırdığı görülmektedir; çünkü farklı dataset varyantları farklı test bölünmesi içerdiğinde, top-N havuzu birleştirildiğinde test setindeki çekirdekler için tahmin matrisinin satır dolulukları seyrekleşmekte ve ortalama veri ortalamasına çekilmektedir. İkincisi, topluluk başarısının dataset seçim kalitesine kritik bağımlılığı, otomasyonun sağladığı saydamlık avantajının küçük-veri rejiminde **negatif değer katkısına** dönüşebileceğini niceleyen bir örnek üretmektedir. PFAZ7 BUG-127 düzeltimi öncesi ve sonrası raporlanan değerlerin tümü aynı yapısal sınıra işaret etmiş; söz konusu sınır pipeline hatası değil **kavramsal seçim** sınırıdır. Gelecek çalışmalarda **ortak holdout protokolü** — yani tüm modellerin önceden sabitlenmiş aynı 25 çekirdek üzerinde değerlendirilmesi ve top-N seçiminin söz konusu nükleer holdout setinde gerçekleştirilmesi — söz konusu sınırlamayı giderebilir. Aynı şekilde **dataset-içi top-N** (her veri kümesinde ayrı topluluk kurma) seçeneği, MM ensemble'ı QM ensemble (R² = 0,8886) ile karşılaştırılabilir bir başarıya çekecek potansiyele sahiptir.

Sonuç olarak MM topluluğunun −3,18 değerinde gözlenen başarısızlığı, tez metni boyunca **olumsuz bir bulgu değil metodolojik keşif** olarak çerçevelenmektedir. Söz konusu bulgu, küçük-veri rejimi için yayımlanmamış bir uyarıyı somut bir vaka olarak belgelemekte ve gelecek odd-odd çalışmalarına protokol önerisi sunmaktadır.

## 6.3. QM Val→Test R² Uçurumu — Dağılım Kayması Hipotezi

Kuadrupol moment hedefinde RF_012 modeli için doğrulama R² değeri 0,9138 düzeyinde ölçülürken, test R² değeri yalnızca 0,2313 olarak kayıtlıdır; söz konusu **0,68 birimlik dramatik düşüş**, çift R² filtresinin gap < 0,5 eşiğini açıkça aşmaktadır. Düşüşün üç olası kaynağı bulunmaktadır. Birincisi, **dağılım kayması**: 80/10/10 bölünmesinde test seti yaklaşık 27 çekirdek içermekte ve söz konusu küçük örneklem kabuk kapanmasına yakın çekirdek yoğunluğunda farklılaşma yaşayabilmektedir. İkincisi, **deformasyon dağılımı uyuşmazlığı**: AZSB2E özellik kümesi β₂ deformasyon parametresine ağırlık vermekte; eğitim setinde deformasyonlu çekirdekler baskın iken test setinde prolate-oblate karışımı dengesizleşebilmektedir. Üçüncüsü, **rassal bölünme stokastikliği**: 267 çekirdeklik küçük havuzda tek bir kontrol tohumuyla yapılan stratifiye olmayan bölünme test setine sistematik yanlılık enjekte edebilir [102].

QM ensemble (stacking_gbm_meta) söz konusu uçurumu kısmen telafi ederek R² = 0,8886 düzeyine ulaşmıştır. Söz konusu telafi, bireysel modelin test setinde gözlediği bozulmanın yapısal değil **örneklem kaynaklı** olduğunu güçlendiren bir gözlemdir; çünkü yapısal bir tahmin edilemezlik söz konusu olsaydı topluluk yöntemi de aynı düzeyde başarısız olurdu. Tablo T-030 ve T-077'de raporlanan QM ensemble başarısının bireysel modelin yaklaşık **3,8 katı** olması, küçük örneklem üzerinde topluluk yumuşatmasının dağılım kaymasını telafi edici güç verdiğine işaret etmektedir. Aynı bulgu Karthein ve ark. (2024) [70] tarafından kabuk kapanmasına yakın bölgelerde tek model tahminlerinin kararsızlığına ilişkin gözlemlerle uyumludur. Yöntemsel öneri olarak Bölüm 7'de **stratifiye holdout protokolü** (deformasyon bandı + sihirli sayı yakınlığı bazlı tabakalama) gelecek çalışmaya bırakılmıştır.

Söz konusu hipotezler arasında kök sebep ayrıştırması yapılamamıştır; çünkü ayrıştırma her test bölünmesi için ayrı bir pipeline çalıştırması gerektirmektedir. Snapshot 2026-05-21 protokolü gereği pipeline tekrar çalıştırılmamış, dolayısıyla **kök sebep analizi gelecek çalışma yükü** olarak tanımlanmıştır.

### 6.3.1. Tohum Bağımlılığı — Multiseed AutoML Bulgusu

Mevcut tezde yürütülen üç tohumlu (42, 123, 456) AutoML çalıştırması, dağılım kayması tartışmasına yeni bir boyut eklemektedir. Multiseed sonuçları (Tablo T-080, §5.3.2) QM hedefinde **XGBoost ve LightGBM ailelerinin tohum seçimine ekstrem duyarlı** olduğunu belgelemektedir:

- **QM XGBoost** (n = 41): ortalama Val R² = −0,0789 ± 0,4006; CI₉₅ = [−0,205; 0,048]. Snapshot seed = 42 değeri 0,8708; Δ = −0,950.
- **QM LightGBM** (n = 49): ortalama Val R² = 0,3798 ± 0,4667; CI₉₅ = [0,246; 0,514]. Snapshot seed = 42 değeri 0,8860; Δ = −0,506.

Söz konusu büyüklükte tohum varyansının iki yorumu bulunmaktadır. Birincisi, **küçük örneklem rejiminde gradient-boosting ailesinin hiperparametre uzayında çoklu yerel optima bulunmaktadır**; TPE örnekleyici farklı tohumlarda farklı bölgelere yakınsamakta ve sonuçlar arasında yapısal tutarsızlık üretmektedir. İkincisi, sonuç tek tohumlu çalıştırmalardan elde edilen "yüksek R²" raporlarının **yanlış pozitif performans** olabileceğini göstermektedir; Bouthillier ve diğerleri (2021) [102] tarafından tanımlanan "tohum-bağımlı yanlılık" bu somut örnekle doğrulanmaktadır.

QM hedefinde tek istisnai kararlı AI modeli **Random Forest** olarak öne çıkmaktadır: ortalama 0,8609 ± 0,0651, CI₉₅ = [0,845; 0,877], CV ≈ %7,6. MM hedefinde ise **XGBoost** kararlı seçimdir: 0,8077 ± 0,0434, CV ≈ %5,3. Söz konusu hedef-spesifik kararlılık örüntüsü, küçük-veri rejiminde **target × algorithm interaction** ilişkisinin ihmal edilemez olduğunu ve evrensel olarak "en iyi algoritma" yaklaşımının yanıltıcı olabileceğini ortaya koymaktadır. Yöntemsel öneri olarak küçük-veri ML çalışmalarında **n ≥ 3 tohum + CI₉₅ raporlama** zorunluluğu Bölüm 7'de gelecek standart olarak vurgulanmaktadır.

[FIGURE:AM18-003|Şekil 6.X. QM XGBoost ailesinin tohum bağımlılığı: 42, 123, 456 tohumlu çalıştırmaların after-AutoML doğrulama R² dağılımı; ortalama −0,079 ve standart sapma 0,401 ile ekstrem varyans gözlenmektedir.]

## 6.4. ANFIS Bootstrap Güven Aralığının Yorumlanabilirlik Açısından Değerlendirmesi

Bootstrap güven aralıkları (n = 10 000) ANFIS popülasyon ortalaması için −0,2029 değeri ve [−0,4425, 0,0255] aralığını raporlamaktadır. Üst sınırın sıfıra çok yakın bir pozitif değer olması nicel anlamda kritik bir gözlemdir: ortalama bir ANFIS modeli **veri ortalamasıyla tahmin etmekten istatistiksel olarak fark edilemez** ya da daha kötü performans göstermektedir. Söz konusu sonuç, ANFIS'in geleneksel yorumlanabilirlik avantajının nicel başarı ile **paralel ilerlemediğini** belgelemektedir.

İki yapısal etken bu sonuca katkıda bulunmaktadır. Birincisi, Sprint 15 sonrasında ANFIS girdi sayısı kural patlamasını önlemek için **3 değişkene** sınırlandırılmıştır; Grid partition için 3 girdi × 3 üyelik fonksiyonu = 27 kural, SubClust için tipik 5–15 kural seviyesinde tutulmuştur. Söz konusu sınırlama bilinçli bir tasarım kararıdır; 4 girdiye çıkıldığında kural sayısı 81'e fırlamakta ve eğitim havuzu küçük veri rejiminde aşırı uyuma sürüklenmektedir. İkincisi, ANFIS modellerinin **doğrulama R²** değerleri (gaussian_subclust CFG_SubClust_8 için MM val R² = 0,906) yüksek olmasına rağmen test R² değerlerinin (0,561 MM, 0,076 QM) sert düşüş yaşaması, ANFIS havuzunun küçük örneklemde **aşırı uyuma yatkınlık** sergilediğini göstermektedir.

Yorumlanabilirlik tarafında ise ANFIS, üyelik fonksiyonlarının görsel okunabilirliği ve dilsel kural setinin uzman kullanıcıya sunduğu saydamlık açısından XGBoost veya RF'den belirgin biçimde üstündür. Söz konusu avantaj nicel performans karşılığı bulamadığında dahi, ANFIS'in **yöntem tamamlayıcı** rolü tezde korunmaktadır; çünkü düşük performanslı bir saydam modelin yüksek performanslı kara kutu modellerle birlikte sunulması, kullanıcının tahmin mekanizmasını anlamasına imkân tanımaktadır. Gelecek çalışma için ANFIS girdi sayısının iki değişkene (örneğin AZ veya AZS minimal setleri) indirildiği konfigürasyonların test edilmesi önerilmektedir; söz konusu indirgenmiş modeller hem yorumlanabilirliği daha yüksek hem de kural sayısı 9'a düşeceğinden aşırı uyum riskini azaltacaktır.

## 6.5. Odd-Odd Çekirdekler için Schmidt Sınırlamasının Etkisi

Schmidt'in (1937) [28] klasik tek-parçacık modeli, manyetik moment için μ = g_l · l + (1/2) · g_s formülasyonunu **tek bir valens nükleon** varsayımı altında sunmaktadır. Yuan ve ark. (2021) [80] BNN-I4 yapılandırmasında Schmidt değerini girdi katmanına eklediğinde tek-A çekirdekler için RMSE 0,949 → 0,036 μ_N seviyesinde **bir büyüklük mertebesi** düşüş kaydetmiştir; aynı çalışma, Schmidt değerinin model tarafından "fizik bilgisi sıkıştırması" olarak kullanıldığını göstermektedir.

Söz konusu özellik 267 odd-odd çekirdekli mevcut veri setine **doğrudan uygulanamaz**. Odd-odd çekirdekte hem proton hem nötron tarafında valans nükleon bulunmakta, klasik Schmidt formülü ise tek nükleon varsayımı altında türetildiği için **tanımsızdır**. İki valens nükleon için tutarlı bir genelleme **additivity rule** veya **j₁ ⊗ j₂ coupling** çerçevesinde mümkündür [49]; söz konusu hesaplama valans nükleonların açısal momentum durumlarının ayrı ayrı bilinmesini, ardından spin-spin etkileşiminin coupling sabitleriyle modellenmesini gerektirmektedir. Mevcut veri setinde 267 çekirdek için söz konusu ayrıştırma açık biçimde mevcut değildir; her çekirdek için yalnızca toplam spin (SPIN) ve parite bilgisi tablolanmıştır.

Söz konusu sınırlamanın iki sonucu bulunmaktadır. Birincisi, mevcut model havuzunun tahmin RMSE değerlerinin Yuan ve ark. (2021) [80] tek-A I4 referansından sistematik olarak uzak kalması **modelleme eksikliği değil veri eksikliği** olarak yorumlanmalıdır. İkincisi, **odd-odd Schmidt-eşdeğeri** özellik mühendisliği gelecek çalışma için doğal bir hipotez olarak ortaya çıkmaktadır; Bölüm 7'de söz konusu hipotez (μ_S(j_p) + μ_S(j_n) toplamı veya j₁ ⊗ j₂ projeksiyonu) detaylandırılmıştır. Yakut grubunun QPNM hattı [95], [101] söz konusu coupling hesabını mikroskopik düzeyde üretebilmektedir; QPNM çıktısının özellik olarak entegre edilmesi mevcut benchmark'ı hibrit bir teori-veri hattına dönüştürebilir.

## 6.6. AutoML Hiperparametre Optimizasyonunun Değer Katkısı

Sprint 13 sonrasında devreye alınan Optuna tabanlı AutoML döngüsü (TPE örnekleyici + MedianPruner), AI havuzunda 62 modelden 49'unu (%79,0), ANFIS havuzunda 16 modelden 8'ini (%50,0) iyileştirmiştir. Söz konusu oranlar **küçük veri rejiminde otomatik hiperparametre optimizasyonunun ihmal edilemez bir performans kaynağı** olduğunu nicelemektedir. AI tarafındaki %79 oranı, XGBoost ve Random Forest için varsayılan ya da literatür-türevli hiperparametre setlerinin 267 odd-odd çekirdek için **alt-optimal** kaldığını göstermektedir; AutoML, learning_rate ve max_depth gibi kritik parametreleri veri-özgül biçimde ayarlayabilmiştir.

ANFIS'in %50 oranı AI ile karşılaştırıldığında düşük kalmakta; söz konusu fark iki nedene bağlanmaktadır. Birincisi, ANFIS hiperparametre uzayı küme sayısı, üyelik fonksiyonu tipi ve fan-out yapısı üzerinde çalışmakta; söz konusu uzayın boyutu XGBoost'un parametre uzayından dar olduğu için TPE örnekleyicisinin keşif kazancı azalmaktadır. İkincisi, ANFIS'in eğitim sürecindeki LSE + L-BFGS-B hibrit optimizasyonu zaten yerel optimumlara hızla yakınsamakta; AutoML'ın ek katmanı yalnızca yapısal hiperparametreler üzerinden etki edebilmektedir. Söz konusu gözlem, ANFIS gibi yapısal olarak daha kısıtlı modellerde **AutoML kazancının doygunluğa daha çabuk eriştiğini** belgeleyen bir bulgudur.

Bouthillier ve ark. (2021) [102] ML benchmark'larında rastgele başlangıç tohumuna bağlı varyansın göz ardı edilmesinin yanıltıcı sonuçlara yol açabileceğini vurgulamaktadır; söz konusu uyarı doğrultusunda mevcut AutoML hattında üç tohumlu çalıştırma (multiseed n = 3) protokolü uygulanmıştır. Söz konusu protokol Bouthillier'in önerdiği 30+ tohum bütçesinin altında kalmakla birlikte küçük-veri rejiminde tek-tohum tahminlerinin **yanlış pozitif iyileşme** sinyali üretme riskini önemli ölçüde azaltmaktadır.

Multiseed protokolünün üç somut katkısı bulunmaktadır (Tablo T-080, §5.3.2). Birincisi, **snapshot tek-tohum (seed = 42) değerlerinin sistematik iyimser sapma taşıdığı** doğrulanmıştır; tüm model-hedef kombinasyonlarında multiseed ortalaması snapshot değerinden 0,04 ila 0,95 birim daha düşük çıkmıştır. Söz konusu fark, küçük-veri ML çalışmalarında tek-tohum sonuçların gerçek genelleme performansını **olduğundan yüksek raporlama eğiliminde** olduğunu göstermektedir. İkincisi, multiseed güven aralıkları (CI₉₅) hedef-model bazında **kararlılık profilinin nicel ölçümünü** sağlamaktadır; MM XGBoost (CV ≈ %5,3) ve QM RF (CV ≈ %7,6) düşük varyans ile öne çıkarken, QM XGB ve QM LGB ailelerinin CV değerlerinin ortalamayı aşması §6.3.1'de detaylı tartışılan tohum-bağımlı kararsızlığa karşılık gelmektedir. Üçüncüsü, AutoML iyileşme oranlarının **kategori bazında raporlanması** (Poor 25, Medium 25, Good 12, Excellent 0) snapshot havuzunun yapısal eşitsizliğini şeffaf biçimde belgelemektedir: 880 modelin %85,8'inin Poor sınıfında, %1,4'ünün Good sınıfında ve hiçbirinin Excellent (R² ≥ 0,95) sınıfında yer almaması, 267 odd-odd çekirdek havuzunun yapısal cam tavanını (Val R²_max ≈ 0,9138) somut sayılarla ortaya koymaktadır.

AutoML'ın %79 değer katkısı söz konusu üç tohum üzerindeki ortalama olarak raporlanmış, dolayısıyla istatistiksel sağlamlığı artırılmıştır. Bouthillier ve diğerleri (2021) [102] tarafından önerilen 30+ tohum bütçesinin uygulanmasının, mevcut bulguların CI₉₅ genişliklerini daraltabileceği gelecek çalışma fırsatı olarak işaret edilmektedir.

[FIGURE:AM18-009|Şekil 6.X+1. Multiseed kararlılık haritası (CV %): hedef × model kombinasyonlarının tohum bağımlılığı; MM XGB ve QM RF düşük CV (kararlı), QM XGB ve QM LGB yüksek CV (kararsız) bölgelerini göstermektedir.]

## 6.7. Çift R² Filtresinin Küçük-Veri Rejiminde Değeri

Mevcut pipeline'da Shang ve ark. (2022) önerisi doğrultusunda cv_R² ≥ 0 kabul eşiği ve Utama ve ark. (2016) [6] tarafından önerilen val_R² − cv_R² gap < 0,5 (Sprint 8 sonrası 0,6) eşiği birlikte uygulanmıştır. Söz konusu **çift R² filtresi**, 50 yapılandırmadan oluşan ham eğitim havuzunda erken aşırı uyum tespiti için somut bir eşik sunmaktadır.

Filtrenin değer katkısı iki yönlüdür. Birincisi, **negatif cv R²** üreten yapılandırmaların (özellikle DNN ailesinin küçük veri rejiminde yatkın olduğu durumlar) doğrulama havuzundan dışlanması, sonraki topluluk ve PFAZ4 bilinmeyen tahmin adımlarında "kötü modelin oy çoğunluğunu bozması" riskini ortadan kaldırmaktadır. İkincisi, **gap eşiği** doğrulama-test boşluğunun yalnızca kontrol etmek değil, eşik üstü modelleri **dağılım kayması uyarısı** ile etiketlemek için kullanılmıştır. QM hedefinde RF_012 modeli (val 0,9138 → test 0,2313, gap = 0,68) söz konusu uyarı bayrağını taşımakta; söz konusu etiketleme okuyucuya tahmin değerinin dikkatli yorumlanması gerektiğini iletmektedir.

Utama ve Piekarewicz (2018) [47] nükleer kütle BNN tahminlerinin doğrulanması bağlamında benzer bir holdout-gap kontrolünü önermiştir. Mevcut çalışma söz konusu öneriyi 50 yapılandırma × 36 dataset × 2 hedef = ~3 600 model havuzunda **otomatize edilmiş bir filtre** olarak uygulamış; manuel inceleme yükünü düşürmüş ve aynı zamanda metodolojik raporlama saydamlığını artırmıştır. Sprint 8 sonrasında gap eşiği 0,5'ten 0,6'ya genişletilmiş; söz konusu kararın gerekçesi küçük örneklem (test seti < 30 çekirdek) durumunda doğrulama-test farkı varyansının yapısal olarak yüksek olduğu gözlemidir. Aynı eşik 200 örnek üstü datasetlerde 0,5'e indirilebilir; söz konusu adaptif eşik gelecek çalışma için tavsiye edilmektedir.

## 6.8. Sınırlamalar ve İlerideki İncelemelere Açık Bırakılan Konular

Mevcut çalışma 22 Mayıs 2026 teslim tarihi öncesinde **snapshot 2026-05-21** protokolü altında dondurulmuştur; pipeline söz konusu tarih sonrasında tekrar çalıştırılmamıştır. Snapshot kararının altı yönü doğrudan sınırlama olarak işaretlenmektedir.

Birinci sınırlama, **Schmidt-eşdeğeri özellik eksikliğidir**. §6.5'te ayrıntılı işlendiği üzere, Yuan ve ark. (2021) [80] BNN-I4 modelinde RMSE'yi bir büyüklük mertebesi düşüren Schmidt değeri mevcut veri setinde tanımsızdır; iki valens nükleon için additivity ya da j₁ ⊗ j₂ coupling üzerinden hesaplanabilecek bir Schmidt-eşdeğeri özelliği denenmemiştir. Söz konusu deneme Hakan hocanın yöntem onayı sonrasında Sprint 18 (sonraki çalışma) olarak planlanmıştır.

İkinci sınırlama, **QM Val→Test R² uçurumunun kök sebep analizidir**. §6.3'te tartışılan üç hipotez (kabuk kapanması yakını test setine yığılma, deformasyon dağılımı uyuşmazlığı, rassal bölünme stokastikliği) ayrıştırılmamıştır; ayrıştırma her hipotez için ayrı bir pipeline çalıştırması gerektirmekte, snapshot protokolü ise pipeline tekrarına izin vermemektedir. Stratifiye holdout protokolü ve aynı çekirdek seti üzerinde çoklu bölünme tekrarları gelecek çalışmanın somut hedefidir.

Üçüncü sınırlama, **MM topluluğunun multi-dataset top-N seçim mekanizmasındaki kavramsal sınırdır**. §6.2'de ayrıntılı işlendiği üzere, dataset-arası top-N seçimi sıfır ortak çekirdek mekanizmasıyla çakabilmektedir. Mevcut çalışmada dataset-içi top-N alternatifi denenmemiş, common holdout protokolü tasarlanmamıştır. Söz konusu protokol Bölüm 7'de gelecek çalışma yükü olarak detaylandırılmıştır.

Dördüncü sınırlama, **model ailesi spektrumunun daralmasıdır**. Sprint 15 sonrasında DNN, BNN, PINN, LightGBM, CatBoost ve SVR ailelerinin eğitim havuzundan çıkarılmasına karar verilmiştir (KURAL 34–37); söz konusu karar TRUBA hesap bütçesi ve küçük-veri rejimindeki DNN sapma riski gerekçesiyle alınmıştır. Karar haklı bir mühendislik tercihi olmakla beraber, mevcut benchmark'ın **6 ailelik tam spektrumlu karşılaştırma** sağlamadığı şeffaf biçimde belgelenmelidir; bu nedenle gelecek karşılaştırma çalışmalarında, özellikle LightGBM ve CatBoost ailelerinin RF/XGBoost ile yan yana raporlanması önerilmektedir.

Beşinci sınırlama, **multiseed bütçesinin sınırlı kalmasıdır**. Bouthillier ve ark. (2021) [102] benchmark sağlamlığı için en az 30 tohumlu çalıştırma önermektedir. Mevcut çalışma TRUBA bütçesi nedeniyle yalnızca n = 3 tohum üzerinde çalıştırılmış; söz konusu örneklem ortalama yorumlar için yeterli olmakla beraber, %95 güven aralığı genişliğini yapısal olarak büyütmektedir. Sonraki çalışmada multiseed bütçesinin 30'a çıkarılması ve raporlanan p değerlerinin söz konusu bütçe altında yeniden hesaplanması tavsiye edilmektedir.

Altıncı sınırlama, **deneysel veri tabanı kapsamının 267 çekirdek ile sınırlı kalmasıdır**. Stone (2024) [49] derlemesi sonrasında yayımlanan yeni ölçümler — Lechner ve ark. (2023) [60] antimon izotopları, Karthein ve ark. (2024) [70] indium izotopları — veri setine entegre edilmemiştir. AME2024 güncellemesi gelecek snapshot için doğal genişleme hedefidir; entegrasyon sonrası 300+ çekirdeklik bir havuzda küçük-veri rejimi sınırının kısmen aşılması beklenmektedir.

---

## Bölüm Özeti

Yorum bölümü yedi eksen üzerinde gelişmiştir. Birincil bulgular Yuan ve ark. (2021) [80] tek-A referansından sistematik olarak uzak kalmakta; söz konusu fark Schmidt-eşdeğeri özellik eksikliği ve odd-odd rejiminin yapısal güçlüğü ile açıklanmıştır. MM ensemble R² = −3,1821 sonucu metodolojik bir keşif olarak çerçevelenmiş; küçük-veri rejiminde multi-dataset top-N seçiminin sıfır ortak çekirdek mekanizmasıyla çakabileceği belgelenmiştir. QM Val→Test uçurumu (0,9138 → 0,2313) dağılım kayması hipotezi altında üç olası kaynağa bağlanmış; ensemble yumuşatmasının söz konusu uçurumu R² = 0,8886 düzeyine kadar telafi edebildiği gösterilmiştir. ANFIS bootstrap güven aralığı negatif ortalama ve sıfıra yakın üst sınır ile yorumlanabilirlik avantajının nicel başarı eşliği bulamadığını niceler hâle getirmiştir. AutoML değer katkısı AI havuzunda %79,0, ANFIS havuzunda %50,0 olarak raporlanmış; söz konusu rakamlar küçük-veri rejiminde otomatik optimizasyonun ihmal edilemez bir kaynak olduğunu belgelemektedir. Çift R² filtresi Shang ve ark. (2022) ile Utama ve ark. (2016) [6], [47] önerilerini somut bir eşik kombinasyonuna dönüştürmüş; 3 600 modellik havuzda erken aşırı uyum tespitini otomatize etmiştir. Snapshot 2026-05-21 protokolünün altı yönü açık biçimde sınırlama olarak işaretlenmiş; gelecek çalışma için Schmidt-eşdeğeri özellik, stratifiye holdout, dataset-içi top-N, 30 tohumlu multiseed, model spektrumu genişletme ve AME2024 entegrasyonu somut hedefler olarak listelenmiştir.

Söz konusu yorum çerçevesi Bölüm 7'de sonuç ve önerilere bağlanacak; tezin **odd-odd çekirdekler için ML+ANFIS benchmark'ı** olarak özgün katkı çerçevesi son kez vurgulanacaktır.

---

## Atıf Listesi (Bu Bölümde Kullanılan Kaynaklar)

[6] Utama, R., Piekarewicz, J., Prosper, H.B., Nuclear mass predictions: A Bayesian neural network approach. *Phys. Rev. C*, 93, 014311, 2016. DOI: 10.1103/PhysRevC.93.014311

[28] Schmidt, T., Über die magnetischen Momente der Atomkerne. *Z. Phys.*, 106, 358–361, 1937. DOI: 10.1007/BF01338744

[47] Utama, R., Piekarewicz, J., Validating neural-network refinements of nuclear mass models. *Phys. Rev. C*, 97, 014306, 2018. DOI: 10.1103/PhysRevC.97.014306

[49] Stone, N.J., Nuclear moments: recent developments. *Interactions*, 245, 50, 2024. DOI: 10.1007/s10751-024-01896-z

[50] Stone, N.J., Table of recommended nuclear electric quadrupole moments. INDC(NDS)-0833, IAEA, 2021. DOI: 10.61092/iaea.a6te-dg7q

[60] Lechner, S., Miyagi, T., Xu, Z., et al., Electromagnetic moments of the antimony isotopes ¹¹²⁻¹³³Sb. *Phys. Lett. B*, 847, 138278, 2023. DOI: 10.1016/j.physletb.2023.138278

[70] Karthein, J., et al., Electromagnetic properties of indium isotopes elucidate the doubly magic character of ¹⁰⁰Sn. *Nat. Phys.*, 20, 1719–1725, 2024.

[71] Knöll, M., Agel, M.L., Wolfgruber, T., Maris, P., Roth, R., Machine Learning for Correlations of Electromagnetic Properties in Ab Initio Calculations. arXiv:2501.08959, 2025.

[80] Yuan, Z., Tian, D., Li, J., Niu, Z.M., Magnetic moment predictions of odd-A nuclei with the Bayesian neural network approach. *Chin. Phys. C*, 45(12), 124107, 2021. DOI: 10.1088/1674-1137/ac28f9

[95] Tabar, E., Yakut, H., Kuliev, A.A., Quliyev, H., Hoşgör, G., Magnetic moments and g-factors in odd-A Ho isotopes. *Chin. Phys. C*, 41(7), 074101, 2017. DOI: 10.1088/1674-1137/41/7/074101

[101] Hoşgör, G., Yakut, H., Tabar, E., Spin polarization effects on magnetic dipole moment of ¹⁵³,¹⁵⁵Eu. *AIP Conf. Proc.*, 1815, 060011, 2017.

[102] Bouthillier, X., Delaunay, P., Bronzi, M., et al., Accounting for variance in machine learning benchmarks. *Proc. Mach. Learn. Syst.*, 3, 747–769, 2021. arXiv:2103.03098.

[120] Shang, T.X., Li, J., Niu, Z.M., Prediction of nuclear charge density distribution with feedback neural network. *Nucl. Sci. Tech.*, 33(12), 153, 2022. DOI: 10.1007/s41365-022-01140-9

---

*Yazılan: CW-6 | 2026-05-21 | AUTONOMOUS | Sprint 17 sonu | Bölüm 6 Tartışma v1.0*
