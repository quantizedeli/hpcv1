# PARALLEL AGENTS SYSTEM
## Claude Code paralel agent mimarisi — tez yazımı için

> **Güncelleme:** v2.0 | 2026-05-21 gece | Sonnet 4.6 revize
> **Değişiklikler:** 11 agent → 23 agent; tek CHAPTER-WRITER → 11 CW; Agent K + COORDINATOR eklendi;
>   hibrit 4-grup paralel mimari; AUTONOMOUS mod (hoca bekleme yok); LaTeX → DOCX
> **Teslim:** 22 Mayıs 2026 | Yol α aktif

---

## İçindekiler

1. [Mimari özet](#1-mimari-özet)
2. [Agent katalogu (23 agent)](#2-agent-katalogu)
3. [Hibrit 4-grup sırası](#3-hibrit-4-grup)
4. [Paralel çalışma stratejisi](#4-paralel-çalışma)
5. [Onay kuralları (AUTONOMOUS)](#5-onay-kuralları)
6. [Çelişki tespit + COORDINATOR](#6-çelişki-tespit)
7. [Hata durumları + recovery](#7-hata-durumları)

---

## 1. Mimari özet

```
┌──────────────────────────────────────────────────────────────────────────┐
│  Claude Desktop — Sonnet 4.6 (bu sohbet)                                │
│  · 23 agent prompt dosyası üretildi (TIER B)                            │
│  · Master kontrol dosyaları revize edildi (TIER D)                      │
│  · thesis-batch2-full.patch → Kemal git am ile uygular                  │
└────────────────────────┬─────────────────────────────────────────────────┘
                         │ git am → push (Kemal)
                         ▼
┌──────────────────────────────────────────────────────────────────────────┐
│  Claude Code — VS Code, lokal (Master: Opus 4.7)                        │
│  · hpcv1/ klonu + hpcv1_outputs/ (~13 GB veri)                          │
│  · agents/*.md — 23 agent prompt dosyası                                │
│  · $env:CLAUDE_CODE_SUBAGENT_MODEL = "claude-sonnet-4-6"               │
└──┬──────┬──────┬──────┬──────┬──────┬──────┬──────┬──────┬──────┬───────┘
   │      │      │      │      │      │      │      │      │      │
   ▼      ▼      ▼      ▼      ▼      ▼      ▼      ▼      ▼      ▼
  A(S)  B(S)  C(S)  D(S)  F(S)  G(S)  H(S)  I(S)  J(S)  K(S)
  faz   stil  excel  viz  lit   eco   skill  docx sched kilavuz
   │      │      │      │      │      │   │
   └──────┴──────┴──────┴──────┴──────┴───┘
                          │
              ┌───────────┴──────────┐
              │                      │
         AGENT E (O)           AGENT COORDINATOR (O)
         Orchestrator          Sayısal kalite kapısı
         Sabah raporu          Grup kalkış onayları
              │                      │
              └───────────┬──────────┘
                          ▼
        ┌─────────────────────────────────────────────────┐
        │  CHAPTER WRITER GRUPLARI (hibrit 4-grup)        │
        │                                                 │
        │  Grup 1 (paralel): CW-3(S) CW-4(S) CW-9(S)     │
        │  Grup 2 (paralel): CW-5(S) CW-2r(S)            │
        │  Grup 3 (paralel): CW-6(O) CW-7(O) CW-1r(S)   │
        │  Grup 4 (sıralı):  CW-0(O) → CW-8(S)           │
        └────────────────────────┬────────────────────────┘
                                 │
                            Agent I(S)
                          DOCX Derleme
                         tez-draft.docx
```

**(O) = Opus 4.7 | (S) = Sonnet 4.6**

---

## 2. Agent katalogu (23 agent)

### Destek agent'ları (11 agent, model: sonnet)

| Agent | Görev | Çıktı | Süre | Bağımlılık |
|---|---|---|---|---|
| **A** | phases/ Sprint 17 senkron | 12 faz md güncelleme | 30-45 dk | — |
| **B** | SAÜ örnek tez stil analizi | sau-thesis-style-guide.md | 45-60 dk | — |
| **C** | Snapshot Excel envanteri | excel-inventory-and-pivots.md | 30-45 dk | — |
| **D** | 193 PNG+68 HTML katalog | figure-catalog-mapping.md | 60-90 dk | — |
| **F** | DOI doğrulama + indirme | citations-log-v2.md | 60-120 dk | — |
| **G** | Eco metodoloji §5 ekleme | UMBERTO-ECO-METODOLOJI.md | 20-30 dk | — |
| **H** | Skill rehberi SAÜ uyumu | academic-writing-pro-v2.md | 20-30 dk | B |
| **I** | Pandoc → DOCX derleme | tez-draft-YYYYMMDD.docx | 45-60 dk | CW-0..9 |
| **J** | Windows Task Scheduler | SCHEDULER-SETUP.md + bat | 15-20 dk | — |
| **K** | SAÜ Kılavuz PDF okuma | sau-kilavuz-ozeti.md | 20-30 dk | — |

### Koordinatör agent'lar (2 agent, model: opus)

| Agent | Görev | Çıktı | Süre | Bağımlılık |
|---|---|---|---|---|
| **E** | Sabah raporu + sentez | ORCHESTRATOR_REPORT.md | 30-45 dk | A..K |
| **COORDINATOR** | Sayısal kalite kapısı + grup onayları | COORDINATOR_REPORT.md | Sürekli | E, B, C, D, K |

### Chapter Writer'lar (10 agent)

| Agent | Model | Bölüm | Grup | Bağımlılık |
|---|---|---|---|---|
| **CW-0** | opus | Özet TR+EN | 4-serial | CW-1..9 |
| **CW-1-revize** | sonnet | §1 Giriş (küçük revize) | 3-parallel | B, K |
| **CW-2-revize** | sonnet | §2 Literatür (atıf güncelle) | 2-parallel | F |
| **CW-3** | sonnet | §3 Yöntem | 1-parallel | A, C |
| **CW-4** | sonnet | §4 Uygulama | 1-parallel | A |
| **CW-5** | sonnet | §5 Bulgular | 2-parallel | C, D |
| **CW-6** | opus | §6 Tartışma | 3-parallel | CW-5 |
| **CW-7** | opus | §7 Sonuç | 3-parallel | CW-5, CW-6 |
| **CW-8** | sonnet | Kaynakça | 4-serial | CW-0, F |
| **CW-9** | sonnet | Ekler A-D | 1-parallel | A, C, D |

---

## 3. Hibrit 4-grup

```
[ÖN HAZIRLIK — paralel, ~2-3 saat]
A + B + C + D + F + G + J + K → paralel
     ↓
     H (B bittikten sonra)
     E + COORDINATOR başlatılır

[GRUP 1 — paralel, ~2 saat]
CW-3 (Yöntem) + CW-4 (Uygulama) + CW-9 (Ekler)
  Önkoşul: A + C tamamlandı + COORDINATOR onayı

[GRUP 2 — paralel, ~2-3 saat]
CW-5 (Bulgular) + CW-2-revize (Literatür atıf)
  Önkoşul: C + D tamamlandı + F tamamlandı

[GRUP 3 — paralel, ~2 saat]
CW-6 (Tartışma) + CW-7 (Sonuç) + CW-1-revize (Giriş)
  Önkoşul: CW-5 tamamlandı + B tamamlandı

[GRUP 4 — sıralı, ~1 saat]
CW-0 (Özet TR+EN) → CW-8 (Kaynakça)
  Önkoşul: CW-1..7 + CW-9 hepsi tamamlandı

[SON — ~1 saat]
Agent I (DOCX derleme)
  Önkoşul: CW-0..9 hepsi tamamlandı
```

**Toplam tahmini süre:** 8-12 saat (gece boyunca lokal, Task Scheduler ile)

---

## 4. Paralel çalışma stratejisi

### Task tool ile subagent başlatma

```
# Master prompt içinde (CLAUDE-CODE-ORCHESTRATION.md'den kopyala):

Task("Agent K", prompt="agents/agent-K-sau-kilavuz-reader.md oku, sau-kilavuz-ozeti.md yaz")
Task("Agent A", prompt="agents/agent-A-phases-update.md oku, phases/ güncelle")
Task("Agent B", prompt="agents/agent-B-sau-style.md oku, sau-thesis-style-guide.md yaz")
Task("Agent C", prompt="agents/agent-C-excel-inventory.md oku, excel-inventory-and-pivots.md yaz")
Task("Agent D", prompt="agents/agent-D-viz-catalog.md oku, figure-catalog-mapping.md yaz")
Task("Agent F", prompt="agents/agent-F-literature.md oku, citations-log-v2.md yaz")
Task("Agent G", prompt="agents/agent-G-eco-methodology.md oku, UMBERTO-ECO-METODOLOJI.md güncelle")
Task("Agent J", prompt="agents/agent-J-scheduler.md oku, SCHEDULER-SETUP.md güncelle")
```

### Dosya yazma çakışması önlemi

Her agent **kendi dosyasına** yazar. `06-FIGURE-TABLE-CATALOG.md` için:
- Agent C → `06-FIGURE-TABLE-CATALOG.md`'ye T-NNN satırları ekler (append)
- Agent D → `06-FIGURE-TABLE-CATALOG.md`'ye S-NNN satırları ekler (append)
- COORDINATOR tutarlılığı kontrol eder

### Model atama

`MULTI-MODEL-CONFIG.md` dosyasına bak. Her agent frontmatter `model:` belirliyor.
Master session → Opus 4.7. Subagent'lar → `$env:CLAUDE_CODE_SUBAGENT_MODEL = "claude-sonnet-4-6"`.

---

## 5. Onay kuralları (AUTONOMOUS mod)

**Yol α aktif — hoca cevabı beklenmez.**

### Otomatik (onay gerektirmez)

- Yeni MD dosyası oluşturma
- Mevcut MD dosyasına ekleme/düzeltme
- Katalog dosyalarına (06-FIGURE-TABLE-CATALOG.md) satır ekleme
- Skill rehberi güncelleme
- Git commit + push (thesis-batch-merge branch)

### Otomatik ama loglanır (COORDINATOR'a bildir)

- Sayısal değer güncellemesi (kanon §4 ile uyumlu ise)
- Chapter Writer çıktısındaki atıf ekleme/düzenleme
- Bölüm yapısı küçük değişikliği (yeni alt başlık)

### Kemal onayı zorunlu

- Pipeline yeniden çalıştırma (PFAZ)
- Ana branch'e push (thesis-writing → sadece thesis-batch-merge'e push)
- Sprint 18-mini başlatma
- `aaa2.txt` değişikliği
- DOCX → tez-FINAL.docx adlandırma (draft yerine)

### Bekleme dosyası protokolü

Karar gerekince:
```
docs/thesis-toolkit/pending-decisions/PD-2026-05-22-N.md
```
Agent devam eder, Kemal sabah okur.

---

## 6. Çelişki tespit + COORDINATOR

### COORDINATOR'ın sayısal kontrol listesi

Her CW çıktısında şu sayıları THESIS-RESEARCH-NOTES.md §4 ile karşılaştırır:

| Sayı | Beklenen | Sorun türü |
|---|---|---|
| MM val R² | 0,8379 | Virgül formatı + değer |
| MM test R² | 0,7834 | — |
| QM ensemble R² | 0,8886 | "0.9794" eski değer riski |
| MM ensemble R² | −3,1821 | Negatif işaret kritik |
| ANOVA p | 0,0015 | — |
| AutoML AI | 49/62 = %79 | Paydayı da kontrol et |
| n çekirdek | 267 | Tek başına 267 riski — "odd-odd" ekle |

### Çelişki tipleri

1. **Sayısal çelişki:** Eski değer (0.9794) vs yeni (0,8886)
2. **Odd-odd eksikliği:** "267 çekirdek" → "267 odd-odd çekirdek" eksik
3. **Atıf formatı:** SAÜ-IEEE vs başka format
4. **Bölüm tutarsızlığı:** CW-3 ile CW-6 çelişen metodoloji iddiası

### Raporlama

`COORDINATOR_REPORT.md` her kontrol turunda güncellenir:
```markdown
## Kontrol Turu N — HH:MM
- CW-3 Yöntem: 15/15 sayı ✅ | Atıf ✅ | Odd-odd ✅
- CW-5 Bulgular: 12/15 sayı ⚠ | MM ensemble -3.18 doğru ama virgül hatası
  → Düzeltme: CW-5'e bildir, "−3,1821" yaz
```

---

## 7. Hata durumları + recovery

| Hata | Recovery |
|---|---|
| Agent crash | Diğerleri devam, Orchestrator işaretler, Kemal tek agent yeniden başlatır |
| API kota bitti | Scheduler (Agent J) bekler, yenileme saatinde devam |
| DOI doğrulanamadı | missing-dois.md'ye yaz, Kemal manuel |
| Dosya çakışması | Git diff kontrol, manuel merge (Kemal) |
| CW çıktısında yanlış sayı | COORDINATOR düzeltme talebi gönderir → CW yeniden çalışır |
| Agent I DOCX hatası | Pandoc log kontrol, python-docx fallback dene |

---

## Versiyonlama

| Versiyon | Tarih | Değişiklik |
|---|---|---|
| v1.0 | 2026-05-21 | İlk oluşturma — 11 agent, tek CHAPTER-WRITER |
| v2.0 | 2026-05-21 | 23 agent, hibrit 4-grup, Agent K + COORDINATOR, AUTONOMOUS mod, DOCX çıktı (Sonnet 4.6 revize) |

---

*PARALLEL-AGENTS-SYSTEM v2.0 | 2026-05-21 | 23 agent | Hibrit 4-grup | AUTONOMOUS*
