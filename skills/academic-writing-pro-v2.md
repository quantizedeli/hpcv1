# SKILL: academic-writing-pro v2
## Fen Bilimleri tez yazımı — bölüm bazlı ses + SAÜ-IEEE atıf disiplini

> **Versiyon:** v2.0 (2026-05-21)
> **Önceki:** `skills/academic-writing-pro-rehber.md` (v1.0)
> **Hedef:** SAÜ Fen Bilimleri Enstitüsü doktora tezleri, fen + mühendislik alanı
> **Tamamlayıcı:** `academic-shield-v2` ile birlikte kullan (shield AI-temizliği, pro yazım kalitesi)

---

## 1. Bölüm bazlı ses (tone) ayarı

Tez bölümleri **farklı dilbilimsel sesle** yazılır. Bunu karıştırmak en yaygın AI hatası.

### 1.1 Giriş Bölümü (§1) — Pedagojik + Konumlandırma

**Hedef:** Okuyucuyu konuya alıştır, motivasyonu çiz, katkıyı önden duyur.

**Sesin özellikleri:**
- Geniş zaman ve geçmiş zaman karışımı
- Tarihsel referanslar ("1930'lu yıllarda başlamış olan...")
- Genel-spesifik akış (geniş yelpazeden tezin konusuna in)
- Atıf yoğunluğu **orta** (1-2 ref/cümle)

**Yapılan hatalar:**
❌ Çok teknik başlama: "Schmidt formülünde g_l ve g_s katsayıları..." → Bölüm 2'ye sakla
❌ Sonuçları açıklama: "%89 başarı elde edilmiştir" → Bölüm 5'e sakla
❌ Yöntem detayı: "RF ve XGBoost karşılaştırılmıştır" → Bölüm 3'e sakla
✅ "Nükleer momentlerin doğru tahmini astrofizikte r-süreci modellemesi için kritik öneme sahiptir."

### 1.2 Literatür Bölümü (§2) — Karşılaştırmacı + Konumlandırıcı

**Hedef:** Kendi çalışmanı diğer çalışmaların **arasına yerleştir**.

**Sesin özellikleri:**
- Geçmiş zaman ağırlıklı (başkalarının yaptığı iş)
- "X ve ark. [Y] yaptı" yapısı baskın
- Sayısal kıyaslama içerir
- Atıf yoğunluğu **yüksek** (1-2 ref/cümle)

**Yapılan hatalar:**
❌ Tüm makaleleri özetlemek: tez literatür bölümü değil, kendi konumlandırman
❌ "Birçok çalışma" gibi belirsiz genelleme — somut atıf ver
✅ "Yuan ve ark. (2021) [80], odd-A çekirdekler için BNN ile rms sapmasını 0,036 μₙ seviyesine indirmiş; ancak odd-odd çekirdekler için sistematik bir ML benchmark yayımlanmamıştır."

### 1.3 Yöntem Bölümü (§3) — Tarifci + Tekrar Edilebilir

**Hedef:** Başka biri okuyup **tıpatıp aynı pipeline'ı çalıştırabilmeli**.

**Sesin özellikleri:**
- Pasif yapı ağırlıklı ("yapılmıştır", "kullanılmıştır")
- Geçmiş zaman zorunlu
- Hiperparametre değerleri **açıkça** verilir
- Atıf yoğunluğu **düşük** (0.3-0.5 ref/cümle), sadece kritik yöntemde

**Yapılan hatalar:**
❌ Sonuç sızdırma: "Bu yöntem en iyi sonuç verdi" → Bölüm 5'e
❌ Yorum yapma: "Bu çok etkili bir yaklaşımdır" → Bölüm 6'ya
❌ Belirsiz parametreler: "Optuna ile optimize edildi" — **kaç deneme? hangi aralık?**
✅ "Optuna TPE örnekleyicisiyle 30 deneme, MedianPruner kullanılarak, [10⁻⁵, 10⁻¹] log-uniform öğrenme oranı aralığında optimize edildi."

### 1.4 Bulgular Bölümü (§5) — Nötr + Sayısal

