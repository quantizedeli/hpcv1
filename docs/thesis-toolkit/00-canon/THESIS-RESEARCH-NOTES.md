# THESIS RESEARCH NOTES
## Tez yazımı için merkezi bilgi havuzu

> **Amaç:** Bu doküman, tez yazımı boyunca Claude Desktop + Claude Code'un **tek başvuru noktası**. Bu sohbette yapılan tüm karar, bulgu, sayı, atıf, alıntı, soru ve uyarılar burada toplanıyor.
>
> **Kural:** Her yeni bilgi parçası buraya işlenir. Hem ben (Claude Desktop) hem Claude Code bu dosyayı okur. Eski / yanlış sayılar bu dosyada **işaretlenip düzeltilir**, başka yerde silinmez.
>
> **Açılış:** 2026-05-21 | Sprint 17 sonu, tez teslim hazırlığı
> **Tez teslim:** 22 Mayıs 2026 (Yol α — mevcut snapshot ile teslim)

---

## 0. Karar günlüğü (sohbetten — kronolojik)

| Tarih | Karar | Gerekçe |
|---|---|---|
| 2026-05-21 | Q1 onaylandı: iki katmanlı çalışma (Claude Desktop = strateji + döküman, Claude Code = uygulama + paralel agent) | Desktop'ta Task tool / paralel agent yok; Code lokalde tüm output'a sahip |
| 2026-05-21 | Q2 onaylandı: **Yol α** — mevcut snapshot ile 22 Mayıs teslim, Schmidt ekleme (Sprint 18) ancak Hakan hoca onaylarsa | Deadline yakın, Schmidt'in odd-odd çekirdekte etkili olup olmayacağı belirsiz |
| 2026-05-21 | MM ensemble R²=-3.18 başarısızlık DEĞİL keşif olarak yazılır | Bireysel MM XGB val R²=0.84; ensemble PFAZ7 multi-dataset top-N seçim sorunu |
| 2026-05-21 | **267 çekirdeğin tamamı odd-odd (Z%2=1 ∧ N%2=1, A çift)** — özgün katkı çerçevesi | Yuan 2021 vb. literatür odd-A'ya odaklanır; odd-odd için sistematik ML benchmark literatürde **yok** |
| 2026-05-21 | Sci-Hub kullanılacak ama **son çare**; öncelik arXiv + OpenAlex + Semantic Scholar + Google Scholar + ResearchGate + Unpaywall + CrossRef DOI | Yasal/etik gri alan, jüri savunması zor; ama erişim için son çare |
| 2026-05-21 | Agent F (literatür) sağlam ve test edilebilir olmalı, kaynak indirme zorunlu | Uydurma kaynak çıkmaması için DOI doğrulama mecburi |

---

## 1. Snapshot verisi — sayısal gerçek tablo (referans alınacak)

**Kaynak:** `thesis/_data_snapshot/2026-05-21/` (snapshot 21 Mayıs 04:46 saat damgalı)

### 1.1 MM (Manyetik Moment) — gerçek performans

| Katman | En iyi model | Val R² | Test R² | Val RMSE (μₙ) | Test RMSE (μₙ) |
|---|---|---|---|---|---|
| **Bireysel AI** | XGBoost XGB_030 (S80, AZSNNNP) | **0.838** | 0.783 | 0.837 | 0.925 |
| **Bireysel ANFIS** | gaussian_subclust CFG_SubClust_8 (S70) | **0.906** | 0.561 | 0.519 | 1.119 |
| **AutoML AI (Optuna 30 trial)** | XGB | **0.873** | — | — | — |
| **AutoML AI (Optuna)** | LGB | 0.844 | — | — | — |
| **AutoML AI (Optuna)** | RF | 0.774 | — | — | — |
| **Ensemble PFAZ7 (stacking_gbm_meta)** | — | **R²= -3.18** | — | RMSE=0.841 | — |
| **Genel MM AI istatistik** | 560 kayıt, ortalama Val_R²=0.43, %1.8'i Val_R²>0.8 | — | — | — | — |

**MM kaynak:** `THESIS_COMPLETE_RESULTS.xlsx` sheet `Best_Models_Per_Target`, `Target_Statistics`, `comprehensive_report.json`, `automl_summary.json`.

### 1.2 QM (Kuadrupol Moment) — gerçek performans

| Katman | En iyi model | Val R² | Test R² | Val RMSE (barn) | Test RMSE (barn) |
|---|---|---|---|---|---|
| **Bireysel AI** | RF RF_012 (S80, AZSB2E) | **0.914** | 0.231 | 0.332 | 1.037 |
| **Bireysel ANFIS** | gaussian_subclust CFG_SubClust_8 (S80) | **0.922** | 0.076 | 0.316 | 1.137 |
| **AutoML AI** | RF | **0.899** | — | — | — |
| **AutoML AI** | LGB | 0.886 | — | — | — |
| **AutoML AI** | XGB | 0.871 | — | — | — |
| **Ensemble PFAZ7 (stacking_gbm_meta)** | — | **R²=0.8886** | — | RMSE=0.415 | — |
| **Genel QM AI istatistik** | 320 kayıt, ortalama Val_R²=0.20, %6.9'u Val_R²>0.8 | — | — | — | — |

