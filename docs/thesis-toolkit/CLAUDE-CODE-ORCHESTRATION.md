# CLAUDE-CODE-ORCHESTRATION
## Kemal'in Claude Code'a vereceği tek ana prompt

> **Amaç:** Bu doküman, Claude Code'a verilecek **tek bir master prompt** içerir. Bu prompt yapıştırıldığında Claude Code:
> 1. 11 agent için alt-prompt dosyalarını **kendi üretir** (Claude Desktop yazmaz)
> 2. Agent'ları paralel veya sıralı başlatır
> 3. Orchestrator raporu üretir
>
> **Tarih:** 2026-05-21 gece | Tez teslim: 22 Mayıs

---

## Kullanım

1. Repo'yu `git pull origin thesis-writing` ile güncelle.
2. VS Code'da Claude Code panelini aç.
3. Aşağıdaki **MASTER PROMPT**'u tek mesajda yapıştır.
4. Claude Code'un sorularını (varsa) onayla.
5. Çalışmayı izle veya `Task Scheduler` ile gece çalışmasına bırak.

---

## MASTER PROMPT (kopyala-yapıştır)

```
Sen tez yazımı için Claude Code orkestratörüsün. Görevin: 22 Mayıs tez teslimi
için 11 paralel agent'ı yönetmek.

═══════════════════════════════════════════════════════════════════
ÖN OKUMA (sırayla)
═══════════════════════════════════════════════════════════════════

1. docs/thesis-toolkit/THESIS-RESEARCH-NOTES.md
   — Merkezi bilgi havuzu. Tüm sayısal sözlük, kararlar, atıflar burada.

2. docs/thesis-toolkit/THESIS-PLAN-v2.md
   — Tez yapısı (4-bölüm / 7-bölüm A/B karar matrisi).
     Hakan hoca cevabı sonrası tek varyant aktive edilecek.

3. docs/thesis-toolkit/guide/PARALLEL-AGENTS-SYSTEM.md
   — 11 agent'ın görev tanımları, bağımlılıklar, çıktı bekleyişleri.

4. docs/thesis-toolkit/SUBMISSION-CHECKLIST.md
   — Teslim öncesi son kontrol listesi.

═══════════════════════════════════════════════════════════════════
GÖREVİN
═══════════════════════════════════════════════════════════════════

ADIM 1 — Agent prompt'larını üret
─────────────────────────────────
docs/thesis-toolkit/agents/ dizinine 11 ayrı prompt dosyası yaz:

  agent-A-phases-update.md       (faz md güncelleme, Sprint 17 senkron)
  agent-B-sau-style.md           (14 SAÜ tezi stil analizi)
  agent-C-excel-inventory.md     (snapshot xlsx envanteri + pivot)
  agent-D-viz-catalog.md         (193 PNG + 68 HTML eşleştirme)
  agent-E-orchestrator.md        (sentez + sabah raporu)
  agent-F-literature.md          (Gemini Deep Research + arXiv + Sci-Hub)
  agent-G-eco-methodology.md     (Umberto Eco özet)
  agent-H-skill-update.md        (skill rehberi güncelleme, Agent B sonrası)
  agent-I-latex-compile.md       (Pandoc/pdflatex)
  agent-J-scheduler.md           (Windows Task Scheduler)
  agent-CHAPTER-WRITER.md        (★ TEZ METNİ YAZICI — en kritik)

Her dosya şu yapıda olsun:
  - Kimlik / rol tanımı
  - Zorunlu okumalar (RESEARCH-NOTES + ilgili faz dosyaları)
  - Görev maddeleri (sırayla)
  - Çıktı dosyaları (tam yol)
  - Onay kuralları (otomatik / Kemal onayı zorunlu)
  - Kalite kontrol checklist
  - Kullanılacak skill ve ECC agent'ları
  - Başlatma promtu (kendi içinde recursive)

Detay seviyesi: PARALLEL-AGENTS-SYSTEM.md §2'deki agent kataloğunu temel
al; her agent için ~200-300 satır detaylı prompt yaz. Görev maddelerini
RESEARCH-NOTES §7'deki agent görev listesinden genişlet.

ADIM 2 — Agent CHAPTER-WRITER için detaylı planı yap
────────────────────────────────────────────────────
Bu agent **tezin asıl metnini** yazacak (Bölüm 3-7 + Özet + Kaynakça + Ekler).

Plan:
  a) writing-plans skill'i ile her bölüm için bir mini-plan yap
  b) Bölüm sırası: Yöntem → Uygulama → Bulgular → Tartışma → Sonuç → Özet → Kaynakça → Ekler
  c) Her bölüm için:
     - Snapshot LaTeX'i oku (chapters/chapter3-6_*.tex)
     - Sprint 14 dönemi yanlış sayıları RESEARCH-NOTES §1.3 ile güncelle
     - SAÜ stil rehberini (Agent B çıktısı) uygula
     - academic-shield Mod B ile yaz
     - DOI'leri Agent F çıktısından çek
     - Figür referanslarını Agent D çıktısından, tablo referanslarını Agent C'den al
  d) Her bölüm yazımı sonrası verification-before-completion ile kontrol
  e) Çıktı: thesis/03-yontem.md, 04-uygulama.md, ..., 09-ekler.md

ADIM 3 — Agent'ları başlat
──────────────────────────
Aşağıdaki sırayla, paralel + sıralı:

AŞAMA 1 (paralel, 60-90 dk):
  Task tool → Agent A (phases güncelleme)
  Task tool → Agent B (SAÜ stil)
  Task tool → Agent C (Excel envanter)
  Task tool → Agent D (Viz katalog)
  Task tool → Agent F (literatür)
  Task tool → Agent G (Eco)

AŞAMA 2 (sıralı, Aşama 1 sonrası, 45 dk):
  Task tool → Agent H (skill güncelleme, Agent B'ye bağımlı)

AŞAMA 3 (sıralı, Aşama 1+2 sonrası, 90-150 dk):
  Task tool → Agent CHAPTER-WRITER

AŞAMA 4 (sıralı, Aşama 3 sonrası, 30 dk):
  Task tool → Agent I (LaTeX derleme)

AŞAMA 5 (paralel her aşamada, 30 dk son):
  Task tool → Agent E (Orchestrator) — sabah raporu
  Task tool → Agent J (Scheduler) — gece çalışma kurulumu

ADIM 4 — Hakan hoca cevabı için karar noktası
────────────────────────────────────────────
Eğer "Hakan hocadan cevap geldi" mesajı alırsan:
  - THESIS-PLAN-v2.md'deki A/B kararını netle
  - Etkilenen agent'ları (genelde CHAPTER-WRITER) yeniden başlat veya devam ettir
  - Schmidt onaylanırsa → Sprint 18 dokümanını üret (separate prompt)

ADIM 5 — Orchestrator raporu
────────────────────────────
Tüm agent'lar bitince Agent E'yi tetikle. Çıktı:
  docs/thesis-toolkit/ORCHESTRATOR_REPORT_2026-05-22.md

Bu rapor Kemal sabah okuyacak. İçerik:
  - Tamamlanan agent'lar (commit hash'leri ile)
  - Çelişki tespit (sayısal tutarsızlık varsa)
  - Pending decisions (Kemal onayı gereken)
  - Otomatik düzeltilen hatalar
  - Sonraki adım önerisi (LaTeX derleme + Submit checklist)

═══════════════════════════════════════════════════════════════════
ONAY KURALLARI
═══════════════════════════════════════════════════════════════════

OTOMATIK (Kemal onayı GEREKMEZ):
  ✅ Yeni MD dosyası
  ✅ MD düzenleme (eski versiyon _archive/'e)
  ✅ Skill v2 dosyaları
  ✅ Lokal branch'lere commit + push
  ✅ Pipeline çıktılarını okuma

ONAY ZORUNLU (Kemal sabah görür):
  ⛔ Pipeline yeniden çalıştırma (PFAZ eğitim)
  ⛔ Ana thesis-writing branch'e doğrudan push
  ⛔ Sprint 18 başlatma (Schmidt)
  ⛔ aaa2.txt veri değişikliği

Karar gereken bir durumda:
  - docs/thesis-toolkit/pending-decisions/PD-YYYY-MM-DD-N.md yaz
  - Sorunu + varyantları + default'unu belgele
  - Default ile ilerle, not düş

═══════════════════════════════════════════════════════════════════
ÇIKTI DOSYALARI (özet)
═══════════════════════════════════════════════════════════════════

Yeni dosyalar:
  docs/thesis-toolkit/agents/*.md (11 dosya)
  docs/thesis-toolkit/AGENT-{A..J}-REPORT.md (10 rapor)
  docs/thesis-toolkit/ORCHESTRATOR_REPORT_2026-05-22.md
  thesis/03-yontem.md ... thesis/09-ekler.md (8 dosya)
  skills/academic-shield-v2.md (Kemal hazır verdi)
  skills/academic-writing-pro-v2.md (Kemal hazır verdi)
  skills/humanizer-thesis-mode.md (Kemal hazır verdi)
  thesis/output/tez.pdf (final)

Güncellenen dosyalar:
  phases/*.md (12 dosya)
  docs/thesis-toolkit/06-FIGURE-TABLE-CATALOG.md
  docs/thesis-toolkit/07-GLOSSARY-SYMBOLS.md
  docs/thesis-toolkit/tez-yazim-not-defteri.md (canonical)

Arşivlenen dosyalar:
  thesis/_archive/bolum-02-literatur-v1.md
  thesis/_archive/tez-yazim-not-defteri-OLD.md

═══════════════════════════════════════════════════════════════════
BAŞLATMA
═══════════════════════════════════════════════════════════════════

Hazır mısın? Eğer evet:
  1. ADIM 1'i yap (agent prompt'larını üret, 11 dosya)
  2. Kemal'e "11 agent prompt hazır, Aşama 1'i başlatıyorum (6 agent paralel)"
     mesajı ver
  3. Onay alırsan veya 5 dk sessizlik sonrası otomatik başlat
  4. Her aşama bitiminde özet rapor

GİT TAKTİĞİ:
  - Master branch: thesis-writing
  - Her agent kendi alt-branch: agent-A-phases-update, agent-B-sau-style, ...
  - Aşama sonu Orchestrator squash-merge eder
  - Final: thesis-writing branch'ine push (Kemal görür)

KOTA YÖNETİMİ:
  - Kemal'in kullanım limitini kontrol et
  - Limit dolarsa Scheduler (Agent J) yenileme saatini hesaplar
  - Otomatik devam mekanizması Agent J prompt'unda

Başlayabilirsin.
```

