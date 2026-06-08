# Önemli Tespitler — Süreç Anlatısı (Nuclear-Data Agent)

> **Amaç:** Tez savunması ve metni için "buraya nasıl geldik" anlatısı. Her tespit: **NE bulduk →
> NASIL bulduk (süreç/kanıt) → NEDEN önemli → TEZE etkisi**. Sadece sonuç değil, **karar zinciri**
> de kayıtlı — çünkü tezde "şu metodolojik kararı şu kanıtla verdik" diye savunulur.
> Master tutar; her master-doğrulanmış tezsel teknik bulgu buraya eklenir (memory:
> `feedback_tez_kritik_bilgi_yakala`). Sayılar `MASTER-DOGRULAMA-*`, `*-SONUC.md`, envanterlerden.
> Tarih: 2026-06-03 başlangıç.

---

## T1 — Tutarlılık ölçütü: tek-split val DEĞİL, CV (kırılganlık keşfi)

**NE:** Model "başarısı" tek 15-noktalı val/test skoruyla ölçülemez; ölçüt = CV `r2_test_mean ± std`.

**NASIL (süreç):** İlk envanter stored-val temelliydi. Master doğrulamada QM RF_008'in CV'si
`0.404 ± 0.271` çıktı — tek-split R² ±0.27 oynuyor. Yani aynı model "tutarlı" ya da "tutarsız"
görünebilir, hangi 15 noktaya baktığına göre. n=15 istatistiksel olarak kırılgan.

**NEDEN önemli:** "R²=0.90 başardık" türü iddialar tek-split'te yanıltıcı. Savunulabilir tek yol CV.

