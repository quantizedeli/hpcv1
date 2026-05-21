# THESIS PLAN v2
## Karar matrisi, zaman planı, kritik yollar

> **Versiyon:** v2.1 (2026-05-21 gece — Sonnet 4.6 aktive)
> **Önceki:** v2.0 (Opus 4.7, hoca cevabı bekleniyor)
> **Strateji:** **YOL α AKTİF** — hoca cevabı beklenmez, tüm varsayılanlar aktive
> **Teslim:** 22 Mayıs 2026
>
> **AKTİF KARARLAR (tüm Default'lar uygulandı):**
> - ✅ Schmidt ekleme YOK (Yol α, sınırlama olarak belgelenir)
> - ✅ 7-bölüm yapı (SAÜ doktora standardı)
> - ✅ SAÜ-modifiye IEEE atıf formatı
> - ✅ AI beyanı önsözde 3-4 cümle
> - ✅ 22 Mayıs teslim (deadline uzatma yok)
> - ✅ DOCX çıktı (SAÜ Word şablonu, LaTeX DEĞİL)
> - ✅ Sprint 18-mini multiseed OPSİYONEL (teslim sonrası)

---

## 1. Karar matrisi — Hakan hoca cevaplarına göre

### 1.1 Soru 1: Schmidt odd-odd

| Cevap | Aktivasyon | Etkilenen agent'lar | Süre |
|---|---|---|---|
| **(a) Schmidt eklemeli** | Sprint 18 başlat | A (yeni faz md), F (schmidt ref ekle), CHAPTER-WRITER (yeniden) | +5-7 gün |
| **(b) Anlamsız, geç** | Yol α devam | Sadece bölüm 6/7 sınırlama notu | 0 gün |

**Default (cevap yoksa):** (b). Çünkü 22 Mayıs deadline.

### 1.2 Soru 2: Bölüm sayısı

| Cevap | Bölümler | Etkilenen dosya |
|---|---|---|
| **(a) 7 bölüm** (1=Giriş, 2=Literatür, 3=Yöntem, 4=Uygulama, 5=Bulgular, 6=Tartışma, 7=Sonuç) | thesis/01-09 (mevcut hazırlık) | Hiçbir şey değişmez (default plan) |
| **(b) 4 bölüm** (1=Giriş, 2=QPNM benzeri Teori, 3=Bulgular ve Yöntem, 4=Sonuçlar) | thesis/01, 02-birleşik, 03-birleşik, 04 | CHAPTER-WRITER farklı yapıda yazar |

**Default:** (a). SAÜ doktora tezleri için 7-bölüm uygun ve **Hoca onaylasa muhtemel** (Sarıbaş YL 2020 4-bölüm ama YL; Kemah Dr 2023 daha uzun yapıda).

### 1.3 Soru 3: Atıf formatı

| Cevap | Aktivasyon | Süre |
|---|---|---|
| **(a) SAÜ-modifiye IEEE** `[N] Soyad, A., Soyad, B., Başlık, Dergi, c, s, yıl, DOI` | Mevcut Bölüm 2 v2 zaten bu formatta | 0 gün |
| **(b) Klasik IEEE** `[N] A. Soyad and B. Soyad, "Başlık," Dergi, c, ss. yy-zz, yıl.` | BibTeX'i yeniden format | 30 dk script |

**Default:** (a). SAÜ örnek tezleri (484495, 651082, 841762) bu formatı kullanmış.

### 1.4 Soru 4: AI kullanım beyanı

| Cevap | Aktivasyon |
|---|---|
| **(a) Zorunlu** | Önsöze 3-4 cümlelik beyan ekle |
| **(b) Hayır** | Hiçbir şey |

**Default:** (a). Şeffaflık için. Beyan örnek metni `THESIS-RESEARCH-NOTES.md` §5.4'te.

### 1.5 Soru 5: Deadline uzatma

| Cevap | Aktivasyon |
|---|---|
| **(a) +1 hafta onay** | Sprint 18 aktive olur (Soru 1=a şartına bağlı) |
| **(b) Yok, 22 Mayıs** | Yol α |

**Default:** (b).

---

## 2. Zaman planı (22 Mayıs için saat saat)

**SENARYO: Hoca cevapları varsayılan (a, a, a, a, b) — Yol α + Schmidt yok**

### 21 Mayıs (BUGÜN gece) 22:00 — 02:00
- [x] THESIS-RESEARCH-NOTES.md
- [x] HAKAN-HOCA-SORULAR.md
- [x] thesis/01-giris.md
- [x] thesis/02-literatur-incelemesi-v2.md
- [ ] PARALLEL-AGENTS-SYSTEM.md
- [ ] CLAUDE-CODE-ORCHESTRATION.md
- [ ] academic-shield-v2.md
- [ ] academic-writing-pro-v2.md
- [ ] humanizer-thesis-mode.md
- [ ] THESIS-PLAN-v2.md (bu dosya)
- [ ] UMBERTO-ECO-METODOLOJI.md
- [ ] SUBMISSION-CHECKLIST.md
- [ ] SCHEDULER-SETUP.md
- [ ] PATCH üretimi + push

**Bitiş:** 21 Mayıs gece 03:00 — TÜM hazırlık tamamlanmış olmalı.

### 22 Mayıs sabah (08:00-10:00) — Hoca toplantısı
- HAKAN-HOCA-SORULAR.md sunum
- Bölüm 1 + Bölüm 2 v2 göster
- 5 sorunun cevabını al
- Eve dön

### 22 Mayıs öğle (10:30-12:00) — Yeni Claude Desktop sohbeti
- Hoca cevaplarını ver
- Plan v2 → tek varyant aktive
- Etkilenen dosyalar revize edilir (eğer varsa)

### 22 Mayıs öğleden sonra (12:00-18:00) — Claude Code çalışıyor
- CLAUDE-CODE-ORCHESTRATION.md master prompt başlatılır
- 11 agent paralel çalışır
- Tahmini bitiş: 17:00-18:00

### 22 Mayıs akşam (18:00-22:00) — Final cilalama
- Agent E orchestrator raporu oku
- Pending decisions varsa Kemal müdahale
- Agent I Pandoc/pdflatex ile final PDF
- Submission checklist çalıştır
- Teslim et

---

## 3. Kritik yol analizi

### 3.1 Mutlak kritik (gecikemez)
```
THESIS-RESEARCH-NOTES.md   ──┐
HAKAN-HOCA-SORULAR.md      ──┤
Bölüm 1 + Bölüm 2          ──┤── 21 Mayıs gece bitmiş olmalı
CLAUDE-CODE-ORCHESTRATION  ──┘
                              │
                              ▼
                       22 Mayıs sabah hoca toplantısı
                              │
                              ▼
                       Hoca cevabı (deadline 30 dk)
                              │
                              ▼
Plan v2 aktivasyon            │
Claude Code agent başlat      ▼
        │
        ▼
Agent CHAPTER-WRITER (en kritik) ──┐
Agent I LaTeX                       │
                                    ▼
                            22 Mayıs akşam PDF
                                    │
                                    ▼
                              Teslim
```

### 3.2 Yedekleme planları

**Risk:** Hoca toplantısı uzun sürer (öğleden sonra geç biter)
**Etki:** Claude Code başlatması gecikir
**Mitigasyon:** Default cevaplarla başlat (Plan v2 §1'de tanımlı), hoca cevabı geldiğinde güncelle

**Risk:** Claude Code agent'ı hata verir
**Etki:** Bölüm tamamlanamaz
**Mitigasyon:** Kemal manuel müdahale; eski snapshot LaTeX'i fallback olarak kullan

**Risk:** Pandoc/LaTeX derleme başarısız
**Etki:** PDF üretilemez
**Mitigasyon:** Overleaf'e Word şablonuyla manuel kopyala (en kötü senaryo)

**Risk:** Schmidt kararı (a) — Sprint 18 gerek
**Etki:** +5-7 gün ek süre
**Mitigasyon:** Sprint 18 dokümanı hazır; deadline uzatma talebi onaylanmış olmalı

---

## 4. Bölüm sayısı varyantları detay

### Varyant A: 7 bölüm (default)

```
1. Giriş                              (8-12 s)
   1.1 Nükleer momentlerin önemi
   1.2 Mevcut yaklaşımların sınırları
   1.3 Yapay zekâ yaklaşımının motivasyonu
   1.4 Tezin özgün katkıları
   1.5 Çalışmanın organizasyonu

2. Literatür İncelemesi                (15-25 s)
   2.1 Nükleer moment ölçümleri ve veritabanları
   2.2 Makine öğrenmesi — nükleer fizik arayüzü
   2.3 Manyetik moment için ML yaklaşımları
   2.4 Kuadrupol moment için ML yaklaşımları
   2.5 ANFIS uygulamaları
   2.6 Fizik-bilgili öğrenme
   2.7 Belirsizlik nicelemesi
   2.8 Odd-odd çekirdek için literatür boşluğu

3. Yöntem                              (25-40 s)
   3.1 Veri kümesi
   3.2 Özellik mühendisliği (75 feature)
   3.3 Dataset üretimi (1472 dataset)
   3.4 ANFIS modeli (8 yapılandırma)
   3.5 Yapay zekâ modelleri (RF, XGBoost)
   3.6 Çapraz doğrulama + çift R² filtresi
   3.7 Ensemble yöntemler
   3.8 İstatistiksel doğrulama
   3.9 Monte Carlo belirsizlik
   3.10 AutoML (Optuna)

4. Uygulama                            (8-15 s)
   4.1 Pipeline mimarisi (PFAZ 0-13)
   4.2 Donanım ve yazılım
   4.3 TRUBA HPC üzerinde dağıtık eğitim
   4.4 Veri akışı

5. Bulgular                            (15-25 s)
   5.1 Bireysel model performansı (MM, QM)
   5.2 ANFIS karşılaştırması
   5.3 AutoML iyileşmeleri (49/62 AI, 8/16 ANFIS)
   5.4 Ensemble sonuçları (QM 0.8886, MM -3.18)
   5.5 Bilinmeyen çekirdek tahminleri (PFAZ4)
   5.6 Çapraz model analizi (PFAZ5)
   5.7 İstatistiksel testler (ANOVA p=0.0015)
   5.8 İzotop zinciri analizi (sudden changes)
   5.9 Monte Carlo belirsizlik bantları

6. Tartışma                            (8-15 s)
   6.1 Bulguların literatür bağlamında değerlendirilmesi
   6.2 MM/QM asimetri (Val R² yüksek, Test R² düşük QM)
   6.3 Schmidt eksikliği ve odd-odd Schmidt-eşdeğeri (gelecek çalışma)
   6.4 Multi-dataset top-N ensemble sınırı (MM -3.18 keşfi)
   6.5 Çift R² filtresinin değeri
   6.6 Sınırlamalar

7. Sonuç ve Öneriler                   (5-8 s)
   7.1 Tezin ana bulguları (özet 5 madde)
   7.2 Gelecek çalışma önerileri
       - Sprint 18: Schmidt-eşdeğeri (odd-odd)
       - Within-dataset ensemble
       - Daha çok ANFIS varyantı
       - Transfer learning (odd-A → odd-odd)

EKLER:
EK A. Kod deposu yapısı
EK B. Hiperparametre detayları
EK C. Ek figürler
EK D. Sembol ve kısaltma sözlüğü
```

**Toplam:** 84-140 sayfa (içerik + EK)

### Varyant B: 4 bölüm (SAÜ YL stiline benzer)

```
1. Giriş                              (15-20 s)
   1.1 Konu ve motivasyon
   1.2 Teorik arka plan (Schmidt + ML kısaca)
   1.3 Literatür özetı
   1.4 Tezin organizasyonu

2. Kuramsal Çerçeve                   (25-35 s)
   2.1 Nükleer momentler (Schmidt, Bohr-Mottelson)
   2.2 Makine öğrenmesi temelleri
   2.3 ANFIS ve fuzzy sistemleri
   2.4 Belirsizlik nicelemesi
   2.5 Mevcut çalışmanın konumlanması

3. Bulgular ve Yöntem (birleşik)     (40-55 s)
   3.1 Veri kümesi ve özellik mühendisliği
   3.2 Model mimarisi
   3.3 Eğitim ve değerlendirme
   3.4 Bireysel sonuçlar
   3.5 Ensemble sonuçları
   3.6 İstatistiksel anlamlılık
   3.7 Yorumlama

4. Sonuçlar ve Öneriler              (10-15 s)
   4.1 Ana bulgular
   4.2 Sınırlamalar
   4.3 Gelecek çalışmalar
```

**Toplam:** 90-125 sayfa

**Hangisi tercih edilir?**
- SAÜ örnek tezleri: 484495 (YL, 73 s, 4-bölüm), 651082 (YL, 50 s, 4-bölüm), 841762 (PhD, 160 s, daha uzun yapı)
- Doktora seviyesinde **7-bölüm yaygın**
- Default: **Varyant A (7-bölüm)**

---

## 5. Yedek dosya organizasyonu

```
docs/thesis-toolkit/
├── THESIS-RESEARCH-NOTES.md       ✅ HAZIR
├── HAKAN-HOCA-SORULAR.md          ✅ HAZIR
├── THESIS-PLAN-v2.md              ✅ HAZIR (bu)
├── CLAUDE-CODE-ORCHESTRATION.md   ✅ HAZIR
├── PARALLEL-AGENTS-SYSTEM.md      ✅ HAZIR
├── UMBERTO-ECO-METODOLOJI.md      ✅ HAZIR
├── SUBMISSION-CHECKLIST.md        ✅ HAZIR
├── SCHEDULER-SETUP.md             ✅ HAZIR
├── 06-FIGURE-TABLE-CATALOG.md     (Agent C+D doldurur)
├── 07-GLOSSARY-SYMBOLS.md         (Agent A günceller)
├── tez-yazim-not-defteri.md       (canonical, 1655 satır)
├── agents/                        (Claude Code üretir)
│   ├── agent-A-phases-update.md
│   ├── agent-B-sau-style.md
│   ├── agent-C-excel-inventory.md
│   ├── agent-D-viz-catalog.md
│   ├── agent-E-orchestrator.md
│   ├── agent-F-literature.md
│   ├── agent-G-eco-methodology.md
│   ├── agent-H-skill-update.md
│   ├── agent-I-latex-compile.md
│   ├── agent-J-scheduler.md
│   └── agent-CHAPTER-WRITER.md
├── references/                    (Agent F üretir)
│   ├── citations-log-v2.md
│   └── (DOI doğrulanmış kaynaklar)
├── references-pdf/                (Agent F indirir)
│   └── *.pdf
└── pending-decisions/             (Agent'lar yazar, Kemal okur)

skills/
├── academic-shield-rehber.md      (v1, mevcut)
├── academic-shield-v2.md          ✅ YENİ
├── academic-writing-pro-rehber.md (v1, mevcut)
├── academic-writing-pro-v2.md     ✅ YENİ
├── humanizer-rehber.md            (v1, genel)
├── humanizer-thesis-mode.md       ✅ YENİ
└── INDEX.md                       (güncellenecek)

thesis/
├── 01-giris.md                    ✅ HAZIR
├── 02-literatur-incelemesi-v2.md  ✅ HAZIR
├── 03-yontem.md                   (Agent CHAPTER-WRITER yazacak)
├── 04-uygulama.md                 (Agent CHAPTER-WRITER)
├── 05-bulgular.md                 (Agent CHAPTER-WRITER)
├── 06-tartisma.md                 (Agent CHAPTER-WRITER)
├── 07-sonuc.md                    (Agent CHAPTER-WRITER)
├── 00-ozet-tr-en.md               (Agent CHAPTER-WRITER, son)
├── 08-kaynakca.md                 (Agent CHAPTER-WRITER + Agent F)
├── 09-ekler.md                    (Agent CHAPTER-WRITER)
└── _archive/
    ├── bolum-02-literatur-v1.md   (eski Bölüm 2 v1)
    └── tez-yazim-not-defteri-OLD.md (864 satır eski)
```

---

## 6. Riskleri özetle ve önlem

| Risk | Olasılık | Etki | Önlem |
|---|---|---|---|
| Hoca toplantısı 12:00'den sonra biter | Orta | Yüksek (Code başlatma gecikir) | Default cevaplarla başlat, sonra revize |
| Claude Code agent crash | Düşük | Orta | Manuel müdahale + eski snapshot fallback |
| LaTeX derleme başarısız | Orta | Yüksek | Pandoc → docx → PDF alternatifi |
| Sprint 18 onayı + 1 hafta | Düşük | Düşük (zaten plan B) | Sprint 18 dokümanı hazır |
| Kaynak DOI doğrulanmaz | Orta | Düşük (Bölüm 2 v2'de işaretli) | Manuel kontrol Kemal |
| API kotası gece biter | Yüksek | Orta | Agent J Scheduler ile devam |
| Plagiarism kontrolü yüksek skor | Düşük | Çok yüksek | academic-shield Mod B + Mod C gerekirse |

---

## 7. Hızlı referans — Kemal için

**Yarın sabah ne yapacaksın?**
1. 08:00 — Hocaya git, HAKAN-HOCA-SORULAR.md elinde
2. 5 sorunun cevabını al, not et
3. 10:00 — Eve dön, yeni Claude Desktop sohbeti aç
4. Yeni sohbete bu mesajı at:
   ```
   Hakan hocadan cevaplar:
   - Soru 1: ...
   - Soru 2: ...
   - Soru 3: ...
   - Soru 4: ...
   - Soru 5: ...
   
   THESIS-PLAN-v2.md §1 karar matrisini uygula.
   ```
5. Sohbetten döndüğünde Claude Code'a şu prompt:
   ```
   docs/thesis-toolkit/CLAUDE-CODE-ORCHESTRATION.md
   açıp master prompt'u uygula.
   ```
6. 12:00-18:00 — Claude Code çalışır, sen başka iş yap
7. 18:00 — Orchestrator raporunu oku
8. 18:00-22:00 — Final cilalama + teslim

---

*v2.0 | 2026-05-21 | Karar matrisi + zaman planı*