---

## Kullanımdan sonra Kemal ne yapacak

1. **Sabah hoca cevabı geldikten sonra** Claude Code'a şu kısa mesajı ver:

```
Hakan hocadan cevaplar:
  Soru 1 (Schmidt odd-odd): [a / b]
  Soru 2 (bölüm yapısı): [4-bölüm / 7-bölüm]
  Soru 3 (atıf formatı): [IEEE-SAÜ / klasik IEEE]
  Soru 4 (AI beyanı): [zorunlu / hayır]
  Soru 5 (deadline): [uzatma onayı / yok]

THESIS-PLAN-v2.md'de ilgili varyantı aktive et.
Etkilenen agent'ları (özellikle CHAPTER-WRITER) bu karara göre yeniden tetikle.
```

2. **Eğer Schmidt onaylanırsa** (Soru 1 = a):

```
Sprint 18 başlat. Plan dosyası: docs/thesis-toolkit/sprints/sprint-18-schmidt-odd-odd.md
Bunu da Claude Code üretsin (henüz yok).
1 hafta deadline, 1472 dataset → ~80 yeni Schmidt'li dataset, lokal yeniden eğitim.
```

3. **Eğer Schmidt onaylanmazsa** (Soru 1 = b):

```
Yol α devam. Mevcut snapshot final.
LaTeX derleme + Submission checklist çalıştır.
```

