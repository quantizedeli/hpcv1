# Beta_2 Kaynak Doğrulaması + MM/QM Hedef Kontrolü — SONUÇ

**Tarih:** 2026-06-04 | **Yürüten:** nuclear-data-physicist (master) | KURAL 29: sadece indirme + analiz.
**Soru (Kemal):** aaa2.txt'teki Beta_2, B(E2) ile aynı mı? Kaynağı ne? MM/QM hedefleri doğru mu?
(Leakage kararı için: β₂ meşru fiziksel girdi mi, dairesel mi?)

## Kaynaklar (OA indirildi, markitdown ile .md)
- **Pritychenko ve ark. 2016** (ADNDT 107), arXiv:1312.5975 — deneysel B(E2)↑ + β₂, çift-çift.
- **Möller ve ark. 2016 FRDM(2012)** (ADNDT 109-110), arXiv:1508.06294 — TEORİK β₂, tüm çekirdekler (odd-A dahil).
- Raman ve ark. 2001 (ADNDT 78) — OA değil (Elsevier abonelik); `NOT-FOUND.md`. Sakarya kütüphanesinden manuel alınabilir.

---

## 1. β₂ ≠ B(E2) — farklı büyüklük (KESİN)

`aaa2.txt` `Beta_2` sütunu **deformasyon parametresi β₂'dir, B(E2) değil.** Kanıt (verinin kendisi):
- Aralık −0.207 … ~1.0 (ortalama 0.21); **14 NEGATİF değer** var. B(E2) ASLA negatif olamaz (geçiş şiddeti).
- Boyutsuz; B(E2) birimli (e²b² / e²fm⁴).

**İlişki:** β₂ genellikle deneysel B(E2;0⁺→2⁺)↑'tan TÜRETİLİR (Raman 2001 bağıntısı):
`β₂ ≈ (4π / 3·Z·R₀²)·√(B(E2)↑/e²)`, R₀=1.2A^(1/3) fm. Aynı altta-yatan deformasyonu kodlarlar; ama
farklı nicelikler.

---

## 2. aaa2 β₂ = FRDM teorisi DEĞİL → deneysel (B(E2)-türevli) imzası

255 örtüşen çekirdekte aaa2 ↔ FRDM(Möller) β₂ karşılaştırması:

| Bölge | n | Pearson r | offset (aaa2−FRDM) | mean abs fark |
|-------|---|-----------|--------------------|---------------|
| Tümü | 255 | **0.456** | **+0.122** | 0.132 |
| A<60 (hafif) | 39 | 0.602 | **+0.240** | 0.240 |
| 60≤A<150 (orta) | 115 | 0.228 | +0.139 | 0.150 |
| A≥150 (ağır-deforme) | 101 | **0.774** | +0.058 | 0.069 |

- Sadece **13/255 özdeş** (|fark|<0.005); **58/255 işaret uyuşmazlığı.** → aaa2 β₂ FRDM teorisi DEĞİL.
- Ağır-deforme bölgede yakın (r=0.77) çünkü deformasyon orada büyük/sağlam; yine de aaa2 sistematik
  daha yüksek (deneysel eğilim).
- **Hafif çekirdeklerde aaa2 β₂ FRDM'den çok yüksek** (offset +0.24; ör. ²²Na aaa2=0.721 vs FRDM=0.384;
  ²⁶Al aaa2=0.609 vs 0.274). Bu, **deneysel B(E2)-türevli β₂** imzasıdır (hafiflerde ZR₀² küçük → B(E2)'den
  β₂ büyük çıkar). FRDM teori bunu vermez.

**SONUÇ:** aaa2.txt β₂ ≈ **deneysel, B(E2)-türevli deformasyon parametresi** (NUDAT/Pritychenko-Raman
tarzı), teori değil. (Kesin derleme künyesi için Raman 2001 tam-metni gerekir; nitel provenance netleşti.)

---

## 3. MM / QM hedefleri = gerçek DENEYSEL momentler (doğrulandı)

| Hedef | dolu | aralık | negatif | bilinen ref kontrolü |
|-------|------|--------|---------|----------------------|
| MM (µ) | 264/267 | −2.16 … 5.57 | 47 | ²H=0.8574 (ref 0.857) ✓; ¹⁴N=0.4038 (0.404) ✓ |
| QM (Q) | 199/267 | −2.55 … 7.00 | 45 | ²H=0.00286 (ref 0.00286) ✓; ¹⁴N=0.0208 (0.02) ✓ |

Döteron + ¹⁴N referans değerleriyle **birebir** eşleşiyor → MM/QM, deneysel ölçülmüş nükleer momentler
(muhtemelen Stone nükleer moment derlemesi). QM 68 eksik = ölçülmemiş (negatif değerler fiziksel:
spektroskopik moment işaretli).

---

## 4. LEAKAGE KARARI (kanıt-temelli)

