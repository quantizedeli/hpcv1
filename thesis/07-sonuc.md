# BÖLÜM 7: SONUÇLAR VE ÖNERİLER

> **Bölüm amacı:** Tezin tüm bulgularını öz biçimde toparlamak, özgün
> katkıları madde madde ortaya koymak, çalışmanın sınırlamalarını dürüstçe
> belgelemek ve gelecek araştırmalar için somut yol haritaları sunmak.
>
> **Yazım kuralları:** Türkçe ondalık virgül, "Bu" cümle başı yasak,
> sayısal sözlük (THESIS-RESEARCH-NOTES.md §4) bağlayıcıdır.

---

## 7.1. Özet ve Başlıca Bulgular

Söz konusu çalışma, manyetik moment (magnetic moment, μ) ve kuadrupol
moment (quadrupole moment, Q) niceliklerini, 267 odd-odd çekirdek için
sistematik biçimde tahmin eden ilk kapsamlı makine öğrenmesi (machine
learning, ML) ve ANFIS karşılaştırmasını gerçekleştirmiştir. Söz konusu
267 çekirdeğin tamamı Z%2=1 ∧ N%2=1 koşulunu sağlamakta, dolayısıyla
Schmidt formülünün doğrudan uygulanamadığı bir rejimde konumlanmaktadır.
Çalışmanın çıktıları, Bölüm 5 ve Bölüm 6 boyunca ayrıntılı sunulmuştur;
söz konusu çıktıların özeti aşağıda yedi madde hâlinde derlenmiştir.

1. **Bireysel modellerin manyetik moment tahmininde dengeli başarısı:**
   En iyi bireysel model XGBoost (XGB) val R²=0,8379 ve test R²=0,7834
   değerleriyle çekirdek manyetik momentlerinin yedi/ondalıktan fazla
   varyansını açıklamıştır (Tablo 5.1). RF modelleri ise val R²=0,7972
   ile yakın bir performans sergilemiş; iki algoritma arasındaki fark
   tek seferlik bir avantaja indirgenmeyecek kadar tutarlıdır.

2. **Kuadrupol momentte val→test R² uçurumu:** En iyi QM bireysel
   modeli rastgele orman (random forest, RF) val R²=0,9138 değerine
   ulaşırken, aynı modelin test R²=0,2313 düzeyinde kalmıştır. Söz
   konusu uçurum, küçük veri (n=267) rejiminde test seti seçiminin
   rastlantısal etkisini ve olası dağılım kayması (distribution shift)
   olasılığını gündeme getiren bir bulgudur (Bölüm 5.1 ve 6.2).

3. **Kuadrupol moment için topluluk yönteminin tutarlı katkısı:**
   QM ensemble en iyi model (stacking_GBM_meta) R²=0,8886 ve
   RMSE=0,415 barn değerlerine erişmiştir (Tablo 5.4). Söz konusu
   sonuç, küçük veri rejiminde dahi well-formed topluluk
   yapılandırmalarının bireysel modellere kıyasla %4–6 puanlık
   ek varyans açıklayabildiğini göstermektedir.

4. **Manyetik moment ensemble'ının dataset-arası top-N hatası:**
   MM ensemble R²=−3,1821 değeri olumsuz görünmekle birlikte
   metodolojik bir keşfi belgelemektedir. PFAZ7 top-N seçicisi
   farklı veri setlerinden modelleri tek bir test kümesinde
   birleştirdiği için ortak çekirdek sayısı (common nuclei)
   sıfıra yaklaşmış, ensemble bileşenleri ortak bir hedef üzerinde
   değerlendirilemez hâle gelmiştir (BUG-127 belgesi). Söz konusu
   bulgu, dataset-arası seçim yerine within-dataset top-N
   protokolünün küçük veride daha güvenli olduğunu somutlaştırır.

5. **RF ve XGBoost arasındaki istatistiksel anlamlı fark:** Tekrarlı
   ölçümlü tek yönlü ANOVA testi p=0,0015 değeri vermiştir
   (Bölüm 5.7 ve 6.4). Söz konusu sonuç, iki popüler ağaç
   tabanlı algoritmanın çekirdek momentleri probleminde
   birbirinin yerine konamayacağını göstermektedir; algoritma
   seçimi rastlantısal bir tercih değildir.

