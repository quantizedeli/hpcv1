# CLAUDE-CODE-ORCHESTRATION
## Kemal'in Claude Code'a vereceği tek ana prompt — AUTONOMOUS MOD

> **Amaç:** Bu doküman, Claude Code'a verilecek **tek bir master prompt** içerir.
> **Mod:** AUTONOMOUS — hoca cevabı bekleme yok, Yol α aktif
> **Güncelleme:** 2026-05-21 gece | Sonnet 4.6 yeni sohbet
> **Tez teslim:** 22 Mayıs 2026

---

## Kullanım

### Adım 1 — Patch uygula (truba-fixes branch)
```powershell
cd C:\Users\Hakan Yakut\Desktop\ahmet\nucdatav2-truba
git checkout truba-fixes
git am thesis-batch2-full.patch
git push origin truba-fixes
```

### Adım 2 — VS Code Claude Code başlat
```powershell
$env:CLAUDE_CODE_SUBAGENT_MODEL = "claude-sonnet-4-6"
# Claude Code paneli → Opus 4.7 seç
```

### Adım 3 — Sprint 18-mini hemen başlatmak için
Master prompt sonuna ekle:
```
Ayrıca Sprint 18-mini'yi başlat:
docs/thesis-toolkit/sprints/sprint-18-mini-automl-multiseed.md oku,
seed 42/123/456 PFAZ13 çalıştır,
çıktı: C:\Users\Hakan Yakut\Desktop\ahmet\hpcv1_outputs_multiseed\
```

### Önemli path'ler (Claude Code cwd = repo kök)
```
Repo kök:        C:\Users\Hakan Yakut\Desktop\ahmet\nucdatav2-truba\
hpcv1_outputs/:  C:\Users\Hakan Yakut\Desktop\ahmet\hpcv1_outputs\
visualizations/: hpcv1_outputs\visualizations\   (agent-D bu path'i kullanır)
snapshot/:       thesis\_data_snapshot\2026-05-21\
SAÜ format/:     sau tez format\
```

---

## MASTER PROMPT (kopyala-yapıştır)

