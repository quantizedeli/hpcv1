# BÖLÜM 1 (GİRİŞ) STİL ANALİZİ — SAÜ KARŞILAŞTIRMASI

> **Üretim:** Agent B — Task B4
> **Tarih:** 2026-05-21
> **Karşılaştırılan dosyalar:**
> - Mevcut tez: `thesis/01-giris.md` (v1.0, 2026-05-21, 84 satır, ~2 700 kelime)
> - SAÜ örnek tezler: `saü tez format/örnek tez/484495.pdf`, `651082.pdf`, `841762.pdf`

---

## 1. Uzunluk karşılaştırması

| Tez | Bölüm 1 (Giriş) sayfa sayısı | Yaklaşık kelime |
|---|---|---|
| 484495 Hoşgör YL 2017 | 6–7 sayfa | ~2 200 kelime |
| 651082 Sarıbaş YL 2020 | 5 sayfa | ~1 700 kelime |
| 841762 Kemah Dr 2023 | 10–12 sayfa | ~4 500 kelime |
| **Bu tez `01-giris.md`** | **8–12 sayfa hedef** | **~2 700 kelime** (taslak) |

**Değerlendirme:** Doktora seviyesi için `01-giris.md`'nin mevcut uzunluğu **Kemah 2023 tezinin yarısı** kadar. Bulgular ve metodoloji önizlemesi §1.4'te detaylandırıldığı için **8–10 sayfa hedefi gerçekçi**.

---

## 2. Alt başlık sayısı

| Tez | Alt başlık (1.X) sayısı |
|---|---|
| 484495 | 4 (Giriş, Önem, Literatür özeti, Tez yapısı) |
| 651082 | 3 |
| 841762 | 6 |
| **Bu tez** | **5** (1.1 Önem, 1.2 Mevcut yaklaşımlar, 1.3 ML motivasyonu, 1.4 Özgün katkılar, 1.5 Organizasyon) |

**Sonuç:** Alt başlık yapısı **Kemah 2023'e yakın** (doktora seviyesi), 4–6 başlık aralığında.

---

## 3. Cümle kalıpları — örtüşme analizi