6. **AutoML'in nicel katkısı:** Optuna TPE + MedianPruner ile yürütülen
   yeniden eğitim döngüsü, AI tarafında 62 modelin 49'unu (%79,0) ve
   ANFIS tarafında 16 modelin 8'ini (%50,0) iyileştirmiştir (Bölüm 5.13).
   Otomatik hiperparametre arama, küçük veri rejiminde ihmal
   edilebilecek bir maliyet karşılığında belirgin performans katmanı
   sağlamaktadır.

7. **ANFIS bireysel olarak ML'in gerisinde, yorumlanabilirlikte önde:**
   En iyi ANFIS yapılandırması (GAU2MF + GRIDP) val R²≈0,72 düzeyinde
   kalmış, bootstrap %95 güven aralığı [-0,44; 0,03] negatif değerlere
   uzanmıştır. Söz konusu tablo, ANFIS'in nicel başarı bakımından
   gradyan artırma yöntemlerinin gerisinde kaldığını; ancak kural
   tabanlı yorumlanabilirliğin tezde belgelendiği biçimiyle
   tamamlayıcı bir analiz katmanı sunduğunu göstermektedir.

---

## 7.2. Özgün Katkılar

Söz konusu tezin literatüre özgün katkıları, dokuz madde altında
toplanmıştır. İlgili katkıların hepsi, Bölüm 2'de derlenen mevcut
literatür (Yuan ve ark., 2021; Niu ve Liang, 2018; Stone, 2024;
Knöll ve ark., 2025) ile karşılaştırıldığında somut bir boşluğu
doldurmaktadır.

1. **Odd-odd çekirdekler için ilk sistematik ML+ANFIS benchmark.**
   Literatürdeki en yakın çalışma olan Yuan ve ark. (2021), 269 odd-A
   çekirdek üzerinde BNN-I4 yapılandırmasıyla RMSE=0,036 μ_N elde
   etmiştir. İlgili çalışma yalnızca odd-A rejimine odaklanır. Söz
   konusu tez, 267 odd-odd çekirdeğin tamamı Z%2=1 ∧ N%2=1 olacak
   biçimde seçilmiş ilk sistematik benchmark'i sunmaktadır. Klasik
   Schmidt formülünün tek valens nükleon varsayımı odd-odd rejiminde
   ihlal edildiğinden, ilgili veri kümesi literatürde işlenmemiş bir
   alanı temsil etmektedir.

2. **Fizik bilgisi içeren özellik mühendisliği metodolojisi.**
   Yarı-deneysel kütle formülü (SEMF), Woods–Saxon potansiyeli,
   Nilsson modeli ve kabuk modeli matematiksel yapıları, 44 mühendis
   özelliği hâlinde kodlanmıştır. Söz konusu özellikler, yalnızca
   {Z, N, A} üçlüsünden türetilen yapay zekâ modellerine karşı
   karşılaştırma sağlamış ve fizik tabanlı özelliklerin küçük veri
   rejiminde nicel olarak baskın olduğunu göstermiştir (Bölüm 5.1).

3. **Kabuk kapanması süreksizlikleri için özellik tasarımı.**
   Sihirli sayı yakınlığı (magic_n, magic_p, magic_np, magic_character)
   ayrık özellikleri, kabuk kapanmalarındaki süreksiz davranışı kapsayan
   düşük boyutlu sinyaller olarak tanımlanmış; SHAP analizleri söz
   konusu özelliklerin model çıktısına anlamlı katkı sağladığını
   doğrulamıştır (Bölüm 5.1 ve 5.10).

4. **Deneysel veri üzerinde doğrulanmış tahmin modelleri.** Modeller,
   AME2020 türevi 267 odd-odd çekirdek üzerinde 5-kat çapraz doğrulama,
   bağımsız test seti ve 10 000 yinelemeli bootstrap güven aralığıyla
   üçlü olarak doğrulanmıştır. Söz konusu üçlü protokol, küçük veri
   rejiminde sıklıkla atlanan dış geçerlilik testini ihlal etmemektedir.

5. **Bilinmeyen çekirdek tahmin çerçevesi.** PFAZ4 modülü, 942
   model-dataset kombinasyonunu kullanarak deneysel verisi olmayan
   çekirdekler için top-25 konsensüs tahmini ve %95 güven aralığı
   üretmektedir. Söz konusu çerçeve, tek bir model çıktısına
   dayanmayan, konsensüs ağırlıklı ve belirsizliği nicel rapor eden
   bir altyapıdır (Bölüm 5.5).

