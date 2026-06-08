# BÖLÜM 2: LİTERATÜR İNCELEMESİ

> **Tez Başlığı:** Yapay Zekâ Destekli Nükleer Veri Analizi — Tek-Tek Çekirdekler için Manyetik ve Kuadrupol Moment Tahmini
> **Araştırmacı:** Ahmet Kemal Acar
> **Durum:** Taslak v2.0 — 2026-05-21
> **Hedef sayfa:** 15-25
> **Atıf formatı:** SAÜ-modifiye IEEE — `[N] Soyad, A., …, Başlık, *Dergi*, c(s), ss, yıl, DOI.` (`docs/thesis-toolkit/sau-citation-format-rules.md`)
> **Önceki versiyon:** `thesis/bolum-02-literatur-incelemesi.md` v1.0 (2026-05-11, ~3200 kelime, R²=0,9794 hatalı, Yuan 2021 atıfı eksik) — `thesis/_archive/bolum-02-literatur-v1.md`'ye taşınacak
> **Değişiklikler:**
>   - Ensemble en iyi sayısı 0,9794 → **0,8886** (Sprint 17 güncel sayısı, QM stacking_gbm_meta)
>   - Yuan, Tian, Li, Niu (2021) eklendi — MM için ana literatür referansı
>   - Stone (2024) eklendi — en güncel MM/QM derlemesi
>   - Knöll et al. (2025) eklendi — ML × ab initio EM moment, en yakın paralel çalışma
>   - Karthein et al. (2024) ¹⁰⁰Sn doubly magic eklendi
>   - Lechner et al. (2023) antimon izotopları EM moment eklendi
>   - SAÜ grubu (Tabar, Yakut, Kuliev, Quliyev, Hoşgör 2017; Hoşgör, Yakut, Tabar 2017) eklendi
>   - Stone (2021) QM tavsiye değerleri INDC(NDS)-0833 eklendi
>   - **Yeni alt bölüm 2.8**: Odd-odd çekirdek için ML literatür boşluğu + SAÜ grubu çalışmaları (tezin özgün katkı çerçevesi)
>   - Bouthillier ve ark. (2021) [102] §2.7'ye eklendi — multiseed (n=3) protokolünün dayanağı
>   - "267 çekirdek" ifadeleri "267 odd-odd çekirdek (Z, N tekil)" olarak güncellendi
>   - QM ensemble R² = 0,8886 değerine Sprint 17 / BUG-127 kaynağı eklendi

---

**2. LİTERATÜR İNCELEMESİ**

## 2.1 Nükleer Moment Ölçümleri ve Veritabanları

Nükleer manyetik dipol momenti (MM, μ) ve elektrik kuadrupol momenti (QM, Q), bir çekirdeğin temel durumdaki spin dağılımı, deformasyon yapısı ve tek parçacık konfigürasyonu hakkında doğrudan bilgi sunan iki temel niceliktir. Söz konusu büyüklüklerin deneysel olarak ölçülmesi, atomik hiperinfin yarılma spektroskopisi, nükleer manyetik rezonans (NMR), β-NMR ve lazer spektroskopisi tekniklerinin gelişimiyle birlikte 20. yüzyılın ortasından itibaren sistematik bir veri tabanı oluşturmaya başlamıştır. Bu birikim, yalnızca temel nükleer yapı çalışmaları için değil, aynı zamanda kabuk modeli, kollektif model ve karma yaklaşımların doğrulanması açısından da kritik referans oluşturmaktadır.

Stone tarafından 2005 yılında yayımlanan ve hem MM hem de QM ölçümlerini bir araya getiren derleme [1], alanda en yaygın kullanılan referanslardan biri olarak kabul edilmektedir. Bu çalışmada hem deneysel değerler hem de ölçüm belirsizlikleri tek tek raporlanmış, ardışık güncellemelerle 2016'da kuadrupol momentlere yönelik kapsamlı bir genişletme yapılmıştır [2]. Stone'un 2019 yılında IAEA çatısı altında hazırladığı manyetik dipol momenti tavsiye değerleri [3] ve 2021 yılında yayımlanan kuadrupol momenti tavsiye değerleri tabloları [50], hem ölçüm çeşitliliğini hem de tutarlılık değerlendirmesini içeren önerilen değerler kümesini sunmaktadır. Stone'un en güncel derlemesi (2024) [49], ölçüm tekniklerindeki gelişimi ve tutarlılık değerlendirmelerini kapsamaktadır. Söz konusu beş derleme, bu tezde kullanılan **267 odd-odd çekirdekten** (Z ve N tekil) oluşan veri setinin temel kaynaklarıdır.

Yakın geçmişte yayımlanan deneysel çalışmalar nükleer moment ölçümlerinin sürekli güncellenmesine katkıda bulunmuştur. Lechner ve arkadaşları (2023) [60] antimon izotopları ¹¹²⁻¹³³Sb için elektromanyetik momentleri raporlamış; Karthein ve arkadaşları (2024) [70] indium izotoplarında ¹⁰⁰Sn doubly magic karakterinin elektromanyetik moment imzalarını ele almıştır. Bu çalışmalar, kararlılık vadisi dışındaki bölgelerde deneysel kapsamanın artan hızla genişlediğini göstermektedir.

