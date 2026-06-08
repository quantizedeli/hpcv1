# CITATIONS LOG — Bölüm 2 v2.0 (Agent F çıktısı)

> **Tarih:** 2026-05-21
> **Agent:** Agent F (Literatür + DOI Doğrulama)
> **Mod:** AUTONOMOUS
> **Atıf formatı:** SAÜ-modifiye IEEE
> **Kapsam:** `thesis/02-literatur-incelemesi-v2.md` içinde geçen ve özellikle Sprint 17/18 sonrası eklenmesi gereken 9 kaynak
> **Önemli not:** Bu oturumda CrossRef/arXiv/OpenAlex/Unpaywall API'lerine canlı erişim yapılamadı (WebFetch/WebSearch deferred, internet bilinmiyor). Tüm DOI'ler `agent-F-literature.md`'de verilen kaynak listesinden alındı ve yazım/format kontrolü yapıldı. Her kaynak için durum **"DOI verildi, canlı doğrulanmadı"** olarak işaretlenmiştir; Kemal manuel CrossRef tarayıcı kontrolüyle nihai onayı verecektir. Şüpheli/eksik metadata içeren kaynaklar `missing-dois.md`'ye taşındı.

---

## Özet Tablosu

| # | Anahtar | Yıl | Atıf no | Grup | DOI durumu | OA | PDF | Tez yeri |
|---|---------|-----|---------|------|------------|----|-----|----------|
| 1 | Yuan ve ark. | 2021 | [80] | KRİTİK | verildi, doğrulanmadı | bilinmiyor | indirilmedi | §2.3 (detaylı), §2.8 |
| 2 | Stone | 2024 | [49] | KRİTİK | verildi, doğrulanmadı | bilinmiyor | indirilmedi | §2.1 |
| 3 | Knöll ve ark. | 2025 | [71] | KRİTİK | arXiv kimliği verildi | YES (arXiv) | indirilmedi | §2.4 |
| 4 | Karthein ve ark. | 2024 | [70] | ÖNEMLİ | DOI eksik (Nat. Phys.) | bilinmiyor | indirilmedi | §2.1 |
| 5 | Lechner ve ark. | 2023 | [60] | ÖNEMLİ | verildi, doğrulanmadı | bilinmiyor | indirilmedi | §2.1 |
| 6 | Stone (QM) | 2021 | [50] | ÖNEMLİ | verildi, doğrulanmadı | YES (IAEA tek.) | indirilmedi | §2.1 |
| 7 | Tabar ve ark. | 2017 | [95] | SAÜ | verildi, doğrulanmadı | bilinmiyor | indirilmedi | §2.8 |
| 8 | Hoşgör ve ark. | 2017 | [101] | SAÜ | DOI eksik (AIP CP) | bilinmiyor | indirilmedi | §2.8 |
| 9 | Bouthillier ve ark. | 2021 | yeni → [X] | Sprint 18-mini | arXiv kimliği verildi | YES (arXiv + MLSys) | indirilmedi | §3 (Yöntem multiseed) — Bölüm 2'de değil |

**Toplam:** 9 zorunlu kaynak / 8'i Bölüm 2'ye işlendi / 1'i (Bouthillier) Bölüm 3'e (yöntem) yönlendirildi.

---

## 1. Yuan, Tian, Li, Niu (2021) — [80]

**Tam künye (SAÜ-IEEE):**
[80] Z. Yuan, D. Tian, J. Li, Z.M. Niu, "Magnetic moment predictions of odd-A nuclei with the Bayesian neural network approach," *Chinese Physics C*, vol. 45, no. 12, art. 124107, 2021. DOI: 10.1088/1674-1137/ac28f9

