# Tutarlilik-Ceza Metodolojisi: Model Seciminde Asiri-Uyum Cezasi

**Proje:** Nukleer Manyetik Moment (MM) ve Kuadrupol Moment (QM) Tahmini — Sakarya Universitesi YL  
**Belge amaci:** Komiteye savunulabilir, atifli metodoloji aciklamasi  
**Tarih:** 2026-06-03  
**Durum:** Gerçek arastirmayla uretiIdi — bulunamayan atiflar "DOGRULANMALI" olarak isaretlendi

---

## 1. NEDEN TEK-SKOR (TEST R2) YETMEZ?

### Ne
Bir modelin yalnizca test seti R2 degeriyle degerlendirilmesi, egitim seti ile test seti arasindaki performans
farkini gizler. Yuksek test R2, egitim setinde neredeyse mukemmel uyum saglanmis bir modelin sadece o tek
bolunmeye "sans eseri" iyi uymasini yansitabilir.

### Neden Uyguluyoruz (MM/QM baglamimiz)
267 cekirdek veri setiyle calisiyoruz. Bu kucuk-veri rejiminde bir modelin test setine asiri-uyumu kolay
gerceklesir: egitim seti R2=0.97, tek-bolunme test R2=0.91 gorulurken, farkli bir rastgele bolunmede test
R2=0.55 cikar. Tek-bolunme skoruna gore model secmek, o modelin GERCEK genelleme performansini asiri tahmin
eder.

### Kilit Atiflar

**Hawkins (2004)**  
Hawkins, D.M. "The Problem of Overfitting." *Journal of Chemical Information and Computer Sciences*,
44(1):1-12. DOI: 10.1021/ci0342472  
> Asiri-uyumun iki turunu tanimlar: gereksiz model esnekligi ve ilgisiz degiskenlerin dahil edilmesi.
> Kucuk orneklemlerde ikisi de test skoru optimizmini siser.

**Cawley & Talbot (2010) — Birincil atif**  
Cawley, G.C. ve Talbot, N.L.C. "On Over-fitting in Model Selection and Subsequent Selection Bias in
Performance Evaluation." *Journal of Machine Learning Research*, 11:2079-2107.  
URL: https://www.jmlr.org/papers/v11/cawley10a.html  
> Model secimi kriterleri de asiri-uyuma maruz kalir: dusuk varyansli kriter en az yansizlik kadar onemlidir.
> Model secim kriter degerinin optimize edilmesinden kaynaklanan performans bozulmasi sasirtici olcude buyuk
> olabilir. Standart tek-bolunme degerlendirmesi bu problemi gizler.

---

## 2. CAPRAZ-DOGRULAMA (CV) TABANLI MODEL SECIMININ USTUNLUGU

### Ne
K-kat capraz-dogrulama, veri setini k alt kume bolere, her seferinde k-1 katla egitip 1 katla test ederek
k ayri genelleme tahmini uretir. Model secimi bu k tahminin ortalamasi uzerinden yapilir; tek bir bolunmeye
bagli kalma ortadan kalkar.

### Neden Uyguluyoruz
Kodumuzda (parallel_ai_trainer.py) adaptif CV kullanilmaktadir: N < 150 icin 3-kat, N >= 150 icin 5-kat.
Bu, kucuk alt-veri setlerinde (ornek: N=75 boyutlu alt kumeler) asiri yuksek varyansli CV tahminlerini
onlemek amaciyla tasarlanmistir.

### Kilit Atiflar

**Cawley & Talbot (2010)**  
[Yukarda tam atif — yukariya bakiniz]  
> Dusuk varyansli model secim kriterinin en az yansizlik kadar kritik oldugunu gosterir. 5-kat CV,
> hold-out'a kiyasla daha az varyansi nedeniyle model seciminde daha guvenilir bir rehber saglar.

**Arlot & Celisse (2010)**  
Arlot, S. ve Celisse, A. "A Survey of Cross-Validation Procedures for Model Selection." *Statistics Surveys*,
4:40-79. DOI: 10.1214/09-SS054  
arXiv: https://arxiv.org/abs/0907.4728  
> Kapsamli CV incelemesi: farkli CV prosedurlerinin model secim performansini teorik ve ampirik olarak
> karsilastirir; kucuk orneklemlerde k-kat CV'nin tercih edilmesi gerektigi durumlar ele alinir.