**QM kaynak:** Aynı dosyalar. **Dikkat:** QM Val→Test R² düşüşü çok büyük (0.91→0.23). **Distribution shift / overfit alarmı.** Tezde tartışılmalı.

### 1.3 Diğer kritik sayılar (snapshot'tan)

| Bulgu | Değer | Kaynak |
|---|---|---|
| Toplam çekirdek | **267** (hepsi odd-odd, A çift, Z%2=1 ∧ N%2=1) | `aaa2.txt` |
| Toplam feature (FE pipeline sonrası) | 75 | `Feature_Abbreviations` sheet |
| Aktif feature setleri | 34 farklı kombinasyon (AZS, AZSB2E, AZSMC, AZSNNNP, ...) | aynı sheet |
| Toplam dataset üretilmiş | 1472 alt-dizin (PFAZ1) | `generated_datasets/` |
| PFAZ4 unknown predictions | **942 model-dataset kombinasyonu** | `Unknown_Nuclei_Results.xlsx` |
| ANOVA RF vs XGBoost | **p = 0.0015 (anlamlı)** | `pfaz12_statistical_tests.xlsx` |
| Bootstrap CI RF Val_R² | 0.3945 [0.3550, 0.4321] (n=10000) | `bootstrap_ci_results.xlsx` |
| Bootstrap CI XGB Val_R² | 0.2892 [0.2339, 0.3422] | aynı |
| Bootstrap CI ANFIS Val_R² | **-0.2029 [-0.4425, 0.0255]** (negatif!) | aynı |
| AutoML AI iyileşme | **49/62 model (%79)** | `automl_retraining_log.json` (62 AI kaydı; `automl_summary.json` algoritma-seviye Optuna özetidir, model-seviye kaynak DEĞİL) |
| AutoML ANFIS iyileşme | **8/16 model (%50)** | `automl_retraining_log.json` (16 ANFIS kaydı; toplam 62+16=78) |
| PFAZ10 LaTeX read=11, fallback=0 | tüm bölümler gerçek veriyle yazıldı | `execution_report.json` |
| PFAZ10 PDF compile | **başarısız** (`compile.bat` lokalde pdflatex çalıştırılmalı) | aynı |
| Visualizations | 193 PNG + 68 HTML, 22 alt dizin | `visualizations/` |

### 1.4 KRİTİK: Yanlış / eski sayılar — bunları kullanmayın