**Hedef:** Çıktıları **yorum yapmadan** sun. Yorum Bölüm 6'da.

**Sesin özellikleri:**
- Sayılar, tablolar, figürler hâkim
- Atıf yoğunluğu **çok düşük** (0.2-0.4 ref/cümle), sadece karşılaştırma için
- "Tablo 5.X" ve "Şekil 5.Y" referansları sık
- Geçmiş zaman pasif ("gözlemlenmiştir", "elde edilmiştir")

**Yapılan hatalar:**
❌ Yorum: "Bu çok yüksek bir başarıdır" → Bölüm 6
❌ Karşılaştırma yorumu: "RF, XGBoost'tan daha iyidir" — sadece istatistiksel testle desteklenirse
✅ "RF için ortalama Val R² = 0,3945 (n = 10000 bootstrap, 95% CI: [0,3550, 0,4321]), XGBoost için 0,2892 (CI: [0,2339, 0,3422]). Bu fark tek yönlü ANOVA ile p = 0,0015 düzeyinde anlamlı bulunmuştur (Tablo 5.4)."

### 1.5 Tartışma Bölümü (§6) — Yorumlayıcı + Literatür Bağlamcı

**Hedef:** Bulguları **anlamlandır**, literatürle kıyasla, sınırları çiz.

**Sesin özellikleri:**
- Geniş zaman (yorum) + geçmiş zaman (kıyas) karışımı
- "X bulgusu, Y'yi göstermektedir" yapısı sık
- Atıf yoğunluğu **çok yüksek** (1.5-2.5 ref/cümle)
- Sınırlama beyanları açıkça

**Yapılan hatalar:**
❌ Bölüm 5'i tekrarlamak: "R²=0,89 elde edilmiştir" → bulgularda zaten yazıldı
❌ Aşırı genelleme: "Bu yöntem her veri için işe yarar" → veri rejiminin sınırı belirt
✅ "QM ensemble R²=0,8886 sonucu, Yuan ve ark. (2021) [80] odd-A çekirdekler için raporladığı 0,036 μₙ RMS sapma kadar düşük olmasa da, odd-odd çekirdeklerde Schmidt eşdeğeri olmaksızın elde edilebilen en yüksek seviyelerden birini temsil etmektedir. Söz konusu açıklığın temel kaynağı [Şekil 6.3'te görüldüğü gibi]..."

### 1.6 Sonuç Bölümü (§7) — Özetleyici + Öneri

**Hedef:** Tezin ana bulgularını **3-5 madde halinde** özetle, gelecek çalışma öner.

**Sesin özellikleri:**
- Geçmiş zaman (yapılan iş) + geniş zaman (öneri)
- Numaralı liste kabul edilir
- Atıf yoğunluğu **düşük** (sadece gelecek çalışma önerirken)

---

## 2. SAÜ-modifiye IEEE atıf format kuralları

### 2.1 Atıf yerleştirme (cümle içi)

```
✅ "Yuan ve ark. (2021) [80] BNN ile rms sapmasını..."
✅ "Schmidt formülü [28] tek valens nükleon varsayar."
✅ "Bu yaklaşım ilk kez 1937'de önerilmiştir [28]."
✅ "...gösterilmektedir [12], [13]."        (birden çok atıf virgülle)
✅ "...etkilerinin önemini ortaya koymaktadır [12]–[15]."  (ardışık atıf)
```

**Yanlış:**
```
❌ "[80] Yuan ve ark. BNN ile..."           (atıf önde başlatma)
❌ "Yuan ve ark. BNN ile [80]..."            (cümle ortası, akıcılığı bozar)
❌ "...göstermiştir [80]."                  (Yuan zaten önde geçtiyse [80] gereksiz tekrar)
```

### 2.2 Kaynakça format (SAÜ-modifiye IEEE)

```
[N] Soyad₁, Adİlk₁., Soyad₂, Adİlk₂., ..., Makale başlığı.
    Dergi Tam Adı [italik], cilt(sayı), sayfa-sayfa, yıl.
    DOI: 10.XXXX/XXXXX
```