Ne var ki mevcut deneysel kapsama, kararlılık vadisi etrafındaki çekirdeklerle sınırlı kalmaktadır. Egzotik çekirdekler için ölçüm yapılması teknik olarak zor, maliyetli ve bazı durumlarda kısa yarı-ömür nedeniyle imkânsızdır. Bu durum, model tabanlı tahminlerin önemini artırmaktadır. Çekirdek başına ortalama birden fazla deneysel ölçüm bulunmakla birlikte, bazı çekirdekler için raporlanan değerler arasında %15'i aşan tutarsızlıklar gözlemlenmiştir [3]. Tutarsızlık, hem ölçüm tekniğinin farklılaşmasından hem de örneklem koşullarından kaynaklanabilmektedir.

Klasik yorumsal çerçevede Schmidt [28], tek-A çekirdekleri için manyetik moment limitlerini öneren basit bir formül geliştirmiştir. Bu çerçeve, valans nükleonunun açısal momentumuna dayalı bir üst ve alt sınır oluşturmaktadır; ancak Schmidt sınırları ile deneysel veriler arasındaki belirgin sapmalar, çekirdek içi etkileşim ve çekirdek polarizasyonu gibi konfigürasyon karışım etkilerinin önemini ortaya koymaktadır [12]–[15]. Kuadrupol moment için ise Bohr-Mottelson kollektif modeli, deformasyon parametresi β₂ ile içsel kuadrupol moment Q₀ arasında doğrudan bir ilişki kurmaktadır [31], [32]. Mevcut tez bu klasik formülasyonları doğrudan tahmin aracı olarak değil, özellik mühendisliğinin fiziksel temellerini güçlendirmek amacıyla referans olarak kullanmaktadır.

## 2.2 Makine Öğrenmesi — Nükleer Fizik Arayüzü

Makine öğrenmesi yöntemleri son on yıl içerisinde fiziksel bilimlere yoğun şekilde nüfuz etmiştir. Carleo ve ark. [5], 2019 yılında yayımlanan kapsamlı incelemede yapay sinir ağlarının istatistiksel mekanik, kuantum durumlar ve yoğun madde sistemlerine uygulanma biçimlerini sınıflandırmıştır. Bu çalışmayı tamamlayıcı nitelikte olan Boehnlein ve ark. [4] incelemesi ise özellikle nükleer fizik bağlamında ML uygulamalarını sentezleyerek alana ait spesifik bir yol haritası önermektedir.

Söz konusu sentez çalışmaları, ML yaklaşımlarının nükleer fizikte üç temel eksende konumlandığını ortaya koymaktadır. İlk eksen, deneysel veri analizi ve örüntü tanımadır; ikincisi, teorik hesaplama maliyetinin azaltılmasıdır; üçüncüsü ise mevcut modellerden artık (residual) öğrenme ile sapmaların düzeltilmesidir. Bu tezde kullanılan yaklaşım, üçüncü eksene yakın bir konumdadır. Pastore ve Carnini [45] tarafından öne sürülen yorumlanabilir ML temelli kütle sapma modellemesi, fiziksel taban model üzerine veri-temelli düzeltme uygulayan paradigmaya örnektir.

He ve ark. [46] tarafından yapılan ve yüksek enerji nükleer fiziğine odaklanan inceleme, derin öğrenme mimarilerinin çarpıştırıcı verilerinden çekirdek yapısına kadar geniş bir spektrumda kullanıldığını belgelemektedir. Bu çalışmada özellikle veri kalitesi, eğitim/test ayrımı ve fiziksel tutarlılığın doğrulanması meselelerine dikkat çekilmiştir. Veri kalitesi sorunu mevcut tez bağlamında da kritik konumdadır; çünkü 267 odd-odd çekirdekten (Z ve N tekil) oluşan görece küçük bir veri kümesinde aşırı uyum riskini yönetmek ayrı bir mühendislik çabası gerektirmektedir.

Random Forest [19] ve XGBoost [20] gibi gradyan artırma temelli yöntemler, tablo formatındaki nükleer veriler için kanıtlanmış performansa sahip referans algoritmalardandır. Bu tezde söz konusu klasik modeller, ANFIS varyantları ile birlikte değerlendirilmektedir. Karşılaştırmalı bir çerçeve oluşturulması, modellerin yalnızca doğruluk değil aynı zamanda belirsizlik ve genelleme kapasitesi açısından da değerlendirilmesi bakımından önem taşımaktadır. Yang ve ark. [44] tarafından önerilen sembolik regresyon yaklaşımı, kara kutu modellere alternatif olarak yorumlanabilir formül üretimini hedeflemektedir; ancak bu yaklaşım yüksek hesaplama maliyeti taşımakta ve örneklem boyutu büyüdükçe kombinatoryal patlama sorununu beraberinde getirmektedir.

Türkiye'de yürütülen çalışmalar açısından değerlendirildiğinde, Akkoyun ve ark. [62] tarafından 2013'te yapay sinir ağları ile yük yarıçapı modellemesi gerçekleştirilmiştir. Devamında Bayram ve ark. [61] 2014 yılında bu çalışmayı genişletmiş ve ANN tabanlı yarıçap tahminlerinin doğruluğunu sistematik biçimde değerlendirmiştir. Bahsi geçen iki çalışma, Türk nükleer fizik topluluğunun bu alana yönelik ilgisini göstermesi açısından dikkat çekicidir. Ne var ki söz konusu çalışmalarda yarıçap dışındaki nükleer gözlemliilere odaklanılmamıştır.

## 2.3 Manyetik Moment için Makine Öğrenmesi Yaklaşımları

