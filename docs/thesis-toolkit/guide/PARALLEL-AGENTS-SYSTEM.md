# PARALLEL AGENTS SYSTEM
## Claude Code paralel agent mimarisi — tez yazımı için

> **Amaç:** Bu doküman, Claude Code'da paralel olarak çalışacak 11 agent'ın görev tanımlarını, başlatma sırasını, çıktı bağımlılıklarını ve onay kurallarını içerir.
>
> **Tarih:** 2026-05-21 | Tez teslim: 22 Mayıs
>
> **Önceki doküman:** `THESIS-RESEARCH-NOTES.md` — bu sistemin **veri kaynağı**, her agent o dosyayı okur.
>
> **Tetikleyici:** Bu doküman okunduğunda Claude Code, `CLAUDE-CODE-ORCHESTRATION.md` rehberini izleyerek agent'ları **paralel** başlatır.
>
> **Önemli not:** Bu sistemde her agent için **detaylı prompt dosyası** (`agents/agent-X-*.md`) Claude Code tarafından otomatik olarak üretilir — Claude Desktop sadece bu mimari iskeleti ve §2'deki agent kataloğunu sağlar. Master prompt için bkz. `CLAUDE-CODE-ORCHESTRATION.md`.

---

## İçindekiler

1. [Mimari özet](#1-mimari-özet)
2. [Agent katalogu (11 agent)](#2-agent-katalogu)
3. [Başlatma sırası ve bağımlılıklar](#3-başlatma-sırası-ve-bağımlılıklar)
4. [Paralel çalışma stratejisi](#4-paralel-çalışma-stratejisi)
5. [Onay kuralları (Kemal müdahalesi olmadan)](#5-onay-kuralları)
6. [Çelişki tespit + orchestrator raporu](#6-çelişki-tespit)
7. [Skill ve agent kullanımı (ECC + superpowers)](#7-skill-ve-agent-kullanımı)
8. [Hata durumları + recovery](#8-hata-durumları)

---

## 1. Mimari özet

```
┌──────────────────────────────────────────────────────────────┐
│  Claude Desktop (planlama)                                   │
│  · THESIS-RESEARCH-NOTES.md (canonical bilgi havuzu)         │
│  · HAKAN-HOCA-SORULAR.md (yarın hoca cevabı sonrası)         │
│  · Bu dosya (agent sistem mimarisi)                          │
└────────────────────────┬─────────────────────────────────────┘
                         │ commit → push (Kemal)
                         ▼
┌──────────────────────────────────────────────────────────────┐
│  Claude Code (VS Code, lokal)                                │
│  · hpcv1/ klonu + hpcv1_outputs/ (~13 GB veri)               │
│  · agents/*.md dosyaları her birinin görev tanımı            │
└──────┬──────┬──────┬──────┬──────┬──────┬──────┬──────┬─────┘
       │      │      │      │      │      │      │      │
       ▼      ▼      ▼      ▼      ▼      ▼      ▼      ▼
    AGENT A  AGENT B  AGENT C  AGENT D  AGENT F  AGENT G  CHAPTER  AGENT I
    phases   SAÜ stil Excel    Viz      Lit      Eco      WRITER   LaTeX
    update   analizi  envanter katalog  tarama   metod    (★)      derleme
       │       │        │       │       │       │         │         │
       └───────┴────────┴───────┴───────┴───────┴─────────┴─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │  AGENT E         │
                         │  Orchestrator    │
                         │  (sentez + rapor)│
                         └──────────────────┘
                                  │
                                  ▼
                       ORCHESTRATOR_REPORT.md
                       (Kemal sabah okuyor)
```

---

## 2. Agent katalogu

### Agent A — `phases/` ve eski döküman güncelleyici
- **Görev:** `phases/faz-01..13.md` Sprint 17 güncel duruma göre yenile
- **Girdi:** `THESIS-RESEARCH-NOTES.md` (gerçek sayılar), snapshot xlsx
- **Çıktı:** 12 güncellenmiş faz md + glossary güncellemesi
- **Süre tahmini:** 30-45 dk
- **Komşu:** Agent C (Excel envanter) çıktısı yardımcı, ama bağımsız çalışabilir
- **Prompt:** `agents/agent-A-phases-update.md`

### Agent B — SAÜ örnek tez stil analizi
- **Görev:** 14 örnek tez (özellikle 484495, 651082, 841762) yapısal analiz
- **Girdi:** `sau tez format/örnek tez/*.pdf` (14 dosya, ~40 MB)
- **Çıktı:** `docs/thesis-toolkit/sau-thesis-style-guide.md` + `sau-citation-format-rules.md`
- **Süre tahmini:** 45-60 dk
- **Kritik:** Bu agent'ın çıktısı **Chapter Writer ve Agent H (skill güncelleme)**'nin girdisidir
- **Prompt:** `agents/agent-B-sau-style.md`

### Agent C — Excel envanteri + pivot önerileri
- **Görev:** Snapshot xlsx'lerin tüm sayfaları, sütunları, kısaltmaları
- **Girdi:** `thesis/_data_snapshot/2026-05-21/*.xlsx` (10 dosya)
- **Çıktı:** `docs/thesis-toolkit/excel-inventory-and-pivots.md` + `06-FIGURE-TABLE-CATALOG.md`'ye T-NNN tablo girişleri
- **Süre tahmini:** 30-45 dk
- **Prompt:** `agents/agent-C-excel-inventory.md`

### Agent D — Görselleştirme katalog + bölüm eşleştirme
- **Görev:** 193 PNG + 68 HTML görseli kategorize et, bölüm/şekil numarasına ata
- **Girdi:** `hpcv1_outputs/visualizations/` (22 alt dizin)
- **Çıktı:** `docs/thesis-toolkit/figure-catalog-mapping.md` + `06-FIGURE-TABLE-CATALOG.md`'ye S-NNN şekil girişleri + caption taslakları
- **Süre tahmini:** 60-90 dk (görsel sayısı çok)
- **Prompt:** `agents/agent-D-viz-catalog.md`

### Agent E — Orchestrator
- **Görev:** A/B/C/D/F/G çıktılarını topla, çelişki tespit et, sabah raporu
- **Girdi:** Tüm diğer agent çıktıları
- **Çıktı:** `ORCHESTRATOR_REPORT_YYYY-MM-DD.md`
- **Süre tahmini:** 15-20 dk (diğerlerinin bitiminden sonra)
- **Prompt:** `agents/agent-E-orchestrator.md`

### Agent F — Literatür tarama + kaynak doğrulama (Gemini + Sci-Hub)
- **Görev:** `THESIS-RESEARCH-NOTES.md §3.2`'deki 8 yeni kaynağı indir, DOI doğrula, eksik kaynak ara
- **Girdi:** `THESIS-RESEARCH-NOTES.md` + `02-literatur-incelemesi-v2.md`
- **Çıktı:** `docs/thesis-toolkit/references/citations-log-v2.md` + `references-pdf/{slug}.pdf` dizini
- **Strateji:** Gemini Deep Research (eğer Kemal aboneliği varsa) → kaynak listesi; Claude Code → indirme + doğrulama
- **Süre tahmini:** 60-120 dk
- **Prompt:** `agents/agent-F-literature.md`

### Agent G — Umberto Eco metodoloji uyarlayıcı
- **Görev:** "Tez Nasıl Yazılır" tavsiyelerini özet doküman
- **Çıktı:** `docs/thesis-toolkit/UMBERTO-ECO-METODOLOJI.md`
- **Süre tahmini:** 30-45 dk
- **Prompt:** `agents/agent-G-eco-methodology.md`

### Agent H — Skill rehberi güncelleyici
- **Görev:** `skills/academic-shield-rehber.md` + `academic-writing-pro-rehber.md` + `humanizer-rehber.md`'yi SAÜ tezlerinden çıkardığı stil ile güncelle
- **Girdi:** Agent B çıktısı (SAÜ stil rehberi)
- **Çıktı:** `skills/academic-shield-v2.md`, `academic-writing-pro-v2.md`, `humanizer-thesis-mode.md`
- **Süre tahmini:** 45 dk
- **Bağımlılık:** Agent B bitmeden başlayamaz
- **Prompt:** `agents/agent-H-skill-update.md`

### Agent I — Pandoc/LaTeX derleme + final PDF
- **Görev:** Tüm MD bölümleri + snapshot LaTeX'leri birleştir, PDF derle
- **Girdi:** Tüm `thesis/*.md` + Chapter Writer çıktıları
- **Çıktı:** `thesis/output/tez.pdf` + `.tex` + `.bib`
- **Süre tahmini:** 30 dk + LaTeX kurulum süresi
- **Bağımlılık:** Chapter Writer bitmeden başlayamaz
- **Prompt:** `agents/agent-I-latex-compile.md`

### Agent J — Windows Task Scheduler kurulum
- **Görev:** Sen uyurken çalışabilen iş kuyruğu
- **Çıktı:** `docs/thesis-toolkit/SCHEDULER-SETUP.md` + PowerShell script
- **Süre tahmini:** 30 dk
- **Prompt:** `agents/agent-J-scheduler.md`

### ★ Agent CHAPTER-WRITER — Tez bölüm yazıcı
- **Görev:** `thesis/03-yontem.md`, `04-uygulama.md`, `05-bulgular.md`, `06-tartisma.md`, `07-sonuc.md`, `00-ozet-tr-en.md`, `08-kaynakca.md`, `09-ekler.md` yaz
- **Girdi:** Tüm önceki agent çıktıları + `THESIS-RESEARCH-NOTES.md` + snapshot LaTeX'leri (Sprint 14 sayıları → güncel sayılara çevir)
- **Çıktı:** 8 yeni MD dosyası
- **Süre tahmini:** 90-150 dk (en uzun + en kritik agent)
- **Strateji:** Sırayla yazar (Yöntem → Uygulama → Bulgular → Tartışma → Sonuç → Özet → Kaynakça → Ekler) — Eco metodolojisi
- **Bağımlılık:** Agent A, B, C, D çıktılarına ihtiyaç duyar
- **Prompt:** `agents/agent-CHAPTER-WRITER.md`

---

## 3. Başlatma sırası ve bağımlılıklar

### Aşama 1 — Hazırlık (bağımsız, paralel) — 60-90 dk
```
Agent A (phases) ──┐
Agent B (SAÜ stil) ─┤
Agent C (Excel)   ─┼─→ Paralel başlat (4'ü aynı anda)
Agent D (Viz)     ─┤
Agent F (Literatür) ┘
Agent G (Eco)      ─→ Bağımsız, dilersen burada
```

### Aşama 2 — Skill güncellemesi — 45 dk
```
(Aşama 1 sonrası)
Agent H (skill) ← Agent B çıktısı gerekli
```

### Aşama 3 — Tez metni — 90-150 dk
```
(Aşama 1 + 2 sonrası)
Agent CHAPTER-WRITER ← Agent A, B, C, D, F çıktıları gerekli
                    ← Skill v2'ler (Agent H çıktısı) gerekli
```

### Aşama 4 — Derleme — 30 dk
```
(Aşama 3 sonrası)
Agent I (LaTeX/Pandoc) ← Chapter Writer çıktısı gerekli
```

### Aşama 5 — Orchestrator + scheduler — 30 dk
```
(Tüm aşamalar sonrası)
Agent E (Orchestrator) → sabah raporu
Agent J (Scheduler) → gece çalışma kurulumu
```

**Toplam süre tahmini:** 4-6 saat lokal işlem (paralel ile)

---

## 4. Paralel çalışma stratejisi

### 4.1 Paralel başlatma (VS Code'da)

**Yöntem 1: Birden fazla VS Code chat sekmesi**
- Sekme 1: Agent A
- Sekme 2: Agent B
- Sekme 3: Agent C
- Sekme 4: Agent D
- ...

Her sekme bağımsız bir Claude Code instance. Birbirini bilmezler ama **aynı dosya sistemine** yazarlar. Orchestrator (Agent E) sentezler.

**Yöntem 2: Tek Claude Code, Task tool ile alt-agent**
```
"Aşağıdaki 4 agent'ı paralel başlat:
Task: Agent A — phases/ güncelleme. Prompt: agents/agent-A-phases-update.md oku.
Task: Agent B — SAÜ stil. Prompt: agents/agent-B-sau-style.md oku.
..."
```

Bu yöntem Claude Code'un kendi **subagent** özelliğini kullanır (ECC plugin'inin sağladığı). Her subagent isolated context'te çalışır, sonuç ana context'e döner.

**Önerim: Yöntem 2** (Task tool) çünkü:
- Tek konsol, tek log
- Orchestrator otomatik tetiklenir
- Manuel sekme değiştirmeye gerek yok

### 4.2 Eş zamanlı dosya yazma çakışmaları

Sorun: İki agent aynı dosyaya yazmak isteyebilir (ör. `06-FIGURE-TABLE-CATALOG.md` hem Agent C hem Agent D yazmak ister).

Çözüm:
- Her agent **kendi alt-dosyasını** yazar:
  - Agent C → `06-FIGURE-TABLE-CATALOG-tables.md`
  - Agent D → `06-FIGURE-TABLE-CATALOG-figures.md`
- Orchestrator (Agent E) bunları **birleştirir** → `06-FIGURE-TABLE-CATALOG.md`

### 4.3 Git çakışmaları

Her agent **kendi branch'inde** çalışır:
```
git checkout -b agent-A-phases-update
git checkout -b agent-B-sau-style
...
```

Orchestrator (Agent E) bunları **squash merge** eder → `thesis-writing` ana branch.

---

## 5. Onay kuralları (Kemal müdahalesi olmadan)

> **Kural:** Kemal sabaha kadar uyuyor olabilir. Agent'lar onay almadan ilerlemeli ama **hata yapmamalı**.

### Otomatik (onay gerektirmez)

✅ Yeni MD dosyası oluşturma
✅ Mevcut MD dosyasını düzenleme (eski versiyon `_archive/`'e taşınır)
✅ `06-FIGURE-TABLE-CATALOG.md` gibi katalog dosyalarına satır ekleme
✅ Skill rehberi v2 oluşturma (eski v1 silinmez)
✅ Git commit + push **lokal branch'e** (ana branch'e değil)
✅ Pipeline çıktılarını okuma (read-only)

### Onay zorunlu (Kemal sabah görür, onaylar)

⛔ Pipeline yeniden çalıştırma (PFAZ yeniden eğitim)
⛔ `aaa2.txt` veri değişikliği
⛔ `pfaz_status.json` değişikliği
⛔ Ana branch'e (`thesis-writing`) doğrudan push
⛔ Tezin yapısal kararı (4-bölüm mü 7-bölüm mü) — hoca cevabı bekleniyor
⛔ Sprint 18 başlatma (Schmidt eklenmesi)

### Onay isteme yöntemi

Agent karar gereken bir noktaya gelirse:
1. **Bekleme dosyası** oluşturur: `docs/thesis-toolkit/pending-decisions/PD-YYYY-MM-DD-N.md`
2. Sorularını yazar + olası varyantları sunar
3. **Default eylemi** belirler (varsayılan tercih)
4. Default'a göre ilerler ama not düşer
5. Kemal sabah `pending-decisions/` dizinini kontrol eder

---

## 6. Çelişki tespit + orchestrator raporu

Agent E (Orchestrator), tüm agent çıktılarını okuyup şunları kontrol eder:

1. **Sayısal çelişki:** Agent A "267 çekirdek" diyor, Agent C "266 çekirdek" diyorsa hata.
2. **Atıf çelişkisi:** Agent F "Yuan 2021 DOI doğrulandı" diyor, Agent CHAPTER-WRITER farklı DOI kullanıyorsa hata.
3. **Sürüm çelişkisi:** Agent A faz md'leri Sprint 17 sayılarıyla, Chapter Writer Sprint 14 sayılarıyla yazıyorsa hata.
4. **Dosya konum çelişkisi:** İki agent aynı dosyaya yazmış mı?

Çıktı: `ORCHESTRATOR_REPORT_YYYY-MM-DD.md` şu yapıda:

```markdown
# Orchestrator Raporu — YYYY-MM-DD HH:MM

## 1. Tamamlanan agent'lar
- [x] Agent A: 12 phase md güncelledi (commit abc1234)
- [x] Agent B: 14 SAÜ tez analiz, çıktı yazıldı
...

## 2. Çelişki tespit
- ⚠ Çelişki #1: Agent A "267 çekirdek" / Agent C "266"
  - Kök neden: ...
  - Önerim: ...

## 3. Tamamlanamadı / bekleyen
- [ ] Agent F: 2 kaynak indirilemedi (DOI hatası: ...)

## 4. Pending decisions (Kemal'in onayı gerekli)
- PD-2026-05-22-01: ...

## 5. Otomatik düzeltilen
- 23 sayısal hata düzeltildi (yanlış 18-sheet → 25-sheet)

## 6. Önerilen sonraki adım
- ...
```

---

## 7. Skill ve agent kullanımı (ECC + superpowers)

Her agent prompt'unda **hangi skill/agent'i çağıracağı** açıkça yazılı. Genel kurallar:

### Skill öncelikleri
1. **academic-shield (Mod B):** Tez metni yazımında ZORUNLU. AI izi temizleme + SAÜ format.
2. **academic-writing-pro:** Bölüm bölüm yazımda destek (Fen/Müh profili).
3. **literature-review:** Agent F'in iç pipeline'ı (5-aşama tarama).
4. **humanizer:** SADECE son pass. Tek mesajda iki kez kullanma.
5. **superpowers:writing-plans:** Karmaşık bölüm öncesi plan.
6. **superpowers:verification-before-completion:** Her agent çıktısının son kontrolü.

### ECC agent öncelikleri (Task tool ile)
- `code-explorer` — pipeline kodunu anlama (Agent A için)
- `python-reviewer` — kod örneği üretilirse
- `code-reviewer` — son pass
- `comment-analyzer` — eski dökümanlarda kalmış yorum/notları temizleme

### Çakışma çözümü (RESEARCH-NOTES'ta da yazılı)
- `superpowers:code-reviewer` ≠ `everything-claude-code:code-reviewer`
- Her zaman **prefix ile çağır**

### Skill aktivasyon mekaniği (Claude Code'da)
```
Kullanıcı: "Bölüm 3 Yöntem yazımına başla. academic-shield Mod B kullan, 
            superpowers:writing-plans ile plan yap, 
            sonra writing-plans çıktısı üzerinden yaz."
            
Claude Code: [skill auto-discovery yapar, sırayla başlatır]
```

---

## 8. Hata durumları + recovery

### Hata 1: Bir agent crash etti
- Diğer agent'lar bağımsız çalışmaya devam eder
- Orchestrator raporda işaretler
- Kemal sabah ilgili agent'ı yeniden başlatır (idempotent prompt)

### Hata 2: API kotası bitti
- Claude Code otomatik bekleme moduna geçer
- Scheduler (Agent J) kotanın yenileneceği saati hesaplar
- Saat geldiğinde otomatik devam

### Hata 3: Dosya yazma çakışması
- Git rebase ile çözülür (otomatik)
- Çözülemezse pending-decision olarak işaretlenir

### Hata 4: DOI doğrulama başarısız (Agent F)
- 3 alternatif kaynaktan dene (arXiv → OpenAlex → Sci-Hub)
- Hepsi başarısızsa kaynağı `citations-log-v2.md`'ye "❌ doğrulanamadı" notuyla yaz
- Kemal sabah manuel kontrol eder

---

*Sistem v1.0 | 2026-05-21*
