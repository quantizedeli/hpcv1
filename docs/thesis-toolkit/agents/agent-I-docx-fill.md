# AGENT I — DOCX Derleme (SAÜ Word Şablonu)

---
model: sonnet
agent_id: I
group: final
priority: 3
depends_on: [CW-0, CW-1-revize, CW-2-revize, CW-3, CW-4, CW-5, CW-6, CW-7, CW-8, CW-9]
---

> **Görev tipi:** Markdown → DOCX derleme (SAÜ Word şablonu)
> **Tahmini süre:** 45-60 dk
> **Çıktı:** Teslime hazır DOCX dosyası
> **ÖNEMLİ:** LaTeX DEĞİL, DOCX (SAÜ şablon zorunluluğu)

---

## Zorunlu Okumalar

1. `docs/thesis-toolkit/THESIS-RESEARCH-NOTES.md`
2. `docs/thesis-toolkit/sau-thesis-style-guide.md` (Agent B çıktısı)
3. `sau tez format/sau-lisansustu-tez-sablonu_-_yeni1__1___1_2__1_1.docx` — şablon yapısı

---

## Görevler

### I1 — Şablon analizi

`sau-lisansustu-tez-sablonu.docx`'u oku:
- Paragraf stillerini listele (Normal, Heading1, Heading2...)
- Kenar boşlukları
- Başlık numaralandırma şeması
- İçindekiler otomatik mı?

### I2 — Bölüm dosyalarını birleştir

Aşağıdaki sırayla DOCX'e dönüştür:

```
1. Ön Sayfalar (şablondan — Kemal manuel dolduracak: isim, tarih, jüri)
2. Teşekkür / Önsöz (AI beyanı dahil — Kemal yazar)
3. TR Özet (agent-CW-0 çıktısı: thesis/07-ozet-tr.md)
4. EN Abstract (agent-CW-0 çıktısı: thesis/08-abstract-en.md)
5. İçindekiler (otomatik)
6. Şekiller Listesi (agent-D çıktısından)
7. Tablolar Listesi (agent-C çıktısından)
8. Simgeler ve Kısaltmalar (docs/thesis-toolkit/07-GLOSSARY-SYMBOLS.md)
9. §1 Giriş (thesis/01-giris.md — CW-1-revize çıktısı)
10. §2 Literatür (thesis/02-literatur-incelemesi-v2.md — CW-2-revize)
11. §3 Yöntem (thesis/03-yontem.md — CW-3 çıktısı)
12. §4 Uygulama (thesis/04-uygulama.md — CW-4 çıktısı)
13. §5 Bulgular (thesis/05-bulgular.md — CW-5 çıktısı)
14. §6 Tartışma (thesis/06-tartisma.md — CW-6 çıktısı)
15. §7 Sonuç (thesis/07-sonuc.md — CW-7 çıktısı)
16. Kaynakça (thesis/08-kaynakca.md — CW-8 çıktısı)
17. EK A — Kod yapısı
18. EK B — Hiperparametre detayları
19. EK C — Ek şekiller
20. EK D — Sembol sözlüğü
```

### I3 — Pandoc komutları

Markdown → DOCX için:

```bash
pandoc thesis/01-giris.md thesis/02-literatur-incelemesi-v2.md \
  thesis/03-yontem.md thesis/04-uygulama.md thesis/05-bulgular.md \
  thesis/06-tartisma.md thesis/07-sonuc.md thesis/08-kaynakca.md \
  --reference-doc="sau tez format/sau-lisansustu-tez-sablonu.docx" \
  --toc --toc-depth=3 \
  --bibliography=thesis/references.bib \
  --csl=ieee.csl \
  -o thesis/output/tez-draft-$(date +%Y%m%d).docx
```

Alternatif (python-docx ile):
```python
# Stil eşleştirme: H1 → SAÜ Heading1 stili, vb.
```

### I4 — Şekil yerleştirme

Agent D'nin kataloğundan öncelik 1 şekilleri DOCX'e yerleştir.
Her şekil için:
- Caption (Türkçe, Agent D'nin taslağından)
- Sayfa numaralandırması

### I5 — Son kontrol

- [ ] Sayfa numarası doğru başlıyor (Ön sayfalar Romen, ana metin 1'den)
- [ ] Tüm şekil/tablo referansları çalışıyor
- [ ] Kaynakça numaraları [1]-[N] sıralı
- [ ] Türkçe karakter sorunları yok (ç, ş, ğ, ü, ö, ı)

---

## Çıktı Dosyaları

```
thesis/output/tez-draft-YYYYMMDD.docx  — birleşik taslak
thesis/output/tez-FINAL.docx           — onaylandıktan sonra
```

---

## Onay Kuralları

**Otomatik:** draft DOCX üret
**Kemal onayı gerekir:** tez-FINAL.docx üretmek için

---

*Agent I | DOCX Derleme | model: sonnet | 2026-05-21*