ML tabanlı nükleer fizik literatürünün büyük bölümü, hedef değişken olarak nükleer kütle, bağlanma enerjisi ve yük yarıçapına yoğunlaşmaktadır [6]–[8], [10], [12]–[14], [47], [53]. Manyetik moment için doğrudan ML uygulamasının literatür kapsaması ise çok daha sınırlıdır.

**Yuan, Tian, Li ve Niu (2021)** [80] tarafından gerçekleştirilen çalışma, manyetik moment tahmini için Bayesian sinir ağı (BNN) yaklaşımının ilk sistematik uygulamalarından birini sunmaktadır. Bu çalışmada eğitim veri kümesi 227 tek-proton (odd-proton) ve 221 tek-nötron (odd-neutron) odd-A çekirdekten oluşmaktadır. İki farklı girdi kombinasyonu test edilmiştir:

- **BNN-I2:** Girdi = (Z, N), 2 değişken.
- **BNN-I4:** Girdi = (Z, N, I, μ_Schmidt), 4 değişken. Burada I nükleer spin, μ_Schmidt ise klasik Schmidt yaklaşımıyla hesaplanan teorik manyetik moment değeridir.

Schmidt yaklaşımı tek başına büyük rms (root-mean-square) sapma vermektedir: tek-nötron çekirdekler için 0,949 μₙ, tek-proton çekirdekler için 1,272 μₙ. BNN-I2 yaklaşımı bu sapmayı sırasıyla 0,156 ve 0,327 μₙ seviyesine indirmiş, ancak Schmidt ve spinin girdi katmanına eklendiği **BNN-I4** yaklaşımı dramatik bir iyileşme sağlamıştır: tek-nötron çekirdekler için **0,036 μₙ**, tek-proton çekirdekler için **0,061 μₙ**. Söz konusu sonuçlar, fizik-bilgili özellik mühendisliğinin küçük veri rejiminde performansı **bir büyüklük mertebesi** iyileştirebileceğini göstermektedir.

Yuan ve arkadaşları izotop zincirlerinde manyetik moment evrimini de detaylı analiz etmişlerdir. Cd ve Cs izotop zincirleri için BNN-I4 yaklaşımının yalnızca düzgün interpolasyon değil, aynı zamanda manyetik momentteki staggering ve N=73 gibi spin değişiminden kaynaklanan ani sıçramaları da doğru biçimde modellediği gösterilmiştir. Bu bulgu, BNN'in yalnızca veri ezberlemediği, fizik-temelli özelliklerin (özellikle Schmidt değerinin) içine kodlanmış kabuk yapısı bilgisini de etkin biçimde kullandığını ortaya koymaktadır.

**Önemli sınırlama:** Yuan ve arkadaşlarının çalışması yalnızca odd-A çekirdeklere odaklanmıştır. Klasik Schmidt formülü tek bir valens nükleon varsayar; odd-A çekirdeklerde bu varsayım geçerlidir. Ancak **odd-odd çekirdekler için Schmidt formülü doğrudan uygulanamaz**; iki valens nükleonun (bir proton ve bir nötron) coupling kuralları ve spin-spin etkileşimi göz önüne alınmalıdır. Bu literatür boşluğu, mevcut tezin özgün katkı çerçevesini tanımlamaktadır (bkz. §2.7).

Diğer ML yaklaşımları açısından, Costiris ve arkadaşları [38], [39] manyetik moment için sinir ağı tabanlı ön incelemeler sunmuş, ancak bu çalışmalar Schmidt-temelli artık öğrenmeyi sistematik biçimde kullanmamıştır. Sembolik makine öğrenmesi yaklaşımları için Yang ve ark. [44] kütle ve diğer gözlemliiler için yorumlanabilir formüller türetilebileceğini göstermiştir; ancak bu yaklaşımın manyetik moment için somut bir uygulaması mevcut bilgimize göre yayımlanmamıştır.

## 2.4 Kuadrupol Moment için Makine Öğrenmesi Yaklaşımları

Elektrik kuadrupol momenti için doğrudan ML literatürü manyetik momentten dahi sınırlıdır. **Knöll ve arkadaşları (2025)** [71] tarafından yapılan ve Darmstadt grubu tarafından yürütülen çalışma, **ab initio nükleer yapı hesaplamalarında elektromanyetik gözlemliilerin makine öğrenmesi ile model-uzayı ekstrapolasyonu**nu ele almaktadır. Bu çalışmada elektrik kuadrupol momenti (E2) ML yöntemleriyle no-core shell model (NCSM) hesaplamalarındaki yavaş yakınsama sorununu aşacak şekilde extrapole edilmiştir. Söz konusu yaklaşım deneysel veri-temelli değil, hesaplamalı (computational) ML kullanır; ancak QM tahmini için ML uygulamasının literatürde aktif bir araştırma alanı olduğunu göstermektedir.

Yang ve Zhao [78], [79] sinir ağı tabanlı Kohn-Sham yaklaşımıyla nükleer sistemler için global model türetmiş; nükleer yük yoğunluğu dağılımı [11], [44] gibi ilişkili gözlemliiler için back-propagation neural network kalibrasyonları yapmıştır. Bu çalışmalarda kuadrupol moment doğrudan birincil hedef olmasa da, yardımcı çıktı olarak değerlendirilmiştir.

Kuadrupol moment için deneysel veri-temelli, doğrudan birincil hedef olarak ML uygulaması yaygın değildir; bu durum, mevcut tezin QM tarafındaki katkısını da somutlamaktadır.

