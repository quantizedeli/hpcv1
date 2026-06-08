# AGENT H — Skill Güncelleme (SAÜ Stil Entegrasyonu)

---
model: sonnet
agent_id: H
group: support
priority: 2
depends_on: [B]
---

> **Görev tipi:** Skill rehberi güncelleme
> **Tahmini süre:** 20-30 dk
> **Bağımlılık:** Agent B (SAÜ stil analizi) tamamlanmalı

---

## Zorunlu Okumalar

1. `docs/thesis-toolkit/sau-thesis-style-guide.md` (Agent B çıktısı)
2. `docs/thesis-toolkit/sau-citation-format-rules.md` (Agent B çıktısı)
3. `thesis/skills/academic-writing-pro-v2.md`
4. `thesis/skills/academic-shield-v2.md`

---

## Görevler

### H1 — academic-writing-pro-v2.md'ye SAÜ kuralları ekle

Agent B'nin bulduğu SAÜ-spesifik stil kurallarını skill'e entegre et:

```markdown
## SAÜ Doktora Tezi Spesifik Kurallar (Agent B bulgularına dayanarak)

### Atıf formatı
[Agent B'nin çıkardığı tam format]

### Şekil caption stili
[Agent B'nin bulduğu format]

### Denklem numaralandırma
[...]
```

### H2 — humanizer kurallarına SAÜ örnek kalıpları ekle

`thesis/skills/humanizer-thesis-mode.md`'ye SAÜ tezlerinden çıkarılan
doğal Türkçe akademik cümle kalıpları ekle (Agent B'nin 3 tezdeki örneklerinden):

```markdown
## SAÜ Nükleer Fizik Tezi Kalıpları

### Sonuç cümleleri
- "Elde edilen sonuçlar, ... göstermektedir."
- "Bu durum, ... olarak yorumlanabilir."
- "Söz konusu bulgular, ... ile örtüşmektedir."

### Kısıtlama cümleleri
- "Bu çalışmanın kapsamı dışında kalan ..."
- "İlerideki çalışmalarda ... incelenmesi önerilmektedir."
```

### H3 — academic-shield-v2.md güncelle

Yeni AI kalıbı pattern'leri ekle (varsa tespit ettiklerin):
- Fazla "kesinlikle/mutlaka/hiç şüphesiz" kullanımı
- "Bu çalışma göstermektedir ki" → "Bu çalışmada elde edilen bulgular..."
- İngilizce AI kalıpları: "delve", "crucial", "comprehensive" → bunlara Türkçe karşılık yok ama
  Türkçede "kapsamlı bir şekilde" overuse olabilir

---

## Çıktı Dosyaları

```
thesis/skills/academic-writing-pro-v2.md  — SAÜ kuralları bölümü eklendi
thesis/skills/humanizer-thesis-mode.md    — SAÜ örnek kalıpları eklendi
thesis/skills/academic-shield-v2.md       — güncel AI pattern listesi
```

---

## Kalite Kontrol

- [ ] Agent B çıktısı okundu (bekliyorsa bekle)
- [ ] SAÜ-spesifik atıf kuralı skill'e eklendi
- [ ] En az 5 SAÜ cümle kalıbı humanizer'a eklendi
- [ ] Mevcut skill içeriği SİLİNMEDİ (sadece ekleme)

---

*Agent H | Skill Güncelleme | model: sonnet | 2026-05-21*