**TEZE etkisi:** Tüm MM/QM "tutarlı model" sayıları CV-kanonik ölçütten alınır (gevşek val'den değil).
Kaynak: `MASTER-DOGRULAMA-2026-06-03.md` §3-4.

---

## T2 — Kaydedilen PKL ŞİŞİK: deployment modeli ≠ honest model (ND-PATTERN-12)

**NE:** Kaydedilen `.pkl` modeli, saklı `metrics_*.json`'daki honest val R²'den farklı; PKL ile val
yeniden-tahmini in-sample → şişer. Tutarlılık denetimi PKL ile YAPILAMAZ; saklı metrikler kullanılır.

**NASIL (süreç):** QM RF_008'de saklı val=0.7354 ama PKL ile val.xlsx yeniden-tahmini 0.9378 çıktı.
Önce "sklearn 1.5.2→1.7.2 sürüm-drift'i" hipotezi kuruldu → sabitlenmiş `.venv-sklearn152` ile
**çürütüldü** (aynı uyumsuzluk). Sonra kod-audit (CODE-AUDIT görevi) kesin mekanizmayı izole etti:
`RobustnessTester.test_outlier_sensitivity` (`model_validator.py:~497`) baseline ölçümü için
`self.model.fit(_X_combined)` ile aynı model nesnesini **train+val birleşiminde IN-PLACE refit**
ediyor (`__init__`'te `self.model=model`, deepcopy yok). PKL kaydı (`parallel_ai_trainer.py:1545`)
bu mutasyona uğramış modeli yazıyor; metrics.json honest val (L1401 train-only) değişmiyor. BUG-96 yan etkisi.

**NEDEN önemli:** Tez sayıları yanlış kaynaktan alınırsa hepsi şişer. test refit'e girmediği için test
yeniden-tahmini geçerli kalır — bu yüzden test tutarlı, val tutarsız görünür.

**TEZE etkisi:** Tüm honest sayılar `metrics_*.json` + `cv_results_*.json`'dan; G0-D residual'ı
train-only modelle yeniden hesaplandı (bkz T6). Deployment-PKL yalnızca tahmin (PFAZ4/9) için.

---

## T3 — QM ağaçta zayıf, ANFIS'te tutarlı (model-sınıfı hedefe bağlı)

**NE:** QM, AI ağaç modellerinde (RF/XGB/GBM) 0 CV-tutarlı modele sahip (en iyi interp CV≈0.44).
AMA ANFIS'te tutarlı QM modelleri VAR (bell A-Z-SPIN test≈0.64; gaussian Z-β2-magic-SPIN test≈0.636).

**NASIL (süreç):** Önce "QM=0 tutarlı" sonucu çıktı — ama bu kısmen bayat `anfis_training_summary.json`'a
dayanıyordu (1/1225 success; TRUBA `/arf/scratch` yol hatası). Kemal "ANFIS için yanlış yere bakıyor
olabilir misin?" diye sordu → gerçek 578 per-model `metrics_*.json` tarandı (dedup 482): QM'de tutarlı
ANFIS bulundu. "QM=0" manşeti **ağaç modellerine** scope'landı.

**NEDEN önemli:** "QM tahmin edilemiyor" demek YANLIŞ olurdu; doğrusu "ağaç yetersiz, ANFIS yeterli".
Model-sınıfı seçimi hedefe bağlı: MM → ağaç+ANFIS ikisi de; QM → ANFIS öncelik.

**TEZE etkisi:** QM kolu ANFIS-merkezli kurgulanır. Kaynak: `anfis-gercek-envanteri.csv`,
`anfis-fair-comparison-SONUC.md`. **Ders:** özet/summary JSON bayat olabilir → daima per-model gerçek
metrics tara (ND-PATTERN-13).

---

## T4 — ANFIS "kazanan MF" bir CONFOUND: bell yalnızca grid'te eğitilmiş (ND-PATTERN-14)

**NE:** "bell vs gaussian" naif karşılaştırması yanıltıcı; `bell` MF'i YALNIZCA `grid` method'ta
eğitilmiş (bell-subclust = 0). En güçlü ANFIS performansı **method'tan (subclust)** geliyor, MF'den değil.

**NASIL (süreç):** Sonnet sub-agent "MM'de bell 12/12 kazanıyor" raporladı — sayılar doğruydu. Master
spot-check'te `groupby([mf,method]).size()` ile dengesizliği gördü: bell sadece grid'te var; güçlü MM
ANFIS (gaussian-subclust test 0.76) ile kıyaslanacak bir bell-subclust YOK. "MM bell kazanır" yalnızca
zayıf grid modelleri arasında (ikisi ~0.2, kullanışsız).

**NEDEN önemli:** Dengesiz tasarımda "kazanan" artefakt olur. Adil MF kararı için tam-çapraz
({gauss,bell}×{grid,subclust}) gerekir — bu eksik = **veri sınırı**, tezde böyle raporlanmalı.

**TEZE etkisi:** "MF tek başına belirleyici değil; method+dataset baskın" diye yazılır. GÖREV 0-B'de
bell-subclust eklenmesi planlandı. **Ders:** subagent "X kazandı" derse grupları çapraz-tabüle et
(groupby.size) ÖNCE, kazanan-say SONRA (ND-PATTERN-14).

---

## T5 — MM = minimal AZS; Beta_2 (deformasyon) MM'i DÜŞÜRÜR

**NE:** 8 MM CV-tutarlı modelin **HEPSİ AZS** (A,Z,SPIN; B2E yok). B2E içeren setler ortalama
cv 0.428 vs B2E'siz 0.522 (max 0.615 vs 0.648). Sprint 15'in "B2E+S kritik" bulgusu MM için GEÇERSİZ.

**NASIL (süreç):** CV-kanonik envanter (`model-inventory-cv-canonical.csv`) MM için feature-set
bazında gruplandı. Tutarlı modellerin tamamı AZS çıktı. Yüksek-cv görünen AZSMCBEPA'lar test≈0.26 →
CV-test gap (tutarsız, sayılmaz) — yani naif "en yüksek cv" de yanıltıcı, test kontrolü şart.

**NEDEN önemli:** Manyetik moment Schmidt tek-nükleon resmiyle açıklanır (kolektif değil); deformasyon
(β₂) MM için gürültü ekler. Fiziksel beklenti + ampirik kanıt örtüşüyor — tez için güçlü argüman.

**TEZE etkisi:** MM bölümü "minimal fiziksel girdi (spin+kütle+yük) yeterli, kolektif değişken zararlı"
diye çerçevelenir. QM için β₂ ayrı mesele (bkz T7). Kaynak: bu oturum MM-FEATURE analizi.

---

## T6 — Genelleme rejimi: interpolasyon var, ekstrapolasyon YOK (tezsel ana bulgu)

**NE:** Modeller komşuluk varsa tahmin ediyor (interp QM +0.40 / MM +0.55) ama yeni kütle bölgesine
ekstrapole edemiyor (extrap QM −0.29 / MM −0.06).

**NASIL (süreç):** İlk feature-impact agent SHUFFLED (rastgele) CV kullanmıştı. Master spot-check'te
bölge-bazlı (leave-one-region-out) CV ile yeniden bakıldı → uçurum ortaya çıktı. Kemal kararı:
İKİSİNİ DE RAPORLA (interp + ekstrap yan yana).

**NEDEN önemli:** "Model nükleer momentleri öğreniyor" iddiası ancak interpolasyon rejiminde doğru.
Dürüst çerçeve: "bilinen bölge içindeki boşlukları doldurur; bilinmeyen bölge sınırdır".

**TEZE etkisi:** Negatif ekstrapolasyon "küçük-veri sınırı" tezsel bulgusu olarak savunulur (dürüstlük
> şişirme). Bloklu-CV gerekçesi: Roberts et al. 2017 (Ecography). Kaynak: `GOREV-0B-PLAN.md` §0.

---

## T7 — Q-LEAKAGE: Beta_2 QM'de leakage mı? (kod dairesellik üretmiyor — veri-provenance sorusu)

**NE:** AI ağaç pipeline `Beta_2_estimated`'i QM için leakage sayıp çıkarıyor; QM ANFIS tutarlı
modeller + BAP reçetesi onu ANA QM girdisi kullanıyor. Çelişki.

**NASIL (süreç):** Kaynak kod izlendi: `theoretical_calculations_manager.py:221-228` →
`Beta_2_estimated` = `aaa2.txt`'in ham `Beta_2` sütunu (numeric'e çevrilir); Beta_2 yoksa shell-model
`_estimate_beta2(Z,N)` ile (Z,N'den). `aaa2.txt` sütun 8 = Beta_2 (ham girdi). **Kodda Q'dan
TÜRETİLMİYOR — pipeline dairesellik üretmiyor.**

**NEDEN önemli:** Leakage olup olmadığı yalnızca `aaa2.txt`'teki Beta_2 değerlerinin nasıl ölçüldüğüne
bağlı: deneysel B(E2) / bağımsız teori (FRDM) = meşru fiziksel girdi; Q ölçümlerinden türetilmiş =
dairesel. CLAUDE.md'deki "always removed" muhtemelen fazla-temkinli varsayılan.

**DOĞRULANDI (2026-06-04, literatür kıyası — `beta2-source-verification-SONUC.md`):**
- β₂ ≠ B(E2) (negatif değerler + boyutsuz = β₂; B(E2) hep pozitif/birimli). β₂, B(E2)↑'tan türetilir.
- aaa2 β₂ **FRDM teorisi DEĞİL** (255 çekirdek: r=0.46, offset +0.12, 13/255 özdeş). Hafiflerde aaa2≫FRDM
  (deneysel B(E2)-β₂ imzası); ağır-deformede yakın (r=0.77). → aaa2 β₂ = **deneysel B(E2)-türevli deformasyon.**
- MM/QM hedefleri gerçek deneysel momentler (²H/¹⁴N referansla birebir; Stone tarzı).
- **KESİN LEAKAGE TESTİ (2026-06-04):** Pearson(β₂, aaa2-QM) = **0.18** (Spearman 0.16). Q'dan türetilse
  ~1.0 olurdu → β₂ aaa2'nin kendi QM'inden **türetilmemiş = dairesellik DEĞİL** (sayısal kesin kanıt).
- **VERİ GERÇEĞİ:** aaa2 = **267 çekirdeğin TAMAMI odd-odd.** Odd-odd'da B(E2;0→2) doğrudan ölçülemez →
  β₂ komşu çift-çift sistematiğinden (deneysel B(E2)) atanmış. Proje dokümanı da "Deneysel deformasyon" diyor.
- **KARAR (kanıt-temelli):** β₂ (B(E2)'den) ≠ spektroskopik Q (hedef) — farklı gözlemlenebilir →
  β₂ ile QM tahmini fiziksel **MEŞRU, dairesellik DEĞİL.** Pipeline "β₂ removed" fazla-temkinli (Q0_intrinsic
  β₂'den hesaplandığı için bundle'lanmış). **Öneri:** QM'de β₂ meşru girdi (Q0_intrinsic/schmidt dışarıda).
  Tam derleme künyesi: derleyici (Ahmet/Hakan) teyidi veya Raman 2001 tam-metni (bilimsel sonuç değişmez).

**KAYNAK BULUNDU (2026-06-04, Raman 2001 değer-değer):** Kemal Raman 2001 tam-metnini temin etti;
md PDF ile birebir doğrulandı; parser bilinen β₂'lerle sınandı (Sm/Er/U/Dy özdeş). **KESİN:** aaa2 odd-odd
β₂ = **(Z−1,N−1) çift-çift çekirdeğin Raman B(E2)↑-türevli deneysel β₂'si** (sabit kural, medyan |fark|=0.0023,
33/45 <0.01 — rastlantı değil). Künye: **Raman/Nestor/Tikkanen 2001, ADNDT 78, DOI 10.1006/adnd.2001.0858.**

**TEZE etkisi:** QM kolu β₂-girdili kurulabilir; BAP N-I-β2 reçetesi meşru. β₂ = deneysel B(E2) (farklı
gözlemlenebilir + farklı çekirdek/komşu) → spektroskopik Q hedefiyle dairesel DEĞİL (kesinleşti). Son onay
Kemal + fizik danışmanı. Detay: `beta2-source-verification-SONUC.md` §4-EK2.

---

## T8 — BAP-ANFIS bağımsız çapraz-doğrulama (feature-impact'imizle örtüşme)

**NE:** Hoca'nın MATLAB/ANFIS BAP raporu (Proje 2024-25-54-60) bağımsız olarak aynı feature
önemini buldu: QM → β₂,N,I (SHAP); MM → minimal N,Z,I. BAP: MM N-Z-I [6 5 5] 0.86/0.85/0.90;
QM N-I-β2 [5 5 4] 0.80/0.84.

**NASIL (süreç):** BAP ara raporları işlendi (`BAP-ANFIS-ara-raporlari-OZET.md`); SHAP sıralaması
bizim Python feature-impact analizimizle karşılaştırıldı → örtüştü.

**NEDEN önemli:** İki bağımsız yöntem (MATLAB-ANFIS BAP + Python-hpcv1) aynı feature sonucuna varınca
tez argümanı güçlenir. AMA BAP referans, **birebir değil** (metodoloji farkı: BAP %90/%10 tek-split,
bizimki 5-fold CV).

**TEZE etkisi:** Feature seçimi savunması iki-kaynaklı. **Ders:** iki kolu (MATLAB-BAP vs Python-hpcv1)
karıştırma (ND-PATTERN-10/A7).

---

## T9 — β₂ vs B(E2) feature seçimi: ayrı B(E2) dataset GEREKSİZ (atlandı)

**NE:** B(E2)'li ayrı dataset varyantı yapılmadı (Kemal kararı 2026-06-04). β₂ tek deformasyon feature'ı.

**NASIL (gerekçe):**
- β₂ ve B(E2) **aynı bilgi** = monotonik dönüşüm: `β₂ ∝ √(B(E2)↑)/(Z·R₀²)` (Raman bağıntısı). Bağımsız değiller.
- **Ağaç modelleri (RF/XGB/GBM) monoton dönüşüme DUYARSIZ** → β₂↔B(E2) swap birebir aynı sonuç. Boşa koşu.
- **β₂ daha iyi feature:** B(E2) (e²b²) çekirdek boyutuyla ölçeklenir (~Z²A^(4/3)) = boyut confound; model
  boyutu zaten A,Z'den alıyor. β₂ boyut-normalize = saf deformasyon. B(E2) eşit-veya-daha-kötü.
- Odd-odd'da B(E2) de aynı (Z−1,N−1) komşudan gelir = β₂ ile aynı kaynak, farklı ölçek.
- ANFIS nüansı: Gauss/bell MF ölçeğe duyarlı; β₂ (0–1 sınırlı) MF için B(E2)'den (geniş/çarpık) daha uygun.

**NEDEN önemli:** Jüri "neden B(E2) değil β₂?" sorarsa hazır savunma. Boşa eğitim önlendi (Kemal "az ama doğru").

**TEZE etkisi:** Tek deformasyon feature'ı = β₂ (size-normalize biçim). "B(E2) eşdeğer bilgi taşır,
β₂ normalize formu seçildi; ağaçta monoton-değişmez, ANFIS'te β₂ MF-uyumu daha iyi" diye yazılır.
Opsiyonel ablasyon (5-10 ANFIS) yapılmadı — gerekirse ileride eklenebilir (düşük öncelik).

## T10 — Dataset veri-kalitesi: As-76 QM anomalisi + Random-split dağılım çarpıklığı

**NE:** (a) As-76 QM=7.00 muhtemel veri hatası; (b) Random split QM dataset'lerinde hafif-çekirdek test
fazla-temsili; (c) tek-nokta test hâkimiyeti (Lu-168 %83.6).

**NASIL (A3 analizi, master-teyitli):** Başarılı modellerin dataset'leri incelendi (salt-okuma).
- As-76 (Z33N43A76): QM=7.00 = dataset max, SPIN=2, β₂=0.285. AMA tüm yüksek-spin deforme lantanidleri
  (Lu176 spin7=4.92, Lu168 spin6=4.77) geçiyor. Rotasyon modeli Q∝spin-projeksiyonu ile çelişik
  (düşük spinde en yüksek Q olmaz); A=76 hafif çekirdek için 7.00 eb aşırı → veri hatası şüphesi.
- QM_150_AZS Random: train A<40 %7.5 vs test %26.7 (3.5× covariate shift).
- Lu-168 QM_150_AZB2EMCS test SS'nin %83.6'sı; n=15 kırılgan.

**NEDEN önemli:** As-76 hatalıysa QM modellerini sistematik yanıltır (train'de kalıyor, "yüksek QM tahmin et"
yönünde). Random split kütle-bölgesi dengeleyemiyor → test temsili değil → R² yanıltıcı. Tek-nokta hâkimiyeti
→ tek-split R² anlamsız (CV şart).

**TEZE etkisi:** (1) As-76 literatür-doğrula (NNDC/Stone), hatalıysa düzelt/çıkar (Kemal onayı, A2-etiği).
(2) QM dataset'leri stratified mass-region split ile yeniden üret. (3) Test R²'leri outlier-with/without +
CV raporla. Detay: `GOREV-0A-REPRO-SONUC.md` A3.

## T11 — aaa2 hedef verisinde SİSTEMATİK HATALAR (Stone otoriter audit) [TEZ-KRİTİK]

**NE:** aaa2.txt MM/QM hedef değerleri IAEA Stone otoriter derlemesiyle (spin-eşleşmeli) denetlendi;
**gerçek veri hataları** bulundu: işaret hatası, çarpan-2, büyük sapma, kaynaksız değerler.

**NASIL (süreç):** Kemal `mm qm kaynak.md` (Stone IAEA, nds.iaea.org/nuclearmoments) sağladı. 3 blok temiz
CSV'ye çevrildi (stone_mm/qm/combo). aaa2 (z,A,**SPIN**) ile eşleştirildi — spin ŞART (aaa2 bazı çekirdekte
izomer kullanıyor, ör. Ga-80 spin-3 izomer). Combo TAM DEĞİL (recommended'da 130 MM+135 QM fazla) → recommended ana.

**Bulgular (UZLAŞTIRMA v2 — ekran+combo+web teyitli):** MM 251 / QM 184 eşleşti. ⚠️ **Otomatik audit
yanlış-pozitif oranı ~%40** (çok-state, belirsiz spin, yeni ölçüm). **DOĞRULANMIŞ gerçek hata (~6):**
As-76 QM=7.00 (combo'da 7±8 çöp → çıkar); Sb-124 MM işaret (−1.20→+1.20); Cl-44 MM çarpan-2 (−0.275→−0.550);
Cs-118 MM 4.29→3.87 + QM 1.90→1.31. **Eski-değer güncelleme:** Au-182 MM 1.30→1.66; Pm-148 MM 1.84→2.1;
Sb-124 QM 1.87→2.8. **YANLIŞ-POZİTİF (aaa2 DOĞRU):** Bi-202, Y-102, Mn-64, **Sc-40 MM=5.57 (2022 FRIB ölçümü)**.

**NEDEN önemli:** aaa2 hedef verisi **çoğunlukla SAĞLAM**; birkaç gerçek hata var (en kritik As-76). İlk
audit alarmı abartılıydı (yüksek yanlış-pozitif). Yine de gerçek hatalar QM'i kısmen etkiler; düzeltme faydalı.

**TEZE etkisi:** Birkaç kaynak-teyitli hatayı düzelt (özellikle As-76 çıkar); otomatik audit'e körlemesine
güvenME (her hata kaynakla teyit). Bilinmeyen tahminde Stone CSV referans. **Metodolojik ders: ML veri-audit'i
yüksek yanlış-pozitif üretir → kaynak-doğrulama şart.** Detay: `docs/research/stone-moments/AAA2-VERI-KALITE-AUDIT.md` (v2).

---

## T12 — FAZ-LOKAL-DENEME lokal A/B: nuc_v2 iyileşiyor + QM stratified ekstrapolasyon çöküşü

**NE:** nuc_v2 (düzeltilmiş veri) ile aaa2 karşılaştırıldı: MM test +0.05, QM test +0.084 delta (tutarlı
pozitif). MM stratified mass-region split'te bile test pozitif (0.6206); QM stratified split'te test
R² **negatif (−0.36…−0.53)** = ekstrapolasyon çöküşü. Dual-split raporlama tez metodolojisi olarak benimsendi.

**NASIL (süreç):** `scripts/faz_lokal_deneme.py` koşuldu (2 veri × 2 hedef × 5 FS × 2 split × 3 model × 3
tohum × 5-fold CV, honest). `outputs_lokal_deneme/lokal_deneme_sonuc.csv` (90 satır) master tarafından
değerlendirildi. QM ZNIB random test=0.759 vs stratified test=−0.40: aynı model, farklı split → gap >1.0.

**NEDEN önemli:**
- Random split QM'de sahte iyimserlik üretiyor (bölge-içi interpolasyon artefaktı olarak test sızıyor).
- Stratified split bunu açıkça teşhis ediyor: QM bölge-dışına ekstrapolasyon yapamıyor.
- Bu, B2 (interpolasyon var / ekstrapolasyon yok) ve ND-PATTERN-12 bulgularını lokal, bağımsız kanıtla destekliyor.
- MM ise stratified'de de genelleşiyor: Schmidt tek-nükleon fiziği → bölge bağımsız.

**TEZE etkisi:** (1) nuc_v2 = veri düzeltmesinin ML'e somut katkısı (tez metodoloji argümanı). (2) QM ekstrapolasyon
çöküşü gizlenmez, tezsel "küçük-veri sınırı + interpolasyon/ekstrapolasyon dürüstlüğü" çerçevesine dahil edilir.
(3) Dual-split (random=interp, stratified=ekstrap) raporlama TRUBA üretiminde uygulanır; ikisi yan yana raporlanır.
Kaynak: `outputs_lokal_deneme/lokal_deneme_sonuc.csv`, JOURNAL 2026-06-05.

---

## KAYNAKLAR — Tez atıfları (bu oturumda doğrulanmış, DOI'li)

- **Stone, N.J. — IAEA nükleer moment derlemesi** (nds.iaea.org/nuclearmoments): manyetik dipol
  INDC(NDS)-0915, kuadrupol INDC(NDS)-0833, compiled. **MM/QM hedef verisinin kaynağı.** (Stone 2014/2021/2024.)
- **Raman, Nestor, Tikkanen (2001)** — "Transition probability from the ground to the first-excited 2+ state
  of even-even nuclides", ADNDT 78, 1-128. **DOI: 10.1006/adnd.2001.0858.** aaa2 β₂ kaynağı (B(E2)-türevli).
  Ön sürüm: Raman ve ark. (1987) ADNDT 36, DOI 10.1016/0092-640X(87)90016-7.
- **Pritychenko ve ark. (2016)** — ADNDT 107, B(E2)+β₂ çift-çift. **arXiv:1312.5975.**
- **Möller ve ark. (2016) FRDM(2012)** — ADNDT 109-110, teorik β₂. **arXiv:1508.06294.** (aaa2 ≠ FRDM kanıtı.)
- **Barzakh ve ark. (2019)** PRC 99, 054317 — At-217/218 momentleri (aaa2 At-218 değerinin kaynağı; doğru).
- **Sc-40 μ=5.57(4)** — FRIB 2022, **arXiv:2201.08332** (aaa2 Sc-40 doğru, Stone CSV'sinden yeni ölçüm).
- Tutarlılık-ceza metodolojisi atıfları (önceki): Cawley&Talbot 2010, Roberts 2017, Shang 2022, Utama 2016 vb.
  (`tutarlilik-ceza-metodolojisi.md`). BAP-ANFIS ara raporları (Proje 2024-25-54-60).

## KARARLAR — Metodolojik (tez savunması)
- **β₂ QM girdisinde MEŞRU** (deneysel B(E2)-türevli deformasyon, spektroskopik Q'dan bağımsız gözlemlenebilir;
  dairesel leakage DEĞİL — β₂↔aaa2-QM r=0.18). Q0_intrinsic + schmidt_moment leakage (dışarıda).
- **Tutarlılık ölçütü = CV (r2_test_mean±std)**, tek-split değil (T1).
- **Honest metrik = saklı metrics_*.json / train-only**, deployment-PKL DEĞİL (ND-PATTERN-12, T2).
- **Veri-kalite:** aaa2 hedefleri çoğunlukla sağlam; birkaç kaynak-teyitli hata düzeltildi (T11). Otomatik
  ML-audit ~%40 yanlış-pozitif → kaynak-doğrulama şart (metodolojik ders).
- **Genelleme:** interpolasyon var, ekstrapolasyon yok (T6) — tez ana çerçevesi.
- **2-aşamalı doğrulama-sonra-tahmin:** Belge B (bilinen, görülmemiş, YAKIN/UZAK) → başarılı modeller →
  Belge A (hiç-ölçülmemiş, literatür gap-fill). TRUBA compute; PFAZ10 hariç. Hibrit robustluk (CV+multiseed+split).

## TEZ SONUÇ-BÖLÜMÜ İÇİN (özet anlatı)
"267 odd-odd çekirdekte MM/QM tahmini. Veri Stone IAEA'dan; β₂ Raman 2001 B(E2)-türevli (Z−1,N−1 komşu).
Veri-kalite denetimi birkaç hata düzeltti (As-76 QM=7±8 güvenilmez çıkarıldı vb.). Tutarlılık CV ile ölçüldü.
MM minimal girdiyle (A,Z,SPIN) öğrenilir; QM ANFIS'te tutarlı (bell+gaussian). Modeller interpole eder,
ekstrapole edemez (küçük-veri sınırı). Başarılı modeller, ölçülmemiş çekirdeklerin moment tahmininde
kullanıldı (literatür boşluğu) — önce bilinen-görülmemişlerde doğrulandı."

*v1.4 | 2026-06-04 | Master. Tez-kritik bulgu/kaynak/karar — atlanmadan. Yeni bulgu çıktıkça eklenir.*
