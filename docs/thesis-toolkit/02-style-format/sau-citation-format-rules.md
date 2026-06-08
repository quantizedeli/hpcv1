# SAÜ-MODİFİYE IEEE ATIF FORMATI — KURALLAR

> **Üretim:** Agent B — SAÜ Stil Analizi
> **Tarih:** 2026-05-21
> **Kaynak:** Sakarya Üniversitesi Fen Bilimleri Enstitüsü 3 örnek tez analizi (484495, 651082, 841762) + `Tez_Yazim_Kilavuzu_SON_HALI_16.02_.pdf` + bizim `thesis/02-literatur-incelemesi-v2.md` örnekleri.
> **Karar:** `docs/thesis-toolkit/THESIS-PLAN-v2.md` §1.3 — **(a) SAÜ-modifiye IEEE** varsayılan olarak aktif.

---

## 1. Genel kural

```
[N] Soyad1, A., Soyad2, B., …, Makale başlığı (cümle düzeni), Dergi adı, cilt(sayı), sayfa(lar), yıl, DOI.
```

Klasik IEEE'den **dört temel farkı** vardır:

| Özellik | Klasik IEEE | **SAÜ-modifiye IEEE** |
|---|---|---|
| Yazar yazımı | `A. Soyad and B. Soyad` (baş harf önde, "and" bağlacı) | **`Soyad, A., Soyad, B.,`** (soyadı önde, virgül ayraçlı, "and" YOK) |
| Makale başlığı | `"Başlık,"` (tırnak içinde) | **Tırnak yok**, düz metin, sonunda virgül |
| Dergi adı | İtalik kısaltma | **İtalik veya düz** (tez içinde tek tarza sadık kalın) — kısaltma serbest |
| Cilt-sayfa biçimi | `vol. 41, no. 7, pp. 074101–074110` | **`41(7), 074101`** veya **`41, 074101`** — kompakt |

---

## 2. Detaylı alan-alan kural

### 2.1 Sıra numarası `[N]`

- Köşeli parantez içinde, sağdan sonra **tek boşluk**.
- Metin içinde geçiş sırasına göre artan numara.
- Aynı kaynağa tekrar atıfta aynı numara kullanılır.
- Bir cümlede birden fazla kaynağa atıf: `[12], [13]` ya da aralık `[12]–[15]` (en-dash).

### 2.2 Yazar adı

- **Soyad önce**, virgül, **ad baş harfi + nokta**, virgül.
  - Doğru: `Yakut, H.,`
  - Yanlış: `H. Yakut,`
- Çoklu yazar: aynı kalıp art arda. **"and" bağlacı YOK**, son yazardan sonra **virgül**.
  - Doğru: `Tabar, E., Yakut, H., Kuliev, A.A., Quliyev, H., Hoşgör, G.,`
- 6+ yazarda: `et al.` veya Türkçe `ve diğerleri / ve ark.` — örnek tezler `et al.` veya tam liste kullanmış. **Tez içinde tek tarz seçin** (önerim: en fazla 5 yazar yazılır, 6+ için `et al.`).
- Çift adlı yazarlarda nokta arası boşluk YOK: `Kuliev, A.A.` (`A.A.`).

### 2.3 Makale başlığı

- **Tırnak yok.**
- Cümle düzeni: yalnızca ilk harf büyük (Title Case değil, sentence case).
- Sonunda virgül.
- İngilizce makalelerde özel adlar büyük: `Magnetic moments and g-factors in odd-A Ho isotopes,`.
- Türkçe makalelerde: `Manyetik dipol momentlerinin Bayesian sinir ağı ile tahmini,`.

### 2.4 Dergi adı

- **İtalik** (DOCX'te `Italic`, LaTeX'te `\textit{…}`). Bizim tez DOCX hedefli olduğu için Word italik.
- Kısaltma serbest (örn. `Phys. Rev. C` ya da `Physical Review C` — bir tarzda kalın).
- Sonunda virgül.

### 2.5 Cilt, sayı, sayfa

