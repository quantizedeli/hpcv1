# BÖLÜM 1. GİRİŞ

> **Tez Başlığı:** Yapay Zekâ Destekli Nükleer Veri Analizi — Tek-Tek Çekirdekler için Manyetik ve Kuadrupol Moment Tahmini
> **Araştırmacı:** Ahmet Kemal Acar
> **Durum:** Revize v2.0 — 2026-05-21
> **Hedef sayfa:** 8–12
> **Atıf formatı:** SAÜ-modifiye IEEE (`docs/thesis-toolkit/sau-citation-format-rules.md`)
> **Revizyon notu:** v2.0 — Sayısal değerler `THESIS-RESEARCH-NOTES.md` §4 sözlüğü ile hizalandı; özgün katkı listesi 9 maddeye genişletildi; SAÜ giriş stiline (1.1., 1.2., …) uyarlandı.

---

## 1.1. Nükleer Momentlerin Önemi

Atom çekirdeğinin manyetik dipol momenti (μ) ve elektrik kuadrupol momenti (Q), nükleer yapı hakkında en doğrudan deneysel bilgi sağlayan iki temel niceliktir. Manyetik moment çekirdeğin spin dağılımına ve tek-parçacık konfigürasyonuna duyarlı bir niceliktir; valens nükleonların hangi yörüngede bulunduğunu ve eşlenim etkilerinin nasıl tezahür ettiğini ortaya koymaktadır [1], [3]. Kuadrupol moment ise çekirdeğin küresellikten sapışını niceler; β₂ deformasyon parametresi aracılığıyla içsel kuadrupol moment Q₀ ile doğrudan ilişkilidir [31], [32]. İki nicelik birlikte ele alındığında, çekirdek temel halinin hem **spin yapısı** hem de **deformasyon karakteri** hakkında tamamlayıcı bilgi vermektedir.

Söz konusu büyüklüklerin ölçümü 1930'lu yıllarda atomik hiperinfin yarılma yöntemleriyle başlamış; lazer spektroskopisi, nükleer manyetik rezonans (NMR) ve β-NMR teknikleriyle 20. yüzyılın ikinci yarısında sistematik biçimde genişletilmiştir [1]. Stone tarafından derlenen ve düzenli aralıklarla güncellenen tablolar [1], [2], [3], [49] alanın referans veritabanını oluşturmaktadır. En güncel derleme olan Stone (2024) [49], hem ölçüm tekniklerindeki gelişimi hem de tutarlılık değerlendirmelerini kapsamaktadır.

Nükleer momentlerin doğru tahmin edilebilmesi yalnızca nükleer yapı araştırmaları için değil; aynı zamanda astrofizikte r-süreci ve s-süreci modellemesi, kararsız çekirdek bölgelerinde hiperinfin yapı hesaplamaları ve çekirdek-atom etkileşimlerine dayalı temel fizik testleri açısından da kritik önem taşımaktadır [4], [13]. Ne var ki deneysel kapsama kararlılık vadisi yakınındaki çekirdeklerle sınırlı kalmakta; egzotik çekirdekler için ölçüm hem teknik açıdan zor hem de bazı durumlarda kısa yarı-ömür nedeniyle imkânsız olmaktadır.

## 1.2. Mevcut Yaklaşımların Sınırları

Manyetik moment tahmini için klasik teorik çerçeve, Schmidt'in 1937 yılında önerdiği tek-parçacık kabuk modeli yaklaşımıdır [28]:

$$
\mu_s = \langle (nl)\,jm \mid g_l \hat{l}_z + g_s \hat{s}_z \mid (nl)\,jm \rangle_{m=j}
$$

Söz konusu formül **tek bir valens nükleon** varsaymakta ve bu varsayım altında manyetik momenti spin-yörünge bileşkesi olarak vermektedir. Schmidt limitleri (j = l ± 1/2 için iki ayrı eğri) deneysel verilerin yaklaşık zarfını çizmektedir; ancak veri noktalarının çoğu iki eğri arasında dağılmaktadır [1]. Söz konusu sapma, Arima-Horie etkisi olarak bilinen konfigürasyon karışımı [12], [13] ve meson exchange current (MEC) düzeltmeleri [14], [15] üzerinden açıklanmaktadır. Kuadrupol moment tarafında Bohr-Mottelson kollektif modeli, deformasyon parametresi β₂ ile içsel kuadrupol moment Q₀ arasında doğrudan bir ilişki kurmaktadır [31], [32]; ne var ki ilişki ideal deformasyonlu çekirdekler için geçerlidir ve geçiş bölgelerinde sapma göstermektedir.

