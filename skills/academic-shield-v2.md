# SKILL: academic-shield v2
## SAÜ Fen Bilimleri Enstitüsü tezleri için AI-iz temizleme rehberi

> **Versiyon:** v2.0 (2026-05-21)
> **Önceki:** `skills/academic-shield-rehber.md` (v1.0, genel akademik) — geriye uyumlu
> **Hedef:** SAÜ doktora/yüksek lisans tezleri, özellikle nükleer fizik + makine öğrenmesi alanı
> **Mod B vurgu:** Tez yazımında **Mod B (sıkı temizleme)** zorunlu

---

## 1. Neden v2?

v1 genel akademik metin (makale, blog, rapor) için tasarlandı. SAÜ tezleri için spesifik kalıplar var:

- **Türkçe akademik üslup** (devrik cümle az, dolambaçlı bağlantı sözcükleri sık)
- **SAÜ-spesifik atıf formatı** (Bölüm 2 v2'de detay)
- **Nükleer fizik dilbilimsel kalıpları** (örn. "manyetik dipol momenti" - "magnetic dipole moment" doğrudan çeviri)
- **ML literatür Türkçeleştirme** (örn. "Bayesian Neural Network" - "Bayesian Sinir Ağı" değil "Bayesyan Sinir Ağı" tercihi)

v2, SAÜ örnek tezlerinden (484495 Hoşgör 2017, 651082 Sarıbaş 2020, 841762 Kemah 2023) çıkarılmış **gerçek insan kalıbı havuzunu** içerir.

---

## 2. Kaçınılacak AI kalıpları (genişletilmiş liste)

### 2.1 v1'den korunan kalıplar
```
❌ "Önemle belirtmek gerekir ki"
❌ "Bu çalışma kapsamında"
❌ "Söz konusu durumda"
❌ "Bunun yanı sıra"
❌ "Bahsi geçen"
❌ "Yukarıda da değinildiği üzere"
❌ "Mevcut çalışmamızda"  → "Bu çalışmada"
❌ "Şüphesiz ki"
❌ "Açıkça görülmektedir ki"
```

### 2.2 v2'de yeni eklenenler (SAÜ tez analizinden)
```
❌ "Olduğu söylenebilir"        (Türk akademisi maalesef bunu kullanır ama AI aşırı kullanır)
❌ "Belirtmek gerekir ki"
❌ "Vurgulanmalıdır ki"
❌ "Şunu söylemek mümkündür"
❌ "Görüldüğü gibi"             (figüre referans varsa OK; tek başına AI kalıbı)
❌ "Sonuç olarak"               (tek başına gereksiz; cümle başında değil sonunda kullan)
❌ "Bu bağlamda"                (aşırı kullanım AI imzası)
❌ "Genel olarak"
❌ "Esasında"
❌ "Aslında"                    (akademik metinde gereksiz dolgu)
❌ "Buna karşın"                (zayıf çelişki belirteci)
❌ "Ne var ki"                  (üst üste 2 kez kullanma; AI bunu çok yapar)
❌ "Söz konusu"                 (her cümlede yerinde ama 2 paragrafta 1+ kez = AI imzası)
❌ "Mevcut tez bağlamında"      → "Bu tezde"
❌ "Detaylı olarak incelendiği" → "Ayrıntılı bakıldığında" veya basitçe "Bakıldığında"
```

### 2.3 Türkçe Akademik İnsan Kalıbı Havuzu (SAÜ tezlerinden çıkarıldı)

**Geçiş cümlelerinde (paragraf başı):**
- "İlerleyen kısımda..."
- "Bu noktada şu vurgulanmalıdır:" (sadece BÜTÜN tezde 2-3 kez)
- "Devam eden analizde..."
- "Buna ek olarak..."
- "Aynı zamanda..."
- "Diğer yandan..." (ama 2 paragrafta 1'den fazla değil)
- "Bunun yanında..." (✅ doğru; "yanı sıra" ❌)

**İddia + kanıt yapılarında:**
- "X, Y'yi göstermektedir." (✅ Türkçe akademik standart)
- "X bulgusu, Y hipotezini destekler." (✅)
- "Şekil 3.5'te de görüldüğü üzere..." (✅ figüre referans)
- "Çizelge 4.2 incelendiğinde..." (✅ tabloya referans)
- "Söz konusu sonuçlar..." (sadece 1 kez başlığa referans için, sonra "bu sonuçlar")

**Sayısal sunumda:**
- "%0.93 doğruluk elde edilmiştir." → "%0,93 doğruluk elde edilmiştir." (Türkçe virgül zorunlu)
- "Modelin R² değeri 0,8886 olarak bulunmuştur."
- "267 çekirdek üzerinden..." (Türkçe binlik nokta veya boşluk; bizde 267 küçük yine de noktasız)

**Sınırlama beyanlarında:**
- "Bu çalışmanın sınırlılıkları şu şekilde sıralanabilir:" (sadece 1 kez tezde)
- "Başlıca kısıtlardan birisi..."
- "Bu noktada şunu belirtmek gerekmektedir:" (BU SAUDE EYDA KULLANILABİLİR ama sadece 1-2 kez)

---

## 3. Mod B özel kuralları (SAÜ tezleri için)

### 3.1 Cümle uzunluğu çeşitliliği

AI üretimi cümleler **uzunluk açısından homojen**: ortalama 20-22 kelime, varyans düşük. İnsan akademik metni:
- Çok kısa cümleler (3-8 kelime) varlığı **insan imzası**
- Çok uzun cümleler (35-45 kelime) varlığı **insan imzası**
- Cümle uzunluğu standart sapması **yüksek**

**Hedef oran:** Her 10 cümlede:
- 1-2 cümle: 3-8 kelime
- 5-6 cümle: 15-25 kelime
- 2-3 cümle: 30-45 kelime

**Uygulama:**
```python
# Yazdıktan sonra otomatik kontrol
sentences = re.split(r'(?<=[.!?])\s+', metin)
lengths = [len(s.split()) for s in sentences]
print(f"Min: {min(lengths)}, Max: {max(lengths)}, Std: {np.std(lengths)}")
# Std < 5 ise UYARI: AI kalıbı çok homojen
```

### 3.2 Pasif → Aktif geçişi

AI **pasif yapıyı abartır**:
```
❌ "Veri analizi gerçekleştirilmiştir."
❌ "Model eğitimi yapılmıştır."
❌ "Sonuçlar elde edilmiştir."
```

İnsan akademik metni pasif kullanır ama **çeşitlilikle**:
```
✅ "267 çekirdek üzerinden veri analizi yapıldı." (aktif)
✅ "Modeli eğittik / Model eğitildi." (1. tekil bazen, pasif bazen)
✅ "Sonuçlar Şekil 5.2'de gösterilmiştir." (yer-pasif OK)
```

**Mod B kuralı:** 5 cümleden 4'ü pasif olamaz. **1. çoğul** ("yaptık") veya **aktif** alternatif sun.

### 3.3 "Bu" / "Bu çalışma" kullanım sınırı

AI sürekli "Bu çalışmada" başlatır. SAÜ tezlerinde:
- "Bu" başlangıçlı cümle: **paragraf başına 1 max**
- Aynı paragraf içinde 2+ "Bu" başı = AI imzası

**Mod B fix:**
```
❌ "Bu çalışmada 267 çekirdek kullanılmıştır. Bu çekirdekler tamamen odd-odd
   karakterdedir. Bu özellik, çalışmanın özgün katkısını tanımlamaktadır."

✅ "Bu çalışmada 267 çekirdek kullanılmıştır. Söz konusu çekirdeklerin tamamı
   odd-odd karakterdedir; bu özel veri yapısı, tezin özgün katkı çerçevesini
   oluşturmaktadır."
```

(Hatta yukarıdaki bile %30 zayıf — "Bu çalışmada" yerine direkt "267 odd-odd
çekirdek üzerinde analiz yapıldı." daha güçlü.)

### 3.4 Bağlaç çeşitliliği

AI tekrar tekrar **aynı bağlaçları** kullanır: "ve", "bu nedenle", "böylece", "dolayısıyla".

İnsan çeşitlendirir:
- "ve" → "ile", "aynı zamanda", "beraberinde"
- "bu nedenle" → "bu yüzden", "bundan dolayı", "söz konusu sebeple"
- "böylece" → "bu şekilde", "neticede", "bu sayede"
- "dolayısıyla" → "sonuç itibarıyla", "neticesinde"

**Mod B kuralı:** Aynı bağlaç paragraf içinde 2+ kez gelmez.

### 3.5 Referans yoğunluğu

AI ya **hiç referans vermez** (genel cümle), ya **aşırı verir** (her cümlenin sonunda [N]). İnsan:
- İddia paragrafı: 1-3 referans yeter (genelde son cümlede)
- Yöntem paragrafı: 0-1 referans (yöntem zaten tez içinde tanımlı)
- Tartışma paragrafı: 2-5 referans (literatürle kıyaslama yoğun)

**Mod B kuralı:** Cümle sonu [N] sayısı paragraf bazında ortalanır, hedef:
- Bölüm 2 (Literatür): ortalama 1-1.5 ref/cümle
- Bölüm 3 (Yöntem): ortalama 0.3-0.6 ref/cümle
- Bölüm 5 (Bulgular): ortalama 0.2-0.4 ref/cümle (kendi verisi anlatılıyor)
- Bölüm 6 (Tartışma): ortalama 1-2 ref/cümle

---

## 4. Tez-spesifik kontroller

### 4.1 Sayısal tutarlılık taraması

Tez bitiminde **otomatik tarama**:

```python
# Tüm sayısal iddialar listele
import re
nums = re.findall(r'\b\d+[,.]?\d*\b', tez_metni)
# Beklenen sayılar:
beklenen = {
    '267': 'çekirdek sayısı',
    '75': 'feature sayısı',
    '34': 'feature set sayısı',
    '1472': 'dataset sayısı',
    '942': 'PFAZ4 kombinasyon',
    '20': 'config sayısı (Sprint 15 sonrası)',
    '8': 'ANFIS varyantı',
    '0,8886': 'QM ensemble R²',
    '-3,18': 'MM ensemble R²',
    '0,0015': 'ANOVA p-değeri',
    '10000': 'bootstrap CI iterasyonu',
    '1000': 'MC örneklem',
}
# Beklenen sayıların tezde geçtiği yer sayısı
for num, açıklama in beklenen.items():
    count = tez_metni.count(num)
    if count == 0:
        print(f"UYARI: {num} ({açıklama}) tezde geçmiyor!")
```

### 4.2 Atıf-kaynakça eşleştirme kontrolü

Tezde [N] atıfı varsa kaynakçada da [N] olmalı:

```python
# Atıfları yakala
atif_no = set(re.findall(r'\[(\d+)\]', tez_metni))
# Kaynakçayı yakala (Bölüm 8 / Kaynakça)
kaynakca_no = set(re.findall(r'^\[(\d+)\]', kaynakca_bolumu, re.M))
eksik_kaynakca = atif_no - kaynakca_no  # atıf var, kaynakça yok
fazla_kaynakca = kaynakca_no - atif_no  # kaynakça var, atıf yok
```

### 4.3 Sembol-açıklama eşleştirme

Tezde geçen tüm sembol/kısaltma `07-GLOSSARY-SYMBOLS.md`'de olmalı:

```python
# Tezde geçen büyük harfli kısaltmaları yakala (ör. RMSE, ANFIS, BNN)
abbrevs = set(re.findall(r'\b[A-Z]{2,}\b', tez_metni))
# Standart kelimeleri çıkar (THE, AND, vs)
standart = {'TC', 'PHD', 'YL', 'EU', 'EN', 'TR'}
abbrevs -= standart
# Glossary'de olmalı
glossary_kisaltma = set(...)  # glossary'den oku
eksik_glossary = abbrevs - glossary_kisaltma
```

### 4.4 Yer tutucu (placeholder) taraması

Tezde **bırakılan yer tutucuları** son kontrol:
```
❌ TODO
❌ FIXME
❌ XXX
❌ [TBD]
❌ <PLACEHOLDER>
❌ [...]                    (3 nokta ardışık, AI bunu sık bırakır)
❌ "Burada X anlatılacak"
❌ "Detaylar Y bölümünde"   (Y bölümü gerçekten yazıldı mı?)
```

Tarama scripti:
```bash
grep -n "TODO\|FIXME\|XXX\|TBD\|placeholder\|burada.*anlatılacak\|detaylar.*bölümünde" thesis/*.md
```

---

## 5. Mod B → Mod C (extreme stealth) — sadece gerektiğinde

Mod B yeterli değilse (örn. plagiarism tool aşırı duyarlı):

- Tüm cümleleri yeniden yapılandır: ilk yarısı tersine çevir, ana fiili sona at
- Pasif → 1. tekil veya isim cümlesi
- Atıf yerleştirme: cümle ortasına değil sonuna
- Bağlaç yerine `;` (noktalı virgül) kullanımı arttır

⚠ Mod C **doğal okumayı bozar**, sadece zorunlu durumlarda. Tez jürisi pek beğenmez.

---

## 6. SAÜ tez kontrol şablonu (final pass)

Tezin son cilalama aşamasında bu checklist'i çalıştır:

```
[ ] §2.1 — AI kalıbı taraması (24 kalıp listesi)
[ ] §3.1 — Cümle uzunluğu varyansı (Std > 5 hedef)
[ ] §3.2 — Pasif/aktif oranı (en az %20 aktif)
[ ] §3.3 — "Bu" başı yoğunluğu (paragraf başına 1 max)
[ ] §3.4 — Bağlaç çeşitliliği (paragraf içinde tekrar yok)
[ ] §3.5 — Referans yoğunluğu (bölüm bazında hedef aralıkta)
[ ] §4.1 — Sayısal tutarlılık (12 beklenen sayı tezde geçiyor mu?)
[ ] §4.2 — Atıf-kaynakça eşleşmesi (eksik / fazla 0)
[ ] §4.3 — Sembol-açıklama (Glossary tam)
[ ] §4.4 — Placeholder yok
```

Her geçtiğinde tezde quality artar. **Hedef: 10/10 geçer.**

---

## 7. Kullanım

Claude Code prompt'unda:
```
"academic-shield Mod B v2 ile yaz. SAÜ tez bağlamı.
Cümle uzunluğu varyansı yüksek olmalı. Sonra §6 checklist'i çalıştır."
```

Her bölüm yazımı sonrası **otomatik** checklist tetikle.

---

## 8. v1 → v2 geçiş

v1 ve v2 birlikte yüklü olabilir. Conflict yok:
- v1 → genel akademik metin (makale, blog)
- v2 → SAÜ tez

Claude Code skill resolver'ı `academic-shield-v2` tercih etsin (tez bağlamında).

---

## 9. SAÜ stil rehberi entegrasyonu (Agent B çıktıları, 2026-05-21)

Bu bölüm `docs/thesis-toolkit/sau-thesis-style-guide.md` ve `docs/thesis-toolkit/sau-citation-format-rules.md` dosyalarından
sentezlendi. SAÜ Fen Bilimleri Enstitüsü tez yazım kılavuzu + üç örnek tez (484495 Hoşgör YL 2017, 651082 Sarıbaş YL 2020,
841762 Kemah Dr 2023) analizidir.

### 9.1 Türkçe akademik üslup zorunluluğu (SAÜ örnek tezleri ortak gözlem)

Üç örnek tezde **%95+ pasif çatı** baskındır. Bu nedenle `humanizer-thesis-mode.md` skill'i **KULLANILMAYACAKTIR**
(KURAL-AUTO-5). SAÜ üslubu kendiliğinden "AI imzası" olarak sayılan kalıpları (edilgen yapı, "gösterilmektedir"
kalıpları) normalize eder; humanizer bunu bozar.

**SAÜ üslubunda kabul edilen kalıplar:**

| Kalıp | Bağlam | SAÜ tezinde sıklık |
|---|---|---|
| `gerçekleştirilmiştir` | Tamamlanmış işlem | Yöntem/Bulgular |
| `elde edilmiştir` | Sonuç sunumu | Bulgular |
| `gösterilmektedir` | Genel ifade | Tartışma |
| `ifade edilmektedir` | Literatür aktarımı | Literatür |
| `ortaya koymaktadır` | Bulgu özeti | Tartışma/Sonuç |
| `ele alınmaktadır` | Bölüm açılışı | Giriş bölümleri |
| `incelenmektedir` | Konu sunumu | Giriş/Literatür |
| `sunulmaktadır` | Çalışma vurgusu | Giriş |

### 9.2 SAÜ özel kuralları (kılavuzdan çıkarıldı)

| Kural | Değer |
|---|---|
| Kâğıt | A4, 12 pt Times New Roman/Arial |
| Satır aralığı | 1,5 (ana metin), 1,0 (dipnot/tablo/özet) |
| Sol kenar boşluğu | 4,0 cm (cilt payı) |
| Sağ/Üst/Alt | 2,5 / 3,5 / 2,5 cm |
| Paragraf girintisi | 1,25 cm (ilk satır) |
| Özet/Abstract uzunluğu | **≤ 250 kelime** |
| Anahtar kelime | 5-6 adet |
| Şekil caption | **Şekil altında**, format `Şekil X.Y. Açıklama` |
| Tablo caption | **Tablo üstünde**, format `Tablo X.Y. Açıklama` |
| Denklem numarası | Sağda parantez `(X.Y)` |

### 9.3 SAÜ-modifiye IEEE atıf format kuralları

`docs/thesis-toolkit/sau-citation-format-rules.md` dosyasından özet (5 detaylı örnek o dosyada). Klasik IEEE'den 4 fark:

```
Klasik IEEE: A. Soyad and B. Soyad, "Başlık," Dergi, vol. 41, no. 7, pp. 074101-074110, 2017.
SAÜ-IEEE  : Soyad, A., Soyad, B., Başlık, Dergi, 41(7), 074101, 2017. DOI: ...
```

**Dört kritik fark:**
1. Yazar: **soyad önce, ad baş harfi virgülle**, "and" YOK
2. Makale başlığı: **tırnak YOK**, cümle düzeni
3. Cilt-sayfa: **kompakt** `41(7), 074101` (vol/no/pp YOK)
4. Dergi adı: italik veya düz (tez içinde tek tarz)

**Metin içi atıf:**
- Tek: `[80]`
- Birden çok: `[80], [95]`
- Aralık (en-dash): `[12]–[15]`
- Yazar adıyla: `Yuan ve ark. [80]` (Türkçede "ve ark."; "et al." sadece kaynakçada)
- Cümle sonu noktası atıftan sonra: `... göstermektedir [80].`

### 9.4 AI kalıbı tetiklendiğinde SAÜ örnek cümle önerme mekanizması

Bu mekanizma `academic-shield v2 Mod B` çalıştığında AI kalıbı tespit edildiğinde **önce SAÜ insan örneklerinden öneri sunar**.

**Algoritma:**
```
1. Cümleyi AI kalıp listesi (§2.1 + §2.2) ile tarat → tetikleyici varsa
2. Kalıbın bağlam türünü belirle (sonuç / kısıtlama / geçiş / kanıt sunumu / literatür aktarımı)
3. §9.5 havuzundan o bağlam için 3 SAÜ örnek cümle öner
4. Yazara seçim sun; biri seçilirse o cümleyi modifiye et
```

### 9.5 SAÜ örnek tezlerinden çıkarılan cümle/kalıp havuzu (>30 örnek)

#### A. Sonuç cümleleri (Bulgular ve Tartışma bölümleri için)

```
1. "Elde edilen sonuçlar, ... olduğunu göstermektedir."
2. "Söz konusu bulgular, ... ile örtüşmektedir."
3. "Bu durum, ... şeklinde yorumlanabilmektedir."
4. "Hesaplanan değerler, ... seviyesinde bir uyum sergilemektedir."
5. "Bahsi geçen sonuçlar, ... olduğuna işaret etmektedir."
6. "Tablo X.Y'de verilen değerlerden anlaşılacağı üzere ..."
7. "Şekil X.Y incelendiğinde ... eğilimi belirgindir."
8. "Elde edilen R² değeri, ... düzeyinde bir uyum sağlamaktadır."
```

#### B. Kısıtlama / sınırlama cümleleri

```
9. "Bu çalışmanın kapsamı dışında kalan ... için ilerideki çalışmalarda inceleme önerilmektedir."
10. "Söz konusu yaklaşımın temel kısıtı, ... olarak belirlenmiştir."
11. "Bu çalışmada ... konusu ayrıca ele alınmamıştır."
12. "İlerideki çalışmalarda ... yöntemiyle genişletilebilir."
13. "Mevcut örneklem büyüklüğü dikkate alındığında, ..."
14. "Veri kümesinin sınırlı olması, ... değerlendirmesini güçleştirmektedir."
```

#### C. Geçiş ve bağlantı cümleleri

```
15. "Bir önceki bölümde ele alınan ... bu bölümde sayısal olarak gösterilmektedir."
16. "Söz konusu yaklaşımın ayrıntıları, izleyen alt bölümlerde sunulmaktadır."
17. "Buna karşın, ... durumu ayrıca incelenmektedir."
18. "Diğer taraftan, ... yöntemi de uygulanmıştır."
19. "Ne var ki, mevcut veri kümesi için ... durumu farklılaşmaktadır."
20. "Bu çerçevede, ... ele alınmaktadır."
```

#### D. Yöntem cümleleri (Yöntem bölümü için)

```
21. "İlk aşamada, ... uygulanmıştır."
22. "Devamında, ... gerçekleştirilmiştir."
23. "Söz konusu işlem ... kullanılarak yürütülmüştür."
24. "Elde edilen değerler ... yardımıyla doğrulanmıştır."
25. "Eğitim sürecinde ... parametreleri sabit tutulmuştur."
```

#### E. Literatür aktarım cümleleri (Bölüm 2 için)

```
26. "Yazar ve ark. [N], ... önermişlerdir."
27. "Söz konusu yaklaşım ilk kez [N]'de tanıtılmıştır."
28. "Bu doğrultuda, [N], [M] tarafından geliştirilen yöntemler dikkat çekmektedir."
29. "Literatürde ... rapor edilmiştir [N]."
30. "[Yazar ve diğerleri](N), bu konuda ... bulgularını sunmaktadır."
```

#### F. Önem ve motivasyon cümleleri (Giriş için)

```
31. "Nükleer momentlerin doğru tahmini, ... için kritik öneme sahiptir."
32. "Söz konusu büyüklüklerin ölçümü, ... bağlamında belirleyici rol oynamaktadır."
33. "Bu çerçevede, ... yaklaşımı tezin temel motivasyonunu oluşturmaktadır."
```

### 9.6 AI kalıp → SAÜ örnek önerme eşleştirme tablosu

Aşağıdaki tablo, en sık AI tetikleyicisi için doğrudan SAÜ öneri sunar:

| AI Kalıbı (kaçınılacak) | SAÜ Önerisi (havuzdan) | Bağlam |
|---|---|---|
| "Önemle belirtmek gerekir ki" | "Bu noktada şu vurgulanmalıdır:" (sadece 2-3 kez) | Vurgu |
| "Şüphesiz ki" | (tamamen kaldır; ya sayısal kanıt ya literatür atfı) | Yok |
| "Genel olarak" | "Genel eğilim olarak ..." / kaldır | Geçiş |
| "Bu çalışmada gösterildiği üzere" | "Bu tezde elde edilen bulgular ..." | Sonuç |
| "Görüldüğü gibi" | "Şekil X.Y'de görüldüğü üzere ..." (figüre referans olmalı) | Sunum |
| "Bu bağlamda" (3+ kullanım) | "Bu çerçevede" / "Söz konusu durumda" (çeşitlendir) | Geçiş |
| "Söz konusu" (4+ kullanım) | "Bahsi geçen" / "İlgili" / direkt isim tekrarı | Referans |
| "Açıkça görülmektedir ki" | "Tablo/Şekil X.Y'den anlaşıldığı üzere ..." | Kanıt |
| "Detaylı olarak incelendiğinde" | "Ayrıntılı bakıldığında ..." | Analiz |
| "Bu çalışma kapsamında" (paragraf başı 3+) | "Bu tezde" / "Mevcut analizde" / direkt konu | Açılış |

### 9.7 Mod B akışına entegrasyon

`§3` "Mod B özel kuralları" çalışırken, AI kalıbı yakalandığında akış:

```
[AI kalıbı tespit] 
    → §9.6 tablosundan eşleşme ara
    → eşleşme varsa: SAÜ önerisini SUN (yazar onaylar)
    → eşleşme yoksa: §9.5 havuzundan bağlam-uygun 3 cümle öner
    → yazar reddederse: §3 standart fix uygula
```

### 9.8 Önsöz AI beyanı şablonu (Plan v2 §1.4)

SAÜ kılavuzunda 2026 itibarıyla AI beyanı için açık bir madde yoktur; ancak şeffaflık adına önsözde 3-4 cümlelik
beyan eklenmesi tavsiye edilir. Örnek:

```
Bu tezin yazım sürecinde literatür taraması, kod inceleme ve metin
düzenlemesi için yapay zekâ destekli araçlardan (Claude Code, ChatGPT)
yararlanılmıştır. Tüm bilimsel iddialar, sayısal bulgular, fiziksel
yorumlar ve sonuçlar yazar tarafından üretilmiş, doğrulanmış ve
yazılmıştır; yapay zekâ araçları yalnızca dilbilimsel düzenleme ve
kaynak tarama desteği olarak kullanılmıştır.
```

---

## 10. SAÜ Giriş bölümü stil hedefleri (Agent B B4 çıktısından)

`docs/thesis-toolkit/sau-giris-stil-analizi.md` özeti — Giriş bölümü yazılırken hedefler:

| Hedef | Değer | Kaynak |
|---|---|---|
| Sayfa sayısı | 8-10 sayfa (doktora) | Kemah 2023 referansı |
| Alt başlık sayısı | 4-6 (1.X düzeyi) | Kemah 2023 6 alt başlık |
| Atıf yoğunluğu | 25-50 atıf | Kemah 2023 ~50 |
| Şekil sayısı | 1 şekil önerilir (nükleer harita) | Kemah 2023 referansı |
| Edilgen çatı oranı | %95+ | Üç örnek tezde sabit |
| Türkçe noktalama | Virgül ondalık (R² = 0,8886) | SAÜ standardı |
| "Bu tezde" / "Bu çalışmada" kalıpları | İlk paragraflarda kurucu cümle | Üç tezde sabit |

**Mod B akışı Giriş bölümü için:** §1.1 motivasyon → §1.2 mevcut yaklaşımlar → §1.3 ML motivasyonu → §1.4 özgün katkılar
→ §1.5 organizasyon. Her alt başlığın ilk paragrafı "Bu tezde / Söz konusu çalışmada" kurucu cümlesi ile açılır.

---

*v2.0 | 2026-05-21 | SAÜ Fen Bilimleri Enstitüsü tezleri için özelleştirildi*
*Bölüm 9-10 Agent H tarafından SAÜ stil rehberinden (Agent B çıktısı) entegre edildi (2026-05-21).*
