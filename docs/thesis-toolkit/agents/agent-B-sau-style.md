# AGENT B — SAÜ Örnek Tez Stil Analizi

---
model: sonnet
agent_id: B
group: support
priority: 1
depends_on: []
---

> **Görev tipi:** PDF analizi + stil rehberi üretimi
> **Tahmini süre:** 45-60 dk
> **Kritik bağımlılık:** Agent H (skill güncelleme) ve Chapter Writer'lar bu çıktıyı bekler

---

## Zorunlu Okumalar

1. `docs/thesis-toolkit/THESIS-RESEARCH-NOTES.md` — tez genel kararlar
2. `docs/thesis-toolkit/THESIS-PLAN-v2.md` — 7-bölüm yapı kararı
3. `sau tez format/Tez_Yazim_Kilavuzu_SON_HALI_16.02_.pdf` — SAÜ resmi kılavuz

---

## Görevler

### B1 — Öncelikli 3 tezi detaylı analiz et

Aşağıdaki tezleri `sau tez format/ornek tez/` klasöründen oku:

- `484495.pdf` (Hoşgör YL 2017, Yakut hoca danışmanlığı)
- `651082.pdf` (Sarıbaş YL 2020, Yakut hoca danışmanlığı)
- `841762.pdf` (Kemah Dr 2023, Yakut hoca danışmanlığı)

Her tez için belgele:

```
1. Bölüm sayısı ve sırası (başlıklar)
2. Özet / Abstract uzunluğu (kelime)
3. Giriş bölümü yapısı (alt başlıklar)
4. Kaynakça formatı — tam örnek (3 kaynak kopyala)
5. Şekil caption stili (Türkçe mi? "Şekil X:" mi?)
6. Tablo caption stili ("Tablo X:" mi? sütun başlıkları büyük mü?)
7. Denklem numaralandırma (sağda mı? (X.Y) formatı mı?)
8. Sayfa yapısı: kenar boşlukları, satır aralığı, font
9. Paragraf başı girintisi var mı?
10. Teşekkür/önsöz stili
```

### B2 — Atıf formatını kesin belgele

Üç tezden atıf örnekleri karşılaştır:

```
484495 atıf örneği 1: [tam kaynakça satırı]
651082 atıf örneği 1: [tam kaynakça satırı]
841762 atıf örneği 1: [tam kaynakça satırı]
```

SAÜ-modifiye IEEE formatı:
```
[N] Soyad, A., Soyad, B., Başlık, Dergi, cilt(sayı), ss, yıl, DOI
```
ile uyuşuyor mu? Fark varsa tam formatı çıkar.

### B3 — Tez Yazım Kılavuzu önemli noktaları

`Tez_Yazim_Kilavuzu_SON_HALI_16.02_.pdf`'ten:
- Sayfa yapısı zorunlulukları (kenar boşlukları)
- Özet uzunluğu sınırları
- AI kullanım beyanı zorunlu mu?
- Etik kurul beyanı şart mı?
- Kaynakça minimum sayısı var mı?

### B4 — Bölüm 1 (Giriş) stili karşılaştır

Mevcut `thesis/01-giris.md`'yi SAÜ örnek giriş bölümleriyle karşılaştır:
- Uzunluk (sayfa/kelime)
- Alt başlık sayısı
- Tablo/şekil giriş bölümünde var mı?
- "Bu çalışmada..." cümle kalıpları

---

## Çıktı Dosyaları

```
docs/thesis-toolkit/sau-thesis-style-guide.md
  — bölüm yapısı, font, sayfa, caption, paragraf kuralları (200+ satır)

docs/thesis-toolkit/sau-citation-format-rules.md
  — tam atıf formatı + 5 örnek + BibTeX karşılığı

docs/thesis-toolkit/sau-giris-stil-analizi.md
  — Giriş bölümü karşılaştırma + mevcut thesis/01-giris.md düzeltme önerileri
```

---

## Kalite Kontrol

- [ ] 3 tezin tümünden en az 2 gerçek kaynakça örneği kopyalandı
- [ ] Atıf formatı tutarsızlıkları (varsa) belgelendi
- [ ] SAÜ kılavuzundaki zorunlu bölümler listelendi
- [ ] AI beyanı sorusu cevaplanmış

---

## Onay Kuralları

**Otomatik:** stil rehberi dosyaları yazılır
**Kemal onayı gerekir:** mevcut thesis/*.md dosyalarında değişiklik YAPMAZ (önerir)

---

*Agent B | SAÜ Stil Analizi | model: sonnet | 2026-05-21*
