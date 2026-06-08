# Tez Toolkit — Klasör İndeksi

**Son Güncelleme:** 2026-06-01 (reorganization sonrası)
**Amaç:** YL tezi yazım sürecinin tüm dokümantasyonu (kanon, planlar, stil, envanter, fizik analiz, checklist, orkestrasyon, raporlar).

---

## 📂 Klasör Yapısı (Temalı)

### `00-canon/` — Kanon (sayısal sözlük + tüm KURAL/BUG)
Her oturum başında okunması zorunlu.
- `THESIS-RESEARCH-NOTES.md` — sayısal sözlük kanon (§4)
- `claude-hatalarim-ve-dersler.md` — KURAL 1-91 (v2.12)
- `pipeline-hatalari.md` — BUG-001..169
- `universal-lessons-merged.md` — KURAL 62-90 çoklu-proje sentezi
- `universal-bugs-merged.md` — BUG-142..167 evrensel pattern

### `01-planning/` — Planlama + ilk prompt'lar
- `00-MASTER-PROMPT.md`, `01-WORKFLOW-PLAN.md`, `02-PROJECT-CLAUDE.md`, `03-PHASE-DOC-TEMPLATE.md`
- `THESIS-PLAN-v2.md` — aktif yol α planı
- `HAKAN-HOCA-SORULAR.md` — danışman onay soruları
- `YENI-SOHBET-ILK-PROMPT.md` — yeni oturum başlangıç prompt'u

### `02-style-format/` — SAÜ format + yazım stili
- `04-THESIS-WRITING-GUIDE.md`
- `UMBERTO-ECO-METODOLOJI.md` — Eco yazım metodolojisi
- `sau-format-forensic.md` — 3 SAÜ tez forensik analiz
- `sau-thesis-style-guide.md`, `sau-citation-format-rules.md`, `sau-giris-stil-analizi.md`, `sau-kilavuz-ozeti.md`

### `03-inventory/` — Tablo/şekil/Excel envanteri + sözlük
- `06-FIGURE-TABLE-CATALOG.md` — T-NNN + S-NNN katalog
- `07-GLOSSARY-SYMBOLS.md` — sembol + kısaltma sözlüğü
- `excel-inventory-and-pivots.md`, `figure-catalog-mapping.md`
- `embed-manifest-with-qc.yaml` — DOCX embed kararları
- `MODEL-RANKING-COMPOSITE.xlsx` — 9-sheet kompozit skor sıralaması
- `physics-best-worst-real.csv` — gerçek best/worst nuclei

### `04-physics-analysis/` — Nükleer fizik yorum katmanı
- `physics-interpretation-layer.md` — fizikçi gözüyle yorum
- `faz-degerlendirme-notlari.md`, `pfaz3-pfaz2-veri-akisi.md`, `inter-pfaz-dependency-map.md`

### `05-checklists/` — Teslim öncesi kontroller
- `05-CODE-INSPECTION-CHECKLIST.md`, `SUBMISSION-CHECKLIST.md`, `TRUBA_SUBMIT_CHECKLIST.md`

### `06-orchestration/` — Multi-agent + scheduler
- `CLAUDE-CODE-ORCHESTRATION.md` — master orkestrasyon prompt
- `MULTI-MODEL-CONFIG.md` — Opus/Sonnet/Haiku atama tablosu
- `SCHEDULER-SETUP.md` — Windows Task Scheduler
- `SPRINT18-MINI-RUN-GUIDE.md` — multiseed çalıştırma
- `memory-additions-proposal.md` — AGENT-REF memory önerisi

### `07-reports/` — Sprint/agent raporları
- `AGENT-A-REPORT.md`, `AGENT-6-ANOMALY-REPORT.md`, `AGENT-EMPTY-SCAN-REPORT.md`
- `COORDINATOR_REPORT.md`, `ORCHESTRATOR_REPORT.md`
- `SPRINT15_AUDIT_REPORT.md`

### `agents/` (mevcut) — 24 agent prompt dosyası
### `guide/`, `phases/`, `references/`, `references-pdf/`, `reports/`, `research/`, `sau-thesis-extracts/`, `scripts/`, `sprints/` (mevcut)

---

## 📄 Kök Dosyalar (toolkit kökü)

- `README.md` (bu dosya) — klasör indeksi
- `CLAUDE.md` — Claude Code için proje rehberi (toolkit alt-bağlamı)
- `tez-yazim-not-defteri.md` — canlı tez yazım notları
- `v10-todo.md` — eski v10 TODO (arşiv adayı)

---

## 🗺 Önerilen Okuma Sırası

**Yeni oturum başı (zorunlu, sıralı):**
1. `00-canon/THESIS-RESEARCH-NOTES.md` §4 (sayısal sözlük)
2. `00-canon/claude-hatalarim-ve-dersler.md` son 3 kural
3. `01-planning/THESIS-PLAN-v2.md` (aktif plan)
4. `07-reports/` en son raporu (Sprint durumu)

**Tez bölümü yazılırken:**
- `02-style-format/sau-format-forensic.md` (SAÜ format spec)
- `02-style-format/UMBERTO-ECO-METODOLOJI.md` §5 (yazım kuralları)
- `04-physics-analysis/physics-interpretation-layer.md` (fizik yorum)
- `03-inventory/06-FIGURE-TABLE-CATALOG.md` (referans tablo/şekil)

**Multi-agent orkestrasyonu:**
- `06-orchestration/CLAUDE-CODE-ORCHESTRATION.md` (master prompt)
- `06-orchestration/MULTI-MODEL-CONFIG.md` (model atama)
- `00-canon/universal-lessons-merged.md` KURAL 72-75 (multi-agent kuralları)

---

*Reorganization: 2026-06-01 — 7 temalı alt-klasör + 9 mevcut + 4 kök dosya*
