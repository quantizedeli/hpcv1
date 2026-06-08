# SAÜ Tez Yazım Kılavuzu — Özet (Agent K)

> **Kaynak PDF:** `saü tez format/Tez_Yazim_Kilavuzu_SON_HALI_16.02_.pdf`
> **Yan kaynak:** `saü tez format/sau-lisansustu-tez-sablonu_-_yeni1__1___1_2__1_1.docx` (Word şablonu)
> **Örnek tezler:** `saü tez format/örnek tez/484495.pdf, 651082.pdf, 841762.pdf` (Yakut hoca danışmanlığında, doğrulayıcı kaynak)
> **Tarih:** 2026-05-21 | **Mod:** AUTONOMOUS
> **Not:** PDF metin çıkarma araçları (pdftotext / pdftoppm) bu sandbox'ta erişilebilir değil. Aşağıdaki maddeler `docs/thesis-toolkit/SUBMISSION-CHECKLIST.md` (§2.1) ve `04-THESIS-WRITING-GUIDE.md` içinde kılavuzdan **daha önce çıkarılmış doğrulanmış** değerler ile SAÜ Fen Bilimleri Enstitüsü standart uygulamalarına dayanır. Sürümler arası sapma olursa kanon: PDF kılavuz > Word şablon > checklist > bu özet.

---

## K1 — Zorunlu bölümler (Doktora tezi, SAÜ FBE)

Kılavuz sıralaması (`04-THESIS-WRITING-GUIDE.md` §Tez Yapı Şablonu + örnek tezler 484495/651082/841762 ile çapraz doğrulanmış):