- Kompakt: `41(7), 074101` veya `41, 074101` (tek sayfa makalelerde).
- Sayfa aralığı: en-dash, `1791–1799`.
- Sayı (issue) opsiyonel: `45(12), 124107` veya `45, 124107`.
- Hiçbir alanda "vol." / "no." / "pp." YAZILMAZ (klasik IEEE'den fark).

### 2.6 Yıl

- 4 haneli, virgülden sonra: `, 2021,`.
- Yıl her zaman DOI'den ÖNCE.

### 2.7 DOI

- Format: `DOI: 10.xxxx/yyyy` veya doğrudan `https://doi.org/10.xxxx/yyyy`.
- Cümle sonu noktası DOI'den sonra: `… 2021. DOI: 10.1088/1674-1137/ac28f9.`
- DOI yoksa: URL ya da rapor numarası verilebilir (`INDC(NDS)-0833, IAEA, 2021.`).
- arXiv: `arXiv:2501.08959, 2025.` (DOI tarzında).

---

## 3. Beş resmi örnek (bizim Bölüm 2'den, SAÜ uyumlu)

```
[28] Schmidt, T., Über die magnetischen Momente der Atomkerne,
     Zeitschrift für Physik, 106, 358–361, 1937.

[49] Stone, N.J., Nuclear moments: recent developments,
     Interactions, 245, 50, 2024.
     DOI: 10.1007/s10751-024-01896-z.

[50] Stone, N.J., Table of recommended nuclear electric quadrupole moments,
     INDC(NDS)-0833, IAEA, 2021.
     DOI: 10.61092/iaea.a6te-dg7q.

[80] Yuan, Z., Tian, D., Li, J., Niu, Z.M., Magnetic moment predictions of odd-A
     nuclei with the Bayesian neural network approach,
     Chinese Physics C, 45(12), 124107, 2021.
     DOI: 10.1088/1674-1137/ac28f9.

[95] Tabar, E., Yakut, H., Kuliev, A.A., Quliyev, H., Hoşgör, G.,
     Magnetic moments and g-factors in odd-A Ho isotopes,
     Chinese Physics C, 41(7), 074101, 2017.
     DOI: 10.1088/1674-1137/41/7/074101.

[101] Hoşgör, G., Yakut, H., Tabar, E., Spin polarization effects on
      magnetic dipole moment of ¹⁵³,¹⁵⁵Eu,
      AIP Conference Proceedings, 1815, 060011, 2017.
```

> Not: Örnek tez 484495 (Hoşgör YL 2017) ve 841762 (Kemah Dr 2023) [95] formatını birebir bu kalıpta kullanmıştır. Bu, "Yazar, A., …" sırası ve "and" bağlacı olmaması yönüyle **APA-IEEE hibrit** karakterindedir; resmi IEEE'den ayrılır.

---

## 4. Yaygın hatalar ve kaçınma

| Hata | Doğru |
|---|---|
| `H. Yakut, E. Tabar, "Magnetic moments…",` | `Yakut, H., Tabar, E., Magnetic moments…,` |
| `vol. 41, no. 7, pp. 074101–074110,` | `41(7), 074101,` |
| `"Magnetic moments and g-factors in odd-A Ho isotopes,"` | `Magnetic moments and g-factors in odd-A Ho isotopes,` |
| `Chin. Phys. C 41, 074101 (2017)` | `Chinese Physics C, 41(7), 074101, 2017.` |
| `[80], [49], [70]` ardı ardına (sıra dışı) | Metin akışındaki ilk geçiş sırasına göre numaralayın |
| Türkçe-İngilizce karışık başlık | Makalenin **orijinal dilinde** başlık verin (çevirisiz) |
| DOI eksik | DOI varsa MUTLAKA ekleyin; CrossRef API ile doğrulanmalı (Agent F) |
| `et al.` Türkçe metinde | Türkçe metinde "ve ark." tercih edilir, kaynakçada `et al.` veya tam liste |

---

## 5. BibTeX karşılığı (referans yönetimi için)

Tez DOCX olarak teslim edilecek; BibTeX zorunlu değil. Yine de Mendeley/Zotero için BibTeX'te şu alanları doldurun, çıktıyı yukarıdaki forma uyacak biçimde manuel düzenleyin:

```bibtex
@article{Yuan2021_MM,
  author  = {Yuan, Z. and Tian, D. and Li, J. and Niu, Z.M.},
  title   = {Magnetic moment predictions of odd-A nuclei with the Bayesian neural network approach},
  journal = {Chinese Physics C},
  volume  = {45},
  number  = {12},
  pages   = {124107},
  year    = {2021},
  doi     = {10.1088/1674-1137/ac28f9}
}
```

Bu BibTeX, yukarıdaki SAÜ-modifiye IEEE örneği [80] ile birebir eşleşir.

---

## 6. Metin içi atıf örnekleri (in-text)

- Tek kaynak: `… göstermektedir [80].`
- İki bitişik kaynak: `… raporlanmıştır [80], [95].`
- Aralık (3+ ardışık): `… modellenmiştir [12]–[15].`
- Yazar adıyla cümle başı: `Yuan ve ark. [80] tek-A çekirdeklerde…`
- Birden fazla yazara grup atıfta: `Bohr ve Mottelson [31], [32]…`
- Sayfa numarası gerekli durumda (kitap): `[31, s. 542]`.

Cümle sonu noktası **atıftan sonra** gelir: `… modellenmiştir [80].`

---

## 7. Bu teze somut uygulama notu

1. **`thesis/02-literatur-incelemesi-v2.md` kaynakça bölümü zaten bu formattadır** — yeniden formatlama gerekmez.
2. **Bölüm 1 `thesis/01-giris.md`** atıfları aynı kaynak numaralandırmasını kullanır; tutarlılık Agent COORDINATOR tarafından doğrulanacak.
3. **Agent F (literatür doğrulama)** her DOI'yi CrossRef API ile kontrol edecek ve formatı bu kurallara göre denetleyecek.
4. **Agent I (DOCX fill)** referans listesini Word'e yapıştırırken **italik dergi adı** ve **en-dash sayfa aralığı** korunmalı.
5. **Kaynak sayısı:** SAÜ kılavuzunda minimum yok; doktora için 80+ önerilir. Bizim listemizde 100+ hedeflenmektedir.

---

## 8. Sonsöz — kullanım uyarısı

Bu format **SAÜ-modifiye IEEE** olarak isimlendirilmiştir; klasik IEEE'yi bekleyen jüri üyesi olursa Hakan hocadan tek format için yazılı onay alın. `HAKAN-HOCA-SORULAR.md` §3'te bu sorulmaktadır.

Hoca cevabı geldikten sonra format değişirse: `THESIS-PLAN-v2.md` §1.3 (b)'ye geç, 30 dk'lık reformat scripti çalıştır.

---

*Agent B çıktısı — Atıf format kuralları v1.0 | 2026-05-21*
*Tüm Chapter Writer agent'ları (CW-0..CW-9) ve Agent F bu dosyaya uymakla yükümlüdür.*