---

## Risk yönetimi

### Risk 1: Claude Code agent prompt'larını üretirken hata yapar
**Çözüm:** Her agent prompt'u üretildikten sonra Kemal **5 dakika ön gözden geçir**. Hata varsa düzelt. Bunlar Kemal'in onayını beklemez ama Kemal isterse müdahale eder.

### Risk 2: API kotası gece biter
**Çözüm:** Agent J (Scheduler) Windows Task Scheduler ile kotanın yenileneceği saati (genelde 05:00 UTC) hesaplar, otomatik devam eder.

### Risk 3: Hakan hoca cevabı çok beklenmedik şey (örn. "tez tamamen farklı yapıya gitmeli")
**Çözüm:** Bu çok düşük olasılık. Olursa Claude Desktop'a dön, yeni karar matrisi üret.

### Risk 4: Çelişki tespit edilemez
**Çözüm:** Agent E orchestrator raporu Kemal'in **manuel kontrolü** için tasarlandı. Otomatik karar vermiyor.

---

## Önemli: Bu doküman canlı

Master prompt değişirse bu dosyayı güncelle. Her sürüm:
- Versiyon
- Tarih
- Değişiklik özeti

| Versiyon | Tarih | Değişiklik |
|---|---|---|
| v1.0 | 2026-05-21 | İlk oluşturma |

---

*Bu dokuman Claude Code'a tek mesajda verilecek master prompt'u barındırır.*
*Detay agent prompt'ları Claude Code tarafından üretilecektir.*