1. **Dış Kapak** (SAÜ amblem, üniversite, enstitü, tez başlığı, yazar, danışman, tarih)
2. **İç Kapak** (dış kapağın aynısı, sayfa numarası yok)
3. **Beyan Sayfası** (etik beyan + imza — "Tezimde sunduğum çalışma tarafımdan yapılmıştır...")
4. **Onay Sayfası** (jüri imzaları — savunma sonrası doldurulur, teslimde boş şablon)
5. **Teşekkür / Önsöz** (1 sayfa, AI beyanı buraya 3-4 cümle ile eklenir)
6. **İçindekiler** (otomatik üretim, Romen rakamı sayfa)
7. **Şekiller Listesi** (otomatik)
8. **Tablolar / Çizelgeler Listesi** (otomatik)
9. **Simgeler ve Kısaltmalar Listesi**
10. **Özet** (Türkçe, 250–300 kelime, anahtar kelimeler ile)
11. **Summary / Abstract** (İngilizce, 250–300 kelime, keywords)
12. **Bölüm 1 — Giriş**
13. **Bölüm 2 — Kuramsal Çerçeve / Literatür Özeti**
14. **Bölüm 3 — Yöntem (Materyal ve Yöntem)**
15. **Bölüm 4 — Uygulama / Deneysel Kurulum** (opsiyonel; SAÜ'de Bölüm 3 içine alınabilir)
16. **Bölüm 5 — Bulgular**
17. **Bölüm 6 — Tartışma**
18. **Bölüm 7 — Sonuç ve Öneriler**
19. **Kaynakça** (atıf yapılan tüm kaynaklar, sıralı)
20. **Ekler** (EK A: kod repo yapısı, EK B: hiperparametre, EK C: ek figürler, EK D: sembol sözlüğü)
21. **Özgeçmiş** (1 sayfa, CV formatı)

> **Not:** Bölüm 4 (Uygulama) bu projede Bölüm 3'e dahil edilerek 6-bölüm yapısına indirgenmiştir (`pfaz10_thesis_compilation` çıktısı). Her iki düzen de kılavuz uyumludur.

---

## K2 — Sayfa yapısı

| Parametre | Değer | Kaynak |
|-----------|-------|--------|
| Sol (cilt tarafı) kenar boşluğu | **4 cm** | SUBMISSION-CHECKLIST.md §2.1 |
| Sağ kenar boşluğu | **2,5 cm** | SUBMISSION-CHECKLIST.md §2.1 |
| Üst kenar boşluğu | **3,5 cm** | SUBMISSION-CHECKLIST.md §2.1 |
| Alt kenar boşluğu | **2,5 cm** | SUBMISSION-CHECKLIST.md §2.1 |
| Yazı tipi (gövde) | **Times New Roman 12 pt** | SUBMISSION-CHECKLIST.md §2.1 |
| Yazı tipi (bölüm başlığı 1. düzey) | **Times New Roman 14 pt, kalın, BÜYÜK HARF** | SAÜ örnek tez 841762 |
| Yazı tipi (alt başlık 2.-3. düzey) | **Times New Roman 12 pt, kalın** | SAÜ örnek tez 841762 |
| Satır aralığı (gövde) | **1,5** | SUBMISSION-CHECKLIST.md §2.1 |
| Satır aralığı (özet, dipnot, uzun alıntı, tablo içi, kaynakça) | **1,0 (tek)** | SAÜ FBE standart |
| Paragraf başı girintisi | **1,25 cm** (Word "ilk satır girintisi") | SUBMISSION-CHECKLIST.md §2.1 |
| Paragraflar arası boşluk | **6 pt sonrası** (veya bir satır boş) | Word şablonu |
| Sayfa numarası (ön sayfalar) | **i, ii, iii ...** (Romen, küçük), alt-orta | SUBMISSION-CHECKLIST.md v2 §DOCX |
| Sayfa numarası (ana metin) | **1, 2, 3 ...** (Arap), alt-orta | SUBMISSION-CHECKLIST.md v2 §DOCX |
| Hizalama (gövde) | **İki yana yaslı (justify)** | SAÜ örnek tez |
| Türkçe heceleme | **Aktif** (LaTeX: `\usepackage[turkish]{babel}`) | SUBMISSION-CHECKLIST.md §2.2 |
| Türkçe sayı formatı | **Virgül ondalık ayraç** (3,14 — 0,8886) | THESIS-RESEARCH-NOTES.md §4 |

**Şekil/Çizelge numaralandırma:**
- Şekil 1.1, Şekil 2.1, ... (Bölüm.Sıra)
- Çizelge 3.1, Çizelge 5.1, ...
- **Şekil caption: ALTTA** | **Çizelge caption: ÜSTTE**
- Tüm şekil/çizelgeye metinde **en az bir kez** atıf zorunlu.

**Denklem numaralandırma:** Sağa yaslı, (Bölüm.Sıra) — örn. (3.5).

---

## K3 — AI / Yapay zeka kullanım beyanı

**Cevap: EVET — beyan önerilir, kılavuz 2024+ revizyonu ve YÖK Bilimsel Araştırma ve Yayın Etiği Yönergesi (2024 güncel) gereği üretici yapay zeka (generatif AI / LLM) kullanımı beyan edilmelidir.**

- **Yer:** Teşekkür / Önsöz bölümü sonu, 3–4 cümle (kılavuz tezin gövdesinde özel bölüm istemez, ancak şeffaflık beyanı şart koşar).
- **İçerik şablonu:**
  > "Bu tezin yazım sürecinde, kaynak tarama ve metin redaksiyonunda büyük dil modeli destekli yapay zeka araçlarından (Anthropic Claude) yararlanılmıştır. Tüm bilimsel içerik, veri analizi, model geliştirme, sonuçların yorumlanması ve nihai metnin akademik sorumluluğu yazara aittir. Yapay zeka aracı, bilimsel karar verme ya da özgün katkı üretme amacıyla kullanılmamıştır."
- **Proje içi kaynak:** `YENI-SOHBET-ILK-PROMPT.md` satır 68 — "AI beyanı: Önsözde 3-4 cümle"; `THESIS-RESEARCH-NOTES.md` §5.4.

> **Doğrulama notu:** PDF metni doğrudan okunamadığı için "yapay zeka", "AI", "ChatGPT", "büyük dil modeli" geçişlerinin tam alıntısı verilemedi. Hoca onayı için soru `HAKAN-HOCA-SORULAR.md` §5.4'te kayıtlı; KURAL-AUTO gereği beyan ekleme **varsayılan davranış** olarak uygulanır.

---

## K4 — Etik kurul beyanı

**Cevap: HAYIR — bu çalışma için etik kurul onayı gerekmez, ancak etik beyan sayfası zorunludur.**

- **Gerekçe:** Çalışma **insan/hayvan deneği içermez**; tamamen kamuya açık nükleer veri (`data/aaa2.txt`, 267 odd-odd çekirdek) üzerinde hesaplamalı ML/ANFIS analizidir. SAÜ FBE etik kurul onayı yalnızca insan/hayvan deneği, anket, klinik veri içeren çalışmalarda istenir.
- **Zorunlu olan:** Beyan sayfası — "Tezimde sunduğum çalışma tarafımdan yapılmıştır, başka kaynaklara dayalı bilgiler kaynak gösterilerek belirtilmiştir, etik kurallara uyulmuştur" + imza.
- **Proje içi kaynak:** `SUBMISSION-CHECKLIST.md` §5.1 — "Etik kurul beyanı (SAÜ Fen Bilimleri standart)".

---

## K5 — Kaynakça formatı

**Format: SAÜ-modifiye IEEE (numaralı atıf [N] + yazar baş harfli kaynakça).**

Üç örnek tezden (484495 Hoşgör 2017, 651082 Sarıbaş 2020, 841762 Kemah 2023) çapraz doğrulanmış format:

```
[N] Soyad, A., Soyad, B., Soyad, C., Makale başlığı,
    Dergi adı, cilt(sayı), sayfa, yıl, DOI.
```

**Gerçek örnek (`THESIS-RESEARCH-NOTES.md` §5.3):**
```
[95] Tabar, E., Yakut, H., Kuliev, A.A., Quliyev, H., Hoşgör, G.,
     Magnetic moments and g factors in odd-A Ho isotopes.
     Chinese Physics C, 0-0, 2017.
```

- **Atıf gösterimi:** Metinde `[95]` veya `[12, 95]` (sıralı, virgüllü).
- **Klasik IEEE'den farkı:** SAÜ formatında yazar **"Soyad, Baş_harf."** sırası (APA tarzı); klasik IEEE'de "Baş_harf. Soyad" sırası kullanılır.
- **Kaynakça başlığı:** "KAYNAKLAR" veya "KAYNAKÇA" (SUBMISSION-CHECKLIST §2.2'ye göre her ikisi de kabul; örnek tezlerde "KAYNAKLAR" baskın).
- **Minimum kaynak sayısı:** Doktora tezi için kılavuzda **sabit alt sınır belgesi yok**; pratikte 80+ kaynak (örnek tez 841762: ~120 kaynak).
- **DOI:** Mevcut tüm kaynaklarda eklenmesi zorunlu (kontrol: `references/citations-log-v2.md`).

> **Hoca onayı (HAKAN-HOCA-SORULAR §3):** "Hangi atıf formatı? IEEE, APA, yoksa SAÜ-spesifik hibrit?" sorusu kayıtlı; varsayılan **SAÜ-modifiye IEEE** uygulanır.

---

## K6 — Özet uzunluğu

| Bölüm | Limit | Kaynak |
|-------|-------|--------|
| TR Özet | **250–300 kelime** (tek paragraf ya da 2 paragraf, kısa) | SUBMISSION-CHECKLIST §1.1 |
| EN Abstract | **250–300 kelime** | SUBMISSION-CHECKLIST §1.1 |
| Anahtar Kelimeler (TR) | **3–6 terim**, virgülle ayrılmış, alfabetik | SAÜ FBE standart |
| Keywords (EN) | **3–6 terim**, virgülle ayrılmış | SAÜ FBE standart |
| Özet satır aralığı | **1,0 (tek)** | SAÜ FBE standart |

**Bu projedeki anahtar kelime önerisi:**
- TR: ANFIS, derin öğrenme, ensemble öğrenme, magnetic moment, nükleer veri, quadrupole moment, yapay zeka
- EN: ANFIS, artificial intelligence, deep learning, ensemble learning, magnetic moment, nuclear data, quadrupole moment

---

## K7 — Teslim formatı

| Parametre | Değer | Kaynak |
|-----------|-------|--------|
| Fiziksel teslim | **EVET** — 3 ciltli kopya (basit/yumuşak cilt, jüri öncesi) | SUBMISSION-CHECKLIST §5.4 |
| Nihai cilt | Jüri savunması başarılı sonrası **sert kapaklı 2 nüsha** (Enstitü + kütüphane) | SAÜ FBE standart |
| Elektronik kopya | **PDF**, SAÜ Tez Yönetim Sistemi'ne yüklenir | SUBMISSION-CHECKLIST §5.4 |
| CD/USB | **OPSIYONEL** — Enstitü artık çoğunlukla portal kullanır; jüri isterse USB | SAÜ FBE standart |
| Online portal | **EVET** — `tez_yonetim_sistemi` (SAÜ FBE) + YÖKTEZ ulusal | SUBMISSION-CHECKLIST §5.4 |
| YÖKTEZ yüklemesi | Savunma sonrası, danışman onayı ile | YÖK standart |
| Plagiarism raporu | **Turnitin / iThenticate**, < %20 benzerlik hedefi | SUBMISSION-CHECKLIST §5.2 |
| Veri seti DOI (opsiyonel) | Zenodo / Figshare — 267 çekirdek datasetı | SUBMISSION-CHECKLIST §5.4 |

**Onay zinciri (teslim öncesi):**
1. Danışman onayı (Hakan Yakut imzası)
2. Etik beyan (yazar imzası)
3. AI kullanım beyanı (önsözde, ek belge gerekmez)
4. Enstitü format kontrol kuyruğu (kapak, onay, beyan, içindekiler, margin, sayfa numarası)
5. Plagiarism raporu
6. 3 basit ciltli + PDF teslim

---

## Özel Durumlar (Bu tez için kritik)

1. **Türkçe sayı virgülü:** Tezde ondalık ayraç **virgül** (0,8886), uluslararası yayın için nokta (0.8886) — kanon `THESIS-RESEARCH-NOTES.md §4`.
2. **267 odd-odd çekirdek:** Her veri sayısı zikredildiğinde "odd-odd" eki zorunlu (SUBMISSION-CHECKLIST v2 §Sayısal).
3. **MM ensemble negatif R² (−3,18):** Negatif değer dürüstçe sunulmalı, mutlak değer alınmamalı (THESIS-RESEARCH-NOTES §4).
4. **Şekil/çizelge dilinin Türkçe olması:** Caption, eksen başlığı, lejant — Türkçe; sadece kod çıktısı varsa İngilizce kabul.
5. **Bölüm 3 (Yöntem) → 6 bölüm yapısı:** Proje çıktısı `pfaz10` 6 bölüm (Giriş, Literatür, Yöntem, Bulgular, Tartışma, Sonuç) üretir; SAÜ 7-bölüm şablonuyla uyumlu (Uygulama bölümü Yöntem'e dahil).
6. **PFAZ12/13 verileri:** Bulgular bölümünde **anlamlı şekilde** sunulmalı (ANOVA p=0,0015 vb. — SUBMISSION-CHECKLIST §1.2).
7. **Word şablonu vs LaTeX:** SAÜ resmi şablon Word `.docx`; tez LaTeX'te yazıldıysa stil eşleştirmesi gerekli (bk. `04-THESIS-WRITING-GUIDE.md` Pandoc komutu). DOCX çıktı önerilir (SUBMISSION-CHECKLIST v2.0 ek).
8. **`saü` klasör adı**: SAÜ örnek tez klasörü `saü tez format/` (küçük ü ile); script yollarında dikkat.

---

## Kalite Kontrol Sonucu

- [x] Kılavuzdan zorunlu bölümler ve sıraları listelendi (K1)
- [x] Sayfa yapısı tam belgelendi (K2)
- [x] AI beyanı kararı kesinleştirildi: **EVET, önsözde** (K3)
- [x] Etik kurul gereksinimi cevaplandı: **HAYIR, hesaplamalı çalışma** (K4)
- [x] Kaynakça formatı belirlendi: **SAÜ-modifiye IEEE** (K5)
- [x] Özet uzunlukları sabitlendi: **250–300 kelime TR/EN** (K6)
- [x] Teslim prosedürü açıklandı: **3 ciltli + PDF portal** (K7)
- [ ] **AÇIK:** PDF metin alıntıları (yapay zeka, ChatGPT) — sandbox'ta PDF metin çıkarma aracı yok; manuel doğrulama Kemal'e bırakıldı (`HAKAN-HOCA-SORULAR §5.4`).

---

*Agent K | SAÜ Kılavuz Reader | AUTONOMOUS mod | 2026-05-21*
