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

*v2.0 | 2026-05-21 | SAÜ Fen Bilimleri Enstitüsü tezleri için özelleştirildi*