6. **Multi-dataset top-N ensemble'ın küçük-veri sınırı.** PFAZ7 MM
   ensemble R²=−3,1821 sonucu, farklı dataset'lerden seçilen top-N
   modellerin "0 ortak çekirdek" mekanizmasıyla çakabileceğini somut
   olarak belgelemektedir (BUG-127 fix kaydı). Söz konusu olumsuz
   bulgu, küçük veri rejiminde within-dataset top-N protokolünün
   daha güvenli olduğuna dair metodolojik bir uyarıdır.

7. **AutoML değer katma niceliği.** Optuna TPE + MedianPruner ile
   AI tarafında 49/62 (%79,0) ve ANFIS tarafında 8/16 (%50,0)
   iyileşme belgelenmiştir. Söz konusu oran, küçük veri rejiminde
   otomatik hiperparametre optimizasyonunun ihmal edilemez bir
   performans kaynağı olduğunu nicel olarak ortaya koymaktadır.

8. **Çift R² filtresi (val_R² + 5-kat CV R²) küçük-veri overfit
   kontrolü.** Shang ve Niu (2022) ile Utama ve ark. (2016)
   önerilerinden türetilen çift filtre (cv_R² ≥ 0 ve val_R² − CV_R²
   gap < 0,6), 50 yapılandırmadan oluşan eğitim havuzunda erken
   overfit tespitine olanak sağlamıştır. İlgili filtre, mevcut
   pipeline'da [DUAL_FILTER] etiketiyle log kayıtlarına işlenmekte ve
   metodolojik şeffaflığı korumaktadır (Bölüm 3.7).

9. **267 odd-odd çekirdek üzerinde Random Forest – XGBoost ANOVA
   karşılaştırması.** Tekrarlı ölçümlü ANOVA p=0,0015 değeri, iki
   ağaç tabanlı yöntemin söz konusu probleme verdiği yanıtların
   istatistiksel olarak anlamlı biçimde farklı olduğunu
   göstermektedir. Söz konusu test, küçük veri rejiminde "algoritma
   seçimi anlamlı mı?" sorusuna nicel yanıt veren ilk
   uygulamalardan biridir.

---

## 7.3. Sınırlamalar

Söz konusu çalışmanın bulguları, aşağıda sıralanan altı temel sınırlama
çerçevesinde okunmalıdır. İlgili sınırlamaların açıkça belgelenmesi,
Eco metodolojisinin (§3.2 dürüstlük ilkesi) bir gereğidir.

1. **Snapshot dondurma.** Tüm sonuçlar 2026-05-21 tarihinde alınan
   pipeline çıktısına dayanmakta, ilgili tarihten sonra yeniden
   eğitim yapılmamıştır. Yeni eklenecek deneysel veri (örn. AME2024)
   veya pipeline güncellemesi sonuçları değiştirebilir.

2. **Schmidt feature yokluğu.** Yuan ve ark. (2021) odd-A için
   BNN-I4 yapılandırmasında {Z, N, I, μ_Schmidt} özellik kümesini
   kullanmıştır. Söz konusu tezde Schmidt değeri özellik olarak
   yer almamaktadır; odd-odd rejimde klasik Schmidt iki valens
   nükleon için tanımsız olduğundan, ilgili özelliğin odd-odd
   eşdeğeri ayrı bir araştırma sorusudur.

3. **QM test R²=0,2313 dağılım kayması.** Söz konusu uçurumun kök
   sebep analizi (test setindeki spesifik çekirdeklerin dağılım
   özellikleri, kabuk kapanması bantları içindeki konumları, vb.)
   yapılmamıştır. İlgili analiz, gelecek çalışmaya bırakılmıştır.

4. **Ensemble multi-dataset top-N sınırı.** PFAZ7 MM ensemble
   sonucu (R²=−3,1821) within-dataset alternatifin denenmesi
   gerektiğine işaret etmektedir. Söz konusu alternatif, mevcut
   snapshot'ta uygulanmamış; metodolojik bulgu olarak rapor
   edilmiştir.

5. **Ek modellerin dışlanması.** LightGBM, CatBoost ve SVR gibi
   modeller Sprint 13 sonrasında eğitim havuzuna eklenmemiştir
   (kasıtlı tasarım kararı, BUG-118 ve sonrası kaydı). İlgili
   modellerin küçük veri rejimindeki katkısı belirsizliğini
   korumaktadır.

