# Bulunamayan Kaynaklar — beta2-refs

> ✅ **GÜNCELLEME (2026-06-04): Raman 2001 BULUNDU.** Kemal tam-metni temin etti →
> `docs/research/raman2001.{pdf,md}`. Değer-değer doğrulama tamam (`beta2-source-verification-SONUC.md`
> §4-EK2): aaa2 β₂ = (Z−1,N−1) çift-çift Raman deneysel β₂'si (medyan |fark|=0.0023). Aşağıdaki kayıt arşiv.

| Konu | Kaynak | DOI | Neden gerekli | Denenen yöntemler |
|------|--------|-----|---------------|-------------------|
| B(E2) ve β₂ tabloları — deneysel, çift-çift | Raman, Nestor, Tikkanen (2001). "Transition probability from the ground to the first-excited 2+ state of even-even nuclides", Atomic Data and Nuclear Data Tables 78, 1-128. | 10.1006/adnd.2001.0858 | aaa2.txt Beta_2 sütununun deneysel veri provenance dogrulamasi; Pritychenko 2016 ile karsilastirma | (1) Unpaywall API: is_oa=False, best_oa_location=None. (2) Europe PMC REST: eslesme yok. (3) OSTI.gov API: eslesme yok. (4) OpenAlex DOI lookup: oa_status=closed, pdf_url=None. Elsevier ADNDT — abonelik gerektirir. Kullanici manuel yukleyene kadar bekleniyor. |

## Raman künye detayı (2026-06-04, Kemal "bulamadim, DOI ver")

- **2001 (aranılan):** S. Raman, C.W. Nestor Jr., P. Tikkanen, *"Transition probability from the ground
  to the first-excited 2+ state of even-even nuclides"*, **ADNDT 78(1), 1-128 (2001).** DOI: **10.1006/adnd.2001.0858**.
  ScienceDirect: https://doi.org/10.1006/adnd.2001.0858
- **1987 (daha ünlü, ön sürüm):** S. Raman, C.H. Malarkey, W.T. Milner, C.W. Nestor Jr., P.H. Stelson,
  aynı başlık, **ADNDT 36, 1-96 (1987).** DOI: **10.1016/0092-640X(87)90016-7**.
- Düz "Raman 2001" araması gömülü kalır → **başlıkla** ara: "Transition probability ground first-excited 2+ even-even Raman".

### ⚠️ Provenance uyarısı (kritik)
Raman/Pritychenko **YALNIZCA çift-çift** çekirdek tablolarıdır. aaa2.txt **tamamen odd-odd** → bu tablolarda
satır YOK. Raman temin edilse bile odd-odd β₂'yi DOĞRUDAN vermez; sadece çift-çift komşu üzerinden dolaylı
doğrulama. aaa2 odd-odd β₂ kaynağı muhtemelen: (a) komşu çift-çift B(E2)-β₂ ataması, (b) ENSDF/NUDAT adopted
deformasyon, (c) belirli teorik/sistematik derleme. Kesin künye = derleyici (Ahmet/Hakan) teyidi.

### Ücretsiz alternatifler (paywall yok)
- **Pritychenko 2016** (arXiv:1312.5975) — indirildi; Raman'ı süperseder + β₂ (çift-çift).
- **NNDC/BNL:** https://www.nndc.bnl.gov (ENSDF tabanlı B(E2) + adopted deformasyon; odd-odd dahil sorgu).
- **IAEA Livechart:** https://www-nds.iaea.org/relnsd/vcharthtml/VChartHTML.html
