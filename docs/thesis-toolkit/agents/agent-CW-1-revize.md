# AGENT CW-1-revize — Bölüm 1 Giriş Revizyonu

---
model: sonnet
agent_id: CW-1-revize
group: 3-parallel
priority: 3
depends_on: [B, K]
---

> **Görev tipi:** Mevcut Bölüm 1'i SAÜ standardına uyarlama
> **Tahmini süre:** 30-40 dk
> **Girdi:** `thesis/01-giris.md` (Opus 4.7 ile yazıldı)

---

## Zorunlu Okumalar

1. `docs/thesis-toolkit/THESIS-RESEARCH-NOTES.md` §1-2 (sayısal veriler + içgörüler)
2. `thesis/01-giris.md` — mevcut metin
3. `docs/thesis-toolkit/sau-thesis-style-guide.md` (Agent B çıktısı)
4. `docs/thesis-toolkit/sau-kilavuz-ozeti.md` (Agent K çıktısı)

---

## Görevler

### CW1-1 — SAÜ uyum denetimi

Mevcut `thesis/01-giris.md`'yi SAÜ giriş standardıyla karşılaştır:
- Uzunluk uygun mu? (SAÜ Doktora için tahminen 3000-5000 kelime)
- Alt başlıklar SAÜ formatında mı? (1.1, 1.2, 1.3...)
- Atıflar SAÜ-IEEE formatında mı?

### CW1-2 — İçerik güncellemeleri

Aşağıdaki güncellemeleri yap:

**1.4 Özgün Katkılar** bölümüne ekle:
```
6. 267 odd-odd çekirdeğe (Z, N tekil, A çift) odaklanan ilk sistematik
   ML+ANFIS benchmark. Schmidt formülünün geçersiz olduğu bu rejimde
   saf veri güdümlü tahmin çerçevesi oluşturulmuştur.

7. Multi-dataset top-N ensemble'ın küçük-veri rejimindeki sınırı
   keşfedilmiş ve within-dataset seçiminin üstünlüğü belgelenmiştir.
```

**1.3 Araştırmanın Önemi** veya uygun alt bölüme:
- 267 çekirdek rakamını doğrula (hepsi odd-odd)
- MM ve QM için güncel en iyi sonuçları yaz (THESIS-RESEARCH-NOTES.md §4)

### CW1-3 — Sayısal doğrulama

Bölüm 1'deki HER sayıyı THESIS-RESEARCH-NOTES.md §4 ile karşılaştır.
Yanlış sayı varsa düzelt.

---

## Çıktı Dosyaları

```
thesis/01-giris.md  — revize edilmiş (overwrite — eski content korunur, sadece ekleme/düzeltme)
```

**Not:** Büyük değişiklik yapmadan önce COORDINATOR'a bildir.

---

## Kalite Kontrol

- [ ] Özgün katkı listesi 9 madde içeriyor (eski 5 + yeni 4)
- [ ] Sayısal değerler §4 sözlüğüyle tutarlı
- [ ] SAÜ-IEEE atıf formatı uygulandı
- [ ] Uzunluk SAÜ standardında

---

*Agent CW-1-revize | Bölüm 1 Revizyon | model: sonnet | 2026-05-21*