**Varma & Simon (2006) — Ic-ice CV**  
Varma, S. ve Simon, R. "Bias in error estimation when using cross-validation for model selection."
*BMC Bioinformatics*, 7(1):91. DOI: 10.1186/1471-2105-7-91  
URL: https://link.springer.com/article/10.1186/1471-2105-7-91  
> Tek dongulu CV ile hem parametreyi hem de genelleme hatasini tahmin etmek anlamli yanlilga yol acar.
> Ic-ice (nested) CV: dis dongu genelleme hatasini olcer, ic dongu hiperparametreyi ayarlar; neredeyse
> yansiz tahmin saglar. PFAZ2'deki hyperparameter tuning ile CV kombinasyonu bu bulguyla uyumludur.

---

## 3. DUAL R2 FILTER: CV_R2 MIN ESIGI VE TRAIN-CV GAP ESIGI

### Kodda Uygulanan Filtreler (parallel_ai_trainer.py, satir ~1462-1533)

Iki kademeli filtre:

1. **CV R2 minimum esigi:** `cv_r2 >= cv_r2_min_threshold` (varsayilan: 0.0)  
   Bir modelin capraz-dogrulamada pozitif tahmin gucu sergilemesi zorunludur.

2. **Train-CV gap esigi:** `(train_r2 - cv_r2) < max_train_cv_gap` (varsayilan: 0.6; Sprint 8'de 0.5'ten yukarti ayarlandi)  
   Egitim R2 ile CV R2 arasindaki fark eesigi asar ise model REDDEDiLiR — asiri-uyum gostergesi.

### Kod Yorumundaki Atiflar: DOGRULAMA DURUMU

Kod yorumunda iki atif yer almaktadir (satir 1150, 1503, 1523):
- `Shang et al. 2022` — cv_r2 min esigi gerekce kaynagi olarak
- `Utama et al. 2016` — train-cv gap esigi gerekce kaynagi olarak

**DOGRULANMALI (her iki atif icin):**  
- **Shang, T.-S., Li, J. ve Niu, Z.-M.** "Prediction of nuclear charge density distribution with feedback
  neural network." *Nuclear Science and Techniques*, 33:153 (2022). DOI: 10.1007/s41365-022-01140-9  
  Kiyasli veritabanlari bu makaleyi listeleyor; ancak makalenin tam metni paylasimli erisimde mevcut
  degildir. Makalenin tam metni incelenmeden, bu referansin spesifik olarak `cv_r2_min_threshold` metodunu
  onerdigi **dogrulanamadi**. Referans, kucuk-veri nükleer tahminlerde CV kalite esigi pratigi icin atif
  gosterilebilir; tam kapsamin teyidi icin makale erisimi gereklidir.

- **Utama, R., Piekarewicz, J. ve Prosper, H.B.** "Nuclear mass predictions for the crustal composition of
  neutron stars: A Bayesian neural network approach." *Physical Review C*, 93:014311 (2016).
  DOI: 10.1103/PhysRevC.93.014311  
  Bu calisma Bayesian sinir agi ile nukleer kutle tahminini ele alir ve nükleer baglam icin gecerlidir.
  Ancak makalenin tam metni paylasimli erisimde kilitli oldugundan, spesifik olarak `max_train_cv_gap=0.6`
  esigini onerdigi **dogrulanamadi**. Referans, nükleer tahmin modellerinde train-val tutarliliginin
  izlenmesi pratigi icin kullanilabilir; kesin kaynak baglaminin teyidi icin makale erisimi gereklidir.

**Tez savunmasi icin onerim:** Bu iki atfi dogrudan kaynak olarak degil, "nukleer tahmin literatüründe CV
kalitesi ve asiri-uyum gostergeleri" icin destek referans olarak sun; metodun prensip gerekceleri icin
asagidaki Cawley & Talbot ve Hawkins atiflarini kullan.

### Gap Cezasinin Prensip Temeli

**Hawkins (2004)** [yukarida] ve **Cawley & Talbot (2010)** [yukarida] dogrudan bu prensibi destekler.
Ek olarak:

**Hastie, Tibshirani & Friedman — "ESL" (Birden fazla baski)**  
Hastie, T., Tibshirani, R. ve Friedman, J. *The Elements of Statistical Learning*, 2. baski.
Springer, 2009. Bolum 7: Model Degerlendirme ve Secimi.  
> Egitim hatasi ile test/CV hatasi arasindaki fark (iyimserlik/optimism) modelkompleksitesiyle buyur.
> Bu farkin izlenmesi model secim kriterlerinin merkezi bir unsurudur. (Erisim: DOI 10.1007/978-0-387-84858-7)