Hem tek-A'lı (odd-A: yalnızca proton veya yalnızca nötron sayısı tek) hem de tek-tek (odd-odd: hem proton hem nötron sayısı tek) çekirdekler için sistematik mikroskopik hesaplamalar göreceli ve göreceli olmayan ortalama alan yaklaşımları altında yapılmıştır [7], [22], [23]. Buna karşın, **odd-odd çekirdeklerde iki valens nükleonun spin-spin etkileşimi nedeniyle Schmidt türü tek-parçacık yaklaşımı doğrudan uygulanamamakta**; bunun yerine iki-parçacık coupling kuralları veya QPNM (Quasiparticle-Phonon Nuclear Model) gibi mikroskobik modeller gerekli olmaktadır [95], [101]. Türkiye'de Sakarya Üniversitesi Yakut grubu, Eu/Gd [101] ve Ho [95] gibi odd-A izotop zincirlerinde QPNM-tabanlı analizler gerçekleştirerek SAÜ literatürüne önemli katkılarda bulunmuştur.

Mikroskopik modellerin uygulanamadığı ya da hesaplama maliyetinin yüksek olduğu durumlarda, **veri-temelli yaklaşımlar** alternatif bir paradigma sunmaktadır.

## 1.3. Yapay Zekâ Yaklaşımının Motivasyonu

Makine öğrenmesi (ML) son on yıl içerisinde fiziksel bilimlere yoğun şekilde nüfuz etmiştir; nükleer fizik bağlamında özellikle nükleer kütle [6], [7], [14], [53], yük yarıçapı [10], [44], [62], β-bozunum yarı-ömrü [45] ve diğer gözlemliilerin tahmininde başarılı sonuçlar raporlanmıştır. Carleo ve diğerleri [5] ile Boehnlein ve diğerleri [4] kapsamlı incelemeleri alanın haritasını sunmaktadır.

Manyetik moment için doğrudan ML uygulamasının literatür kapsaması çok daha sınırlıdır. Yuan, Tian, Li ve Niu (2021) [80] tek-A'lı (odd-A) çekirdekler için Bayesyen sinir ağı yaklaşımıyla MM tahmini gerçekleştirmiş; Schmidt değerini ve nükleer spini girdi olarak ekleyerek tek-nötron çekirdekler için rms sapmasını **0,949 μₙ → 0,036 μₙ**, tek-proton çekirdekler için **1,272 μₙ → 0,061 μₙ** seviyesine indirmiştir. Söz konusu çalışma, fizik-bilgili özellik mühendisliğinin küçük veri rejiminde dramatik iyileşme sağlayabileceğini göstermektedir.

Öncül bulgular **veri-temelli yaklaşımın nükleer moment tahmininde anlamlı bir araç olabileceğini** somutlamıştır; ancak literatürdeki uygulamaların büyük bölümü odd-A çekirdeklerle sınırlı kalmıştır. Odd-odd çekirdekler için sistematik bir ML benchmark çalışması mevcut bilgimize göre henüz sunulmamıştır. Söz konusu boşluk, tezin temel motivasyonunu oluşturmaktadır.

## 1.4. Tezin Özgün Katkıları

Tez, **267 odd-odd çekirdekten** (Z, N tekil ve A çift) oluşan deneysel veri kümesi üzerinde manyetik ve kuadrupol momentlerin makine öğrenmesi ve ANFIS (Adaptive Network-Based Fuzzy Inference System) tabanlı tahminini ele almaktadır. Çalışmanın dokuz özgün katkısı aşağıda sıralanmaktadır.

**Katkı 1 — Odd-odd çekirdekler için ilk sistematik ML+ANFIS benchmark çerçevesi.** Mevcut literatür ML tabanlı nükleer moment tahminini odd-A çekirdeklere yoğunlaştırmıştır [80]; odd-odd çekirdekler için sistematik karşılaştırma sunan herhangi bir ML çalışması mevcut bilgimize göre yayımlanmamıştır. Odd-odd çekirdek hem proton hem nötron tarafında valens nükleon barındırdığından klasik Schmidt formülünün doğrudan uygulanmadığı, dolayısıyla fizik-temelli baseline'ın bulunmadığı bir rejimi temsil etmektedir. Tezde 267 çekirdek üzerinde Random Forest (RF), XGBoost ve sekiz ANFIS varyantı için **942 model-veri kümesi kombinasyonu** eğitilmiş ve sistematik performans sınırı ölçülmüştür.