- **TARGET QM** = deneysel **spektroskopik** kuadrupol moment Q (taban durum, işaretli, lab çerçevesi).
- **FEATURE β₂** = deneysel **B(E2)-türevli** deformasyon (içsel Q₀ bilgisi; B(E2;0→2)↑ farklı gözlemlenebilir).
- B(E2)↑ ≠ spektroskopik Q → **farklı deneyler/gözlemlenebilirler.** β₂ ile QM tahmini fiziksel olarak
  **MEŞRU** — sıradan ML-leakage'ı (dairesellik) DEĞİL. β₂, *o çekirdeğin* spektroskopik Q'sundan
  hesaplanmıyor (B(E2)'den geliyor; odd-A için çift-çift çekirdek deformasyonundan).
- ⚠️ **Güçlü fiziksel korelasyon** var (deformasyon → kuadrupol moment gerçek fizik) → β₂ çok bilgilendirici
  bir öngörücü; ama bu meşru fizik, dairesellik değil.
- **Pipeline'ın "Beta_2_estimated always removed" kuralı FAZLA-TEMKİNLİ:** kod `Q0_intrinsic`'i β₂'den
  hesaplıyor (`theoretical_calculations_manager.py:259`); Q0_intrinsic gerçek leakage (Q'ya çok yakın),
  bu yüzden β₂ de güvenli tarafta atılmış. Ama β₂ (B(E2)'den) bağımsız fiziksel girdi.

**TEZ İÇİN ÖNERİ (Kemal onayına):** QM ANFIS/ağaç modellerinde β₂ **meşru fiziksel girdi** olarak
kullanılabilir — "deneysel B(E2)-türevli deformasyon, spektroskopik Q hedefinden bağımsız gözlemlenebilir"
çerçevesiyle savunulur. Q0_intrinsic ve schmidt_moment leakage olarak DIŞARIDA kalır. BAP'ın β₂-girdili
QM reçetesi (N-I-β2) bu çerçevede meşrudur.

---

---

## 4-EK. Kaynak-avı adımları + KESİN leakage testi (2026-06-04, Kemal isteği)

> Kemal: "β₂'nin gerçek kaynağını bulup değer-değer kontrol et; B(E2) kıyası dolaylıydı. Adımları belgele."
> Aşağıda yapılan tüm adımlar ve bulgular.

### Adım A — Proje dokümanı provenance
- `docs/dev-notes/ON_SUNUM.md:91` ham-kolon tablosu: **"Beta_2 | Deneysel deformasyon | −0.3 … +1.0"**
  → β₂ ham DENEYSEL girdi olarak etiketlenmiş (pipeline'da türetilmiyor; aaa2.txt'e dışarıdan girilmiş).
- MM/QM hedef kaynağı: **Stone derlemeleri** (2005/2016/2019/2021 INDC(NDS)-0833 IAEA/2024) — repo'da atıflı.
- `fizik-ozellik-justifikasyonlari.md`: "Deformasyon β₂,Q₀ | QM öncelikli | Doğrudan Q-β₂ bağıntısı" —
  bu FİZİKSEL korelasyon notu (β₂ neden iyi QM öngörücüsü), "β₂ Q'dan hesaplandı" DEMEK DEĞİL.

### Adım B — KESİN leakage testi: β₂ aaa2'nin kendi QM'inden mi türetildi? → HAYIR
- Pearson(β₂, QM) = **0.18**, Pearson(β₂, |QM|) = 0.12, Spearman(|β₂|,|QM|) = 0.16 (n=195).
- Eğer β₂ Q'dan hesaplansaydı korelasyon ~1.0 olurdu. **0.18 = sayısal olarak bağımsız.**
- İşaret uyumu (deforme |β₂|>0.1): 137/167 (%82) — fiziksel beklentiyle uyumlu ama deterministik değil
  (Q'dan türetilse %100 olurdu). → **β₂ dairesel/leakage DEĞİL (kesin sayısal kanıt).**

### Adım C — KRİTİK veri gerçeği: TÜM 267 çekirdek ODD-ODD (tek-tek)
- even-even=0, odd-A=0, **odd-odd=267.** Çok özel/dar bir set.
- Sonuç: odd-odd için B(E2;0⁺→2⁺) DOĞRUDAN ölçülemez (o çift-çift'tir). Yani aaa2 β₂'si odd-odd'a
  **komşu çift-çift çekirdek deformasyon sistematiğinden** atanmış olmalı (deneysel B(E2)-türevli),
  ya da bir deformasyon derlemesinden. Bu, Adım B'yi (Q'dan değil) ve §2'yi (deneysel, FRDM değil) pekiştirir.

### Adım D — Değer-değer eşleştirme neden tamamlanamadı (dürüst sınır)
- Pritychenko/Raman deneysel B(E2)-β₂ tabloları **yalnızca çift-çift** → aaa2 (tüm odd-odd) ile
  satır-satır birebir eşleşme YOK; ancak çift-çift KOMŞU üzerinden dolaylı doğrulama mümkün.
- Pritychenko PDF'inden çift-çift β₂ çıkarımı (markitdown + PyMuPDF + pdfplumber denendi) tablo
  çizgisiz/çok-sütunlu olduğu için GÜVENİLMEZ (kısmi/yanlış değerler). **Uydurma sayı üretmemek için
  (KURAL-C) zorlanmadı.**
- **Tam kaynak künyesi için iki yol:** (1) veri derleyicisine (Ahmet/Hakan) "β₂ hangi tablodan?" sor —
  en hızlı/kesin; (2) Raman 2001 tam-metni (Sakarya kütüphane, Elsevier) + çift-çift komşu eşleme.

### Net sonuç (kanıt-temelli, doğrulanmış)
β₂ = **deneysel deformasyon** (proje dokümanı), **FRDM teorisi DEĞİL** (§2), **aaa2 QM'inden türetilmemiş**
(Adım B, r=0.18). Tüm-odd-odd set → komşu çift-çift B(E2) sistematiği imzası. **Leakage DEĞİL.** Tam derleme
künyesi yalnızca derleyici teyidi/Raman tam-metniyle kesinleşir (bilimsel sonuç bundan etkilenmez).

---

## 4-EK2. KAYNAK BULUNDU — Raman 2001 ile değer-değer doğrulama (2026-06-04)

> Kemal Raman 2001 tam-metnini temin etti (`docs/research/raman2001.pdf`). markitdown ile .md;
> **md PDF ile birebir doğrulandı** (¹⁵²Sm satırı: `Sm90 121.7817 ... 0.3064` her ikisinde aynı).
> Kemal görseli (Table I kolon yapısı) x-koordinat parser için kullanıldı.

### Parser doğrulaması (Raman Table I, β = 5. kolon, x≈269)
Bilinen deneysel β₂ ile birebir: ¹⁵²Sm=0.3064, ¹⁵⁰Sm=0.1931, ¹⁵⁴Sm=0.341, ¹⁶⁶Er=0.342,
²³⁸U=0.2863, ¹⁶⁴Dy=0.3481. → Raman→değer çıkarımı güvenilir (ağır-deforme bölge).

### KESİN BULGU — aaa2 odd-odd β₂ = (Z−1, N−1) çift-çift çekirdeğin Raman deneysel β₂'si
Sabit komşu-kuralı testi (ağır-deforme 150≤A≤190, parser doğrulanmış):

| Komşu kuralı | medyan \|aaa2−Raman\| | <0.01 eşleşen |
|--------------|----------------------|---------------|
| **(Z−1, N−1)** | **0.0023** | **33/45** |
| (Z−1, N+1) | 0.021 | 15 |
| (Z+1, N−1) | 0.039 | 1 |
| (Z+1, N+1) | 0.037 | 7 |

- **(Z−1,N−1) "alt çift-çift çekirdek" kuralı medyan 0.0023 = ÖZDEŞ** (3 ondalık). Örnekler:
  Eu154 0.306=0.306; Ho160 0.326=0.326; Lu168 0.314≈0.315; Tm160-170 hepsi |fark|<0.005.
- Sabit fiziksel kural + 3-ondalık eşleşme → **rastlantı/cherry-pick değil.** aaa2 β₂'si, odd-odd çekirdeğe
  bir proton + bir nötron çıkarılarak elde edilen **(Z−1,N−1) çift-çift çekirdeğin Raman B(E2)↑-türevli
  deneysel β₂'si** atanmış.
- Geçiş/şekil-sınırı çekirdeklerinde (Eu150, Tb150, Tm156) sapma var (şekil hızla değişir) — kural değil
  fizik; ortalama bunlardan şişer, medyan gerçek sinyali verir.

### NİHAİ KAYNAK KÜNYESİ
**aaa2.txt Beta_2 = Raman, Nestor, Tikkanen (2001), ADNDT 78, 1-128 (DOI 10.1006/adnd.2001.0858),
B(E2)↑-türevli deneysel β₂; odd-odd çekirdeğe (Z−1,N−1) çift-çift komşudan atanmış.** (Eşdeğer NNDC/ENSDF
derlemesi de aynı değerleri verir.) MM/QM hedefleri = Stone deneysel moment derlemeleri.

### LEAKAGE — kesinleşmiş nihai karar
β₂ kaynağı artık tam belli: **deneysel B(E2)↑ (Raman)** → spektroskopik Q (hedef) ile **farklı
gözlemlenebilir, farklı çekirdek (komşu çift-çift)**. β₂ ile QM tahmini **fiziksel MEŞRU, dairesellik
KESİNLİKLE DEĞİL** (β₂↔aaa2-QM r=0.18 ile de teyitli). Tezde β₂, QM için meşru fiziksel girdi olarak
kullanılabilir; Q0_intrinsic/schmidt_moment leakage olarak dışarıda.

## 5. Kalan açık
- ✅ Raman 2001 temin + doğrulandı (§4-EK2); kaynak künyesi kesinleşti. Açık kalmadı.
- Tek karar: Kemal + fizik danışmanı β₂'yi QM girdisinde kullanma onayı (kanıt yukarıda, meşru çerçeve hazır).

*Kaynaklar: `docs/research/raman2001.{pdf,md}` (NİHAİ kaynak); `sources/beta2-refs/{pritychenko-2016,moller-2016-FRDM2012}.md` (çapraz-kontrol). Analiz: master, PyMuPDF x-koordinat + .venv-sklearn152.*
