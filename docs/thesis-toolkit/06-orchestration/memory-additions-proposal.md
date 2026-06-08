# Memory Eklemeleri Önerisi — AGENT-REF Sentezi

> **Üretim:** 2026-06-01
> **Hedef dizin:** `C:\Users\Hakan Yakut\.claude\projects\c--Users-Hakan-Yakut-Desktop-ahmet-nucdatav2-truba\memory\`
> **Kural:** Kullanıcı onayı ile Ana Opus ekleyecek; AGENT-REF dosya yazmaz.
> **Mevcut MEMORY.md girdileri:** 9 dosya (user_role, thesis_context, physics_first,
> multiseed_required, subagent_sandbox, user_tired, thesis_status, data_locations, thesis_paths, docx_pipeline).

---

## Yeni Önerilen Memory Dosyaları (8 adet)

### 1. `feedback_plan_filesystem_drift.md` (tip: feedback)
- **İçerik:** "Plan ↔ filesystem drift en sık tekrar eden pattern (META-2, 6 vaka).
  Oturum başında NEXT_SESSION_PROMPT veya inline planda geçen tüm dosya/PFAZ/dataset
  adlarını `Glob`/`Bash ls` ile doğrula. Çakışma varsa DURMAK, kullanıcıya tablo
  formatında sun."
- **Tetik:** Yeni oturum başında plan görünür görünmez.

### 2. `feedback_belge_sprint_ici_sync.md` (tip: feedback)
- **İçerik:** "Kod commit ile belge update'i AYNI veya ardışık commit'te. Sprint
  sonuna bırakma; META-9 drift'i yaratır. KURAL 65 yeni."
- **Tetik:** Her `git commit` öncesi.

### 3. `feedback_subagent_hallucination_orani.md` (tip: feedback)
- **İçerik:** "Subagent kapsamlı raporlarda %5-10 yanlış pozitif beklenir
  (Sprint 0 Day 5 vakası 21/1). Rastgele 5-6 bulguya ana shell'de spot-check
  yap. KURAL 75."
- **Tetik:** Her subagent rapor dönüşü.

### 4. `feedback_master_kod_yazmaz.md` (tip: feedback)
- **İçerik:** "Master Opus 4.7 token-pahalı. > 10 satır kod veya birden fazla
  dosya değişikliği için Sonnet subagent ZORUNLU. Belge yazımı master OK
  (KURAL 78 content writer). KURAL 73."
- **Tetik:** Master Write tool kullanmadan önce satır sayısı tahmini.

### 5. `feedback_stale_artifact_yenile.md` (tip: feedback)
- **İçerik:** "Üretici faz (PFAZ1, PFAZ2) sonrası tüketici fazlara subagent
  dispatch öncesi metadata.json/types/schema yenilenir. Sprint 17 BUG-123
  kökü. KURAL 71."
- **Tetik:** PFAZ tüketici dispatch öncesi.

### 6. `reference_universal_lessons.md` (tip: reference)
- **İçerik:** Yeni dosyaların yolu — `docs/thesis-toolkit/universal-lessons-merged.md`
  (KURAL 62-90), `universal-bugs-merged.md` (BUG-142-167). Master her sprint
  başında bu iki dosyayı tarayabilir.

### 7. `reference_multi_agent_playbook_paths.md` (tip: reference)
- **İçerik:** AGENT-A/B/C/CW/REF rolleri, model atamaları, reliability skoru
  pattern'i, prompt şablonu yolu. `claude referans/17-multi-agent-playbook.md`'ten
  uyarlanmış.

### 8. `feedback_tek_seed_yasak.md` (tip: feedback)
- **İçerik:** Mevcut `feedback_multiseed_required.md` zaten var; bu yeni
  dosya **KURAL 90 olarak resmileştirildi** notuyla update. Yeni dosya değil,
  mevcudun güncellenmesi.

---

## Güncellenmesi Önerilen Mevcut Memory Dosyaları (2 adet)

### A. `feedback_subagent_sandbox.md` (güncelle)
- **Ekleme:** KURAL 67 resmi olarak çıktı (`universal-lessons-merged.md`).
  BUG-154 referansı. Sandbox path-asimetri pattern'i artık iki KURAL ile
  destekleniyor (KURAL 66 + 67).

### B. `project_thesis_status.md` (güncelle)
- **Ekleme:** 2026-06-01 itibariyle `universal-lessons-merged.md` +
  `universal-bugs-merged.md` üretildi. KURAL listesi 61'den 90'a genişledi.
  Bu projenin "Sprint 18 sonrası evrensel ders konsolidasyon" adımı tamamlandı.

---

## Memory İndex Güncellemesi (MEMORY.md)

`MEMORY.md` dosyasına eklenmesi gereken satırlar:

```markdown
- [Plan-Filesystem Drift](feedback_plan_filesystem_drift.md) — Oturum başı zorunlu drift kontrolü
- [Belge Sprint İçi Sync](feedback_belge_sprint_ici_sync.md) — KURAL 65, her commit
- [Subagent Hallucination Oranı](feedback_subagent_hallucination_orani.md) — %5-10 spot-check
- [Master Kod Yazmaz](feedback_master_kod_yazmaz.md) — KURAL 73, > 10 satır delege
- [Stale Artifact Yenile](feedback_stale_artifact_yenile.md) — KURAL 71, tüketici dispatch öncesi
- [Universal Lessons Reference](reference_universal_lessons.md) — Sentez dosya yolları
- [Multi-Agent Playbook](reference_multi_agent_playbook_paths.md) — AGENT roller + reliability
```

---

## Özet

- Yeni dosya önerisi: **7 adet** (5 feedback + 2 reference)
- Mevcut güncelleme önerisi: **2 adet**
- MEMORY.md indeksine eklenecek satır: **7 satır**

Kullanıcı onayı bekleniyor; Ana Opus yazımı yapacak.

---

*docs/thesis-toolkit/memory-additions-proposal.md v1.0 | 2026-06-01*