**Katkı 2 — Fizik bilgisi içeren özellik mühendisliği metodolojisi.** Çalışmada SEMF (Bethe-Weizsäcker yarı-deneysel kütle formülü) [37], magic_character (kabuk yapısı skoru), Z_magic_dist ve N_magic_dist (sihirli sayıya uzaklık), Beta_2_estimated (deformasyon tahmini), eşlenim enerjisi ve kabuk gap'i gibi **75 farklı özellik** tanımlanarak **34 farklı özellik seti kombinasyonu** test edilmiştir. Söz konusu metodoloji, küçük veri rejiminde özellik mühendisliğinin de facto veri zenginleştirme rolü oynadığını ortaya koymaktadır.

**Katkı 3 — Kabuk kapanması süreksizliğini ele alan özel özellik tasarımı.** Sihirli sayı bölgelerinde (Z, N ∈ {2, 8, 20, 28, 50, 82, 126}) nükleer momentlerin ani değişim sergilediği bilinmektedir [29], [30]. Klasik ML modelleri söz konusu süreksizliği interpolasyonla geçmeye çalışmakta ve sistematik hata üretmektedir. Tezde magic_character, Z_magic_dist ve N_magic_dist özellikleri girdi vektörüne dahil edilerek süreksizliğin model tarafından tanınmasının önü açılmıştır.

**Katkı 4 — Çift R² filtresi: küçük-veri rejiminde aşırı uyumun erken tespiti.** Yalnızca doğrulama R² (val_R²) üzerinden model seçimi küçük örneklemde aşırı iyimser sonuç üretmektedir [6]. Çalışmada her model için hem 5-kat çapraz doğrulama R² (CV_R²) hem de val_R² hesaplanmış; aralarındaki açıklık (gap) belirli bir eşiği aşan modeller eleme havuzuna alınmıştır. Eşik değerleri **val_R² ≥ 0, CV_R² ≥ 0 ve gap < 0,5** olarak belirlenmiştir (Shang 2022 [6] ve Utama 2016 [44] önerileri temel alınarak). Söz konusu mekanizma 20 yapılandırmadan oluşan eğitim havuzunda erken aşırı uyum tespiti yapmakta; çalışmanın **metodolojik katkısını** oluşturmaktadır.

**Katkı 5 — Belirsizlik nicelemesi ve istatistiksel anlamlılık testleri.** 267 çekirdek için MM ve QM tahminleri Monte Carlo örneklemi **K = 1 000** ile [40] üst 50 model üzerinde gerçekleştirilmiş ve %95 güven aralıkları her tahmin için raporlanmıştır. Modeller arası farkların anlamlılığı bootstrap CI (n = 10 000), paired t-testi, Wilcoxon testi ve tek yönlü ANOVA ile test edilmiştir. RF ile XGBoost arasındaki performans farkı **p = 0,0015** düzeyinde istatistiksel olarak anlamlı bulunmuştur.

**Katkı 6 — 267 odd-odd çekirdek için saf veri güdümlü tahmin çerçevesi.** Schmidt formülünün geçersiz olduğu söz konusu rejimde, klasik tek-parçacık baseline'ın bulunmadığı koşullarda çalışan bir tahmin çerçevesi kurulmuştur. Tek bireysel modeller için MM hedef değişkeninde XGBoost val_R² = **0,8379** ve test R² = **0,7834**; QM hedef değişkeninde RF val_R² = **0,9138** elde edilmiştir. Söz konusu sonuçlar küçük-veri rejimi için literatür kıyasında rekabetçi bir alt bölge oluşturmaktadır.

**Katkı 7 — Multi-dataset top-N ensemble'ın küçük-veri rejiminde sınırı (negatif sonuç keşfi).** Birden fazla veri kümesi üzerinde eğitilmiş en iyi N model üzerinden oluşturulan ensemble, MM hedef değişkeni için **R² = −3,1821** sonucu üretmiştir. Söz konusu başarısızlık dataset-arası top-N seçiminde "0 common nuclei" sorunundan kaynaklanmaktadır. Bulgu, küçük-veri rejiminde **within-dataset top-N**'in dataset-arası top-N'e tercih edilmesi gerektiğini somut biçimde göstermektedir. QM hedef değişkeninde ise stacking_gbm_meta yöntemi ile **R² = 0,8886** elde edilmiş; aynı algoritmik ailenin iki hedef arasında nasıl asimetrik davranabileceği belgelenmiştir.