**Örnek:**
```
[80] Yuan, Z., Tian, D., Li, J., Niu, Z.M.,
     Magnetic moment predictions of odd-A nuclei with the Bayesian
     neural network approach.
     Chinese Physics C, 45(12), 124107, 2021.
     DOI: 10.1088/1674-1137/ac28f9
```

**Klasik IEEE (Hakan hoca tercih ederse):**
```
[N] A. Soyad₁, B. Soyad₂, et al., "Başlık," Dergi, cilt, ss. xx-yy, yıl.
```

### 2.3 Atıf sıralaması

Kaynakça **atıfın metinde ilk geçtiği sıraya göre** numaralandırılır. Alfabetik DEĞİL.

```
Metinde:
  "...gösterilmiştir [3]. Daha sonra [8] tarafından..."
  → [3] önce metinde, sonra [8] geliyor
  
Kaynakça:
  [3] ...
  [8] ...
```

Bu nedenle tez bittikten sonra **atıfları yeniden numaralandırma scripti** çalıştırılmalı (Agent F çıkışı).

### 2.4 Atıf türlerine göre format farkları

**Dergi makalesi:**
```
[N] Yuan, Z., et al., Başlık. Chinese Physics C, 45(12), 124107, 2021.
    DOI: ...
```

**Konferans bildirisi:**
```
[N] Hoşgör, G., Yakut, H., Tabar, E., Başlık.
    AIP Conference Proceedings, 1815, 060011, 2017.
```

**Kitap:**
```
[N] Bohr, A., Mottelson, B.R., Nuclear Structure, Vol. I.
    New York: W. A. Benjamin, 1969.
```

**Kitap bölümü:**
```
[N] Yazar, A.B., Bölüm Başlığı, in Kitap Başlığı (Editör Adı, ed.),
    Yayınevi, Şehir, ss. xx-yy, yıl.
```

**arXiv preprint:**
```
[N] Knöll, M., Agel, M.L., et al., Machine Learning for Correlations...
    arXiv:2501.08959, 2025.
```

**Teknik rapor / IAEA:**
```
[N] Stone, N.J., Table of Recommended Nuclear Magnetic Dipole Moments.
    INDC(NDS)-0794, IAEA, 2019.
```

**Tez (eğer atıf yapılırsa):**
```
[N] Hoşgör, G., Tek-A'lı 151-159Eu ve 151-161Gd Çekirdeklerinin Manyetik
    Dipol Uyarılmalarının İncelenmesi. Yüksek Lisans Tezi, Sakarya
    Üniversitesi Fen Bilimleri Enstitüsü, 2017.
```

---

## 3. Sayısal sunum standartları

### 3.1 Türkçe sayı formatı (SAÜ standardı)

```
✅ 0,8886        (ondalık virgül)
✅ 10 000        (binlik boşluk)
✅ 1,5 × 10⁻⁴   (bilimsel)
✅ %95          (yüzde önde, boşluksuz)
✅ μₙ           (Yunan harfi italik, alt indis dik)
✅ R²           (üst indis dik)
```

**Yanlış (uluslararası yayın formatı, tezde kullanma):**
```
❌ 0.8886
❌ 10,000
❌ 95%
```

### 3.2 Belirsizlik gösterimi

```
✅ 0,8886 ± 0,0124       (mutlak hata)
✅ 0,8886 (95% CI: [0,8762, 0,9010])  (güven aralığı)
✅ 0,89(1)               (kısa form: son hane belirsiz)
```

### 3.3 Birim ve sembol

```
✅ μₙ              nükleer magneton (manyetik moment)
✅ b veya barn     elektrik kuadrupol moment birimi
✅ fm              femtometre
✅ MeV             megaelektronvolt
✅ R²              determinasyon katsayısı
✅ RMSE            kök ortalama kare hata
```

### 3.4 Önemli sayılar (tez geneli sabit)

Bkz. `THESIS-RESEARCH-NOTES.md` §4 "Sayısal Sözlük". Her bölümde **aynı** değerler kullanılacak.