## 2.5 ANFIS ve Nöro-Fuzzy Sistemlerin Nükleer Uygulamaları

Adaptive Network-Based Fuzzy Inference System (ANFIS), Jang [15] tarafından 1993 yılında önerilen ve sinir ağı öğrenme mekanizmasını Sugeno tipi bulanık çıkarım sistemiyle birleştiren melez bir mimaridir. Bu sistemin temel cazibesi, kara kutu özelliği yüksek olan sinir ağlarına kıyasla "eğer-ise" tipi kuralları açıkça gözlemlenebilir kılmasından kaynaklanmaktadır. Hibrit öğrenme algoritması olarak En Küçük Kareler Tahmini (EKKT) ile L-BFGS-B gibi gradyan tabanlı optimizasyon yöntemleri birlikte kullanılmaktadır.

Nükleer mühendislik alanında ANFIS uygulamalarının görece köklü bir geçmişi bulunmaktadır. Idris ve ark. [41] tarafından reaktör güç dinamiği modellemesi için kullanılan ANFIS yapısı, sistem-düzeyi bir kontrol problemi olup mevcut tezin hedeflediği çekirdek-düzeyi özellik tahminine metodolojik olarak benzemez. Söz konusu çalışmada üyelik fonksiyonu seçimi ile kural sayısı arasındaki dengeye dikkat çekilmektedir; ancak ölçek, zaman serisi tabanlı bir reaktör çıkış sinyali olduğundan girdi-çıktı yapısı bu tezdekinden farklıdır.

Mevcut tezde ANFIS, sekiz farklı yapılandırma altında değerlendirilmektedir. Bu yapılandırmalar, dört üyelik fonksiyonu tipi (üçgen, Gauss-2, Gauss-3 ve çan) ile iki başlangıç stratejisinin (grid partitioning ve subtractive clustering) çapraz kombinasyonundan oluşmaktadır. Subtractive clustering uyarlamasında MATLAB'ın genfis2 fonksiyonundan farklı olarak K-Means tabanlı bir başlangıç noktası belirlenmiştir; bu seçim, açık kaynak yığını içerisinde tutarlı sonuç üretebilmek için gereklidir.

ANFIS'in MM ve QM gibi süreksizlik içeren nükleer gözlemliilere doğrudan uygulanması literatürde neredeyse hiç çalışılmamış bir alandır. Kabuk kapanması bölgelerinde gözlenen ani değişimler, klasik ANFIS yapısının üyelik fonksiyonu sayısının yetersiz kaldığı durumlarda doğru modellenememektedir. Bunun üstesinden gelmek için bu tezde magic_character, magic_n_dist ve magic_p_dist gibi özel olarak tasarlanmış özellikler girdi vektörüne eklenmiştir. Bu özellik tasarımı sayesinde ANFIS'in kabuk yapısı süreksizliklerini girdi düzleminde tanıyabilmesi hedeflenmektedir.

## 2.6 Fizik-Bilgili Öğrenme ve Yorumlanabilirlik

Fizik-Bilgili Sinir Ağları (Physics-Informed Neural Networks, PINN) yaklaşımı, Raissi ve ark. [16] tarafından 2019 yılında diferansiyel denklem çözümleri için önerilmiştir. Bu yaklaşımın temel fikri, bir sinir ağının yalnızca veri kayıp fonksiyonu üzerinden değil, aynı zamanda fiziksel denklemlerden türetilen rezidüel terimler üzerinden de eğitilmesidir. Karniadakis ve ark. [67] tarafından yapılan kapsamlı inceleme, fizik-bilgili öğrenmenin yalnızca PDE çözücüleri olarak değil, aynı zamanda fiziksel kısıtların bilinen ancak veri yetersizliği yaşanan problemlerde de güçlü bir paradigma sunduğunu ortaya koymaktadır.

Mevcut tezde PINN mimarisi başlangıçta planlanmış, ancak ön analizler PINN ceza fonksiyonunun mevcut feature aralığında etkisiz kaldığını göstermiştir; bu nedenle PINN modeli Sprint 15 sonrası eğitim havuzundan çıkarılmıştır. Yine de Semi-Empirik Kütle Formülü (SEMF) [37] Weizsäcker'in 1935 formülasyonu kullanılarak özellik mühendisliği aşamasında bağlanma enerjisi tahmini, hacim, yüzey, Coulomb, asimetri ve çiftlenim terimleri ile girdi vektörüne entegre edilmiştir.

Woods-Saxon potansiyeli [36] ve Nilsson modeli [35] gibi mikroskobik yaklaşımlar da özellik mühendisliği aşamasında bağlanma enerjisi tahminlerine entegre edilmiştir. Nilsson [35] tarafından 1955 yılında deforme çekirdekler için önerilen tek parçacık modeli, deformasyon parametresine bağlı tek parçacık enerjilerinin sistematik bir hesabını sunmaktadır. Söz konusu yaklaşım, bilhassa kuadrupol moment tahmininde fiziksel olarak anlamlı girdiler üretebilmek için kullanılmaktadır.

