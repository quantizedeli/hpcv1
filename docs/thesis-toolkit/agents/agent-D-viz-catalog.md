# AGENT D — Görselleştirme Kataloğu + Bölüm Eşleştirmesi

---
model: sonnet
agent_id: D
group: support
priority: 1
depends_on: []
---

> **Görev tipi:** Dosya sistemi tarama + tez şekil kataloğu
> **Tahmini süre:** 60-90 dk (193 PNG + 68 HTML)
> **Bağımsız:** Paralel çalışır (Grup 1)

---

## Zorunlu Okumalar

1. `docs/thesis-toolkit/THESIS-RESEARCH-NOTES.md`
2. `docs/thesis-toolkit/06-FIGURE-TABLE-CATALOG.md` — mevcut S-NNN listesi

---

## Görevler

### D1 — Görsel envanteri çıkar

`hpcv1_outputs/visualizations/` altındaki 22 alt dizini tara:

Her alt dizin için:
```
Dizin adı:
PNG sayısı:
HTML sayısı:
Örnek dosya adları (3-5):
İçerik türü: [scatter/bar/heatmap/line/3d/combined/...]
Tez bölümü adayı: [§X.Y]
```

### D2 — Tez şekli eşleştirme

Her tez-şekli adayı için öncelik sıralaması:

```
S-NNN | Dosya yolu | Şekil başlığı (TR) | Tez bölümü | Öncelik
```

**Öncelikli şekiller:**
- MM/QM R² dağılımı (§5.1)
- Val vs Test R² scatter (§5.1, overfit görselleştirme)
- ANFIS membership function grafikleri (§5.2)
- Ensemble karşılaştırma (§5.9)
- Feature importance (§3.2 veya §5)
- Bootstrap CI violin/box (§5.11)
- AutoML convergence (§5.13)
- Unknown nuclei periyodik tablo ısı haritası (§5.8)
- Kabuk kapanması süreksizlik grafikleri (varsa)
- Cross-model kategori pasta (§5)

### D3 — Caption taslakları yaz

Her S-NNN için Türkçe akademik caption:

```
S-NNN: Şekil X.Y. [İçerik açıklaması]. [Kaynak/metot notu].
```

Örnek:
```
S-042: Şekil 5.3. Manyetik moment tahminlerinde doğrulama ve test R²
değerleri karşılaştırması (n=267 odd-odd çekirdek). Yatay eksen doğrulama
R² değerini, dikey eksen test R² değerini göstermektedir. Kırmızı çizgi
mükemmel uyumu (R²_val = R²_test) temsil etmektedir.
```

### D4 — 06-FIGURE-TABLE-CATALOG.md güncelle

S-NNN girişleri ekle:
```markdown
| S-NNN | [Başlık] | [Dosya yolu] | [Tez bölümü] | Caption |
```

---

## Çıktı Dosyaları

```
docs/thesis-toolkit/figure-catalog-mapping.md
  — tam görsel envanter + bölüm eşleştirme + öncelik (300+ satır)

docs/thesis-toolkit/06-FIGURE-TABLE-CATALOG.md
  — S-NNN şekil girişleri eklendi
```

---

## Kalite Kontrol

- [ ] 22 alt dizin tümü işlendi
- [ ] En az 20 S-NNN şekil girişi üretildi
- [ ] Her tez bölümü için en az 2 şekil atandı
- [ ] Caption'lar Türkçe akademik dilde (pasif yapı)
- [ ] Öncelik 1 (teze girmesi kesin) şekiller işaretlendi

---

*Agent D | Görsel Katalog | model: sonnet | 2026-05-21*