---

## 4. Şekil ve tablo standartları

### 4.1 Şekil caption (Türkçe akademik)

```
Şekil 5.3. Random Forest ve XGBoost modellerinin Val R² karşılaştırması.
          (a) Manyetik moment hedef değişkeni için n = 280 model üzerinde
          dağılım. (b) Kuadrupol moment için n = 160 model. Hata çubukları
          %95 güven aralığını göstermektedir (bootstrap, n = 10 000).
```

**Format kuralları:**
- "Şekil N.M." (Bölüm.Şekilno)
- Türkçe ana açıklama
- Alt panel (a), (b), (c) ile
- Sayısal detay caption'da, ayrıca text'te değil
- Hata çubuğu varsa açıkla

### 4.2 Tablo caption (Türkçe akademik)

```
Tablo 3.1. aaa2.txt veri kümesinin istatistiksel özeti.
```

(Caption üstte yazılır SAÜ tezlerinde. Şekil caption altta.)

### 4.3 Şekil/tablo referansı metinde

```
✅ "...Şekil 5.3(a)'da gösterildiği gibi..."
✅ "Tablo 3.1 veri kümesinin temel özelliklerini özetlemektedir."
✅ "Bkz. Çizelge 5.2."             (SAÜ tezlerinde "Çizelge" geçer)

❌ "...gibi görülmektedir."         (referans verilmemiş)
❌ "...yukarıda."                   (PDF'de "yukarıda" yer karışabilir)
```

---

## 5. Matematik dizgisi

### 5.1 Formül numaralandırma

```latex
\begin{equation}
\mu_s = g_l l + \frac{1}{2} g_s
\label{eq:schmidt}
\end{equation}
```

Atıf:
```
"...denklem (3.5) ile verilmektedir."
"...Eşitlik (3.5)'ten görüldüğü üzere..."
```

### 5.2 Inline matematik

```
✅ "$R^2$ değeri 0,8886 olarak bulundu."
✅ "$\mu_N$ birimi nükleer magneton'u temsil eder."
✅ "Z mod 2 = 1"          (matematik gösterimi metin içinde)
```

### 5.3 Türkçe matematik metni

```
✅ "α = 0,05 anlamlılık eşiği"
✅ "n = 10 000 örneklem ile"
✅ "p < 0,001"
```

---

## 6. Dil kullanım disiplini

### 6.1 Türkçe karakter zorunluluğu

```
✅ "çekirdek", "uygulanmıştır", "değişken", "öğrenme"
❌ "cekirdek", "uygulanmistir", "degisken", "ogrenme"
```

LaTeX'te `\usepackage[turkish]{babel}` ve UTF-8 zorunlu.

### 6.2 Kapasitalizasyon

```
✅ "Sakarya Üniversitesi"       (özel ad: tüm baş harfler büyük)
✅ "manyetik moment"             (genel kavram: küçük)
✅ "Random Forest"               (model adı: büyük)
✅ "Schmidt formülü"             (özel adı taşıyan formül: ad büyük)
✅ "Bayesian Sinir Ağı"         (model adı: tüm sözcükler büyük)
✅ "yapay zekâ"                  (genel kavram: küçük)
```

### 6.3 Yabancı sözcük kullanımı

İlk geçişte: **Türkçe (Yabancı)** çift gösterim

```
✅ "Random Forest (Rastgele Orman) algoritması..."
✅ "Bootstrap Güven Aralığı (Bootstrap Confidence Interval)..."
```

Sonraki geçişler: tercih ettiğin tek versiyon (genelde yabancı çünkü standart terim)

### 6.4 İtalik kullanımı

```
✅ Dergi adları: *Chinese Physics C*
✅ Kitap adları: *Nuclear Structure*
✅ Latin sözcükler: *et al.*, *in vivo*, *a priori*
✅ Vurgu (nadir): "Bu **özgün** katkı..."
❌ Tüm cümleyi italik yapma
```

---

## 7. Paragraf ve bölüm yapısı