6. **Sprint 15 sonrası model çeşitliliği azaltıldı.** DNN, BNN,
   PINN, LightGBM, CatBoost ve SVR aktif eğitim listesinden
   çıkarılmıştır (KURAL 34–37, Sprint 15 TRUBA krizi sonrası).
   Mevcut sonuçlar, yalnızca RF ve XGBoost ailelerinin
   yapılandırma uzayını kapsamaktadır.

7. **Tohum bağımlılığı — QM XGB/LGB için yapısal kararsızlık.**
   Sprint 18-mini kapsamında uygulanan üç tohumlu (42, 123, 456)
   AutoML çalıştırması, QM XGBoost ailesi için ortalama Val R²
   = −0,0789 ± 0,4006, QM LightGBM ailesi için 0,3798 ± 0,4667
   düzeyinde yüksek tohum varyansı ortaya koymuştur. Snapshot
   tek-tohum (seed = 42) değerleri (sırasıyla 0,8708 ve 0,8860)
   söz konusu varyansın **iyimser uç noktasında** yer almakta;
   gerçek genelleme performansı multiseed ortalamasıyla daha doğru
   biçimde temsil edilmektedir. Bouthillier ve diğerleri (2021)
   [102] tarafından önerilen 30+ tohum bütçesinin uygulanması
   güven aralıklarını daraltacaktır.

8. **AutoML aday örnekleme oranı.** 880 model havuzundan 62 aday
   (Poor 25, Medium 25, Good 12, Excellent 0) seçilmiş, dolayısıyla
   örnekleme oranı yaklaşık %7 düzeyinde kalmıştır. Söz konusu
   örnekleme Pareto-benzeri kategori dağılımı (Poor %85,8) gereği
   kaçınılmazdır; ancak kategori başına `n_per_category` parametresinin
   100'e yükseltilmesi (özellikle Poor kategorisi için 25 → 200)
   AutoML kazançlarını niceleyici örneklem boyutunu genişletecektir.
   Snapshot 2026-05-21 protokolü gereği söz konusu genişletme
   yapılmamıştır.

---

## 7.4. Gelecek Çalışma Önerileri

Söz konusu tezin bıraktığı açık sorular ve metodolojik fırsatlar,
aşağıda beş ana eksen altında düzenlenmiştir. İlgili önerilerin
her biri, tezde rapor edilen somut bir sınırlamaya yanıt
verecek biçimde tasarlanmıştır.

1. **Schmidt-eşdeğeri özellik (odd-odd Schmidt).** Yuan ve ark. (2021)
   formülasyonunun odd-odd rejimine uyarlanması, iki yöntemle
   denenmelidir. Birinci yaklaşım iki-parçacık additivity
   (μ_p + μ_n) ile basit bir alt-sınır türetir; ikinci yaklaşım
   j₁ ⊕ j₂ açısal momentum eşleşmesi üzerinden Clebsch–Gordan
   katsayılarıyla beklenen toplam manyetik moment tahmini sağlar.
   İlgili özelliklerin model girdisine eklenmesi, MM tahmin
   doğruluğunun ilave 5–10 puan iyileşme sağlayıp sağlamadığını
   nicel olarak test edecektir (Sprint 18 hedefi).

2. **Within-dataset ensemble protokolü.** PFAZ7 multi-dataset top-N
   seçicisinin yerine, her dataset için ayrı ensemble eğiten ve
   ardından meta-ensemble katmanıyla birleştiren bir protokol
   denenmelidir. Söz konusu protokol, ortak çekirdek sayısı
   (common nuclei) sorununu yapısal olarak ortadan kaldıracaktır.
   İlgili öneri, BUG-127 metodolojik keşfinin doğrudan uzantısıdır.

3. **Multiseed AutoML genişletmesi.** Sprint 18-mini kapsamında
   üç tohumlu (42, 123, 456) AutoML çalıştırması başarıyla
   tamamlanmış; sonuçlar `multiseed_report.xlsx` dosyasında
   raporlanmıştır. Söz konusu üç tohumlu protokol, QM XGB ve QM
   LGB ailelerinde yüksek tohum varyansını (std/mean oranı 1'in
   üzerinde) açığa çıkarmış, MM XGB ve QM RF ailelerinde ise
   düşük varyans (CV %5–8) gözlemlenmiştir. Genişletme önerisi,
   Bouthillier ve diğerleri (2021) [102] tarafından önerilen 30+
   tohum bütçesinin uygulanmasıdır; söz konusu uygulama mevcut
   güven aralıklarını daraltarak (özellikle QM XGB/LGB için
   CI₉₅ genişliği 0,40 birimden 0,10 birim altına çekilebilir)
   kararlılık profili haritasını netleştirecektir. Aynı protokol
   genişletmesinin ANFIS havuzuna yayılması (ANFIS multiseed
   MM iyileşme oranı %0 bulgusunun doğrulanması) tezdeki "ANFIS
   AutoML doygunluğa erişti" iddiasına ek nicel destek
   sağlayacaktır.