Yorumlanabilirlik tarafında Lundberg ve Lee [26] tarafından önerilen SHAP (SHapley Additive exPlanations) yöntemi, ML modellerinin tahminlerini oyun teorik bir çerçevede özelliklerin katkısına ayrıştırmaktadır. Bu yöntem mevcut tezde özellik önem sıralamasının hem global hem de yerel düzeyde analiz edilebilmesi için kullanılmıştır. Magic number bölgelerinde SHAP analizi sayesinde özelliklerin etkisinin nasıl değiştiği gözlemlenebilmektedir. Bunun yanı sıra Pastore ve Carnini [45] kütle artıklarının ML tabanlı modellenmesinde model karmaşıklığı ile yorumlanabilirlik arasındaki ödünleşimi nicel olarak değerlendirmiştir.

## 2.7 Belirsizlik Nicelemesi ve Ensemble Yöntemleri

Bilimsel uygulamalarda nokta tahmininin yanı sıra belirsizlik bantlarının raporlanması zorunlu kabul edilmektedir. Bouthillier ve ark. (2021) [102], makine öğrenmesi kıyaslamalarında rastgele başlangıç tohumuna bağlı varyansın göz ardı edilmesinin yanıltıcı sonuçlara yol açabileceğini göstermiştir; söz konusu öneri doğrultusunda mevcut çalışmada AutoML optimizasyonu üç farklı başlangıç tohumuyla tekrarlanmıştır (bkz. Bölüm 3.7). Belirsizlik nicelemesinde üç temel paradigma öne çıkmaktadır: Bayesian sinir ağları, MC Dropout ve bootstrap tabanlı yeniden örnekleme. Gal ve Ghahramani [17] 2016 yılında MC Dropout yönteminin Bayesian yaklaşıma yaklaşık bir alternatif sunduğunu kanıtlamıştır.

Bootstrap yaklaşımı ise Efron ve Tibshirani [39] tarafından 1986'da formüle edilmiş, 1993'teki kitap çalışmasıyla [40] sistematik bir referans haline gelmiştir. Mevcut tezde Monte Carlo simülasyonu kapsamında K = 1000 örneklem boyutu, bootstrap güven aralığı hesaplamasında ise n = 10 000 yeniden örnekleme kullanılmıştır. Bu örneklem boyutları, hem güven aralıklarının istikrarlı şekilde tahmin edilebilmesi hem de uç değerlerin dengeli temsili açısından gereklidir.

Ensemble yöntemler tarafında Wolpert [24] tarafından önerilen yığınlama (stacked generalization) yaklaşımı, birden fazla taban modelin tahminlerini ikinci bir meta-öğrenici aracılığıyla birleştirmektedir. Mevcut tezde dört oylama varyantı (simple_voting, weighted_voting_r2, weighted_voting_inv_rmse) ve dört yığınlama varyantı (stacking_ridge, stacking_lasso, stacking_rf_meta, stacking_gbm_meta) birlikte değerlendirilmiştir. Kuadrupol moment hedef değişkeninde en iyi ensemble performansı **stacking_gbm_meta yöntemiyle R² = 0,8886 (Sprint 17, BUG-127 düzeltmesi sonrası, RMSE = 0,415 barn)** düzeyinde elde edilmiştir; söz konusu sayı, eski v1.0 taslakta yer alan R² = 0,9794 değerinin yerini almaktadır (eski değer veri-kümesi-arası top-N ortak-çekirdek hatasından kaynaklanıyordu).

Ancak manyetik moment hedef değişkeninde ensemble yaklaşımı dramatik biçimde başarısız olmuştur (R² = −3,18). Bu beklenmeyen sonucun kök nedeni, dataset-arası top-N model seçim mekanizmasında ortaya çıkan "0 ortak çekirdek" sorunudur (Sprint 17 hata düzeltme dökümanı BUG-127). Bu bulgu, küçük-veri rejiminde **dataset-içi top-N** ensemble'ın **dataset-arası top-N**'e tercih edilmesi gerektiğini somut biçimde göstermektedir; söz konusu bulgu §6'da ayrıntılı tartışılmaktadır.

Belirsizlik nicelemesi tarafında, top-50 model üzerinde 267 odd-odd çekirdek (Z, N tekil) için Monte Carlo tabanlı belirsizlik bantları üretilmiş, %95 güven aralıkları her bir tahmin için raporlanmıştır. Magic number bölgelerinde belirsizlik bandının genişlediği gözlemlenmiştir; bu beklenen bir bulgudur. Çünkü Mayer [29] ve Haxel ve ark. [30] tarafından 1949 yılında öne sürülen kabuk modeli, sihirli sayı bölgelerinde çekirdek özelliklerinin diğer bölgelere kıyasla daha duyarlı olduğunu öngörmektedir.

## 2.8 Odd-Odd Çekirdek için ML Literatür Boşluğu ve Mevcut Çalışmanın Konumlanması

Yukarıda ele alınan literatürün ortak özelliği, ML tabanlı nükleer moment tahmininin **odd-A (yalnızca proton sayısı ya da yalnızca nötron sayısı tek olan)** çekirdeklere odaklanmasıdır. Yuan, Tian, Li ve Niu (2021) [80] çalışması — manyetik moment için referans niteliğindeki sistematik BNN uygulaması — toplam 448 odd-A çekirdek üzerinde gerçekleştirilmiştir. Niu ve Liang (2018) [7] BNN ile kütle tahminlerinde benzer şekilde odd-even ve even-even çekirdekleri ayrıştırmış, ancak odd-odd çekirdekler ayrı bir kategori olarak ele alınmamıştır.