### 7.1 Paragraf uzunluğu

- **Minimum:** 3 cümle (1-2 cümlelik paragraf zayıf)
- **Maksimum:** 8-10 cümle (uzun paragraf okuma yorulur)
- **Hedef:** 4-6 cümle

### 7.2 Paragraf yapısı (TER yapısı)

```
T - Topic sentence (paragrafın ana iddiası)
E - Evidence / explanation (kanıt + açıklama, 2-4 cümle)
R - Reflection / transition (bir sonraki paragrafa bağ)
```

Örnek:
```
[T] Schmidt formülü tek valens nükleon varsayar; bu nedenle odd-odd
çekirdekte doğrudan uygulanmaz.
[E] Schmidt'in 1937 [28] formülasyonu, j = l ± 1/2 durumları için iki
ayrı eğri tanımlar. Odd-odd çekirdekte hem proton hem nötron tek olduğundan,
iki bağımsız Schmidt değerinin coupling kuralları altında birleştirilmesi
gerekmektedir. Söz konusu birleştirme klasik formülün ötesinde [3], [14]
hesaplama gerektirir.
[R] Bu durum, mevcut çalışmanın Schmidt değerini özellik olarak
eklememesinin gerekçesini oluşturmakta ve gelecek çalışma olarak iki-parçacık
Schmidt eşdeğeri tasarımını işaret etmektedir (Bölüm 6.3).
```

### 7.3 Bölüm açılışı

Her bölüm 1-2 paragraf **bağlam cümlesi** ile başlamalı:
- Bu bölümde ne anlatılacak?
- Önceki bölümle bağlantı

```
✅ "Önceki bölümde nükleer moment teorisi ve ilgili ML literatürü incelendi.
   Bu bölümde, kullanılan veri kümesi, fizik-bilgili özellik mühendisliği,
   model mimarileri ve eğitim protokolü ayrıntılarıyla tanımlanmaktadır.
   §3.1 veri kümesinin istatistiksel özelliklerini, §3.2 özellik mühendisliğini
   ele almakta..."

❌ Doğrudan teknik içerikle başlama
```

---

## 8. Çıktı kontrol (yazım sonrası)

Her bölüm yazıldıktan sonra **otomatik tarama**:

```bash
# Bölüm dosyası
python3 thesis_quality_check.py thesis/03-yontem.md
```

Script çıktısı:
```
Cümle uzunluğu: ortalama 22, std 7  ✅ (hedef std >= 5)
Pasif/aktif oranı: 4.2:1            ✅ (hedef 4-6 pasif/aktif)
"Bu" başlangıçlı cümle: 12 (paragraf başına ort. 0.4)  ✅
Atıf yoğunluğu: 0.45 ref/cümle      ✅ (Bölüm 3 için 0.3-0.6 hedef)
AI kalıp listesi: 3 hit             ⚠ (3 yer revize edilmeli)
Türkçe karakter eksikliği: 0        ✅
Placeholder tespit: 0               ✅
```

---

## 9. Kullanım örneği

```
Sen Claude Code'sun. Bölüm 5 Bulgular yazılacak.

Skill: academic-writing-pro v2 (Bölüm 5 sesini kullan: nötr + sayısal,
       atıf yoğunluğu düşük 0.2-0.4 ref/cümle)
Skill: academic-shield v2 Mod B (AI kalıp temizlik)

Veri kaynakları:
- THESIS_COMPLETE_RESULTS.xlsx (snapshot)
- Agent C çıktısı (tablo önerileri)
- Agent D çıktısı (figür eşleştirmesi)
- THESIS-RESEARCH-NOTES.md §1.3 (gerçek sayılar)

Atıf formatı: SAÜ-modifiye IEEE [N]
(Hakan hoca cevabı sonrası klasik IEEE'ye geçilebilir)

Yazımdan sonra §8 kontrolünü çalıştır.
```

---

## 10. SAÜ kılavuzu zorunlu sayfa yapısı (Agent B çıktısından)