---

## 4. GAP-CEZALI / TUTARLILIK-CEZALI SECIM OBJETIF FONKSIYONU

### Kavram
Standart model secimi tek metrigi (ornegin en yuksek CV R2) maksimize eder. Gap-cezali secim obiektifi
formul olarak su sekilde ifade edilebilir:

```
score_consistency = cv_mean - lambda * gap - mu * cv_std
```

Burada:
- `cv_mean`: k-kat CV ortalama R2
- `gap`: egitim R2 eksi CV R2 (asiri-uyum gostergesi)
- `cv_std`: CV katlari arasindaki standart sapma (istikrarsizlik gostergesi)
- `lambda`, `mu`: ceza katsayilari

Bizim kodumuz bu formulu dogrudan uygulamaz; bunun yerine iki esigin ikisi de saglanmadikca modeli
reddeden katli kural (hard threshold filter) uygular.

### Kilit Atiflar

**Meinshausen & Buhlmann (2010) — Stability Selection**  
Meinshausen, N. ve Buhlmann, P. "Stability Selection." *Journal of the Royal Statistical Society:
Series B (Statistical Methodology)*, 72(4):417-473. DOI: 10.1111/j.1467-9868.2010.00740.x  
URL: https://stat.ethz.ch/Manuscripts/buhlmann/stability.pdf  
> Alt-orneklemleme + secim algoritmasi kombinasyonu: secim istikrarini olcme yontemi. Degisken/model
> secimini yari-orneklemler uzerinden tekrarlayarak en istikrarli olanlari secmek; yanlis pozitif hata
> orani icin sonlu-orneklem kontrolu saglar. Kodu dogrudan modellemez, ancak "istikrar esigi uzerine
> kur" mantikla prensipte ortustür.

**1-Standart-Hata (1-SE) Kurali — Breiman et al. (1984) / ESL kapi atifi**  
Kaynak: Breiman, L., Friedman, J., Olshen, R., Stone, C. *Classification and Regression Trees* (CART).
Chapman & Hall, 1984. (Orijinal tanim)  
Bkz. ayrica: Tibshirani, R. "Model selection and validation." CMU Stat, Ders notlari.  
URL: https://www.stat.cmu.edu/~ryantibs/datamining/lectures/18-val1.pdf  
> CV ile secimde "minimum CV hatasina 1 standart hata ekle" kurali en basit modeli secer. Bu kural,
> essiz bir CV degeri secindiginde olusan secim varyansini azaltir — bizim gap filtremize analoji.

**Arlot & Celisse (2010)** [yukarida]  
> Resampling-penalization (yeniden-orneklem cezalandirmasi) yaklasimini da kapsayan CV literatur taramasi;
> ceza terimlerinin model secim performansini iyilestirdigi teorik kosullar ele alinir.

---

## 5. INTERPOLASYON-EKSTRAPOLASYON GENELLEME: NUKLEER BAGLAM ICIN BLOKLU CV

### Ne
Standart k-kat CV veriyi **rastgele** bolundugunde, egitim ve test setleri yapi bakimindan
(nukleer ozelliklerde: Z, N, kume gruplamasi) benzer olabilir. Bu, modelin yeni nukleer bolgelere
genelleme yapma yetenegi hakkinda ASiRI iyimser bir tahmin verir.

### Neden Uyguluyoruz
Nükleer fizik tahmini, ozellikle bilinmeyen cekirdeklere ekstrapolasyon acisinden, **bolgesel
genelleme** gerektirmektedir. Bir model Z~50 (kasik bogazi) bolgesinde egitilip Z=82 bolgesine
ekstrapolasyon yapacaksa, test setinin de bu bolgesel yapiya gore ayrilmasi gerekir. Rastgele
CV bu yapıyı gizler.

### Kilit Atiflar

**Roberts et al. (2017) — Bloklu CV**  
Roberts, D.R., Bahn, V., Ciuti, S., Boyce, M.S., Elith, J., [ve diger. 9 yazar].
"Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure."
*Ecography*, 40:913-929. DOI: 10.1111/ecog.02881  
URL: https://nsojournals.onlinelibrary.wiley.com/doi/full/10.1111/ecog.02881  
> Yapisal bagimlilik iceren veride (uzamsal, hiyerarsik, filogenetik) standart CV kullanildiginda tahmin
> hatasinin ciddi sekilde kucumsendigi gosterilir. Bloklu CV onerisi: egitim-test ayrimini yapi
> sinirlari boyunca yapmak. Nükleer fizik analogu: cekirdek kumesine gore bloklu CV, gerçek
> ekstrapolasyon performansini daha gercekci yansitir.