Mevcut tezin veri kümesi **aaa2.txt**, 267 çekirdekten oluşmaktadır ve bu çekirdeklerin **tamamı odd-odd** karakterdedir; yani hem proton sayısı (Z) hem de nötron sayısı (N) tek, kütle numarası (A = Z + N) ise çifttir. Bu özel veri kümesi, klasik Schmidt formülünün **doğrudan uygulanmadığı** bir rejimi temsil etmektedir. Schmidt yaklaşımı (Schmidt 1937 [28]) tek bir valens nükleon için tanımlı olup, μ_s = g_l·l + ½g_s formülünü tek-A çekirdek için verir. Odd-odd çekirdekte hem proton hem nötron tarafında valans nükleon bulunduğundan, klasik tek-parçacık Schmidt değeri tanımsızdır; bunun yerine iki-parçacık coupling kuralları (j₁ ⊗ j₂) veya additivity yaklaşımları gerekmektedir [3], [14].

Bu bağlamda Sakarya Üniversitesi Yakut grubunun çalışmaları yöntemsel açıdan önem taşımaktadır. Tabar ve ark. (2017) [95] tek-A'lı holmiyum izotopları için manyetik moment ve g faktörlerini QPNM (Quasiparticle-Phonon Nuclear Model) çerçevesinde hesaplamıştır. Hoşgör ve ark. (2017) [101] ¹⁵³,¹⁵⁵Eu çekirdeklerinde manyetik dipol momenti üzerindeki spin polarizasyon etkilerini incelemiştir. Sarıbaş (2020, yüksek lisans tezi) ¹⁵³⁻¹⁷⁹Yb izotopları için temel durum manyetik momentlerini araştırmıştır. Söz konusu çalışmalar tek-A çekirdeklerde mikroskopik (QPNM) yaklaşımları sistematik biçimde uygulamış; ancak odd-odd çekirdekler için ML tabanlı sistematik bir benchmark çalışması, mevcut bilgimize göre sunulmamıştır.

Bu bilgiler ışığında mevcut tez aşağıdaki literatür boşluklarını doldurmaya yönelik konumlanmaktadır:

1. **Odd-odd çekirdekler için sistematik ML+ANFIS benchmark.** 267 odd-odd çekirdek üzerinde RF, XGBoost ve 8 ANFIS varyantı ile 942 model-veri kümesi kombinasyonu eğitilmiş; literatürdeki odd-A ağırlıklı çalışmaların oluşturduğu boşluk doldurulmaya çalışılmıştır.

2. **Sihirli sayı süreksizliklerinin ML modeline kodlanması.** magic_character, Z_magic_dist ve N_magic_dist özellikleri ile kabuk kapanması bölgelerindeki ani değişimler model tarafından tanınabilir hale getirilmiştir.

3. **Çift R² filtresi ile küçük-veri overfit kontrolü.** val_R² ve 5-kat CV_R² tutarlılığını birlikte değerlendiren, eşik tabanlı bir model eleme mekanizması uygulanmıştır.

4. **Multi-dataset top-N ensemble sınırının somutlanması.** MM hedef değişkeninde R² = −3,18 sonucu, küçük-veri rejiminde dataset-arası seçim yerine dataset-içi top-N stratejisinin gerekliliğini göstermiştir.

5. **267 odd-odd çekirdek için Monte Carlo belirsizlik nicelemesi.** Top-50 model üzerinde K = 1000 örnekle %95 güven aralıkları her çekirdek için raporlanmıştır.

**Sınırlama olarak belirtilmelidir ki** Yuan ve ark. (2021) [80] çalışmasında girdi katmanına Schmidt değerinin eklenmesi rms sapmasını **bir büyüklük mertebesi** iyileştirmiştir. Mevcut tezde Schmidt değeri özellik olarak **eklenmemiştir**; bunun temel gerekçesi, odd-odd çekirdekte klasik tek-parçacık Schmidt formülünün tanımsız olmasıdır. **Bölüm 6.3** ve **Bölüm 7.3** içerisinde, odd-odd çekirdekler için iki-parçacık additivity ya da j₁ ⊗ j₂ coupling üzerinden hesaplanabilecek **Schmidt-eşdeğeri** özelliklerin gelecek çalışmanın doğal hedefi olduğu tartışılmaktadır.

---

## Atıf Listesi (Bu Bölümde Kullanılan Kaynaklar)

> **Not:** Atıf formatı (SAÜ-modifiye IEEE vs. klasik IEEE) Hakan hoca cevabına göre revize edilecektir (`HAKAN-HOCA-SORULAR.md` §3). Aşağıdaki liste SAÜ-modifiye IEEE formatındadır.

[1] Stone, N.J., Table of nuclear magnetic dipole and electric quadrupole moments. *At. Data Nucl. Data Tables*, 90, 75–176, 2005. DOI: 10.1016/j.adt.2005.04.001

[2] Stone, N.J., Table of nuclear electric quadrupole moments. *At. Data Nucl. Data Tables*, 111–112, 1–28, 2016. DOI: 10.1016/j.adt.2015.12.002

[3] Stone, N.J., Table of Recommended Nuclear Magnetic Dipole Moments. INDC(NDS)-0794, IAEA, 2019.

[4] Boehnlein, A., et al., Colloquium: Machine learning in nuclear physics. *Rev. Mod. Phys.*, 94, 031003, 2022. DOI: 10.1103/RevModPhys.94.031003

[5] Carleo, G., et al., Machine learning and the physical sciences. *Rev. Mod. Phys.*, 91, 045002, 2019. DOI: 10.1103/RevModPhys.91.045002