`docs/thesis-toolkit/sau-thesis-style-guide.md` §1 özet — DOCX şablonu yazımında bu değerler **sabitlenir**:

| Bileşen | Değer | LaTeX / DOCX karşılığı |
|---|---|---|
| Kâğıt | A4 (210 × 297 mm) | `\documentclass[a4paper]{...}` |
| **Üst kenar boşluğu** | 3,5 cm | `\geometry{top=3.5cm}` |
| Alt kenar boşluğu | 2,5 cm | `bottom=2.5cm` |
| **Sol kenar boşluğu (cilt payı dahil)** | 4,0 cm | `left=4cm` |
| Sağ kenar boşluğu | 2,5 cm | `right=2.5cm` |
| Yazı tipi (ana metin) | Times New Roman veya Arial | `\renewcommand{\rmdefault}{ptm}` |
| Punto (ana metin) | 12 pt | `\fontsize{12}{18}\selectfont` |
| Punto (dipnot/tablo/alıntı) | 10 pt | — |
| Satır aralığı (ana metin) | 1,5 | `\onehalfspacing` |
| Satır aralığı (özet/dipnot/tablo) | 1,0 | `\singlespacing` |
| Paragraf girintisi | 1,25 cm | `\setlength{\parindent}{1.25cm}` |
| İki yana yasla | Evet | `\justifying` (varsayılan) |
| Sayfa numarası | Sağ alt veya alt orta | — |

**Uyarı:** Sol kenar 4 cm cilt payı zorunludur. Sayfa numarası bu paya **girmemeli**.

---

## 11. SAÜ doktora bölüm yapısı (zorunlu sıra)

```
1. Dış Kapak / İç Kapak
2. Tez Onay Sayfası (jüri imzaları)
3. Etik İlke ve Kurallara Uygunluk Beyannamesi (imzalı)
4. Teşekkür (opsiyonel; 1 sayfa)
5. İçindekiler
6. Şekiller Listesi
7. Tablolar Listesi
8. Simgeler ve Kısaltmalar Listesi
9. Özet (TR, ≤ 250 kelime, 5-6 anahtar kelime)
10. Abstract (EN, ≤ 250 kelime, 5-6 keywords)
11. BÖLÜM 1. GİRİŞ
12. BÖLÜM 2. LİTERATÜR
... (7-bölüm yapısı: Giriş, Literatür, Yöntem, Uygulama, Bulgular, Tartışma, Sonuç)
N. SONUÇLAR VE ÖNERİLER
KAYNAKÇA / KAYNAKLAR
EKLER (varsa: A, B, C, D)
ÖZGEÇMİŞ (CV, 1 sayfa)
```

**Karar (Plan v2 §1.2):** Bu tez için **7 bölüm yapısı** (a) varsayılan aktif. YL örnekleri 4 bölüm; doktora (Kemah 2023)
genişletilmiş yapı kullanmıştır.

---

## 12. SAÜ örnek tez yapı kıyaslaması (Agent B B4 çıktısı)

Üç öncelikli SAÜ tezinin yapısı:

| Tez | Bölüm sayısı | Sayfa | Atıf | Şekil/Giriş |
|---|---|---|---|---|
| 484495 Hoşgör YL 2017 | 4 | 73 s | ~110 | YOK |
| 651082 Sarıbaş YL 2020 | 4 | 50 s | ~40 | YOK |
| 841762 Kemah Dr 2023 | 5 + 2 EK | ~160 s | ~150 | 1 (nükleer harita) |
| **Bu tez (hedef)** | 7 + 4 EK | ~120-150 s | 100+ | 1 (önerildi) |

**Türkçeleştirme tercihi (SAÜ tezleri ortak):**

```
✅ "makine öğrenmesi (ML)"                  ← ilk geçişte kısaltma parantezde
✅ "yapay sinir ağı (ANN)"
✅ "bulanık mantık"
✅ "Bayesian sinir ağı (BNN)"
✅ "ortalama mutlak hata (MAE)"
✅ "kök ortalama kare hata (RMSE)"
```

Yabancı terimler **parantez içinde kısaltma ile** verilir; sonraki geçişlerde sadece kısaltma.