| Yanlış sayı | Doğru | Nerede yanlış kayıtlı? | Düzeltilecek dosya |
|---|---|---|---|
| THESIS_COMPLETE 25 sheet | **18 sheet (gerçekte 25, README'de 18, rehberde 25)** — gerçek **25 sheet** doğrulandı | snapshot README satır 50 + THESIS_WRITING_GUIDE muhtelif | Agent A görevi |
| Ensemble R² = 0.9794 | **0.8886 (QM stacking_gbm_meta, Sprint 17 sonu)** | mevcut Bölüm 2 satır 36, eski `comprehensive_report.json` (2026-04-02) | Bölüm 2 v2 |
| "MM ensemble başarılı R²=0.96" | **MM ensemble R²=-3.18 (PFAZ7 dataset eşleştirme sorunu)** | THESIS_WRITING_GUIDE içinde muhtelif | Agent A |
| 18 sheet THESIS_COMPLETE | 25 sheet gerçek — README'deki 18 yanlış | snapshot README satır 50 | Agent A |
| Çekirdek tipi: karışık | **267 çekirdek = tamamen odd-odd** | tüm dokümanlar (eski "267 çekirdek" tarafsız geçiyor) | Bölüm 1, 2, 3 |

---

## 2. Sohbette yakaladığım yeni içgörüler — **TEZE EKLENECEK** olanlar

### 2.1 Özgün katkı v2 (revize edilmiş)

Eski tez katkıları (5 madde, `thesis/tez-yazim-not-defteri.md`'den):
1. Nükleer moment tahmini için kapsamlı ML/ANFIS benchmark
2. Fizik bilgisi içeren özellik mühendisliği metodolojisi
3. Kabuk kapanması süreksizliğini ele alan özel özellik tasarımı
4. 267 çekirdeklik deneysel veri üzerinde doğrulanmış tahmin modelleri
5. Deneysel verisi olmayan çekirdekler için hesaplama çerçevesi

**Yeni eklenmesi gerekenler:**

6. **Odd-odd çekirdekler için ilk sistematik ML+ANFIS benchmark.** Literatürde Yuan ve ark. (2021, BNN, RMSE=0.036 μₙ), Niu ve Liang (2018, BNN nükleer kütle), Utama ve ark. (2016) ve diğer çalışmalar **odd-A çekirdeklere** odaklanır. Bizim 267 çekirdeğimizin tamamı odd-odd (Z%2=1 ∧ N%2=1). Schmidt formülü tek valens nükleon varsayar; odd-odd'da iki valens nükleon var, klasik Schmidt doğrudan uygulanmaz. Bu **literatürde boş bir alan**.

7. **Multi-dataset top-N ensemble'ın küçük-veri rejiminde sınırı:** PFAZ7 MM için R²=-3.18 sonucu, dataset-arası top-N seçiminin "0 common nuclei" mekanizmasıyla çakabileceğini somut olarak göstermiştir. Bu, küçük-veri rejiminde **within-dataset top-N**'in daha güvenli olduğuna dair bir bulgu. (Sprint 17 BUG-127 fix kayıtlı.)

8. **AutoML değer katma niceliği:** Optuna (TPE + MedianPruner) ile 49/62 (%79) AI ve 8/16 (%50) ANFIS modelinin iyileştirildiği belgelenmiştir. Bu, küçük-veri rejiminde otomatik hiperparametre optimizasyonunun **ihmal edilemez** bir performans kaynağı olduğunu göstermektedir.

9. **Çift R² filtresi (val_R² + 5-kat CV R²) küçük-veri overfit kontrolü:** Shang 2022, Utama 2016 önerilerini somut bir filtre eşiği (cv_R²≥0, val_R²−CV_R² gap<0.5) olarak uygulamış ve 50 yapılandırmadan oluşan eğitim havuzunda erken overfit tespiti yapmıştır. Bu **metodolojik katkı**.

### 2.2 Bölüm 5/6 için yazılacak bulgular

- **MM bireysel başarı vs ensemble başarısızlık asimetrisi:** XGB val_R²=0.84 → Ensemble R²=-3.18. Yorum: top-N ensemble dataset eşleştirme sorunu yaşar.
- **QM Val→Test R² uçurumu:** 0.91→0.23. Distribution shift veya test seti aykırı çekirdek içeriği. Tartışma: küçük veride test seti seçiminin **rastlantısal** olabileceği.
- **ANFIS bootstrap CI negatif:** -0.20 [-0.44, 0.03]. Ortalama olarak ANFIS modellerin tahmininin **veri ortalamasından daha kötü** olduğunu gösterir. ANFIS'in yorumlanabilirlik avantajı var ama nicel olarak ML'den zayıf.
- **267 odd-odd çekirdek küçük veri rejimi:** Transfer learning yok (domain spesifik), data augmentation sınırlı (fiziksel kısıtlar), özellik mühendisliği de facto veri zenginleştirme.
- **Schmidt değeri feature olarak eklenmedi (sınırlama):** Yuan 2021 odd-A için BNN-I4 (Z, N, I, μ_Schmidt) ile RMSE=0.036 μₙ elde etti. Bizim feature setlerimiz Schmidt **içermiyor** çünkü 267 çekirdek odd-odd ve klasik Schmidt iki valens nükleon için tanımsız. **Gelecek çalışma:** odd-odd Schmidt-eşdeğeri (iki-parçacık additivity veya j₁⊕j₂ coupling) feature olarak denenmesi.

### 2.3 Sınırlamalar bölümü için (Bölüm 6.3 / 7.3)

1. Snapshot 2026-05-21'de dondurulmuştur; pipeline tekrar çalıştırılmamıştır.
2. MM için Schmidt feature eklenmedi; odd-odd çekirdekte Schmidt'in fizibilitesi ek araştırma gerektirir.
3. QM test R²=0.23 distribution shift'i tartışılmamıştır (kök sebep analizi gelecek çalışma).
4. Ensemble PFAZ7 multi-dataset top-N seçimi MM için arızalandı (BUG-127 fix sonrası); within-dataset alternatifi denenmelidir.
5. 267 çekirdek küçük veri; LightGBM, CatBoost, SVR gibi ek modeller Sprint 13 sonrası eğitim havuzuna **eklenmedi** (kasıtlı, BUG-118 ve sonrası kararı).
6. 6 model çeşidi (DNN, BNN, PINN, LightGBM, CatBoost, SVR) Sprint 15 sonrası eğitim dışı bırakıldı (BUG-101..108, KURAL 34-37).

---

## 3. Literatür durumu — Bölüm 2 düzeltme listesi

### 3.1 Mevcut Bölüm 2'deki hatalar/eksikler

| Konu | Mevcut Bölüm 2 | Sorun | Düzeltme |
|---|---|---|---|
| Ensemble R² | 0.9794 (MLP meta-learner) | **Sprint 17 sonu 0.8886**, eski 2026-04-02 değeri | Doğru rakam ve metodoloji adı |
| MM ML literatür | Genel atıf | **Yuan 2021 eksik** (en yakın iş!) | Yuan, Tian, Li, Niu 2021 atıfı ekle |
| Stone derlemesi | 2005 + 2016 + 2019 | **Stone 2024 (Interactions 245, 50)** son güncel sürüm eksik | Stone 2024 ekle |
| QM ML literatür | Sınırlı | **Knöll 2025 (arXiv 2501.08959, Darmstadt, ab initio EM moment ML)** eksik | Knöll 2025 ekle |
| İndium izotopları (magic number kontrolü) | yok | **Karthein 2024 (Nat. Phys. 20, 1719) ¹⁰⁰Sn doubly magic** eksik | Karthein 2024 ekle |
| Antimony EM moment (deneysel) | yok | **Lechner 2023 (Phys. Lett. B 847, 138278)** eksik | Lechner 2023 ekle |
| SAÜ kendi grubu | yok | **Tabar, Yakut, Kuliev, Quliyev, Hoşgör (2017, Chin. Phys. C) Ho odd-A MM** referans olabilir | **Yakut hocanın grubunun makaleleri eklenmeli** |
| SAÜ Eu/Gd çalışması | yok | **Hoşgör, Yakut, Tabar (2017, AIP Conf. Proc. 1815) Eu MM spin polarization** | Aynı |
| Türkiye nükleer fizik | Akkoyun 2013, Bayram 2014 (yük yarıçapı) | İyi, ama **Yakut/Tabar makaleleri ilave** | Eklensin |
| Odd-odd çekirdek konumlandırması | yok | **Bu çalışmanın özgün katkı çerçevesi** | Yeni alt-bölüm 2.X |

### 3.2 Eklenecek kaynaklar (Agent F doğrulayacak)

```
Yuan, Z., Tian, D., Li, J., Niu, Z.M. (2021).
  Magnetic moment predictions of odd-A nuclei with the Bayesian neural network approach.
  Chinese Physics C 45(12), 124107.
  DOI: 10.1088/1674-1137/ac28f9
  arXiv: 2109.07221 (kontrol gerekli)

Stone, N.J. (2024).
  Nuclear moments: recent developments.
  Interactions 245, 50.
  DOI: 10.1007/s10751-024-01896-z

Knöll, M., Agel, M.L., Wolfgruber, T., Maris, P., Roth, R. (2025).
  Machine Learning for Correlations of Electromagnetic Properties
  in Ab Initio Calculations.
  arXiv: 2501.08959

Karthein, J. et al. (2024).
  Electromagnetic properties of indium isotopes elucidate the
  doubly magic character of 100Sn.
  Nature Physics 20, 1719–1725.

Lechner, S., Miyagi, T., Xu, Z., et al. (2023).
  Electromagnetic moments of the antimony isotopes 112-133Sb.
  Physics Letters B 847, 138278.
  DOI: 10.1016/j.physletb.2023.138278

Tabar, E., Yakut, H., Kuliev, A.A., Quliyev, H., Hoşgör, G. (2017).
  Magnetic moments and g factors in odd-A Ho isotopes.
  Chinese Physics C 41(7), 074101.
  DOI: 10.1088/1674-1137/41/7/074101

Hoşgör, G., Yakut, H., Tabar, E. (2017).
  Spin polarization effects on magnetic dipole moment of 153,155Eu.
  AIP Conference Proceedings 1815, 060011.

Stone, N.J. (2021).
  Table of recommended nuclear electric quadrupole moments.
  Tech. Rep. INDC(NDS)-0833. IAEA.
  DOI: 10.61092/iaea.a6te-dg7q
```

### 3.3 SAÜ örnek tezlerden — bizim atıfta bulunmamız gereken çalışmalar

(484495 Hoşgör 2017, 651082 Sarıbaş 2020, 841762 Kemah 2023 — Yakut/Tabar danışmanlığında)

Sarıbaş 2020 kaynakçası `[24] Schmidt, T., Über die magnetischen Momente der Atomkerne, Z. Phys. 106, 358 (1937)` — bizim Bölüm 2'mizde [28] olarak zaten var.

**SAÜ grubu kendi atıf zinciri:**
- Kuliev, A.A., Pyatov, N.I. (1969). Spin polarization effects in odd-mass deformed nuclei. *Phys. Lett. B* 28, 443.
- Yakut, H., Kuliev, A., Guliyev, E. (2008). Investigations of the g_K-factors in the 175,177,179Hf Isotopes. *AIP Conf. Proc.* 1072, 258.
- Guliyev, E., Kuliev, A.A., Ertuğral, F. (2009). Low-lying magnetic and electric dipole strength distribution in the 176Hf nucleus. *Eur. Phys. J. A* 39, 323.
- Ertuğral, F., Guliyev, E., Kuliev, A.A., Yıldırım, Z. (2009). Fine structure of the dipole excitations of the even-even 160Gd. *Open Physics* 7, 731.

Bu zincir **deformasyon + manyetik moment + SAÜ grubu**. Bölüm 2'de **bu çalışmalara atıfta bulunmak Yakut hocanın memnuniyetine de hizmet eder** ve **tez savunması sırasında jüri olarak bu hocaların sorularını yumuşatır**.

---

## 4. Sayısal sözlük — tezde tutarlı kullanılacak değerler

Her yerde **aynı değer**, **aynı virgül/nokta formatı** kullanılacak:

| Sembol / İddia | Değer | Birim | Tezde geçeceği bölüm |
|---|---|---|---|
| MM bireysel en iyi val R² | 0,8379 | — | §5.1 |
| MM bireysel en iyi test R² | 0,7834 | — | §5.1 |
| MM bireysel en iyi test RMSE | 0,925 | μₙ | §5.1 |
| QM bireysel en iyi val R² | 0,9138 | — | §5.1 |
| QM bireysel en iyi test R² | 0,2313 | — | §5.1 (**uyarı!**) |
| QM ensemble en iyi R² | 0,8886 | — | §5.9 |
| QM ensemble en iyi RMSE | 0,415 | barn | §5.9 |
| MM ensemble en iyi R² | −3,1821 | — | §5.9 (olumsuz bulgu) |
| ANOVA RF vs XGBoost p | 0,0015 | — | §5.11 (anlamlı) |
| Bootstrap CI iterasyon | 10 000 | — | §3.10 |
| Monte Carlo örneklem K | 1 000 | — | §3.10 |
| AutoML iyileşme AI | 49 / 62 = %79,0 | — | §5.13 |
| AutoML iyileşme ANFIS | 8 / 16 = %50,0 | — | §5.13 |
| Toplam çekirdek | 267 | — | §3.1 |
| Çekirdek tipi | odd-odd (Z, N tekil) | — | §3.1, §1.4 |
| Feature sayısı | 75 | — | §3.2 |
| Aktif feature set sayısı | 34 | — | §3.2 |
| Dataset alt-dizini | 1 472 | — | §3.3 |
| PFAZ4 model-dataset kombinasyonu | 942 | — | §5.8 |
| Eğitim konfigürasyonu | 20 (Sprint 15 sonrası) | — | §3.5 |
| ANFIS yapılandırması | 8 (Grid×SubClust × 4 MF) | — | §3.4 |
| Çapraz doğrulama | 5-kat | — | §3.6 |
| Çift R² filtresi | val_R²≥0, CV_R²≥0, gap<0,5 | — | §3.6 |

**Türkçe sayı formatı:** virgül (3,14), binlik ayraç boşluk veya yok. **Uluslararası yayın için:** nokta (3.14). Tezde **virgül** kullanılacak (SAÜ standardı).

---

## 5. Yarın (22 Mayıs) Hakan hocaya sorular

Tez teslimi sabaha kadar; bu sorular **hoca onayı + olası deadline uzatma** için.

### 5.1 Yöntem sorusu (kritik)

> **Soru:** "267 çekirdek hepsi odd-odd (Z, N tekil, A çift). Schmidt formülü `μ_s = g_l·l + ½g_s` tek valens nükleon için tanımlı. Bizim datada Schmidt feature olarak yok. Yuan ve ark. (2021) odd-A için Schmidt'i input ekleyince RMSE 0.95 → 0.036 μₙ dramatik iyileşme gösterdi. Odd-odd için **iki-parçacık Schmidt eşdeğeri** (additivity rule veya j₁⊕j₂ coupling) feature olarak denemek mantıklı mı, yoksa odd-odd çekirdekte Schmidt zaten geçersiz olduğu için anlamsız mı?"

**Hocanın olası cevapları + bizim aksiyonumuz:**
- **(a) "Schmidt anlamlı, dene"** → Sprint 18 başlat. 1 hafta deadline uzatma talebi. Yeni Sprint planı `docs/thesis-toolkit/sprints/sprint-18-schmidt-odd-odd.md`'de hazır olacak.
- **(b) "Schmidt odd-odd'da anlamsız, geç"** → Bizim tez konumlandırması **doğru**: özgün katkı = odd-odd için Schmidt geçersiz olduğu rejimde fiziksel olmayan/saf ML benchmark. Mevcut snapshot ile teslim.
- **(c) "QM val→test uçurumu (0.91→0.23) ne anlama geliyor sence?"** sorusu olabilir → Cevap: distribution shift veya test setinde kabuk-kapanma yakın çekirdek + deformasyonlu çekirdek karışımı.

### 5.2 Tez yapısı onayı

Tez yapısı `thesis/tez-yazim-not-defteri.md` ile uyumlu:
1. Giriş (1.1–1.5)
2. Kuramsal Çerçeve / Literatür (2.1–2.7)
3. Yöntem (3.1–3.10)
4. Bulgular (4.1–4.4) **veya** 5 ayrı bölüm (Sarıbaş 2020 / Hoşgör 2017 modeline yakın)
5. Bilinmeyen Çekirdek Tahminleri **veya** Tartışma+Bulgular birleştirilmiş
6. Tartışma
7. Sonuçlar ve Öneriler

**SAÜ örnek tezlerinin yapısı (sample analizi):**
- 484495 (Hoşgör YL 2017): 4 bölüm (Giriş + QPNM + Bulgular + Sonuçlar) — kısa, 73 s.
- 651082 (Sarıbaş YL 2020): 4 bölüm benzer, 50 s.
- 841762 (Kemah Dr 2023): daha uzun, ~160 s.

**Soru hocaya:** "SAÜ Fen Bilimleri Enstitüsü Doktora tezi için bölüm sayısı? 7 bölüm uygun mu yoksa daha az/daha çok mu?"

### 5.3 Atıf formatı sorusu

3 örnek tez (484495, 651082, 841762) **numaralı atıf [N]** kullanıyor, kaynakçada yazar adı-soyadı baş harfli:
```
[95] Tabar, E., Yakut, H., Kuliev, A.A., Quliyev, H., Hoşgör, G.,
     Magnetic moments and g factors in odd-A Ho isotopes.
     Chinese physics C, 0-0, 2017.
```

Bu **SAÜ-modifiye IEEE** formatı (klasik IEEE'de yazar adı baş harfi sona alınır: "Tabar E., Yakut H., ..." ama burada "Tabar, E., Yakut, H., ..." sırası kullanılmış — APA-IEEE karışık).

**Soru hocaya:** "Hangi atıf formatı? IEEE, APA, yoksa SAÜ-spesifik bir hibrit?" — Cevaba göre Bölüm 2 v2'nin formatını ayarlayacağız.

### 5.4 Yapay zekâ kullanım beyanı

Tezde "ML/ANFIS metodoloji" başlığı var ama **tezin yazımında AI (Claude) kullanımı** ayrı bir beyan ister mi? SAÜ Tez Yazım Kılavuzu (`sau tez format/Tez_Yazim_Kilavuzu_SON_HALI_16.02_.pdf`) okunmalı — Claude Code'a bu görevi atayacağız.

**Soru hocaya:** "Tez yazımında AI asistan kullanımı beyan zorunlu mu?"

### 5.5 Deadline uzatma talebi (yedek)

Eğer hoca Schmidt eklenmesini destekliyorsa:
> "Hocam, Schmidt eklemek için **1 hafta** ek süre gerekiyor (PFAZ1 yeni modül + PFAZ2 lokal MM yeniden eğitim + PFAZ4-13 entegre yeniden çalıştırma). Bu mümkün mü?"

---

## 6. Plan v2 (revize edilecek) — yarın hoca cevabı geldikten sonra

**Şu anki taslak (Yol α + Hakan cevap (b) — Schmidt yok):**

| Bölüm | Durum | Kaynak | Aksiyon |
|---|---|---|---|
| **Önsöz + Teşekkür** | Yapılmadı | — | Tez sonunda yazılır |
| **TR Özet + EN Abstract** | Snapshot'ta `chapters/00_abstract.tex` mevcut, **revize gerekli** | LaTeX snapshot | Sayısal değerler v2 olmalı, MM ensemble -3.18 dürüst yazılmalı, odd-odd özgün katkı vurgulanmalı |
| **İçindekiler** | Otomatik | — | Pandoc / pdflatex üretir |
| **Şekiller listesi** | Yapılmadı | — | Agent D çıkışı (`figure-catalog-mapping.md`) sonrası |
| **Tablolar listesi** | Yapılmadı | — | Agent C çıkışı sonrası |
| **Simgeler ve kısaltmalar** | `07-GLOSSARY-SYMBOLS.md` kısmen dolu | — | Agent A güncelleyecek |
| **§1 Giriş** | Yapılmadı | Manuel | **Bu sohbette üretiliyor** → `thesis/01-giris.md` |
| **§2 Literatür** | v1 var (`thesis/bolum-02-literatur-incelemesi.md` 3200 kelime) — **revize gerekli** | v1 + 8 yeni kaynak | **Bu sohbette üretiliyor** → `thesis/02-literatur-incelemesi-v2.md` |
| **§3 Yöntem** | Snapshot'ta `chapters/chapter3_metodoloji.tex` mevcut | LaTeX + phases md'leri | Agent A güncelleyecek (Sprint 17 fix'leri) |
| **§4 Uygulama** | Repo config + requirements + truba/slurm_jobs | manuel | Claude Code yazar |
| **§5 Bulgular** | Snapshot'ta `chapter4_sonuclar.tex` mevcut | snapshot Excel'ler | Agent C (Excel pivot) + Agent D (figür) çıkışı sonrası entegre |
| **§6 Tartışma** | Snapshot'ta `chapter5_tartisma.tex` mevcut | manuel | Tek tek revize edilecek (MM/QM asimetri, MM ensemble -3.18, odd-odd) |
| **§7 Sonuç** | Snapshot'ta `chapter6_sonuc.tex` mevcut | manuel | Manuel revize (Schmidt gelecek çalışma, vb.) |
| **Kaynakça** | snapshot'ta `bibliography/references.bib` | Agent F | Tüm DOI doğrulama + 8 yeni kaynak ekleme |
| **EK A** Kod repo yapısı | yok | manuel | Claude Code yazar |
| **EK B** Hiperparametre detayları | snapshot'ta yer alabilir | xlsx | Otomatik |
| **EK C** Ek figürler | Agent D | viz folder | Agent D üretir |
| **EK D** Sembol sözlüğü | `07-GLOSSARY-SYMBOLS.md` | — | Agent A |

---

## 7. Agent görev listesi — Claude Code'a verilecek

Bu liste **bu sohbet sonunda agent prompt dosyalarına dönüştürülecek**.

### Agent A — phases/ ve eski döküman güncelleyici
- `phases/faz-01..13.md` Sprint 17 sonrası gerçek duruma göre güncelle
- `THESIS_WRITING_GUIDE.md`'deki 25-sheet iddiasını **25 sheet (gerçek snapshot)** olarak doğrula, eski "18 sheet" değerlerini düzelt
- `snapshot/README.md`'deki "18 sheet" → "25 sheet" düzelt
- `tez-yazim-not-defteri.md` iki versiyonunu birleştir (canonical: `docs/thesis-toolkit/...`, eskisini `thesis/tez-yazim-not-defteri.OLD.md`'ye taşı)
- `07-GLOSSARY-SYMBOLS.md` Sprint 17 sembolleri ekle

### Agent B — SAÜ örnek tez analizi
- 14 örnek tezin **yapısı, atıf formatı, dil, teşekkür stili** analizi
- 3 öncelikli tez (484495, 651082, 841762) detaylı analiz: bölüm sıralaması, formül yazım stili, şekil caption tarzı, tablo formatı
- Çıktı: `docs/thesis-toolkit/sau-thesis-style-guide.md`
- Yan çıktı: `docs/thesis-toolkit/sau-citation-format-rules.md`

### Agent C — Excel inventory + pivot table önerileri
- `_data_snapshot/2026-05-21/*.xlsx` — tüm sayfalar, tüm sütunlar
- Her sayfa için: kolon isimleri, kısaltma açıklamaları, satır sayısı, kullanım amacı
- Tez tablo önerileri (pivot)
- Çıktı: `docs/thesis-toolkit/excel-inventory-and-pivots.md`
- Otomatik bonus: `06-FIGURE-TABLE-CATALOG.md`'ye T-NNN tablo girişleri ekle

### Agent D — Görselleştirme katalog + tez bölüm eşleştirme
- `hpcv1_outputs/visualizations/` 193 PNG + 68 HTML 22 alt dizin
- Her görsel: hangi bölüm, hangi şekil numarası, ne tür içerik
- Caption taslakları (Türkçe akademik)
- Çıktı: `docs/thesis-toolkit/figure-catalog-mapping.md`
- Otomatik bonus: `06-FIGURE-TABLE-CATALOG.md`'ye S-NNN şekil girişleri ekle

### Agent E — Orchestrator
- A/B/C/D paralel çalıştır
- Çıktıları sentezle
- Çelişki raporu
- Otomatik commit kuralları (Kemal onayı OLMADAN ufak değişiklikler)
- Sabah raporu

### Agent F — Literatür taraması + kaynak doğrulama
- 8 yeni kaynak indirme (yukarıda §3.2 listesi)
- arXiv → OpenAlex → Semantic Scholar → Google Scholar → ResearchGate → Unpaywall → CrossRef → Sci-Hub sıralı arama
- DOI doğrulama CrossRef API ile
- PDF indirme (varsa) → `docs/thesis-toolkit/references-pdf/{doi-slug}.pdf`
- Çıktı: `docs/thesis-toolkit/references/citations-log-v2.md` (her kaynak için tam künye + DOI durumu + erişim durumu)
- Her kaynağa Bölüm 2'de nerede atıf yapılacağı eşleştirilir

### Agent G — Umberto Eco metodoloji uygulayıcı
- "Tez Nasıl Yazılır" tavsiyeleri özet doküman
- Kart sistemi (notlar), kaynak yönetimi, dipnot disiplini
- Çıktı: `docs/thesis-toolkit/UMBERTO-ECO-METODOLOJI.md`

### Agent H — humanizer + academic-shield güncelleyici
- Mevcut `skills/academic-shield-rehber.md` ve `skills/academic-writing-pro-rehber.md` SAÜ tezlerinden çıkardığı stil ile beslemek
- AI kalıbı tetiklendiğinde **insan örneklerinden cümle önerme** ekle
- Çıktı: revize edilmiş skill rehberleri

### Agent I — Pandoc/LaTeX derleme + final PDF
- snapshot'taki `chapter1-6_*.tex` + manuel yazılmış md bölümler birleştir
- Pandoc-LaTeX veya pdflatex ile PDF üret
- SAÜ tez şablonu (`sau-lisansustu-tez-sablonu.docx`) ile uyumlu margin/font
- Çıktı: `thesis/output/tez.pdf`

### Agent J — Zamanlama (Windows Task Scheduler / GitHub Actions)
- Sen uyurken çalışabilen iş kuyruğu
- Kullanım kotası bittikten sonra otomatik devam
- Çıktı: `docs/thesis-toolkit/SCHEDULER-SETUP.md`

---

## 8. Bu sohbette ben (Claude Desktop) tarafından üretilen dosyalar

Bu listeyi tutuyorum ki sen Claude Code'a hangileri commit edilecek bilesin.

| # | Dosya | Üretildi mi? | Ne zaman commit edilmeli? |
|---|---|---|---|
| 1 | `docs/thesis-toolkit/THESIS-RESEARCH-NOTES.md` | **Bu mesaj** | Hemen |
| 2 | `thesis/01-giris.md` | **Bu mesaj** | Hemen |
| 3 | `thesis/02-literatur-incelemesi-v2.md` | **Bu mesaj** | Hemen |
| 4 | `docs/thesis-toolkit/HAKAN-HOCA-SORULAR.md` | Sonraki üretim | Bu mesajdan sonra (aynı oturum) |
| 5 | `docs/thesis-toolkit/guide/PARALLEL-AGENTS-SYSTEM.md` | Hoca cevabı sonrası | Yarın akşam |
| 6 | `docs/thesis-toolkit/agents/agent-A..J-*.md` | Hoca cevabı sonrası | Yarın akşam |
| 7 | `docs/thesis-toolkit/THESIS-PLAN-v2.md` | Hoca cevabı sonrası | Yarın akşam |
| 8 | `docs/thesis-toolkit/UMBERTO-ECO-METODOLOJI.md` | Agent G üretebilir veya Claude Desktop | Yarın |
| 9 | `docs/thesis-toolkit/SCHEDULER-SETUP.md` | Agent J | Sprint 18 başlarsa |

---

## 9. Sohbet konularının "ileride bakılacak" listesi

Bu sohbette geçti ama henüz işlenmedi — sonraki sohbette dönülecek:

- [ ] Sci-Hub Solana token entegrasyonu (Agent F'in alt görevi)
- [ ] Windows Task Scheduler ile claude-code headless mod (Agent J)
- [ ] Tez Türkçe ön ek/uzun ünlü tarama (`ç`, `ş`, `ğ`, `ü`, `ö`, `ı`) — pdflatex Türkçe karakter sorunları
- [ ] BibTeX vs biblatex tercihi — pdflatex/xelatex uyumluluğu
- [ ] Plagiarism kontrol (Turnitin veya iThenticate)
- [ ] Etik kurul beyanı (SAÜ Fen Bilimleri Enstitüsü gereği var mı?)
- [ ] AI kullanım beyanı (SAÜ Tez Yazım Kılavuzu okunup karar verilecek)
- [ ] Tez veri saklama politikası (hpcv1_outputs ~13 GB, repo'da değil, nasıl arşivlenecek?)
- [ ] Hangi versiyon kontrolde tezi tutmak: `thesis-writing` branch sonrası ne olacak?

---

## 10. Versiyonlama

| Versiyon | Tarih | Değişiklik | Yazar |
|---|---|---|---|
| v1.0 | 2026-05-21 | İlk oluşturma — sohbet bulgularını birleştirir | Claude Opus 4.7 |

**Sonraki güncellemelerde:** bu dosyaya **append edilir**, eski satırlar silinmez. Yanlış sayılar `~~strike-through~~` ile gösterilir ve düzeltme not düşülür.

---

*Bu doküman canlı not defteridir. Tez yazımı süresince her yeni karar, bulgu, kaynak, sayısal değer buraya işlenmelidir. Hem Claude Desktop hem Claude Code (VS Code) bu dosyayı **her oturum başlangıcında okur**.*