SAÜ örnek tezlerinde sık geçen kalıplar (484495, 841762'den):

- "Bu tezde / Bu çalışmada / Söz konusu çalışmada…"
- "… ele alınmaktadır / incelenmektedir / sunulmaktadır."
- "… göstermektedir / ortaya koymaktadır / ifade etmektedir."
- "Buna karşın / Ne var ki / Söz konusu / Diğer taraftan…"

**Mevcut `01-giris.md`'de geçen kalıplar:**

- §1.1: "Söz konusu büyüklüklerin ölçümü…", "kritik önem taşımaktadır."
- §1.2: "Mikroskopik modellerin uygulanamadığı…", "alternatif bir paradigma sunmaktadır."
- §1.3: "Bu öncül bulgular, … somutlamış…"
- §1.4: "Bu tez, … ele almaktadır."

**Sonuç:** Cümle kalıpları **SAÜ üslubuyla uyumlu**. Aktif çatı kullanımı yok, edilgen yapı baskın. Humanizer skill kullanılmamalı.

---

## 4. Şekil/tablo girişte var mı?

| Tez | Giriş bölümünde şekil/tablo |
|---|---|
| 484495 | YOK |
| 651082 | YOK |
| 841762 | 1 şekil (1.1) — nükleer harita |
| **Mevcut `01-giris.md`** | **YOK** |

**Öneri:** Doktora tezinde Giriş'e **1 nükleer harita figürü** (267 odd-odd çekirdeğin Z-N düzleminde dağılımı) eklenmesi Kemah 2023 stiliyle örtüşür. Agent D bu figürü `visualizations/` altında zaten üretmiş olabilir; eklenmesi tavsiye edilir.

---

## 5. Atıf yoğunluğu

| Tez | Giriş'te atıf sayısı |
|---|---|
| 484495 | ~25 |
| 651082 | ~15 |
| 841762 | ~50 |
| **Mevcut `01-giris.md`** | **~22 atıf** (1, 3, 28, 31, 32, 49, 4, 5, 6, 7, 12, 13, 14, 15, 22, 23, 53, 62, 80, 95, 101 + birkaçı) |

**Sonuç:** Atıf yoğunluğu doktora için sınır değerde. Kemah 2023 modeline yaklaşmak için 5–10 atıf daha eklemek gerekebilir (özellikle §1.3 ML motivasyonunda Pastore-Carnini [45], Yang-Zhao [78], He et al. [46] referansları zaten Bölüm 2'de var; Giriş'e taşınabilir).

---

## 6. Mevcut `01-giris.md` için somut düzeltme önerileri

Aşağıdaki maddeler **öneri**dir; Agent B bu dosyada değişiklik **YAPMAZ** (B madde 5 — `mevcut thesis/*.md dosyalarında değişiklik YAPMAZ (önerir)`). Onay için Kemal'e/CW-1 revize agent'a aktarın.

### 6.1 Format düzeltmeleri

- [ ] §1.4 Katkı 1: "942 model-veri kümesi kombinasyonu" — sayı `THESIS-RESEARCH-NOTES.md` §4 ile tutarlı (PFAZ4 942 kombo). DOĞRU.
- [ ] §1.4 Katkı 5: "p = 0,0015" — Sprint 17 sonucu ile uyumlu, **virgül ondalık**. DOĞRU.
- [ ] §1.4 Katkı 6: "R² = −3,18" — MM ensemble negatif R². Tutarlı, virgül ondalık. DOĞRU.
- [ ] §1.5 Organizasyon: 6 madde verilmiş (Bölüm 2–7). Tezimiz 7 bölüm; "Bölüm 1 Giriş" zaten okumakta olan kişiye verilmiyor. DOĞRU.

### 6.2 İçerik önerileri

1. **§1.1 sonuna** Stone 2024 [49] referansına ek olarak Tabar 2017 [95] kısa atfı eklenebilir — SAÜ grubu konumlandırması Giriş'te de pekiştirilir.
2. **§1.3'e** Karthein 2024 [70] referansı eklenmeli — en güncel deneysel veri kaynağı motivasyonu.
3. **§1.4 Katkı 4'te** "Çift R² filtresi" cümlesine `(KURAL 47)` veya `gap < 0,6` eşik değeri eklenebilir (Sprint 15 dual filter Utama 2016).
4. **§1.4 sonuna ek bir paragraf** olarak "Tez bu çerçevede özgün bir benchmark sunmasına rağmen, küçük örneklem (n = 267) ve odd-odd rejiminin fiziksel olmayan Schmidt benchmark eksikliği gibi sınırlamalar Bölüm 6.3'te tartışılmaktadır." cümlesi eklenirse sınırlama vurgusu erken yapılır.
5. **§1.5'e** EK A–D listesi son cümlede zaten verilmiş; Şekiller/Tablolar listesinin ön sayfalarda bulunduğu hatırlatılabilir.

### 6.3 Eklenmesi tavsiye edilen figür

- **Şekil 1.1:** 267 odd-odd çekirdeğin Z–N düzleminde dağılımı + sihirli sayı çizgileri (Z, N ∈ {8, 20, 28, 50, 82, 126}) + kararlılık vadisi konturu. Görsel kaynağı: `outputs/visualizations/standard/` altında `chart_geographic_distribution_*` veya `chart_z_vs_n_*` benzeri (Agent D katalogundan).

---

## 7. Bölüm 1 yapısı — SAÜ kıyaslama matrisi (özet)

```
                              484495 (YL)  651082 (YL)  841762 (Dr)  01-giris.md (taslak)
Alt başlık sayısı                   4            3           6              5
Sayfa sayısı                        6-7          5           10-12          8-10 (hedef)
Atıf sayısı                         ~25          ~15         ~50            ~22
Şekil sayısı                        0            0           1              0 (önerildi: 1)
Tablo sayısı                        0            0           0              0
Edilgen çatı kullanımı              %95+         %95+        %95+           %95+ (uyumlu)
Türkçe noktalama (virgül ondalık)   ✓            ✓           ✓              ✓
"Bu tezde / Bu çalışmada"           ✓            ✓           ✓              ✓
```

**Sonuç:** `01-giris.md` taslağı SAÜ doktora tezi stiliyle **yapı ve dil açısından uyumlu**, sadece **1 figür ekleme** ve **5–10 atıf zenginleştirme** ile cilalanabilir.

---

## 8. Sonraki adım

- CW-1-revize (Bölüm 1 yazıcı agent) bu dosyayı **zorunlu okuma** olarak alır.
- Agent F figür kataloğundan `chart_z_vs_n` veya muadilini Giriş'e teklif eder.
- Agent COORDINATOR atıf tutarlılığını kontrol eder.

---

*Agent B çıktısı — Bölüm 1 stil analizi v1.0 | 2026-05-21*
*Mevcut `thesis/01-giris.md` dosyası DEĞİŞTİRİLMEMİŞTİR — yalnızca öneri sunulmuştur.*