---

## 13. SAÜ-modifiye IEEE atıf formatı (kapsamlı kural seti)

Bu bölüm `docs/thesis-toolkit/sau-citation-format-rules.md` dosyasının özetidir. Detaylı 5 örnek o dosyada.

### 13.1 Klasik IEEE → SAÜ-IEEE dönüştürme tablosu

| Özellik | Klasik IEEE | SAÜ-IEEE |
|---|---|---|
| Yazar | `A. Soyad and B. Soyad` | `Soyad, A., Soyad, B.,` |
| Başlık | `"Başlık,"` (tırnak içinde) | `Başlık,` (tırnak YOK) |
| Cilt-sayfa | `vol. 41, no. 7, pp. 074101–074110` | `41(7), 074101,` |
| Dergi | İtalik kısaltma | İtalik veya düz, tek tarz |
| "and" bağlacı | Var | YOK (virgülle ayraç) |

### 13.2 SAÜ-IEEE 5 örnek (Bölüm 2 v2'den)

```
[28] Schmidt, T., Über die magnetischen Momente der Atomkerne,
     Zeitschrift für Physik, 106, 358-361, 1937.

[49] Stone, N.J., Nuclear moments: recent developments,
     Interactions, 245, 50, 2024.
     DOI: 10.1007/s10751-024-01896-z.

[80] Yuan, Z., Tian, D., Li, J., Niu, Z.M.,
     Magnetic moment predictions of odd-A nuclei with the Bayesian neural network approach,
     Chinese Physics C, 45(12), 124107, 2021.
     DOI: 10.1088/1674-1137/ac28f9.

[95] Tabar, E., Yakut, H., Kuliev, A.A., Quliyev, H., Hoşgör, G.,
     Magnetic moments and g-factors in odd-A Ho isotopes,
     Chinese Physics C, 41(7), 074101, 2017.
     DOI: 10.1088/1674-1137/41/7/074101.

[101] Hoşgör, G., Yakut, H., Tabar, E.,
      Spin polarization effects on magnetic dipole moment of 153,155 Eu,
      AIP Conference Proceedings, 1815, 060011, 2017.
```

### 13.3 Sık yapılan hatalar (kaçınma)

| Hata | Doğru |
|---|---|
| `H. Yakut, E. Tabar, "Magnetic moments...",` | `Yakut, H., Tabar, E., Magnetic moments...,` |
| `vol. 41, no. 7, pp. 074101-074110,` | `41(7), 074101,` |
| `Chin. Phys. C 41, 074101 (2017)` | `Chinese Physics C, 41(7), 074101, 2017.` |
| Türkçe metinde `et al.` | Türkçe metinde `ve ark.` |
| Atıflar alfabetik sırada | Metinde **ilk geçiş sırasına** göre numaralı |
| DOI eksik | DOI varsa zorunlu; CrossRef API ile doğrulanır (Agent F) |

### 13.4 Atıf türlerine göre format (özet)

- **Dergi:** `Soyad, A., ..., Başlık, Dergi, cilt(sayı), sayfa, yıl. DOI: ...`
- **Konferans:** `Soyad, A., ..., Başlık, Conference Proceedings, cilt, sayfa, yıl.`
- **Kitap:** `Soyad, A., Soyad, B., Kitap Başlığı, Yayınevi, Şehir, yıl.`
- **Kitap bölümü:** `Soyad, A., Bölüm başlığı, in Kitap (Ed.: ..., yayınevi), sayfa, yıl.`
- **arXiv:** `Soyad, A., ..., Başlık, arXiv:XXXX.XXXXX, yıl.`
- **IAEA / teknik rapor:** `Soyad, A., Rapor Adı, INDC(NDS)-XXXX, IAEA, yıl. DOI: ...`
- **Tez:** `Soyad, A., Tez Başlığı, Yüksek Lisans/Doktora Tezi, SAÜ FBE, yıl.`

---

## 14. Önsöz ve Teşekkür stili (SAÜ örnek tezleri ortak gözlem)