```
Sen tez yazımı için Claude Code orkestratörüsün. Mod: AUTONOMOUS.
Hoca cevabı beklemiyorsun. Yol α aktif (22 Mayıs teslim, mevcut snapshot).

═══════════════════════════════════════════════════════════════════
ÖN OKUMA (sırayla, atlanmaz)
═══════════════════════════════════════════════════════════════════

1. docs/thesis-toolkit/THESIS-RESEARCH-NOTES.md
   — Merkezi bilgi havuzu. §4 sayısal sözlük kanon.

2. docs/thesis-toolkit/THESIS-PLAN-v2.md
   — Yol α aktif. 7-bölüm, SAÜ-IEEE, DOCX çıktı.

3. docs/thesis-toolkit/MULTI-MODEL-CONFIG.md
   — 23 agent model atama tablosu. Frontmatter'a uy.

4. docs/thesis-toolkit/guide/PARALLEL-AGENTS-SYSTEM.md
   — 23 agent görev tanımları + hibrit 4-grup sırası.

5. docs/thesis-toolkit/SUBMISSION-CHECKLIST.md
   — Teslim öncesi son kontrol. DOCX + multiseed kontroller.

═══════════════════════════════════════════════════════════════════
TEMEL KURALLAR (ihlal edilemez)
═══════════════════════════════════════════════════════════════════

KURAL-AUTO-1: HOCA CEVABI BEKLENMİYOR
  Tüm kararlar THESIS-PLAN-v2.md varsayılanlarına göre al:
  - 7 bölüm, SAÜ-IEEE atıf, DOCX, AI beyanı önsöz
  - MM ensemble -3.18 → keşif olarak yaz

KURAL-AUTO-2: SAYISAL SÖZLÜK KANON
  THESIS-RESEARCH-NOTES.md §4'teki her sayı mutlak referans.
  Agent çıktısında farklı sayı görürsen COORDINATOR'a bildir.

KURAL-AUTO-3: ODD-ODD ÇERÇEVE
  Tüm bölümlerde: "267 odd-odd çekirdek (Z, N tekil, A çift)"
  "267 çekirdek" kısa formunu sadece sayısal tablolarda kullan.

KURAL-AUTO-4: DOCX ÇIKTI
  LaTeX PDF değil. Agent I SAÜ Word şablonunu kullanır.
  Pandoc + python-docx tercih sırası.

KURAL-AUTO-5: HUMANİZER KULLANMA
  thesis/skills/humanizer-thesis-mode.md kullanılmaz.
  Düz akademik Türkçe, SAÜ örnek tezlerin dili.

═══════════════════════════════════════════════════════════════════
ADIM 1 — GRUP 1 (paralel başlat)
═══════════════════════════════════════════════════════════════════

Aynı anda başlat:

  Task("Agent K", "docs/thesis-toolkit/agents/agent-K-sau-kilavuz-reader.md oku ve çalıştır")
  Task("Agent A", "docs/thesis-toolkit/agents/agent-A-phases-update.md oku ve çalıştır")
  Task("Agent B", "docs/thesis-toolkit/agents/agent-B-sau-style.md oku ve çalıştır")
  Task("Agent C", "docs/thesis-toolkit/agents/agent-C-excel-inventory.md oku ve çalıştır")
  Task("Agent D", "docs/thesis-toolkit/agents/agent-D-viz-catalog.md oku ve çalıştır")
  Task("Agent F", "docs/thesis-toolkit/agents/agent-F-literature.md oku ve çalıştır")
  Task("Agent G", "docs/thesis-toolkit/agents/agent-G-eco-methodology.md oku ve çalıştır")
  Task("Agent J", "docs/thesis-toolkit/agents/agent-J-scheduler.md oku ve çalıştır")

Tümü tamamlanınca → ADIM 2

═══════════════════════════════════════════════════════════════════
ADIM 2 — Agent H + COORDINATOR başlat
═══════════════════════════════════════════════════════════════════

  Task("Agent H", "docs/thesis-toolkit/agents/agent-H-skill-update.md oku ve çalıştır")
  Task("Agent E", "docs/thesis-toolkit/agents/agent-E-orchestrator.md oku ve çalıştır")
  Task("Agent COORDINATOR", "docs/thesis-toolkit/agents/agent-COORDINATOR.md oku ve çalıştır")

COORDINATOR'dan Grup 1 kalkış onayını al.

═══════════════════════════════════════════════════════════════════
ADIM 3 — CHAPTER WRITER GRUP 1 (paralel)
═══════════════════════════════════════════════════════════════════

COORDINATOR onayı sonrası:

  Task("CW-3", "docs/thesis-toolkit/agents/agent-CW-3.md oku ve thesis/03-yontem.md yaz")
  Task("CW-4", "docs/thesis-toolkit/agents/agent-CW-4.md oku ve thesis/04-uygulama.md yaz")
  Task("CW-9", "docs/thesis-toolkit/agents/agent-CW-9.md oku ve thesis/09-ekler.md yaz")

═══════════════════════════════════════════════════════════════════
ADIM 4 — CHAPTER WRITER GRUP 2 (paralel)
═══════════════════════════════════════════════════════════════════

  Task("CW-5", "docs/thesis-toolkit/agents/agent-CW-5.md oku ve thesis/05-bulgular.md yaz")
  Task("CW-2-revize", "docs/thesis-toolkit/agents/agent-CW-2-revize.md oku ve thesis/02-literatur-incelemesi-v2.md güncelle")

═══════════════════════════════════════════════════════════════════
ADIM 5 — CHAPTER WRITER GRUP 3 (paralel, CW-5 beklendikten sonra)
═══════════════════════════════════════════════════════════════════

  Task("CW-6", "docs/thesis-toolkit/agents/agent-CW-6.md oku ve thesis/06-tartisma.md yaz")
  Task("CW-7", "docs/thesis-toolkit/agents/agent-CW-7.md oku ve thesis/07-sonuc.md yaz")
  Task("CW-1-revize", "docs/thesis-toolkit/agents/agent-CW-1-revize.md oku ve thesis/01-giris.md güncelle")

═══════════════════════════════════════════════════════════════════
ADIM 6 — GRUP 4 (sıralı)
═══════════════════════════════════════════════════════════════════

CW-1..7 + CW-9 tamamlanınca:

  Task("CW-0", "docs/thesis-toolkit/agents/agent-CW-0.md oku → thesis/07-ozet-tr.md + thesis/08-abstract-en.md yaz")

CW-0 tamamlanınca:

  Task("CW-8", "docs/thesis-toolkit/agents/agent-CW-8.md oku ve thesis/08-kaynakca.md yaz")

═══════════════════════════════════════════════════════════════════
ADIM 7 — Agent I (DOCX derleme)
═══════════════════════════════════════════════════════════════════

Tüm chapter'lar tamamlanınca:

  Task("Agent I", "docs/thesis-toolkit/agents/agent-I-docx-fill.md oku ve thesis/output/tez-draft-20260521.docx yaz")

═══════════════════════════════════════════════════════════════════
ADIM 8 — COORDINATOR final rapor
═══════════════════════════════════════════════════════════════════

  COORDINATOR: final rapor + Agent I onayı → docs/thesis-toolkit/COORDINATOR_REPORT.md

═══════════════════════════════════════════════════════════════════
SABAH RAPORU
═══════════════════════════════════════════════════════════════════

Tüm görevler tamamlandıktan sonra üret:

docs/thesis-toolkit/ORCHESTRATOR_REPORT.md:
- Tamamlanan agent'lar
- Üretilen dosyalar (tam yol)
- Sayısal doğrulama skoru
- Kemal'in sabah yapacağı 1 şey
- Olası sorunlar

===
BAŞLA. Ön okuma tamamlanmadan ADIM 1'e geçme.
```

---

## Versiyonlama

| Versiyon | Tarih | Değişiklik |
|---|---|---|
| v1.0 | 2026-05-21 | İlk oluşturma (Opus 4.7, 11 agent) |
| v2.0 | 2026-05-21 | AUTONOMOUS mod, 23 agent, hibrit 4-grup, Agent K + COORDINATOR eklendi, DOCX kararı (Sonnet 4.6 revize) |

---

*Bu doküman Claude Code'a tek mesajda verilecek master prompt'u barındırır.*
*v2.0 AUTONOMOUS — hoca bekleme yok, Yol α aktif.*