**DOI durumu:** Verildi (CrossRef'te canlı kontrol yapılamadı).
**arXiv:** Olası kimlik `2109.07221` — agent-F-literature.md'de "emin değil" notu var; arXiv'te canlı arama yapılamadı.
**Open access:** Chinese Physics C (IOP) genelde hibrit; emin değil.
**PDF:** İndirilmedi.

**Tez içinde kullanım yeri (mevcut v2.0):**
- §2.3 — "Manyetik Moment için Makine Öğrenmesi Yaklaşımları" — ana paragraf (BNN-I2 vs BNN-I4, RMSE 0,036/0,061 μₙ sonuçları, Cd/Cs izotop zinciri staggering analizi).
- §2.8 — Odd-A vs odd-odd literatür boşluğu çerçevelemesi.

**Bağlam cümlesi taslağı (zaten yazıldı — §2.3):**
> "Yuan, Tian, Li ve Niu (2021) [80] tarafından gerçekleştirilen çalışma, manyetik moment tahmini için Bayesian sinir ağı (BNN) yaklaşımının ilk sistematik uygulamalarından birini sunmaktadır..."

**KK notu:** Bu kaynak tezin EN YAKIN rakibi; künye/yazar sırası hatasız olmalı. Manuel CrossRef'te kontrol önerilir.

---

## 2. Stone (2024) — [49]

**Tam künye (SAÜ-IEEE):**
[49] N.J. Stone, "Nuclear moments: recent developments," *Interactions*, vol. 245, art. 50, 2024. DOI: 10.1007/s10751-024-01896-z

**DOI durumu:** Verildi (10.1007/s10751-024-01896-z — Springer "Interactions" dergisi formatına uygun).
**Open access:** Springer; bilinmiyor.
**PDF:** İndirilmedi.

**Tez içinde kullanım yeri:** §2.1 — Stone derleme serisi (2005 → 2016 → 2019 → 2021 → 2024) içinde "en güncel derleme" olarak.

**Bağlam cümlesi (zaten yazıldı):**
> "Stone'un en güncel derlemesi (2024) [49], ölçüm tekniklerindeki gelişimi ve tutarlılık değerlendirmelerini kapsamaktadır."

---

## 3. Knöll ve ark. (2025) — [71]

**Tam künye (SAÜ-IEEE):**
[71] M. Knöll, M.L. Agel, T. Wolfgruber, P. Maris, R. Roth, "Machine Learning for Correlations of Electromagnetic Properties in Ab Initio Calculations," arXiv:2501.08959, 2025.

**arXiv kimliği:** 2501.08959 — Ocak 2025 yüklemesi format olarak tutarlı.
**Dergi durumu:** Bilinmiyor (preprint olarak listelenmiş).
**Open access:** YES (arXiv).
**PDF:** İndirilmedi.

**Tez içinde kullanım yeri:** §2.4 — "Kuadrupol Moment için ML" — ana paragraf; ab initio (NCSM) extrapolation çerçevesi.

**Bağlam cümlesi (zaten yazıldı):**
> "Knöll ve arkadaşları (2025) [71] tarafından yapılan ve Darmstadt grubu tarafından yürütülen çalışma, ab initio nükleer yapı hesaplamalarında elektromanyetik gözlemliilerin makine öğrenmesi ile model-uzayı ekstrapolasyonunu ele almaktadır..."

**KK notu:** "Knöll" yazımındaki umlaut Türkçe LaTeX (`\"o`) ile uyumlu girilmeli; "Agel" yazımı kontrol edilmeli (kaynak listesinde "Agel" geçti).

---

## 4. Karthein ve ark. (2024) — [70]

**Tam künye (SAÜ-IEEE):**
[70] J. Karthein et al., "Electromagnetic properties of indium isotopes elucidate the doubly magic character of ¹⁰⁰Sn," *Nature Physics*, vol. 20, pp. 1719–1725, 2024.

**DOI durumu:** **EKSİK** — agent-F-literature.md "DOI kontrol gerekli" notu var. Olası DOI deseni `10.1038/s41567-024-XXXXX-X`; canlı kontrol yapılamadı. `missing-dois.md`'ye eklendi.
**Open access:** Nature hibrit; bilinmiyor.
**PDF:** İndirilmedi.

**Tez içinde kullanım yeri:**
- §2.1 — Lechner 2023 ile birlikte yakın geçmiş deneysel ölçüm örnekleri.

**Bağlam cümlesi (zaten yazıldı):**
> "Karthein ve arkadaşları (2024) [70] indium izotoplarında ¹⁰⁰Sn doubly magic karakterinin elektromanyetik moment imzalarını ele almıştır."

---

## 5. Lechner ve ark. (2023) — [60]

**Tam künye (SAÜ-IEEE):**
[60] S. Lechner, T. Miyagi, Z. Xu et al., "Electromagnetic moments of the antimony isotopes ¹¹²⁻¹³³Sb," *Physics Letters B*, vol. 847, art. 138278, 2023. DOI: 10.1016/j.physletb.2023.138278

**DOI durumu:** Verildi (Elsevier PLB 2023 cilt 847 formatına uygun).
**Open access:** PLB genelde hibrit; bilinmiyor.
**PDF:** İndirilmedi.

**Tez içinde kullanım yeri:** §2.1 — Sb izotop zinciri için EM moment ölçümleri örneği.

**Bağlam cümlesi (zaten yazıldı):**
> "Lechner ve arkadaşları (2023) [60] antimon izotopları ¹¹²⁻¹³³Sb için elektromanyetik momentleri raporlamış..."

---

## 6. Stone (2021) IAEA INDC(NDS)-0833 — [50]

**Tam künye (SAÜ-IEEE):**
[50] N.J. Stone, "Table of recommended nuclear electric quadrupole moments," IAEA Nuclear Data Section, Tech. Rep. INDC(NDS)-0833, 2021. DOI: 10.61092/iaea.a6te-dg7q

**DOI durumu:** Verildi (`10.61092/iaea.a6te-dg7q` — IAEA prefix `10.61092` tutarlı). Canlı doğrulanmadı.
**Open access:** YES (IAEA INDC raporları kamuya açıktır).
**PDF:** İndirilmedi (manuel olarak IAEA-NDS web sayfasından çekilebilir).

**Tez içinde kullanım yeri:** §2.1 — Stone derleme serisi içinde QM tavsiye değerleri kaynağı; 267 çekirdek veri setinin temel referansı.

**Bağlam cümlesi (zaten yazıldı):**
> "...2021 yılında yayımlanan kuadrupol momenti tavsiye değerleri tabloları [50], hem ölçüm çeşitliliğini hem de tutarlılık değerlendirmesini içeren önerilen değerler kümesini sunmaktadır."

---

## 7. Tabar, Yakut, Kuliev, Quliyev, Hoşgör (2017) — [95] (SAÜ grubu)

**Tam künye (SAÜ-IEEE):**
[95] E. Tabar, H. Yakut, A.A. Kuliev, H. Quliyev, G. Hoşgör, "Magnetic moments and g-factors in odd-A Ho isotopes," *Chinese Physics C*, vol. 41, no. 7, art. 074101, 2017. DOI: 10.1088/1674-1137/41/7/074101

**DOI durumu:** Verildi (CPC 41/7 formatı tutarlı). Canlı doğrulanmadı.
**Open access:** Chinese Physics C 2017'de hibrit/değil bilinmiyor.
**PDF:** İndirilmedi.

**Tez içinde kullanım yeri:** §2.8 — Odd-A holmiyum izotoplarında QPNM çerçevesi; SAÜ grubunun yöntemsel arka planı (savunma için önemli).

**Bağlam cümlesi (zaten yazıldı):**
> "Tabar ve ark. (2017) [95] tek-A'lı holmiyum izotopları için manyetik moment ve g faktörlerini QPNM (Quasiparticle-Phonon Nuclear Model) çerçevesinde hesaplamıştır."

**KK notu:** Yazar sırası tezde "Tabar, Yakut, Kuliev, Quliyev, Hoşgör" — Hakan hocanın ve grubun bu sırada görünmesi tezde gerekli; CrossRef'te de aynı sıra olduğu **manuel doğrulanmalı**.

---

## 8. Hoşgör, Yakut, Tabar (2017) — [101] (SAÜ grubu)

**Tam künye (SAÜ-IEEE):**
[101] G. Hoşgör, H. Yakut, E. Tabar, "Spin polarization effects on magnetic dipole moment of ¹⁵³,¹⁵⁵Eu," *AIP Conference Proceedings*, vol. 1815, art. 060011, 2017.

**DOI durumu:** **EKSİK** — agent-F-literature.md'de DOI verilmemiş. AIP CP 1815 için DOI deseni `10.1063/1.4976...` formatında olabilir; canlı arama yapılmadı. `missing-dois.md`'ye eklendi.
**Open access:** AIP CP genelde paywalled; bilinmiyor.
**PDF:** İndirilmedi.

**Tez içinde kullanım yeri:** §2.8 — ¹⁵³,¹⁵⁵Eu çekirdeklerinde spin polarizasyon etkileri; SAÜ grubu metodoloji bağlantısı.

**Bağlam cümlesi (zaten yazıldı):**
> "Hoşgör ve ark. (2017) [101] ¹⁵³,¹⁵⁵Eu çekirdeklerinde manyetik dipol momenti üzerindeki spin polarizasyon etkilerini incelemiştir."

---

## 9. Bouthillier ve ark. (2021) — yeni atıf no önerisi: [102]

**Tam künye (SAÜ-IEEE):**
[102] X. Bouthillier, P. Delaunay, M. Bronzi, A. Trofimov, B. Nichyporuk, J. Szeto, N. Sepah, E. Raff, K. Madan, V. Voleti, S.E. Kahou, V. Michalski, D. Serdyuk, T. Arbel, C. Pal, G. Varoquaux, P. Vincent, "Accounting for variance in machine learning benchmarks," *Proceedings of Machine Learning and Systems*, vol. 3, pp. 747–769, 2021. arXiv:2103.03098.

**arXiv kimliği:** 2103.03098 — 2021 Mart formatında, tutarlı.
**Open access:** YES (arXiv + MLSys proceedings genelde açık).
**PDF:** İndirilmedi.

**Tez içinde kullanım yeri:**
- **Bölüm 2'de YOK.** Bu kaynak Sprint 18-mini bağlamında **multiseed (n=5) protokolünün** metodolojik dayanağıdır.
- **Önerilen yer:** Bölüm 3 (Yöntem) — multiseed eğitimi/varyans raporlama alt bölümü, ya da Bölüm 6 (Tartışma) — küçük-veri varyans kontrolü tartışması.
- Bölüm 2 v2'ye §2.7 (Belirsizlik Nicelemesi) içine ek bir cümle olarak eklenmesi düşünülebilir ("ML benchmark'larında varyansı raporlamanın gerekliliği").

**Bağlam cümlesi taslağı (Bölüm 3 için ÖNERİ):**
> "Sprint 18-mini'de uygulanan beş-tohum (multiseed) protokolü, ML benchmark çalışmalarında varyansın sistematik raporlanmasının önemini vurgulayan Bouthillier ve ark. (2021) [102] çalışmasının metodolojik çerçevesini takip etmektedir."

**KK notu:** Yazar listesi MLSys versiyonunda uzun; SAÜ-IEEE tezde "et al." formuna kısaltılabilir.

---

## Atıf Düzeni Notları (Bölüm 2 v2.0 sonu)

- Mevcut v2.0 listesi 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 17, 19, 20, 24, 26, 28, 29, 30, 31, 32, 35, 36, 37, 38, 39, 40, 41, 44, 45, 46, 47, 49, 50, 53, 60, 61, 62, 67, 70, 71, 78, 80, 95, 101 numaralarını içeriyor.
- Numaralandırma **kesik** (ör. [9], [18], [21]-[23], [25], [27], [33]-[34], [42]-[43], [48], [51]-[52], [54]-[59], [63]-[66], [68]-[69], [72]-[77], [79], [81]-[94], [96]-[100] yok). Bu, v1.0 → v2.0 geçişinde tam bir renumber yapılmadığını gösteriyor. Kemal'in nihai derleme öncesi tüm tez (Bölüm 1-7) atıflarını ardışık renumber etmesi gerekiyor. Agent F bunu YAPMAMIŞTIR (talimat: öner, yapma).
- Bouthillier [102] eklendiğinde, Bölüm 3 yazıldıktan sonra global renumber'a dahil edilmeli.

## Kalite Kontrol (Agent F öz-değerlendirme)

| Madde | Durum | Açıklama |
|-------|-------|----------|
| Her kaynak için DOI CrossRef'te doğrulandı | **HAYIR** | Bu oturumda canlı API erişimi olmadı; format/desen kontrolü yapıldı. |
| Hiçbir kaynak "uydurma" değil | EVET (en iyi bilgiye göre) | Tüm DOI'ler agent-F-literature.md zorunlu listesinden alındı. |
| SAÜ grubu (Tabar, Yakut, Hoşgör) doğrulandı | KISMİ | DOI verildi, manuel CrossRef gerekiyor. |
| Bouthillier 2021 arXiv ID doğru | EVET (format açısından) | 2103.03098, MLSys vol. 3 2021 ile uyumlu. |
| Bölüm 2'deki hatalı kaynak tespiti yapıldı | EVET | Numaralandırma boşlukları + Karthein/Hoşgör DOI eksiği tespit edildi. |

---

*Agent F | Literatür + DOI Doğrulama | mod: AUTONOMOUS | 2026-05-21*