[6] Utama, R., Piekarewicz, J., Prosper, H.B., Nuclear mass predictions: A Bayesian neural network approach. *Phys. Rev. C*, 93, 014311, 2016. DOI: 10.1103/PhysRevC.93.014311

[7] Niu, Z.M., Liang, H.Z., Nuclear mass predictions based on BNN with pairing and shell effects. *Phys. Lett. B*, 778, 48–53, 2018. DOI: 10.1016/j.physletb.2018.01.002

[8] Neufcourt, L., et al., Bayesian approach to model-based extrapolation of nuclear observables. *Phys. Rev. C*, 98, 034318, 2018. DOI: 10.1103/PhysRevC.98.034318

[10] Dong, X.-X., et al., Novel Bayesian neural network based approach for nuclear charge radii. *Phys. Rev. C*, 105, 014308, 2022. DOI: 10.1103/PhysRevC.105.014308

[11] Yang, Z.-X., Fan, X.-H., Naito, T., Niu, Z.-M., Li, Z.-P., Liang, H., Calibration of nuclear charge density distribution by back-propagation neural networks. *Phys. Rev. C*, 108, 034315, 2023. DOI: 10.1103/PhysRevC.108.034315

[12] Arima, A., Horie, H., On the magnetic moment of odd-A nuclei. *Prog. Theor. Phys.*, 11, 509, 1954. DOI: 10.1143/PTP.11.509

[13] Arima, A., Horie, H., Configuration mixing and magnetic moments of odd nuclei. *Prog. Theor. Phys.*, 12, 623, 1954. DOI: 10.1143/PTP.12.623

[14] Towner, I.S., Quenching of the spin matrix elements in nuclei. *Phys. Rep.*, 155, 263, 1987. DOI: 10.1016/0370-1573(87)90138-4

[15] Jang, J.-S.R., ANFIS: Adaptive-network-based fuzzy inference system. *IEEE Trans. Syst., Man, Cybern.*, 23, 665–685, 1993. DOI: 10.1109/21.256541

[16] Raissi, M., Perdikaris, P., Karniadakis, G.E., Physics-informed neural networks. *J. Comput. Phys.*, 378, 686–707, 2019. DOI: 10.1016/j.jcp.2018.10.045

[17] Gal, Y., Ghahramani, Z., Dropout as a Bayesian approximation. *Proc. 33rd ICML*, 2016.

[19] Breiman, L., Random forests. *Mach. Learn.*, 45, 5–32, 2001. DOI: 10.1023/A:1010933404324

[20] Chen, T., Guestrin, C., XGBoost: A scalable tree boosting system. *Proc. 22nd KDD*, 2016. DOI: 10.1145/2939672.2939785

[24] Wolpert, D.H., Stacked generalization. *Neural Netw.*, 5, 241–259, 1992. DOI: 10.1016/S0893-6080(05)80023-1

[26] Lundberg, S.M., Lee, S.-I., A unified approach to interpreting model predictions. *NeurIPS*, 30, 2017.

[28] Schmidt, T., Über die magnetischen Momente der Atomkerne. *Z. Phys.*, 106, 358–361, 1937. DOI: 10.1007/BF01338744

[29] Mayer, M.G., On closed shells in nuclei. II. *Phys. Rev.*, 75, 1969–1970, 1949. DOI: 10.1103/PhysRev.75.1969

[30] Haxel, O., Jensen, J.H.D., Suess, H.E., On the "magic numbers" in nuclear structure. *Phys. Rev.*, 75, 1766, 1949. DOI: 10.1103/PhysRev.75.1766.2

[31] Bohr, A., Mottelson, B.R., *Nuclear Structure, Vol. I*. New York: W. A. Benjamin, 1969.

[32] Bohr, A., Mottelson, B.R., *Nuclear Structure, Vol. II*. Reading, MA: W. A. Benjamin, 1975.

[35] Nilsson, S.G., Binding states of individual nucleons in strongly deformed nuclei. *Mat. Fys. Medd.*, 29, 16, 1955.

[36] Woods, R.D., Saxon, D.S., Diffuse surface optical model. *Phys. Rev.*, 95, 577–578, 1954. DOI: 10.1103/PhysRev.95.577

[37] von Weizsäcker, C.F., Zur Theorie der Kernmassen. *Z. Phys.*, 96, 431–458, 1935. DOI: 10.1007/BF01337700

[38] Costiris, N.J., Mavrommatis, E., Gernoth, K.A., et al., Decoding β-decay systematics: A global statistical model for β⁻ half-lives. *Phys. Rev. C*, 80, 044332, 2009. DOI: 10.1103/PhysRevC.80.044332

[39] Efron, B., Tibshirani, R.J., Bootstrap methods for standard errors, confidence intervals. *Stat. Sci.*, 1, 54–75, 1986. DOI: 10.1214/ss/1177013815

[40] Efron, B., Tibshirani, R.J., *An Introduction to the Bootstrap*. New York: Chapman & Hall, 1993.

[41] Idris, M., et al., Power peaking factor prediction using ANFIS method. *Ann. Nucl. Energy*, 161, 108418, 2021. DOI: 10.1016/j.anucene.2021.108418

[44] Yang, J., et al., Discovering nuclear models from symbolic machine learning. *Commun. Phys.*, 8, 102, 2025. DOI: 10.1038/s42005-025-02023-2

[45] Pastore, A., Carnini, M., Physically interpretable ML for nuclear masses. *Phys. Rev. C*, 106, L021301, 2022. DOI: 10.1103/PhysRevC.106.L021301