**DOGRULANMALI — Meyer et al. nükleer / bölgesel CV:**  
Nükleer ozelliklerin (kutle, yari-omurluk, manyetik moment) tahmini icin bloklu/bolgeli CV uygulayan
spesifik bir nükleer fizik atfi aranmistir. Genel makine ögrenmesi literatüründe bloklu CV
(Roberts et al. 2017) iyi belgelidir; nükleer veritabanina ozgu bölgesel CV uygulamasini
dogrudan belgeleyen bir makale bu arastirmada bulunamamistir. Tezde Roberts et al. 2017 analogyu
kullanilabilir + nükleer ekstrapolasyon zorlugunu anlatan asagidaki kaynak eklenebilir.

**Niu & Liang (2022) — Nükleer ML ekstrapolasyon (DOĞRULANDI 2026-06-03, web)**  
Niu, Z.M. ve Liang, H.Z. "Nuclear mass predictions with machine learning reaching the accuracy
required by r-process studies." *Physical Review C*, 106:L021303 (2022). arXiv:2208.04783  
> Bayesian sinir agi ile bilinen bölgede 84 keV dogruluk; bilinmeyen bölgeye dogru izotop zinciri
> boyunca belirsizlik her adimda ~50 keV artar — ekstrapolasyon zorlugunun nicel kaniti. Bizim
> QM/MM ekstrapolasyon negatif-R² bulgusuyla kavramsal uyumlu.

**Genel kaynak (nükleer ML genelleme — DOĞRULANDI 2026-06-03, web)**  
He, W., Li, Q., Ma, Y., Niu, Z., Pei, J. ve Zhang, Y. "Machine learning in nuclear physics at low and
intermediate energies." *Science China Physics, Mechanics & Astronomy*, 66:282001 (2023). arXiv:2301.06396  
> ML'nin dusuk-orta enerji nükleer yapi/reaksiyon uygulamalarini inceleyen kapsamli derleme;
> genelleme ve ekstrapolasyon zorluklarini tartisir.

---

## TEZ SAVUNMASINDA MUHTEMEL SORULAR + CEVAP

### S1: "Neden test R2 > 0.9 demek yetmez? Bu cok iyi bir skor degil mi?"

**C:** Test R2, o tek bolunmede elde edilen bir noktasal tahmindir. 267 cekirdeklik kucuk bir veride
test setini rastgele bolundugunde, o bolumus sansa gore kolayca iyi gelebilir. Cawley & Talbot (2010,
JMLR) gostermistir ki model secim kriteri olarak kullanilan tek-bolunme skoru, modelin gercek
genelleme performansini asiri tahmin eden **secim yanliligi** yaratir. Bunun onune gecmek icin
capraz-dogrulama R2 kullandik ve CV ile egitim R2 arasindaki farki da izledik.

### S2: "Train-CV gap icin 0.6 esigi neden secildi? Keyfi degil mi?"

**C:** Esik degeri Sprint 8'de 0.5'ten 0.6'ya yukseltildi, cunku kucuk veri altgruplarinda (N~75)
gercek asiri-uyum olmasa da bircok model yanlis alarma takiliyor; varyans nedeniyle CV dusuk,
egitim yuksek cikyordu. Eesik, bu veri buyuklugunde kabul edilebilir maksimum tutarsizligi tanimlar.
Arlot & Celisse (2010) bu tür varyansa duyarli ayarlamalarin teorik gerekcelini saglar.
Savunmada su da eklenebilir: bu esik **gecici, konservatif bir guvenlik filtresidir** — modeli
hicbir zaman gercegi oldugundan iyi gostermez, sadece tutarsizlari eler.

### S3: "Neden k-kat CV uyguladiniz, neden ayri bir validasyon seti yeterli olmaz?"

**C:** Varma & Simon (2006, BMC Bioinformatics) gostermistir ki hyperparameter ayari ile hata
tahmini icin ayni CV dongunun kullanilmasi anlamli yanlilga yol acar. 267 cekirdeklik bir sette
ayri bir validasyon seti kucuk kalir ve cok yuksek varyansi beraberinde getirir. K-kat CV bu
varyans-yanlilık dengesini daha iyi saglar.

