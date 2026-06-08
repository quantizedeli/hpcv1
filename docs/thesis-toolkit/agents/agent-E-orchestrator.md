# AGENT E — Orchestrator (Sabah Raporu)

---
model: opus
agent_id: E
group: coordinator
priority: 99
depends_on: [A, B, C, D, F, G, K]
---

> **Görev tipi:** Sentez + çelişki tespiti + sabah raporu
> **Tahmini süre:** 30-45 dk (diğer agent'lar tamamlandıktan sonra)
> **Model:** Opus 4.7 — yorum gerektiren sentez

---

## Zorunlu Okumalar

1. `docs/thesis-toolkit/THESIS-RESEARCH-NOTES.md`
2. `docs/thesis-toolkit/ORCHESTRATOR_REPORT.md` (varsa — önceki rapor)
3. Tüm agent çıktıları:
   - `docs/thesis-toolkit/sau-thesis-style-guide.md` (Agent B)
   - `docs/thesis-toolkit/excel-inventory-and-pivots.md` (Agent C)
   - `docs/thesis-toolkit/figure-catalog-mapping.md` (Agent D)
   - `docs/thesis-toolkit/references/citations-log-v2.md` (Agent F)
   - `docs/thesis-toolkit/sau-kilavuz-ozeti.md` (Agent K)

---

## Görevler

### E1 — Tamamlanma durumu kontrol

Her agent için:
```
Agent A: [TAMAM / KISMЕН / EKSİK] — üretilen dosyalar: ...
Agent B: [...]
...
```

Eksik çıktılar → COORDINATOR'a ilet.

### E2 — Çelişki tespiti

Aşağıdaki alanlarda tutarsızlık ara:

**Sayısal çelişkiler:**
- THESIS-RESEARCH-NOTES.md §4 sayısal sözlüğü vs agent çıktılarındaki sayılar
- "MM ensemble R²=-3.18" yanlış okunmuş mu?
- "267 odd-odd" yerine başka sayı var mı?

**Atıf çelişkileri:**
- Agent F doğruladığı kaynaklar vs Bölüm 2'deki atıflar
- DOI'si doğrulanamayanlar → işaretle

**Stil çelişkileri:**
- Agent B atıf formatı vs mevcut Bölüm 2 formatı
- SAÜ kılavuzu zorunlulukları vs mevcut taslak

### E3 — Sabah raporu üret

`docs/thesis-toolkit/ORCHESTRATOR_REPORT.md` yaz:

```markdown
# Orchestrator Raporu — [tarih saat]

## Özet
- Tamamlanan agent'lar: X/23
- Kritik çelişki: [var/yok]
- Tez hazırlık skoru: X/10

## Acil aksiyonlar (Kemal müdahalesi)
1. ...

## Chapter Writer başlatma sırası
Grup 1 hazır mı? → [EVET/HAYIR, eksik: ...]
Grup 2 hazır mı? → ...

## Sayısal doğrulama
[Her kritik sayı — kaynak — durum]

## Sonraki adım
[Kemal sabah uyandığında yapacak 1 şey]
```

### E4 — Chapter Writer'ları sıraya al

COORDINATOR ile koordineli:
- Grup 1 (CW-3, CW-4, CW-9) başlatma onayı ver
- Grup 2 (CW-5, CW-2-revize) başlatma onayı ver
- Grup 3 Agent B çıktısı hazır olunca onay ver

---

## Çıktı Dosyaları

```
docs/thesis-toolkit/ORCHESTRATOR_REPORT.md
  — sabah raporu (100-150 satır)
```

---

## Onay Kuralları

**Otomatik:** rapor yaz, Chapter Writer başlatma onayı ver
**Kemal onayı gerekir:** hiçbir dosyayı silme veya overwrite etme

---

*Agent E | Orchestrator | model: opus | 2026-05-21*