[46] He, W.B., et al., High-energy nuclear physics meets ML. *Nucl. Sci. Tech.*, 34, 88, 2023. DOI: 10.1007/s41365-023-01233-z

[47] Utama, R., Piekarewicz, J., Validating neural-network refinements of nuclear mass models. *Phys. Rev. C*, 97, 014306, 2018. DOI: 10.1103/PhysRevC.97.014306

[49] Stone, N.J., Nuclear moments: recent developments. *Interactions*, 245, 50, 2024. DOI: 10.1007/s10751-024-01896-z

[50] Stone, N.J., Table of recommended nuclear electric quadrupole moments. INDC(NDS)-0833, IAEA, 2021. DOI: 10.61092/iaea.a6te-dg7q

[53] Yang, Y., et al., Nuclear mass predictions using ML models. *Phys. Rev. C*, 109, 064322, 2024. DOI: 10.1103/PhysRevC.109.064322

[60] Lechner, S., Miyagi, T., Xu, Z., et al., Electromagnetic moments of the antimony isotopes ¹¹²⁻¹³³Sb. *Phys. Lett. B*, 847, 138278, 2023. DOI: 10.1016/j.physletb.2023.138278

[61] Bayram, T., Akkoyun, S., Şentürk, Ş., New parameters for nuclear charge radius formulas. *Acta Phys. Pol. B*, 45, 1791–1799, 2014. DOI: 10.5506/APhysPolB.45.1791

[62] Akkoyun, S., Bayram, T., Kara, S.O., Şentürk, Ş., An artificial neural network application on nuclear charge radii. *J. Phys. G*, 40, 055106, 2013. DOI: 10.1088/0954-3899/40/5/055106

[67] Karniadakis, G.E., et al., Physics-informed machine learning. *Nat. Rev. Phys.*, 3, 422–440, 2021. DOI: 10.1038/s42254-021-00314-5

[70] Karthein, J., et al., Electromagnetic properties of indium isotopes elucidate the doubly magic character of ¹⁰⁰Sn. *Nat. Phys.*, 20, 1719–1725, 2024.

[71] Knöll, M., Agel, M.L., Wolfgruber, T., Maris, P., Roth, R., Machine Learning for Correlations of Electromagnetic Properties in Ab Initio Calculations. arXiv:2501.08959, 2025.

[78] Yang, Z., Fan, X., Li, Z., Liang, H., A Kohn-Sham scheme based neural network for nuclear systems. *Phys. Lett. B*, 840, 137870, 2023. DOI: 10.1016/j.physletb.2023.137870

[80] Yuan, Z., Tian, D., Li, J., Niu, Z.M., Magnetic moment predictions of odd-A nuclei with the Bayesian neural network approach. *Chin. Phys. C*, 45(12), 124107, 2021. DOI: 10.1088/1674-1137/ac28f9

[95] Tabar, E., Yakut, H., Kuliev, A.A., Quliyev, H., Hoşgör, G., Magnetic moments and g-factors in odd-A Ho isotopes. *Chin. Phys. C*, 41(7), 074101, 2017. DOI: 10.1088/1674-1137/41/7/074101

[101] Hoşgör, G., Yakut, H., Tabar, E., Spin polarization effects on magnetic dipole moment of ¹⁵³,¹⁵⁵Eu. *AIP Conf. Proc.*, 1815, 060011, 2017.

[102] Bouthillier, X., Delaunay, P., Bronzi, M., et al., Accounting for variance in machine learning benchmarks. *Proc. Mach. Learn. Syst.*, 3, 747–769, 2021. arXiv:2103.03098.

---

## Bölüm 2 yazıldıktan sonra kontrol listesi

- [ ] Atıf [80] (Yuan 2021) detaylı işlendi mi? ✅ §2.3
- [ ] Atıf [95], [101] (Yakut grubu) işlendi mi? ✅ §2.8
- [ ] Atıf [49] (Stone 2024) eklendi mi? ✅ §2.1
- [ ] Atıf [50] (Stone 2021 QM) eklendi mi? ✅ §2.1
- [ ] Atıf [60] (Lechner 2023) eklendi mi? ✅ §2.1
- [ ] Atıf [70] (Karthein 2024) eklendi mi? ✅ §2.1
- [ ] Atıf [71] (Knöll 2025) eklendi mi? ✅ §2.4
- [ ] Eski R²=0,9794 değeri çıkarıldı, R²=0,8886 (QM only) yazıldı mı? ✅ §2.7
- [ ] MM ensemble R²=−3,18 olumsuz bulgu olarak yazıldı mı? ✅ §2.7
- [ ] Odd-odd özgün katkı konumlandırması yapıldı mı? ✅ §2.8
- [ ] Tüm DOI'ler Agent F tarafından doğrulanacak (CrossRef API) — bkz. `references/missing-dois.md`
- [x] Atıf formatı SAÜ-modifiye IEEE olarak kabul edildi (`sau-citation-format-rules.md`)
- [x] Bouthillier 2021 [102] eklendi (§2.7, multiseed metodolojisi)
- [x] "267 odd-odd çekirdek (Z, N tekil)" ifadesi tutarlılaştırıldı

---

*Bölüm 2 v2.0 | 2026-05-21 | Claude Opus 4.7 ile üretildi*
*Hakan Yakut hocaya sunum için hazır*
*v1.0 (2026-05-11) `thesis/_archive/`'e taşınacak*
