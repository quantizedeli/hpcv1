# Graphify Yenileme Prompt'u (Diğer Sohbet İçin)

**Amaç:** `graphify-out/` çıktısı 2026-06-01 12:38-12:51 üretildi. Aynı gün öğleden sonra projede **büyük reorganization** yapıldı (Sprint 18 cleanup). Mevcut graph eski yapıyı yansıtıyor.

**Aşağıdaki prompt'u kopyala, diğer Claude Desktop sohbetinde yapıştır** — graphify yeniden çalıştırıp güncel knowledge graph üretecek.

---

## 📋 KOPYALANACAK PROMPT (aşağıdaki blok):

```
/graphify

Proje kökü: C:\Users\Hakan Yakut\Desktop\ahmet\nucdatav2-truba

2026-06-01 öğleden sonra büyük yapısal değişiklikler yapıldı; mevcut
graphify-out/ çıktısı eski yapıyı yansıtıyor (12:38-12:51 üretildi).
Graph'ı yeniden üretmen gerekiyor.

DEĞİŞİKLİKLER (en son commit: 7d19108fe + 3f78cb787, branch:
sprint18-cleanup-reorg):

1. docs/thesis-toolkit/ reorganization (58 root → 7 temalı alt-dizin):
   - 00-canon/        (THESIS-RESEARCH-NOTES, claude-hatalarim,
                       pipeline-hatalari, universal-lessons-merged,
                       universal-bugs-merged) → KANON
   - 01-planning/     (MASTER-PROMPT, WORKFLOW-PLAN, THESIS-PLAN-v2,
                       HAKAN-HOCA-SORULAR, YENI-SOHBET-ILK-PROMPT)
   - 02-style-format/ (THESIS-WRITING-GUIDE, UMBERTO-ECO, sau-format-
                       forensic, sau-thesis-style-guide, citation-rules,
                       sau-kilavuz-ozeti)
   - 03-inventory/    (FIGURE-TABLE-CATALOG, GLOSSARY-SYMBOLS, excel-
                       inventory, figure-catalog-mapping, embed-manifest,
                       MODEL-RANKING-COMPOSITE.xlsx, physics-best-worst)
   - 04-physics-analysis/ (physics-interpretation-layer, faz-degerlendirme,
                           pfaz3-pfaz2-veri-akisi, inter-pfaz-dependency)
   - 05-checklists/   (CODE-INSPECTION, SUBMISSION, TRUBA_SUBMIT)
   - 06-orchestration/(CLAUDE-CODE-ORCHESTRATION, MULTI-MODEL-CONFIG,
                       SCHEDULER-SETUP, SPRINT18-MINI-RUN-GUIDE,
                       MCP-CLAUDE-DESKTOP-SETUP, GRAPHIFY-REGEN-PROMPT)
   - 07-reports/      (AGENT-A, AGENT-6, AGENT-EMPTY, COORDINATOR,
                       ORCHESTRATOR, SPRINT15_AUDIT)

2. Ana proje kökü temizliği (55 → 39 öğe):
   - 24 sprint*.patch → patches/
   - 6 QA raporu → docs/qa-reports/
   - 6 dev belgesi → docs/dev-notes/
   - reports/, research/ → docs/old-reports/, docs/research/
   - _archive/ (eski log + __pycache__)

3. Yeni KURAL'lar (00-canon/claude-hatalarim-ve-dersler.md v2.13):
   - KURAL 91 (boş klasör = kod hatası, silme adayı değil)
   - KURAL 92 (geri alınması pahalı op öncesi backup zorunlu)

4. Yeni BUG'lar (00-canon/pipeline-hatalari.md):
   - BUG-168 (PFAZ8 4 boş viz klasörü: master_report*, isotope_chains,
              model_comparison_dashboard)
   - BUG-169 (8 ek aktif boş klasör — PFAZ9/3/13/6/10/8 üretici hatası)

5. AGENT-EMPTY-SCAN-REPORT.md (07-reports/): 16 aktif boş klasör
   konsolide raporu

6. Yeni Excel: docs/thesis-toolkit/03-inventory/MODEL-RANKING-COMPOSITE.xlsx
   (9 sheet, kompozit skor formülü: 0.35*val + 0.45*test + 0.20*cv -
   gap_penalty + stability_bonus)

7. hpcv1_outputs/ ve hpcv1_outputs_multiseed/ proje-içine sync edildi
   (parent dir'den, KURAL 71 stale artifact temizliği).

8. Yeni dizinler:
   - patches/ (24 sprint patch dosyası)
   - docs/qa-reports/, docs/dev-notes/, docs/old-reports/, docs/research/
   - _archive/

9. Memory sistemi (lokal, graph'ta görünmez ama bilgi için):
   - 20 entry (MEMORY.md + 19 feedback/reference)
   - Yeni: feedback_backup_before_risk, feedback_bos_klasor_kod_hatasi,
     feedback_multi_agent_model_strategy, feedback_plan_filesystem_drift,
     feedback_master_kod_yazmaz, feedback_subagent_hallucination_orani,
     feedback_stale_artifact_yenile, feedback_belge_sprint_ici_sync,
     reference_universal_lessons, reference_multi_agent_playbook

GÖREVLER:

A. Mevcut graphify-out/ klasörünü _archive/ veya graphify-out-old-2026-06-01-12-51/
   olarak yedekle (KURAL 92 — backup before risk).

B. Yeni graphify çalıştırması yap. Aşağıdaki bileşenleri grafa ekle:
   - 7 yeni temalı alt-dizin (00-canon ... 07-reports) — node grupları
   - 24 patch (patches/ klasörü) — kronolojik bağlantı (sprint chain)
   - 4 yeni docs/ alt-dizin (qa-reports, dev-notes, old-reports, research)
   - KURAL 1-92 ve BUG-001..169 düğümleri (canonkürallık zinciri)
   - 20 memory entry (lokal node)
   - PFAZ 1-13 + 7 thesis chapter (mevcut) — yeni alt-dizin yolları ile
     bağlantı güncellemesi

C. GRAPH_REPORT.md güncellemesi:
   - Yeni KURAL 91-92, BUG-168-169 vurguları
   - 7-tema klasör yapısı dependency map
   - claude referans/ klasörünün (12 dosya, çoklu-proje sentezi)
     bağlantıları
   - MCP-CLAUDE-DESKTOP-SETUP entegrasyon notu

D. manifest.json refresh + cache invalidate.

E. Çıktıları kontrol et:
   - graph.html ve graph.svg yeni node'ları içeriyor mu
   - KURAL 91-92 ve BUG-168-169 referansları
   - 7 alt-dizinin grup renkleri

ÖZEL NOTLAR:
- "Bu" cümle başı yasak (Türkçe akademik dil)
- Ondalık virgül (Türkçe)
- humanizer KULLANMA
- Riskli işlemden önce backup (KURAL 92)
- Boş klasör bulursan silme, BUG kaydı yap (KURAL 91)

BAŞLA.
```

---

## ✅ Komut Sonrası Beklenen Çıktı (Doğrulama)

Diğer sohbette çalıştırma sonrası kontrol et:

| Dosya | Beklenen |
|---|---|
| `graphify-out/graph.html` | Yeniden üretildi, daha güncel timestamp |
| `graphify-out/GRAPH_REPORT.md` | KURAL 91-92, BUG-168-169 referansı içeriyor |
| `graphify-out/manifest.json` | 2026-06-01 öğleden sonra timestamp |
| `graphify-out-old-2026-06-01-12-51/` | Eski versiyon yedeklendi (KURAL 92) |

---

*Üretim: Ana Opus | 2026-06-01 (Sprint 18 cleanup sonrası)*
*Kanon konum: `docs/thesis-toolkit/06-orchestration/GRAPHIFY-REGEN-PROMPT.md`*