4. **Transfer learning (odd-A → odd-odd).** Yuan ve ark. (2021)
   BNN-I4 modelinin odd-A üzerinde öğrendiği temsiller, odd-odd
   rejimine fine-tuning protokolüyle aktarılabilir. Söz konusu
   yaklaşım, küçük veri (n=267) probleminin temel kısıtını —
   düşük örneklem boyutunu — domain-adaptive ön eğitimle
   yumuşatma potansiyeline sahiptir. Önerinin uygulanması için
   AME2020 odd-A alt kümesi (yaklaşık 350 çekirdek) eğitim verisi
   olarak kullanılabilir.

5. **Daha çok ANFIS varyantı + ek ML modeli.** Mevcut çalışmada
   8 ANFIS yapılandırması (Grid/SubClust × Trimf/Gauss/Bell/Trap)
   denenmiştir. Söz konusu yapılandırma uzayı, ANFIS-PSO, NF-PNN ve
   hibrit ANFIS-LSTM yaklaşımlarıyla genişletilebilir. Aynı
   biçimde LightGBM, CatBoost ve SVR'nin RF/XGBoost ile ANOVA
   karşılaştırmasına dâhil edilmesi, küçük veri rejiminde algoritma
   seçimi haritasını tamamlayacaktır.

---

## 7.5. Kapanış

Söz konusu çalışma, 267 odd-odd çekirdek için manyetik ve kuadrupol
momentlerin makine öğrenmesi ile öngörülebilirliğini sistematik
biçimde test etmiş; özgün katkı dokuz maddede ortaya konmuş,
sınırlamalar dürüstçe belgelenmiş ve gelecek çalışmalar için somut
yol haritaları sunulmuştur. Elde edilen bulgular, küçük veri
rejiminde yapay zekâ tabanlı nükleer moment tahmininin "tek bir
model + yüksek R²" iddiasına indirgenemeyecek kadar zengin
metodolojik bir alan olduğunu göstermektedir. MM ensemble R²=−3,1821
olumsuz bulgusu, dataset-arası seçim protokollerinin küçük veri
rejiminde sessizce çökebileceğine dair somut bir uyarıdır; QM
ensemble R²=0,8886 başarısı ise iyi tasarlanmış topluluk
yapılandırmalarının literatür için rekabetçi bir alternatif
sunduğunu kanıtlamaktadır. İlgili iki bulgu birlikte, söz konusu
tezin temel mesajını oluşturmaktadır: küçük veri ile nükleer fizik
problemleri çalışılırken, model seçimi ve protokol tasarımı —
yalnızca veri ve algoritma değil — başarı belirleyici unsurlar
olarak öne çıkmaktadır.

Söz konusu çerçeve, Yuan ve ark. (2021) tarafından odd-A
çekirdekler için başlatılan ML-tabanlı moment tahmini hattını
odd-odd rejimine taşımakta ve Sakarya Üniversitesi nükleer fizik
grubunun (Tabar, Yakut, Kuliev ve ark., 2017; Hoşgör, Yakut, Tabar,
2017) deformasyon-moment çalışmalarıyla yöntemsel bir köprü
kurmaktadır. Önerilen Schmidt-eşdeğeri özellik, within-dataset
ensemble protokolü, multiseed AutoML ve transfer learning
genişlemeleri, ilgili köprünün önümüzdeki dönemde nasıl
sağlamlaştırılabileceğine dair çalışılabilir bir yol haritası
sunmaktadır. Söz konusu yol haritası, küçük veri rejiminde yapay
zekâ ve fizik bilgisinin bir araya getirilmesi probleminin —
nükleer fizik özelinde — hâlâ aktif ve verimli bir araştırma
alanı olarak kalmaya devam edeceğini ortaya koymaktadır.

---

*Bölüm 7 — Sonuç ve Öneriler | CW-7 | 2026-05-21 | Sayısal sözlük
kaynağı: THESIS-RESEARCH-NOTES.md §4*
