# AGENT K — SAÜ Tez Yazım Kılavuzu Okuyucu

---
model: sonnet
agent_id: K
group: support
priority: 1
depends_on: []
---

> **Görev tipi:** PDF okuma + zorunluluk listesi çıkarma
> **Tahmini süre:** 20-30 dk
> **Kritik:** AI beyanı + etik kurul + format zorunlulukları

---

## Görev

`sau tez format/Tez_Yazim_Kilavuzu_SON_HALI_16.02_.pdf` dosyasını oku.

Aşağıdaki soruları yanıtla:

### K1 — Zorunlu bölümler

Kılavuza göre doktora tezinde zorunlu olan tüm bölümler ve sıraları:

```
1. ...
2. ...
(tam liste)
```

### K2 — Sayfa yapısı

- Sol kenar boşluğu: ? cm
- Sağ/üst/alt kenar boşluğu: ? cm
- Satır aralığı: ?
- Font ve boyut: ?
- Paragraf başı girintisi: ? cm

### K3 — AI kullanım beyanı

Kılavuzda "yapay zeka", "AI", "ChatGPT", "büyük dil modeli" gibi ifadeler var mı?
Tez yazımında AI kullanımı beyan zorunlu mu?

**Cevap (EVET/HAYIR + alıntı):**

### K4 — Etik kurul

Hesaplamalı çalışmalar (veri analizi, ML) için etik kurul beyanı gerekiyor mu?

**Cevap (EVET/HAYIR + alıntı):**

### K5 — Kaynakça formatı

Kılavuzda atıf formatı belirtilmiş mi?
Hangi format zorunlu? (IEEE, APA, MLA, SAÜ-spesifik?)

### K6 — Özet uzunluğu

TR Özet: ? kelime sınırı
EN Abstract: ? kelime sınırı

### K7 — Teslim formatı

- Fiziksel teslim mi? Elektronik mi?
- Kaç kopya?
- CD/USB şart mı?
- Online portal var mı?

---

## Çıktı Dosyası

```
docs/thesis-toolkit/sau-kilavuz-ozeti.md
  — Tüm K1-K7 cevapları + sayfa referansları (80-100 satır)
```

---

## Kalite Kontrol

- [ ] Kılavuz baştan sona okundu (özellikle Doktora bölümü)
- [ ] AI beyanı sorusu kesin yanıtlandı
- [ ] Sayfa yapısı tam belgelendi
- [ ] Teslim prosedürü açık

---

*Agent K | SAÜ Kılavuz Reader | model: sonnet | 2026-05-21*
