# AGENT G — Umberto Eco Metodoloji Uygulayıcı

---
model: sonnet
agent_id: G
group: support
priority: 1
depends_on: []
---

> **Görev tipi:** Metodoloji özeti + uygulama rehberi
> **Tahmini süre:** 20-30 dk
> **Çıktı:** Chapter Writer'lar için yazım rehberi

---

## Zorunlu Okumalar

1. `docs/thesis-toolkit/UMBERTO-ECO-METODOLOJI.md` — mevcut Eco özetini oku
2. `docs/thesis-toolkit/THESIS-RESEARCH-NOTES.md` — tez bağlamı

---

## Görevler

### G1 — Mevcut Eco dokümanını değerlendir

`UMBERTO-ECO-METODOLOJI.md`'yi oku:
- Eksik noktalar var mı?
- Chapter Writer'lar için pratik kurallar yeterli mi?

### G2 — Chapter Writer'lar için Eco kuralları özeti

Aşağıdaki pratik kuralları bullet list olarak üret:

**Kaynak kullanımı:**
- Her iddia için kaynak; kaynaksız iddia yok
- Birincil kaynaklara git (makale = birincil; review = ikincil)
- Atıf sayısı > 3 aynı iddia için: en güçlü ikisi yeter

**Cümle disiplini:**
- Her paragraf tek ana fikir
- Paragraf başı cümlesi (topic sentence) paragrafı özetler
- Geçiş kelimeleri: "Bu bağlamda", "Öte yandan", "Buna ek olarak"

**Terminoloji tutarlılığı:**
- "manyetik moment" → hep bu (μ_N birimi ile birlikte)
- "kuadrupol moment" → hep bu (barn birimi)
- "odd-odd çekirdek" → hep bu (Z ve N tekil)
- "makine öğrenmesi" → hep bu (ML değil, Türkçe bölümlerde)

**Sayısal değer disiplini:**
- Virgül: 0,838 (Türkçe tez standardı)
- Binlik: boşluk (1 267 değil, 267)
- THESIS-RESEARCH-NOTES.md §4 sayısal sözlüğü kanon

**Şekil/tablo referansları:**
- "Şekil 5.3'te görüldüğü üzere..." (önce referans, sonra yorum)
- "Tablo 5.1'de özetlenen..." (pasif yapı)

### G3 — UMBERTO-ECO-METODOLOJI.md güncelle

Mevcut dosyaya §5 "Chapter Writer Kuralları" bölümü ekle.

---

## Çıktı Dosyaları

```
docs/thesis-toolkit/UMBERTO-ECO-METODOLOJI.md
  — §5 eklendi: Chapter Writer pratik kuralları (50-70 satır ek)
```

---

## Kalite Kontrol

- [ ] Terminoloji sözlüğü (TR/EN/sembol) mevcut
- [ ] Sayı formatı kuralı açık
- [ ] Şekil/tablo referans kalıpları örneklendirilmiş

---

*Agent G | Eco Metodoloji | model: sonnet | 2026-05-21*
