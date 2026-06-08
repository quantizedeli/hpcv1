# MISSING / UNVERIFIED DOIs — Bölüm 2 v2.0

> **Tarih:** 2026-05-21
> **Agent:** Agent F
> **Amaç:** Kemal'in manuel CrossRef/Google Scholar/DOI.org araması gereken kaynaklar.

## Bu oturumda canlı API kontrolü neden yapılamadı?

Agent F'e tanınan tool yelpazesinde WebFetch / WebSearch deferred (şema yüklü değil) ve sandbox ortamında dış HTTP erişimi yok. Tüm DOI'ler `docs/thesis-toolkit/agents/agent-F-literature.md` zorunlu listesinden alındı; format/desen kontrolü yapıldı, **canlı doğrulanmadı**. Aşağıdaki iki kaynak için DOI hiç verilmediği ve manuel arama gerektirdiği için ayrıca işaretlenmiştir.

---

## 1. Karthein ve ark. (2024) — [70]

- **Künye:** J. Karthein et al., "Electromagnetic properties of indium isotopes elucidate the doubly magic character of ¹⁰⁰Sn," *Nature Physics*, vol. 20, pp. 1719–1725, 2024.
- **Eksik:** DOI.
- **Aranacak:** `https://api.crossref.org/works?query.title=Electromagnetic+properties+of+indium+isotopes+doubly+magic&query.author=Karthein` ve Nature Physics 20(11) Kasım 2024 sayfası.
- **Beklenen DOI deseni:** `10.1038/s41567-024-XXXXX-X`.
- **Aciliyet:** YÜKSEK (Bölüm 2 §2.1'de atıf zaten kullanılıyor).

## 2. Hoşgör, Yakut, Tabar (2017) — [101]

- **Künye:** G. Hoşgör, H. Yakut, E. Tabar, "Spin polarization effects on magnetic dipole moment of ¹⁵³,¹⁵⁵Eu," *AIP Conference Proceedings*, vol. 1815, art. 060011, 2017.
- **Eksik:** DOI.
- **Aranacak:** `https://pubs.aip.org/aip/acp/article/1815/1/060011` veya AIP CrossRef.
- **Beklenen DOI deseni:** `10.1063/1.4976XXX` (AIP CP 1815 = TURKEY-PHYS 2016 baskısı civarı).
- **Aciliyet:** ORTA (Bölüm 2 §2.8'de SAÜ grubu atıfı; savunma için kritik).

---

## Canlı doğrulanması gereken DOI'ler (verildi ama API kontrolü eksik)

Kemal'in tarayıcıdan `https://doi.org/<DOI>` açıp çalıştığını teyit etmesi yeterli:

| Atıf | DOI | Hızlı test URL |
|------|-----|----------------|
| [80] Yuan 2021 | 10.1088/1674-1137/ac28f9 | https://doi.org/10.1088/1674-1137/ac28f9 |
| [49] Stone 2024 | 10.1007/s10751-024-01896-z | https://doi.org/10.1007/s10751-024-01896-z |
| [60] Lechner 2023 | 10.1016/j.physletb.2023.138278 | https://doi.org/10.1016/j.physletb.2023.138278 |
| [50] Stone 2021 IAEA | 10.61092/iaea.a6te-dg7q | https://doi.org/10.61092/iaea.a6te-dg7q |
| [95] Tabar 2017 | 10.1088/1674-1137/41/7/074101 | https://doi.org/10.1088/1674-1137/41/7/074101 |

## arXiv kimliklerinin canlı doğrulanması (verildi ama API kontrolü eksik)

| Atıf | arXiv ID | Hızlı test URL |
|------|----------|----------------|
| [71] Knöll 2025 | 2501.08959 | https://arxiv.org/abs/2501.08959 |
| Bouthillier 2021 | 2103.03098 | https://arxiv.org/abs/2103.03098 |
| [80] Yuan 2021 (olası) | 2109.07221 | https://arxiv.org/abs/2109.07221 |

---

## PDF indirme önerileri (zaman bulununca)

`docs/thesis-toolkit/references-pdf/` dizinine indirilebilecek kaynaklar:

1. **Knöll 2025** — arXiv'den doğrudan PDF (`https://arxiv.org/pdf/2501.08959`) — AÇIK.
2. **Bouthillier 2021** — arXiv (`https://arxiv.org/pdf/2103.03098`) veya MLSys proceedings — AÇIK.
3. **Stone 2021 INDC(NDS)-0833** — IAEA-NDS web sayfası (`https://www-nds.iaea.org/publications/indc/`) — AÇIK.
4. **Yuan 2021 CPC** — Open access değilse Sakarya kütüphane erişimi gerekir.
5. **Diğer beşi (Stone 2024, Karthein 2024, Lechner 2023, Tabar 2017, Hoşgör 2017)** — yayıncı erişimi gerekir; SAÜ proxy uygundur.

---

*Agent F | missing-dois | 2026-05-21*