**Katkı 8 — AutoML değer katma niceliği.** Optuna (TPE örnekleyici + MedianPruner) ile gerçekleştirilen otomatik hiperparametre optimizasyonu, **49/62 (%79,0) AI modelinde** ve **8/16 (%50,0) ANFIS modelinde** iyileşme sağlamıştır. Söz konusu sayısallaştırma, küçük-veri rejiminde AutoML'in ihmal edilemez bir performans kaynağı olduğunu belgelemekte ve manuel hiperparametre seçiminin sistematik dezavantajını ortaya koymaktadır.

**Katkı 9 — Deneysel verisi olmayan çekirdekler için tahmin çerçevesi.** Eğitim setinin dışındaki çekirdekler için MM/QM tahmini, üst 25 modelden gelen konsensus ve %95 güven aralığı ile birlikte sunulan bir altyapı üzerinde gerçekleştirilmiştir. Çalışmanın yan ürünü olan tek-çekirdek tahmin arayüzü, deneysel ölçümün erişilmediği çekirdek bölgelerinde sistematik tarama yapılmasına olanak tanımaktadır.

## 1.5. Çalışmanın Organizasyonu

Tezin geri kalanı yedi bölüm hâlinde düzenlenmiştir.

- **Bölüm 2 — Literatür İncelemesi**, nükleer moment teorisi, Schmidt yaklaşımı, Bohr-Mottelson kollektif modeli, SEMF, Woods-Saxon potansiyeli, Nilsson modeli ve nükleer fizikte makine öğrenmesi uygulamalarına ilişkin literatürün incelemesini sunmaktadır.
- **Bölüm 3 — Yöntem**, kullanılan veri kümesini, özellik mühendisliği metodolojisini, model mimarilerini (RF, XGBoost, sekiz ANFIS varyantı), eğitim protokolünü, çift R² filtresini, ensemble stratejisini ve istatistiksel test çerçevesini ayrıntılarıyla tanımlamaktadır.
- **Bölüm 4 — Uygulama**, deneysel kurulumu, kullanılan donanım ve yazılım altyapısını, hiperparametre seçim aralıklarını, çoklu-faz pipeline mimarisini ve değerlendirme metriklerini içermektedir.
- **Bölüm 5 — Bulgular**, eğitim sonuçlarını, çapraz model karşılaştırmasını, kabuk kapanması bölgelerinde model davranışını, AutoML iyileştirmelerini, ensemble performansını ve Monte Carlo belirsizlik analizini sunmaktadır.
- **Bölüm 6 — Tartışma**, bulguların literatür perspektifinden yorumunu, MM bireysel-ensemble asimetrisini, QM val-test uçurumunu, sınırlamaları, geçerlilik tehditlerini ve odd-odd Schmidt-eşdeğeri özellik tasarımının fizibilitesini tartışmaktadır.
- **Bölüm 7 — Sonuçlar ve Öneriler**, tezin ana bulgularını özetlemekte ve gelecek çalışmalar için somut öneriler sunmaktadır.

Ekler bölümünde kod deposu yapısı (EK A), hiperparametre detayları (EK B), ek figürler (EK C) ve sembol-kısaltma sözlüğü (EK D) yer almaktadır.

---

## ÖNEMLİ — Yazım sonrası kontrol listesi

- [x] Sayısal değerler `THESIS-RESEARCH-NOTES.md` §4 sözlüğü ile hizalı (267, 942, 0,8379, 0,8886, −3,1821, %79,0, %50,0)
- [x] Özgün katkı listesi 9 maddeye genişletildi (eski 6 + yeni 3: Katkı 6, 8, 9)
- [x] Türkçe ondalık virgül kullanımı (0,8886, %79,0, K = 1 000)
- [x] SAÜ alt-başlık formatı: `1.1.`, `1.2.`, … (nokta dahil)
- [x] §1.5 yedi-bölüm yapısı (Giriş + 6 + Sonuç)
- [ ] Atıf [80] (Yuan 2021) Bölüm 2'de detaylı işlenmeli
- [ ] Atıf [95], [101] Bölüm 2'de SAÜ Yakut grubu altında işlenmeli
- [ ] §1.3 Yuan 2021 sayıları (0,949 → 0,036 ve 1,272 → 0,061 μₙ) doğrudan makaleden alıntı (DOI: 10.1088/1674-1137/ac28f9)

---

*Bölüm 1 v2.0 (revize) | 2026-05-21 | CW-1-revize agent (sonnet)*
*Önceki sürüm: v1.0 — Claude Opus 4.7 | SAÜ Hakan Yakut hocaya sunum için hazır*
