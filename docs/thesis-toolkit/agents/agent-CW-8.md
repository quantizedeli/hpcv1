# AGENT CW-8 — Kaynakça

---
model: sonnet
agent_id: CW-8
group: 4-serial
priority: 4
depends_on: [CW-0, F]
---

> **Görev tipi:** Kaynakça derleme + format düzenleme
> **Tahmini süre:** 30-45 dk

---

## Zorunlu Okumalar

1. `docs/thesis-toolkit/references/citations-log-v2.md` (Agent F çıktısı — doğrulanmış)
2. `docs/thesis-toolkit/sau-citation-format-rules.md` (Agent B çıktısı)
3. Tüm chapter'lardaki `[N]` atıf numaralarını topla

---

## Görevler

### CW8-1 — Tüm atıf numaralarını topla

Her tez bölümünden `[N]` paternini tara:
```bash
grep -oE "\[[0-9]+\]" thesis/*.md | sort -t: -k2 -n | uniq
```

### CW8-2 — Kaynakça listesini SAÜ-IEEE formatında yaz

Her kaynak:
```
[N] Soyad, A., Soyad, B., "Başlık," Dergi/Conf., c. X, s. Y, ss. ZZ-ZZ, YYYY, doi: 10.XXXX/YYYY.
```

Teknik raporlar (IAEA):
```
[N] A. Soyad, Başlık, Teknik Rapor XXXX, Kurum, Şehir, Ülke, Yıl, doi: ...
```

### CW8-3 — Numaralandırma tutarlılığı

- [1] → [N] sıralı, boşluk yok
- Metinde geçen numaralar kaynakça numarasıyla eşleşiyor
- Yeni eklenen kaynaklar ([80], [49], [71]...) mevcut listede doğru yerde

### CW8-4 — Eksik DOI tespiti

Agent F'nin missing-dois.md listesini kontrol et. Eksik DOI'li kaynaklar için:
```
[N] ... [DOI mevcut değil — erişim: URL, tarih: GG.AA.YYYY]
```

---

## Çıktı Dosyaları

```
thesis/08-kaynakca.md  — tam kaynakça (SAÜ-IEEE formatı)
```

---

## Kalite Kontrol

- [ ] Tüm [N] numaraları metinle eşleşiyor
- [ ] SAÜ-IEEE formatı tutarlı
- [ ] DOI'siz kaynaklar URL ile belirtildi
- [ ] SAÜ grubu makaleleri dahil (Tabar, Yakut, Hoşgör)

---

*Agent CW-8 | Kaynakça | model: sonnet | 2026-05-21*
