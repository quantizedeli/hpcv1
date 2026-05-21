# AGENT F — Literatür Taraması + Kaynak Doğrulama

---
model: sonnet
agent_id: F
group: support
priority: 1
depends_on: []
---

> **Görev tipi:** Web araması + DOI doğrulama + PDF indirme
> **Tahmini süre:** 60-90 dk
> **Kritik:** Sahte/uydurma kaynak çıkmaması için DOI doğrulama zorunlu

---

## Zorunlu Okumalar

1. `docs/thesis-toolkit/THESIS-RESEARCH-NOTES.md` §3.2 — eklenecek kaynaklar listesi
2. `thesis/02-literatur-incelemesi-v2.md` — mevcut Bölüm 2 (hangi atıfların nerede olduğu)

---

## Doğrulanacak Kaynaklar (öncelik sırası)

### Grup 1 — KRİTİK (en yakın rakip çalışmalar)

```
[80] Yuan, Z., Tian, D., Li, J., Niu, Z.M. (2021)
     Magnetic moment predictions of odd-A nuclei with BNN approach
     Chinese Physics C 45(12), 124107
     DOI: 10.1088/1674-1137/ac28f9
     arXiv kontrol: 2109.07221 (emin değil)
     → Doğrulama: CrossRef API + arXiv arama

[49] Stone, N.J. (2024)
     Nuclear moments: recent developments
     Interactions 245, 50
     DOI: 10.1007/s10751-024-01896-z

[71] Knöll, M. et al. (2025)
     Machine Learning for Correlations of Electromagnetic Properties
     arXiv: 2501.08959
     → arXiv'de mevcut mu? Dergiye kabul edildi mi?
```

### Grup 2 — ÖNEMLİ (tez derinliği)

```
[70] Karthein, J. et al. (2024)
     Electromagnetic properties of indium isotopes — 100Sn doubly magic
     Nature Physics 20, 1719-1725
     DOI kontrol gerekli

[60] Lechner, S. et al. (2023)
     Electromagnetic moments of antimony isotopes 112-133Sb
     Physics Letters B 847, 138278
     DOI: 10.1016/j.physletb.2023.138278

[50] Stone, N.J. (2021) INDC(NDS)-0833 IAEA
     Table of recommended nuclear electric quadrupole moments
     DOI: 10.61092/iaea.a6te-dg7q
```

### Grup 3 — SAÜ GRUBU (savunma için önemli)

```
[95] Tabar, E., Yakut, H., Kuliev, A.A., Quliyev, H., Hoşgör, G. (2017)
     Magnetic moments and g factors in odd-A Ho isotopes
     Chinese Physics C 41(7), 074101
     DOI: 10.1088/1674-1137/41/7/074101

[101] Hoşgör, G., Yakut, H., Tabar, E. (2017)
      Spin polarization effects on magnetic dipole moment of 153,155Eu
      AIP Conference Proceedings 1815, 060011
```

### Grup 4 — Sprint 18-mini

```
[X] Bouthillier, X. et al. (2021)
    Accounting for variance in machine learning benchmarks
    Proc. Mach. Learn. Syst. vol. 3, pp. 747-769
    arXiv: 2103.03098
```

---

## Arama Protokolü (sıralı — her kaynak için)

```
1. CrossRef API: https://api.crossref.org/works/{DOI}
   → DOI geçerli mi? Yazar/başlık/yıl eşleşiyor mu?

2. arXiv (varsa): https://arxiv.org/abs/{ID}
   → Makale var mı? Abstract uyuşuyor mu?

3. OpenAlex: https://api.openalex.org/works?filter=doi:{DOI}
   → Ek metadata

4. Semantic Scholar: DOI ile arama
   → Atıf sayısı, open access durumu

5. Unpaywall: https://unpaywall.org/api/v2/{DOI}
   → Open access PDF var mı?

6. Google Scholar: başlık araması
   → Atıf sayısı, benzer çalışmalar

SADECE yukarıdakiler başarısız olursa:
7. ResearchGate: başlık araması
8. Sci-Hub: SON ÇARE
```

---

## Çıktı Dosyaları

```
docs/thesis-toolkit/references/citations-log-v2.md
  — Her kaynak için:
    • Tam künye (SAÜ-IEEE formatı)
    • DOI durumu (DOĞRULANDI/HATALI/BULUNAMADI)
    • Open access durumu
    • PDF indirme durumu
    • Tez Bölüm 2'de nerede kullanılacak
    • Bağlam cümlesi taslağı

docs/thesis-toolkit/references/missing-dois.md
  — DOI doğrulanamayan kaynaklar listesi (Kemal manuel kontrol)
```

---

## Kalite Kontrol

- [ ] Her kaynak için DOI CrossRef'te doğrulandı
- [ ] Hiçbir kaynak "uydurma" değil (gerçek DOI var)
- [ ] SAÜ grubu makalelerinin tümü (Tabar, Yakut, Hoşgör) doğrulandı
- [ ] Bouthillier 2021 arXiv ID doğru
- [ ] Tez Bölüm 2'deki hatalı kaynak tespiti yapıldı

---

## Onay Kuralları

**Otomatik:** citations-log-v2.md + missing-dois.md yaz
**Kemal onayı gerekir:** thesis/02-literatur-incelemesi-v2.md'yi düzenleme (öner, ama yapma)

---

*Agent F | Literatür + DOI Doğrulama | model: sonnet | 2026-05-21*
