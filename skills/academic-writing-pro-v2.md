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

*v2.0 | 2026-05-21 | SAÜ Fen Bilimleri tez yazım stili*