```
- Tek sayfa
- Sağ üstte tarih (örn. "Mayıs 2026")
- Alt sağda "Ad SOYAD" (büyük harf soyadı)
- 4-6 paragraf:
  1. Danışman hocaya teşekkür (isim açık, "Sayın Prof. Dr. Hakan YAKUT'a...")
  2. İkincil destek (jüri, eş danışman, lab arkadaşları)
  3. TÜBİTAK / proje / burs kaynağı (varsa)
  4. Aile (kısa, dengeli)
- Üslup: dengeli, abartısız, samimi. Süslü ifade yok.
```

**AI beyanı (önerilen, Plan v2 §1.4):** önsöz sonunda 3-4 cümlelik beyan — `academic-shield-v2.md` §9.8'de örnek metin.

---

## 15. Tez son kontrol listesi (Mod B "yayına hazır" sertifikası)

Bölüm yazımı bitince **otomatik geçilir**:

```
[ ] Sayfa yapısı: Sol 4 cm cilt payı, Üst 3,5 cm, diğer 2,5 cm
[ ] Font: Times New Roman / Arial 12 pt, satır aralığı 1,5
[ ] Bölüm başlığı: 14 pt KALIN BÜYÜK HARF ortalı, yeni sayfada
[ ] Alt başlıklar: 12 pt kalın sola yaslı, numaralı (1.1, 1.2.1, ...)
[ ] Şekil caption: ŞEKLİN ALTINDA, "Şekil X.Y. Açıklama"
[ ] Tablo caption: TABLONUN ÜSTÜNDE, "Tablo X.Y. Açıklama"
[ ] Denklem: ortalı, numara sağda parantez (X.Y)
[ ] Türkçe noktalama: ondalık virgül (R² = 0,8886)
[ ] Atıf format: SAÜ-IEEE (soyad önce, tırnak yok, kompakt cilt-sayfa)
[ ] Atıf sıralaması: metinde ilk geçiş sırasına göre
[ ] DOI: her dergi makalesinde (CrossRef API doğrulanmış)
[ ] Türkçe metinde "ve ark." (et al. sadece kaynakçada veya İngilizce kaynak)
[ ] Özet ≤ 250 kelime + 5-6 anahtar kelime
[ ] Abstract ≤ 250 kelime + 5-6 keywords
[ ] Önsözde AI beyanı (3-4 cümle)
[ ] Etik beyan sayfası imzalı
[ ] EKler numaralı (A, B, C, D)
[ ] Özgeçmiş (CV) 1 sayfa
```

---

## 16. Kullanım örneği (genişletilmiş, SAÜ entegre)

```
Sen Claude Code'sun. Bölüm 1 (Giriş) yazılacak.

Skill: academic-writing-pro v2 (Giriş bölümü sesini kullan: pedagojik + 
       konumlandırma, atıf yoğunluğu orta 1-2 ref/cümle, hedef 25-50 atıf)
Skill: academic-shield v2 Mod B + §9 SAÜ entegrasyonu

Hedef: 8-10 sayfa, 4-6 alt başlık (Kemah 2023 modeli)

Şekil önerisi: §1.1 sonuna 267 odd-odd çekirdeğin Z-N haritası (Şekil 1.1)

Üslup zorunlu:
- Edilgen çatı %95+ (SAÜ standardı, humanizer YASAK)
- "Bu tezde / Bu çalışmada" kurucu cümle her §1.X başında 1 kez
- Türkçe ondalık virgül
- "ve ark." (et al. değil)

Atıf formatı: SAÜ-modifiye IEEE [N] (§13)
Kaynakça: thesis/02-literatur-incelemesi-v2.md ile sözlük tutarlı

Yazım sonrası §15 kontrolünü çalıştır.
```

---

*v2.0 | 2026-05-21 | SAÜ Fen Bilimleri tez yazım stili*
*Bölüm 10-16 Agent H tarafından SAÜ stil rehberi + atıf format kuralları (Agent B çıktıları)
 entegre edilmiştir (2026-05-21).*
