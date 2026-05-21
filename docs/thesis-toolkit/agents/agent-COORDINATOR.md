# AGENT COORDINATOR — Çapraz Kontrol ve Chapter Writer Koordinasyonu

---
model: opus
agent_id: COORDINATOR
group: coordinator
priority: 99
depends_on: [E, B, C, D, F, K]
---

> **Görev tipi:** Kalite kapısı + Chapter Writer sıralama
> **Tahmini süre:** Sürekli (diğer agent'lar çalışırken paralel)
> **Model:** Opus 4.7 — kritik yargı ve koordinasyon

---

## Zorunlu Okumalar

1. `docs/thesis-toolkit/THESIS-RESEARCH-NOTES.md` §4 — sayısal sözlük (kanon)
2. `docs/thesis-toolkit/THESIS-PLAN-v2.md` — 7-bölüm yapı + Yol α kararı
3. `docs/thesis-toolkit/ORCHESTRATOR_REPORT.md` (Agent E üretince)
4. `docs/thesis-toolkit/sau-kilavuz-ozeti.md` (Agent K üretince)
5. `docs/thesis-toolkit/sau-thesis-style-guide.md` (Agent B üretince)

---

## Görevler

### COORD-1 — Sayısal tutarlılık kapısı

Her Chapter Writer çıktısı TAMAMLANDIĞINDA şunu kontrol et:

```
KRİTİK SAYILAR (THESIS-RESEARCH-NOTES.md §4'ten):
- MM val R² = 0,8379 ✓/✗
- MM test R² = 0,7834 ✓/✗
- QM val R² = 0,9138 ✓/✗
- QM test R² = 0,2313 ✓/✗
- QM ensemble R² = 0,8886 ✓/✗
- MM ensemble R² = −3,1821 ✓/✗
- ANOVA p = 0,0015 ✓/✗
- AutoML AI = 49/62 = %79 ✓/✗
- AutoML ANFIS = 8/16 = %50 ✓/✗
- n = 267 odd-odd çekirdek ✓/✗
- 75 özellik, 34 özellik seti ✓/✗
```

Hatalı sayı tespit edince: Chapter Writer'a bildir ve düzelttir.

### COORD-2 — Atıf biçim kapısı

Agent B'nin çıkardığı SAÜ-IEEE formatına uygunluk:
- Her Chapter Writer çıktısındaki kaynakça satırlarını kontrol et
- [N] numarası tutarlı mı?
- DOI'si olmayan kaynak var mı? (Agent F doğrulamasıyla çapraz kontrol)

### COORD-3 — Çift içerik denetimi

Birden fazla Chapter Writer aynı konuyu mı anlatıyor?
- CW-3 (Yöntem) ile CW-4 (Uygulama) örtüşme kontrol
- CW-5 (Bulgular) ile CW-6 (Tartışma) örtüşme kontrol
- Tekrar eden paragraflar → hangisi kalmalı karar ver

### COORD-4 — Hibrit grup başlatma kapısı

```
GRUP 1 KALKIŞ ONAY KRİTERLERİ:
□ THESIS-RESEARCH-NOTES.md okundu
□ Agent A fazlar güncelledi (faz md'ler Sprint 17 uyumlu)
□ Agent C Excel envanteri hazır (tablo numaraları belli)
→ CW-3 + CW-4 + CW-9 BAŞLAT

GRUP 2 KALKIŞ ONAY KRİTERLERİ:
□ Agent C Excel envanteri hazır
□ Agent D görsel kataloğu hazır
→ CW-5 + CW-2-revize BAŞLAT

GRUP 3 KALKIŞ ONAY KRİTERLERİ:
□ CW-5 Bulgular tamamlandı (tartışma bunu referans alır)
□ Agent B SAÜ stil kılavuzu hazır
→ CW-6 + CW-7 + CW-1-revize BAŞLAT

GRUP 4 KALKIŞ ONAY KRİTERLERİ:
□ CW-1..7 ve CW-9 tamamlandı
→ CW-0 (Özet) BAŞLAT, ardından CW-8 (Kaynakça)
```

### COORD-5 — Son birleştirme raporu

Tüm chapter'lar tamamlandıktan sonra:

```markdown
# COORDINATOR Final Raporu

## Chapter durumları
[Her CW: TAMAM/EKSİK/SORUNLU]

## Sayısal doğrulama skoru
[X/Y kritik sayı doğru]

## Agent I'ya geçiş için hazır mı?
[EVET/HAYIR + eksikler]
```

---

## Çıktı Dosyaları

```
docs/thesis-toolkit/COORDINATOR_REPORT.md  — (her kontrol turunda güncellenir)
```

---

## Onay Kuralları

**Otomatik:** sayısal kontrol, grup kalkış onayı, koordinasyon raporu
**Kemal onayı gerekir:** Chapter Writer çıktısında köklü değişiklik önerisi

---

*Agent COORDINATOR | Çapraz Kontrol | model: opus | 2026-05-21*