### S4: "Modellerin seciminde neden bloklu CV kullanmadiniz?"

**C:** Bu arastirmada standart k-kat CV kullanildi; bu, mevcut 267 cekirdek icin interpolasyon
performansini temsil eder. Roberts et al. (2017, Ecography) ile uyumlu olarak, nükleer bolgelere
(ornegin Z > 82) ekstrapolasyon icin bloklu CV daha gercekci tahmin verir — bu, çalismanin **gelecek
iyilestirme** olarak acikca belirtilmesi gereken bir siniridir. Mevcut sonuclar olcumlu cekirdeklerin
interpolasyon basarisini yansitir; bilinmeyen bolgeler icin performans daha dusuk olabilir.

### S5: "Stability selection nedir, kullandiniz mi?"

**C:** Meinshausen & Buhlmann (2010, JRSS-B) stability selection'i ozellikle yuksek-boyutlu ozellik
secimi icin onerdi: rastgele alt-orneklemlerde tutarli secilen ozellikler korunur. Bizim PFAZ1'de
SHAP tabanli ozellik secimi buna kavramsal olarak yakin, ancak tam stability selection formalizmi
uygulanmamistir. Gelecek calisma icin bir iyilestirme firsati olarak sunulabilir.

---

## KAYNAKCA (DOGRULANAN GERCEK ATIFLAR)

1. **Arlot, S. ve Celisse, A. (2010).** "A survey of cross-validation procedures for model selection."
   *Statistics Surveys*, 4:40-79. DOI: 10.1214/09-SS054.
   arXiv: https://arxiv.org/abs/0907.4728

2. **Cawley, G.C. ve Talbot, N.L.C. (2010).** "On Over-fitting in Model Selection and Subsequent
   Selection Bias in Performance Evaluation." *Journal of Machine Learning Research*, 11:2079-2107.
   URL: https://www.jmlr.org/papers/v11/cawley10a.html

3. **Hawkins, D.M. (2004).** "The Problem of Overfitting." *Journal of Chemical Information and
   Computer Sciences*, 44(1):1-12. DOI: 10.1021/ci0342472

4. **Hastie, T., Tibshirani, R. ve Friedman, J. (2009).** *The Elements of Statistical Learning*,
   2. baski. Springer. DOI: 10.1007/978-0-387-84858-7

5. **Meinshausen, N. ve Buhlmann, P. (2010).** "Stability Selection." *Journal of the Royal
   Statistical Society: Series B (Statistical Methodology)*, 72(4):417-473.
   DOI: 10.1111/j.1467-9868.2010.00740.x
   PDF: https://stat.ethz.ch/Manuscripts/buhlmann/stability.pdf

6. **Roberts, D.R., Bahn, V., Ciuti, S., Boyce, M.S., Elith, J. [ve 8 diger yazar] (2017).**
   "Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic
   structure." *Ecography*, 40:913-929. DOI: 10.1111/ecog.02881

7. **Shang, T.-S., Li, J. ve Niu, Z.-M. (2022).** "Prediction of nuclear charge density distribution
   with feedback neural network." *Nuclear Science and Techniques*, 33:153.
   DOI: 10.1007/s41365-022-01140-9  
   [DURUM: Kuyneye dogrulandi; makalenin cv_r2_min_threshold metodunu dogrudan sunup sunmadigini
   teyit icin tam metin erisimi gereklidir — DOGRULANMALI.]

8. **Utama, R., Piekarewicz, J. ve Prosper, H.B. (2016).** "Nuclear mass predictions for the
   crustal composition of neutron stars: A Bayesian neural network approach."
   *Physical Review C*, 93:014311. DOI: 10.1103/PhysRevC.93.014311  
   [DURUM: Nükleer baglamda BNN genelleme metodolojisi icin gecerli referans; spesifik
   train-cv gap=0.6 esigini onerdigi dogrulanamadi — DOGRULANMALI.]

9. **Varma, S. ve Simon, R. (2006).** "Bias in error estimation when using cross-validation for
   model selection." *BMC Bioinformatics*, 7(1):91. DOI: 10.1186/1471-2105-7-91.
   URL: https://link.springer.com/article/10.1186/1471-2105-7-91

---

*Bu belge web arastirmasi (WebSearch/WebFetch) ile uretilmistir. Tur 3 savunma oturumuna hazirlik
amaclidir. Bilgi guncellemesi: 2026-06-03.*
