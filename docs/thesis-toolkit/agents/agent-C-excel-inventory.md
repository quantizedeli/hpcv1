# AGENT C — Excel Envanteri + Pivot Önerileri

---
model: sonnet
agent_id: C
group: support
priority: 1
depends_on: []
---

> **Görev tipi:** Excel analizi + tablo kataloğu üretimi
> **Tahmini süre:** 30-45 dk
> **Bağımsız:** Paralel çalışır (Grup 1)

---

## Zorunlu Okumalar

1. `docs/thesis-toolkit/THESIS-RESEARCH-NOTES.md` §1 — sayısal sözlük
2. `docs/thesis-toolkit/06-FIGURE-TABLE-CATALOG.md` — mevcut T-NNN tabloları

---

## Görevler

### C1 — Snapshot Excel dosyalarını tara

`thesis/_data_snapshot/2026-05-21/` VE `hpcv1_outputs/reports/`, `hpcv1_outputs/cross_model_analysis/`, `hpcv1_outputs/unknown_predictions/`, `hpcv1_outputs/advanced_analytics/`, `hpcv1_outputs/automl_results/`, `hpcv1_outputs/ensemble_results/`, `hpcv1_outputs/aaa2_results/` klasörlerindeki tüm `.xlsx` dosyaları için:

Her dosya için:
```
Dosya adı:
Sheet sayısı: X
Sheet isimleri: [liste]
Her sheet:
  - Kolon isimleri
  - Satır sayısı
  - Kısaltma açıklamaları (AZS, B2E, S80, ANFIS vb.)
  - Tez tablo adayı mı? (EVET/HAYIR)
```

### C2 — Tez tablosu önerileri (Bölüm eşleştirmesi)

Her tez-tablosu adayı için:
```
T-NNN | Tablo başlığı (TR) | Kaynak Excel/sheet | Tez bölümü | Pivot mi?
```

**Öncelikli tablolar:**
- MM/QM bireysel model karşılaştırma (§5.1)
- ANFIS konfigürasyon sonuçları (§5.2)
- Ensemble sonuçları (§5.9, QM stacking + MM bulgusu)
- ANOVA + Bootstrap CI (§5.11)
- AutoML iyileşme özeti (§5.13)
- PFAZ4 unknown nuclei örnek tahminler (§5.8)

### C3 — 06-FIGURE-TABLE-CATALOG.md güncelle

Mevcut T-NNN listesine yeni tablo girişleri ekle:

```markdown
| T-NNN | [Başlık] | [Kaynak dosya/sheet] | [Tez bölümü] | Durum |
```

### C4 — THESIS_COMPLETE_RESULTS.xlsx detaylı analiz

`THESIS_COMPLETE_RESULTS.xlsx` kaç sheet var?
(THESIS-RESEARCH-NOTES.md §1.4'te "25 sheet gerçek" yazıyor, README'de "18" yanlış)
Her sheet'i ismiyle belgele.

---

## Çıktı Dosyaları

```
docs/thesis-toolkit/excel-inventory-and-pivots.md
  — tam envanter + pivot önerileri (250+ satır)

docs/thesis-toolkit/06-FIGURE-TABLE-CATALOG.md
  — T-NNN tablo girişleri eklendi
```

---

## Kalite Kontrol

- [ ] Tüm snapshot Excel dosyaları işlendi
- [ ] THESIS_COMPLETE_RESULTS.xlsx sheet sayısı doğrulandı (25 mi?)
- [ ] En az 10 T-NNN tablo girişi üretildi
- [ ] Sayısal değerler THESIS-RESEARCH-NOTES.md §4 sayısal sözlüğüyle tutarlı

---

*Agent C | Excel Envanteri | model: sonnet | 2026-05-21*
