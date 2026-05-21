# SKILL: humanizer-thesis-mode
## Tez yazımı için özelleştirilmiş insan üslubu ayarı

> **Versiyon:** v1.0 (2026-05-21)
> **Tip:** Yeni skill (önceki yok)
> **Hedef:** Tez metni, son cilalama aşaması
> **İlişkili:** `academic-shield-v2`, `academic-writing-pro-v2`
> **Kritik kural:** **TEK PASS** — aynı bölüme iki kez uygulanmamalı

---

## 1. Tez modu vs genel humanizer farkı

Genel humanizer (mevcut `skills/humanizer-rehber.md`):
- Cümle çeşitlendirme
- Kasıtlı küçük "hata" enjeksiyonu (typo değil; doğal düzensizlik)
- Söyleyiş üretkenliği
- Kişisel ses tonu

**Tez modunda DEĞİŞENLER:**
- ❌ Kasıtlı küçük hata ENJEKSİYONU **YASAK** (tez akademik, hatasız olmalı)
- ❌ Kişisel ses tonu **YOK** (1. tekil "ben" kullanma; 1. çoğul "biz" 2-3 kez kabul)
- ❌ Konuşma dili kalıpları **YOK**
- ✅ Cümle uzunluğu çeşitlendirme (zaten academic-shield Mod B'de)
- ✅ Bağlaç çeşitlendirme (academic-shield Mod B'de)
- ✅ Pasif/aktif dengesi (academic-shield Mod B'de)
- ✅ "İnsan tutarsızlığı" — kasıtlı küçük yapısal varyans (tek değil)

---

## 2. Tez modunda kullanılan teknikler

### 2.1 Cümle başlangıç çeşitliliği

AI bir paragrafta aynı sözcükle birden fazla cümle başlatabilir:

```
❌ "Bu çalışmada... Bu yöntem... Bu sonuç..."
```

Humanizer-thesis mode bunu **paragraf bazında** tarayıp çeşitlendirir:

```
✅ "Bu çalışmada... Söz konusu yöntem... Elde edilen sonuç..."
```

**Kural:** Bir paragrafta aynı 2 sözcüklü cümle başı tekrarı YASAK.

### 2.2 Paragraf-içi uzunluk osilasyonu

Akademik metinde bile insan **uzunluk osilasyonu** yaratır:

```
İnsan paragrafı:
[Uzun, 35 kelime] - [Kısa, 12 kelime] - [Orta, 22 kelime] - [Uzun, 30 kelime]

AI paragrafı:
[Orta, 22 kelime] - [Orta, 21 kelime] - [Orta, 23 kelime] - [Orta, 22 kelime]
```

Humanizer-thesis mode:
- Her paragrafa **1 kısa** (10-15 kelime) + **1 uzun** (28-40 kelime) cümle yerleştir
- Geri kalan orta (18-25 kelime)

### 2.3 Bağlaç hibridizasyonu

Türkçe akademik metinde **bağlaç çeşitlendirme** insan imzasıdır:

```
AI tercih ettikleri:        İnsan eklemleri:
─────────────────────       ─────────────────
ve                          ile, beraber, aynı zamanda
ancak                       fakat, lakin (nadir)
bu nedenle                  bu yüzden, bundan ötürü
ayrıca                      yanı sıra, üstelik (nadir)
ise                         ise de, lakin (nadir)
dolayısıyla                 neticede, sonuç itibarıyla
```

**Kural:** Aynı bağlaç **2 cümle üst üste** kullanılmaz. Aynı paragraf içinde **3+ kez** kullanılmaz.

### 2.4 Türkçe akademik nadir kullanımlar (kontrollü serpiştirme)

Doğal Türkçe akademik metinde bazı kalıplar **çok nadir** görünür ama bütün tezde **2-3 kez** geçtiğinde insan imzası verir:

```
✅ "Söz konusu yaklaşım..."        (3-5 kez/tez, fazlası AI)
✅ "Belirtmek gerekir ki..."       (2-3 kez/tez, fazlası AI)
✅ "Bu noktada vurgu yapılmalı:"   (1-2 kez/tez, fazlası AI)
✅ "Yapılan çalışma..."            (2-3 kez/tez)
✅ "...göstermektedir."             (sınırsız OK)
```

Humanizer-thesis mode **kullanım sayısını sayar** ve sınırı aşmaz.

### 2.5 Karakter cümle yapısı varyansı

İnsan metni **cümle yapı tipi** açısından çeşit gösterir:

```
Yapı 1: Özne - Yüklem               "Model eğitildi."
Yapı 2: Özne - Yer - Yüklem         "Model 5-kat CV ile değerlendirildi."
Yapı 3: Yer - Özne - Yüklem         "5-kat CV ile model değerlendirildi."
Yapı 4: Zarf - Özne - Yüklem        "Sonuç olarak model %89 başarı verdi."
Yapı 5: Bağlaç ile başlayan         "Ancak söz konusu yaklaşım..."
Yapı 6: Soru / istek                "Bu sonuç nasıl yorumlanmalı?" (NADIR, tezde 2-3 kez)
Yapı 7: Isim cümlesi (yüklemsiz)    "İlk gözlem: ANFIS bootstrap CI'sı negatif."
```

AI ağırlıklı **Yapı 2** üretir. Humanizer her paragrafta 3+ farklı yapı tipi olmasını sağlar.

---

## 3. Tez modunda YASAK edilenler

### 3.1 Kasıtlı hata enjeksiyonu

Genel humanizer'da "küçük tutarsızlık" iyi (insan imzası). Tezde:

```
❌ "Modelin r² değeri 0,89'dur. R² değeri yüksektir."  (büyük/küçük karışık)
❌ "267 çekirdek üzerinde. 266 çekirdek aslında..."   (sayı tutarsızlığı)
❌ "Bu çalışma'da uyguladık."                          (uyumsuz iyelik)
```

Tez **hatasız** olmalı. Bu kural ihlal edilirse jüri puan kırar.

### 3.2 Konuşma dili

```
❌ "Sonuçlar süper çıktı."
❌ "Bizce bu doğru."
❌ "Yaparken bayağı zorlandık."
❌ "Bu da işin püf noktası."
```

### 3.3 1. tekil ("ben")

```
❌ "Bu yöntemi benim önerdiğim..."
❌ "Ben şuna dikkat çekmek isterim..."
```

1. çoğul ("biz") kabul edilir ama **çok sınırlı**:
```
✅ "Bu çalışmada biz, odd-odd çekirdekler için..."    (tezde 2-3 kez max)
✅ "Önerilen yaklaşımımız..."                          (tezde 1-2 kez max)
```

Daha doğal: **özne yok** veya **özne pasif**:
```
✅ "Bu çalışmada odd-odd çekirdekler için..."
✅ "Önerilen yaklaşım..."
✅ "Tarafımızca önerilen..."     (1-2 kez/tez tolere)
```

### 3.4 Çok güçlü iddia kalıpları (overclaim)

```
❌ "Bu kesinlikle kanıtlamaktadır..."         → ✅ "Bu güçlü bir kanıt sunmaktadır"
❌ "Hiçbir şüphe yoktur ki..."                → ✅ "Bulgular ... olduğunu göstermektedir"
❌ "Bu yöntem en iyisidir."                   → ✅ "Bu yöntem en iyi sonucu vermiştir."
❌ "Mükemmel sonuçlar..."                     → ✅ "Yüksek doğruluk seviyesi..."
```

---

## 4. Tez modunda TERCİH edilenler

### 4.1 Bilimsel kibarlık

```
✅ "...öne sürmektedir / önerilmektedir"
✅ "...gözlemlenmektedir / saptanmaktadır"
✅ "...öngörülmektedir / beklenmektedir"
✅ "Bulgular, ... olduğuna işaret etmektedir."
```

### 4.2 Belirsizlik kabul

```
✅ "Mevcut analiz sınırlı sayıdaki veri kümesi nedeniyle ..."
✅ "Sonuçların güvenilirliği, daha geniş kapsamlı çalışmalarla teyit edilmelidir."
✅ "Bu yorum tartışmaya açıktır."
```

### 4.3 Literatür bağlama

```
✅ "Yuan ve ark. [80]'in raporladığı bulgular ile uyumludur."
✅ "Bu sonuç, [12]'deki gözlemleri desteklemektedir."
✅ "Söz konusu eğilim, [50]'de de gözlemlenmiştir."
```

### 4.4 Sınırlama beyanı

```
✅ "Bu sonucun en önemli sınırlaması, ... olmasıdır."
✅ "Mevcut yaklaşımın açıkça dezavantajlarından biri ..."
✅ "Gelecek çalışmalarda, ... ele alınmalıdır."
```

---

## 5. Çalışma protokolü

### 5.1 Ne zaman çağrılır?

Humanizer-thesis mode **SON PASS** olarak çağrılır:

```
SIRA:
1. academic-writing-pro v2     → ana yazım (ses tonu, atıf, sayı format)
2. academic-shield v2 Mod B    → AI iz temizleme (24 kalıp)
3. humanizer-thesis-mode       → SON pass: ince ayar, paragraf bazlı varyans
4. spell-check + grammar       → otomatik
5. quality-check.py            → otomatik tarama
```

### 5.2 Tek pass kuralı

Aynı bölüme **iki kez** uygulanmamalı çünkü:
- Birinci pass: AI kalıpları temizlenir
- İkinci pass: ZATEN insan görünümlü metni "daha insan" yapmaya çalışır → **bozar**

**Kural:** Bir bölüm bir kez humanizer-thesis görür, bir daha görmez.

### 5.3 Çıktı doğrulama

Pass sonrası şu metrik kontrol edilir:

```python
def thesis_humanizer_check(metin):
    # 1. Cümle uzunluğu std
    sentences = re.split(r'(?<=[.!?])\s+', metin)
    lengths = [len(s.split()) for s in sentences]
    std = np.std(lengths)
    assert std >= 5, f"Cümle uzunluk varyansı düşük: {std}"
    
    # 2. Paragraf-içi cümle başı tekrarı
    paragraphs = metin.split('\n\n')
    for p in paragraphs:
        sents = re.split(r'(?<=[.!?])\s+', p)
        starts = [' '.join(s.split()[:2]).lower() for s in sents]
        from collections import Counter
        c = Counter(starts)
        assert max(c.values()) == 1, f"Paragrafta aynı cümle başı: {c.most_common(1)}"
    
    # 3. Bağlaç tekrarı
    baglac_list = ['ve', 'ancak', 'fakat', 'bu nedenle', 'ayrıca', 'dolayısıyla']
    for b in baglac_list:
        count_per_para = [p.lower().count(' ' + b + ' ') for p in paragraphs]
        assert max(count_per_para) <= 2, f"Aynı paragrafta {b} 3+ kez"
    
    # 4. 1. tekil yasağı
    assert 'ben ' not in metin.lower() or metin.lower().count('ben ') <= 0
    # (Eğer "ben" hiç geçmiyorsa OK; geçiyorsa şüpheli)
    
    # 5. AI kalıbı sayısı düşük olmalı
    ai_kaliplari = [
        'önemle belirtmek gerekir',
        'şüphesiz ki',
        'açıkça görülmektedir ki',
        'esasında',
        # ... academic-shield v2 §2'deki tam liste
    ]
    hits = sum(metin.lower().count(k) for k in ai_kaliplari)
    assert hits <= 2, f"AI kalıbı tespit: {hits}"
    
    return True
```

---

## 6. Bölüm bazlı ayar

Humanizer ayarı bölüme göre değişir:

| Bölüm | Cümle başı varyans | Pasif/aktif | 1. çoğul ("biz") |
|---|---|---|---|
| §1 Giriş | Orta | 60% pasif | 0-1 kez |
| §2 Literatür | Yüksek | 50% pasif | 0 kez |
| §3 Yöntem | Düşük (yöntem standart kalır) | 80% pasif | 1-2 kez |
| §4 Uygulama | Orta | 70% pasif | 1 kez |
| §5 Bulgular | Düşük | 75% pasif | 0 kez |
| §6 Tartışma | Yüksek | 55% pasif | 1-2 kez |
| §7 Sonuç | Yüksek | 40% pasif (aktif öneri) | 2-3 kez |

---

## 7. Kullanım örneği

```
Sen Claude Code'sun. thesis/05-bulgular.md yazıldı.
Şimdi sıralı son işlem:

1. academic-writing-pro v2 ile gözden geçir (Bulgular sesi)
2. academic-shield v2 Mod B ile AI temizliği yap
3. humanizer-thesis-mode ile §6 Bulgular ayarını uygula:
   - Cümle başı varyans DÜŞÜK ayarı (yöntemsel)
   - 75% pasif tolere
   - 1. çoğul 0 kez
4. quality-check.py thesis/05-bulgular.md çalıştır
5. Final commit
```

---

## 8. v1.0 sınırlamaları

- Henüz bağımsız Türkçe spell-check entegrasyonu yok
- Stil tutarlılığı bölüm-arası karşılaştırması yok
- Plagiarism kontrolü ayrı araç (Turnitin / iThenticate)

Gelecek v2.0:
- LSP (Language Server Protocol) entegrasyonu
- VS Code extension olarak çalışma
- Real-time AI kalıbı uyarısı

---

*v1.0 | 2026-05-21 | Yeni skill, tez-spesifik humanizer ayarı*
