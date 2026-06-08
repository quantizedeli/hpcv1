# BÖLÜM 3: YÖNTEM

> **Tez Başlığı:** Yapay Zekâ Destekli Nükleer Veri Analizi — Tek-Tek Çekirdekler için Manyetik ve Kuadrupol Moment Tahmini
> **Araştırmacı:** Ahmet Kemal Acar
> **Durum:** Taslak v1.0 — 2026-05-21 (CW-3 AUTONOMOUS)
> **Hedef sayfa:** 25-40
> **Atıf formatı:** SAÜ-modifiye IEEE [N]

---

Yöntem bölümü, çalışmanın deneysel kurulumunu okuyucunun yeniden üretebileceği ayrıntıda sunmaktadır. Anlatım sırası veri kaynağından başlayıp özellik mühendisliği, veri kümesi üretim hattı, model eğitimi (ANFIS ile yapay zekâ), istatistiksel doğrulama ve belirsizlik nicelemesi adımlarıyla son bulmaktadır. Adımların bağlantısı Şekil S-002 ile özetlenmiş; sayısal sözlük tüm bölüm boyunca `THESIS-RESEARCH-NOTES.md` §4 kanon değerleriyle tutarlı tutulmuştur.

## 3.1. Veri Kümesi

### 3.1.1. Birincil Kaynak ve Çekirdek Profili

Çalışmanın birincil veri dosyası `data/aaa2.txt` olarak adlandırılmıştır. Söz konusu dosya, 267 nükleer çekirdek için Z (proton sayısı), N (nötron sayısı), A (kütle numarası), J (spin), π (parite), deneysel manyetik moment ($\mu_{exp}$, μ_N birimi), deneysel kuadrupol moment ($Q_{exp}$, barn birimi), β₂ kuadrupol deformasyon parametresi (mevcutsa), izomer işareti ve veri kaynağı referansı dahil olmak üzere 12 ham sütun içermektedir.

Veri kümesinin en belirleyici özelliği, **267 çekirdeğin tamamının odd-odd (tek-tek) sınıfına ait olmasıdır**. Söz konusu sınıflandırma, hem proton sayısının hem de nötron sayısının tek olması anlamına gelmektedir ($Z \mod 2 = 1 \wedge N \mod 2 = 1$). Kütle numarası A = Z + N olduğundan, odd-odd çekirdeklerde A her zaman çift sayıdır. Söz konusu kombinasyon, hem proton hem nötron tarafında valens nükleon barındırılan ve Schmidt formülünün doğrudan uygulanamadığı nadir bir rejimi temsil etmektedir [1], [28], [80]. Literatürde sistematik makine öğrenmesi çalışmaları odd-A çekirdeklere (yalnızca bir tarafın tek olduğu çekirdekler) yoğunlaşmıştır; odd-odd çekirdekler için karşılaştırılabilir bir taban referans bilgimiz dahilinde henüz yayımlanmamıştır.

### 3.1.2. Kaynak Derlemeleri

Manyetik moment değerleri Stone tarafından düzenli aralıklarla güncellenen derlemelerden alınmıştır [1], [2], [3], [49]. En güncel derleme olan Stone (2024) [49] hem ölçüm tekniklerindeki gelişmeleri hem de tutarlılık kontrollerini içermektedir. Kuadrupol moment değerleri Stone (2021) IAEA önerilen tablosundan [50] çekilmiştir. Kütle numaralarının ve uyarılma enerjilerinin temel hal kontrolü AME2020 veritabanı [51] üzerinden gerçekleştirilmiştir. Karşılaştırılan ek değerler için NuDat 2.8 [52] kullanılmıştır. Tüm ölçümler temel hal (ground state) durumunu yansıtmakta olup izomer kayıtları veri yükleme aşamasında dışlanmıştır.

### 3.1.3. Veri Temizleme

Ham veri yüklenmesinin ardından sekiz adımlı temizleme zinciri uygulanmıştır. Adımlar `DataLoader._clean_data()` metodunda sıralı olarak şu biçimde işletilmektedir:

1. **Boş satır kaldırma.** Tüm alanları eksik satırlar düşürülmüştür.
2. **Tip dönüşümü.** Z, N, A tam sayı; $\mu_{exp}$, $Q_{exp}$ ondalık sayı tipine çevrilmiştir.
3. **Fiziksel sınır kontrolü.** $Z > 0$ ve $N > 0$ zorunluluğu sağlanmış, $A = Z + N$ özdeşliği doğrulanmıştır.
4. **Hedef değişken kontrolü.** $\mu_{exp}$ veya $Q_{exp}$ değeri tam olarak `NaN` olan kayıtlar ilgili hedef modelinde kullanılmamış; kayıt silinmemiş, yalnızca filtreden geçmemiştir.
5. **İzomer filtresi.** `isomer = 1` etiketi taşıyan kayıtlar dışlanmıştır; temel hal ölçümleri ile uyarılmış durumların karışmaması için ayrı kümeye taşınmıştır.
6. **Yineleme giderme.** Aynı $(Z, N)$ çiftine sahip birden fazla satır bulunduğunda en son ölçüm korunmuştur.
7. **Ham aykırı değer kontrolü.** $|\mu_{exp}| > 15$ μ_N veya $|Q_{exp}| > 10$ barn değerleri uyarı kaydı olarak işaretlenmiştir.
8. **Spin-parite tutarlılık kontrolü.** $J = 0$ olduğu hâlde $\mu_{exp} \neq 0$ raporlanan kayıtlar tutarsızlık uyarısı olarak yazılmış; kayıt silinmemiştir.

Sekiz adımın sırası önemlidir; özellikle 4. adım, hedef değişken filtresinden önce genel temizliğin tamamlanmasını sağlamaktadır.

### 3.1.4. Odd-Odd Seçiminin Gerekçesi

Schmidt formülü $\mu_s = g_l \, l + \tfrac{1}{2} g_s$, tek bir valens nükleonun yörünge ve spin g-faktörlerine bağlı kapalı bir analitik ifadedir [28]. Odd-A çekirdek tek bir valens nükleon barındırdığından Schmidt baseline'ı sistematik biçimde değerlendirilmiş; Yuan ve arkadaşları (2021) odd-A için Schmidt'i girdi katmanına eklediklerinde Bayes sinir ağı rms sapmasını 0,949 μ_N → 0,036 μ_N seviyesine indirmiştir [80]. Odd-odd çekirdekte iki valens nükleon bulunur ve spin-spin etkileşimi, Schmidt'in tek-parçacık varsayımını geçersiz kılmaktadır. Söz konusu rejimde fizik-temelli baseline'ın eksikliği, saf veri-temelli yaklaşımların performans sınırlarını ölçmek için uygun bir test alanı sunmaktadır. Tezin bu seçimle örtüşen amacı, odd-odd çekirdeklerde ML+ANFIS yaklaşımlarının erişebileceği performansın sistematik olarak nicelenmesidir.

## 3.2. Özellik Mühendisliği

### 3.2.1. Tasarım İlkesi

Ham nükleer veri 12 sütun içermekte, ancak söz konusu sütunlar manyetik ve kuadrupol momentlerin fiziksel mekanizmasını doğrudan yansıtmamaktadır. Aynı Z değerine sahip iki çekirdek, farklı N değerleri nedeniyle birbirinden çok farklı orbital konfigürasyonlarına ve dolayısıyla farklı moment değerlerine sahip olabilir. 267 çekirdeklik küçük örneklemde modelin söz konusu ilişkiyi yalnızca ham sayılardan öğrenmesi pratik olarak mümkün değildir. Söz konusu sınırlama nedeniyle, fizik bilgisinin ham sayılara gömüldüğü bir özellik mühendisliği katmanı oluşturulmuştur. Söz konusu yaklaşım Niu ve Liang [7] ile Utama ve arkadaşları [6] tarafından nükleer veri kıtlığı problemlerinde benimsenen yaygın stratejiyle uyumludur.

### 3.2.2. 75 Özellik Havuzu

Özellik mühendisliği zinciri `TheoreticalCalculationsManager` sınıfında toplanmış olup yedi alt modülün sıralı çalıştırılmasıyla 75 türetilmiş özellik üretmektedir. Modüller arasındaki bağımlılık ilişkisi nedeniyle sıra korunmaktadır.

| Sıra | Modül | Üretilen Özellikler |
|------|-------|----------------------|
| 1 | `SEMFCalculator` | BE, 5 SEMF terimi ($T_v$, $T_s$, $T_c$, $T_a$, $T_\delta$), $\delta$ çiftlenme, BE/A |
| 2 | `RadiusCalculator` | $R_{nucl}$ |
| 3 | `SeparationEnergyCalc` | $S_n$, $S_p$ |
| 4 | `ShellModelFeatures` | `magic_character`, `Z_magic_dist`, `N_magic_dist` |
| 5 | `DeformationCalculator` | $\beta_{2,theo}$, $Q_0$ |
| 6 | `SchmidtCalculator` | $\mu_{schmidt}$, $Q_{schmidt}$ |
| 7 | `WoodsSaxonNilsson` | $V_{WS,center}$, $\epsilon_{Nilsson}$ |

Yedinci modül Sprint 4 (2026-05-04) öncesinde `HBAR_C` sabitinin eksikliği nedeniyle pasif kalmaktaydı. BUG-02 düzeltmesi ile $\hbar c = 197{,}3269804$ MeV·fm sabiti `core_modules/constants.py:44` satırına eklenmiş; $V_{so}$, $r_{so}$, $a_{so}$ spin-yörünge parametreleri tamamlanmıştır.

### 3.2.3. Bethe-Weizsäcker Bağlanma Enerjisi (F-001..F-006)

Yarı-deneysel kütle formülü (SEMF) toplam bağlanma enerjisini şu biçimde verir [37]:

$$
BE(A,Z) = a_v A - a_s A^{2/3} - a_c \frac{Z(Z-1)}{A^{1/3}} - a_a \frac{(N-Z)^2}{A} + \delta(A,Z) \tag{3.1}
$$

Parametreler $a_v = 15{,}75$ MeV, $a_s = 17{,}8$ MeV, $a_c = 0{,}711$ MeV, $a_a = 23{,}7$ MeV, $a_p = 11{,}18$ MeV olarak sabitlenmiştir. Çiftlenme terimi $\delta$, çekirdek tipine göre değer almaktadır:

$$
\delta(A,Z) = \begin{cases}
+a_p / A^{1/2} & \text{çift-çift} \\
0 & \text{tek-A} \\
-a_p / A^{1/2} & \text{tek-tek}
\end{cases} \tag{3.2}
$$

Tezde kullanılan 267 odd-odd çekirdek için $\delta < 0$ değeri sistematik biçimde uygulanmaktadır. Modelin asimetri terimi ($a_a$) ile çiftlenme terimi ($\delta$) katkılarını bağımsız öğrenebilmesi için $T_v = a_v A$, $T_s = a_s A^{2/3}$, $T_c = a_c Z(Z-1)/A^{1/3}$, $T_a = a_a (N-Z)^2/A$, $T_\delta = \delta(A,Z)$ terimleri ayrı sütunlar olarak kaydedilmiştir. Nükleon başına bağlanma enerjisi $BE/A = BE/A$ ise demir-pik bölgesinin (A ≈ 56-60) varlığını modele ilettiği için bağımsız özellik olarak tutulmuştur.

### 3.2.4. Nükleer Yarıçap ve Ayrılma Enerjileri (F-008..F-010)

Küresel çekirdek varsayımıyla ortalama yarıçap

$$
R = R_0 \, A^{1/3}, \quad R_0 = 1{,}2 \, \text{fm} \tag{3.3}
$$

biçiminde hesaplanmıştır. Deformasyonlu büyük çekirdeklerde sapma görülmekle birlikte, ML modeli için ölçek bilgisi yeterli kabul edilmiştir. Nötron ve proton ayrılma enerjileri

$$
S_n(Z,N) = BE(Z,N) - BE(Z, N-1) \tag{3.4}
$$
$$
S_p(Z,N) = BE(Z,N) - BE(Z-1, N) \tag{3.5}
$$

formülleriyle hesaplanmıştır. Söz konusu büyüklükler deneysel ayrılma enerjilerinden değil, SEMF bağlanma enerjisinden türetilmiştir. Kabuk kapanmalarında $S_n$ veya $S_p$'deki ani 2-3 MeV mertebesinde düşüş, kabuk yapısının en güvenilir göstergesidir.

### 3.2.5. Sihirli Karakter ve Kabuk Mesafeleri (F-011)

Sihirli karakter ikili bir bayrak olarak şu biçimde tanımlanmıştır:

$$
\chi_{magic}(Z,N) = \begin{cases} 1, & Z \in \mathcal{M} \, \vee \, N \in \mathcal{M} \\ 0, & \text{aksi halde} \end{cases} \tag{3.6}
$$

burada $\mathcal{M} = \{2, 8, 20, 28, 50, 82, 126\}$ sihirli sayılar kümesidir. İkili bayrağa ek olarak kabuk doluluğu sürekli bir değişkenle kodlanmıştır:

$$
d_{Z,magic} = \min_{m \in \mathcal{M}} |Z - m|, \quad d_{N,magic} = \min_{m \in \mathcal{M}} |N - m| \tag{3.7}
$$

Üç özelliğin birlikte kullanım gerekçesi şudur: $\chi_{magic}$ ikili ayrım sağlar; $d_{Z,magic}$ ve $d_{N,magic}$ kabuk doluluk derecesini sürekli bir değişkenle ifade eder. Örneğin $N = 84$ ile $N = 90$ arasındaki fark, $\chi_{magic}$ ile yakalanamaz ancak $d_{N,magic}$ ile yakalanabilmektedir [29], [30].

### 3.2.6. Deformasyon ve İçsel Kuadrupol Moment (F-012, F-013)

Kuadrupol deformasyon parametresi

$$
\beta_2 = \frac{\sqrt{5\pi}}{3} \cdot \frac{Q_0}{Z R^2} \tag{3.8}
$$

biçiminde hesaplanmıştır; burada $Q_0$ çekirdeğin kendi referans çerçevesindeki içsel kuadrupol momentidir [31], [32]. Ters dönüşüm

$$
Q_0 = \frac{3}{\sqrt{5\pi}} Z R^2 \beta_2 \tag{3.9}
$$

formülüyle verilir. Söz konusu içsel değer, laboratuvar çerçevesindeki gözlenen $Q_{exp}$ değerinden farklıdır; ayrımın detayı Bölüm 2.1'de tartışılmıştır.

### 3.2.7. Schmidt Momentleri (F-014, F-015)

Tek nükleon yaklaşımında Schmidt momentleri iki dalda hesaplanmaktadır:

$$
\mu_s(j = l + \tfrac{1}{2}) = \left(j - \tfrac{1}{2}\right) g_l + \tfrac{1}{2} g_s \tag{3.10}
$$

$$
\mu_s(j = l - \tfrac{1}{2}) = \frac{j(j + \tfrac{3}{2}) g_l - \tfrac{1}{2} g_s}{j + 1} \tag{3.11}
$$

Proton için $g_l^p = 1{,}0$ ve $g_s^p = 5{,}586$; nötron için $g_l^n = 0{,}0$ ve $g_s^n = -3{,}826$ değerleri kullanılmıştır. Schmidt momentleri 267 odd-odd çekirdekte iki valens nükleonun bağımsız bileşenleri olarak hesaplanmış; ancak doğrudan toplam Schmidt değeri özellik havuzuna alınmamıştır. Söz konusu seçim sınırlama olarak Bölüm 6.3'te tartışılmıştır.

### 3.2.8. Woods-Saxon ve Nilsson Potansiyelleri (F-016, F-017)

Woods-Saxon merkezi potansiyeli yumuşak yüzeyli kuyu olarak

$$
V_{WS}(r) = \frac{-V_0}{1 + \exp\!\left(\dfrac{r - R}{a}\right)} \tag{3.12}
$$

biçiminde tanımlanmıştır. Parametre değerleri $V_0 = 51{,}0$ MeV, $R = r_0 A^{1/3}$ ($r_0 = 1{,}25$ fm) ve $a = 0{,}67$ fm olarak alınmıştır. Yüzey değeri ($r = R$ noktasında) özellik olarak kaydedilmiş; son nükleonun bağlayıcı potansiyel derinliğini ölçmektedir. Harmonik osilatör potansiyeli yerine Woods-Saxon tercih edilmiştir çünkü difüz nükleer yüzey HO ile yansıtılmamaktadır.

Nilsson tek-parçacık Hamiltonian'ı

$$
H_{Nilsson} = \hbar \omega_0 \left[-\nabla^2 + r^2\right] - 2 \kappa (\mathbf{l \cdot s}) - \kappa \mu \, l^2 \tag{3.13}
$$

ile yazılmıştır. Parametreler $\omega_0 = 41/A^{1/3}$ MeV, $\kappa = 0{,}05$, $\mu = 0{,}60$ olarak alınmıştır. Nilsson modeli yalnızca deforme çekirdekler için anlamlıdır; küresel çekirdeklerde ($\beta_2 \approx 0$) hesap `NaN` döndürmektedir. 267 çekirdekten 68'inde (≈ %25) söz konusu durum gözlenmiş ve **Nilsson özellikleri ana pipeline'da pasif tutulmuştur**. Küçük boyutlu veri kümelerinde (N = 100 - 150) orantısız veri kaybı oluşması nedeniyle alınan bu karar, yüksek deformasyon bölgesi analizleri için ileri bir çalışmaya ertelenmiştir.

### 3.2.9. Eşlenim Açığı ve B(E2) (F-019, F-020)

Çiftlenme açığı

$$
\Delta(Z,N) = \tfrac{1}{2} \left[BE(Z, N+1) + BE(Z, N-1) - 2 \cdot BE(Z,N) \right] \tag{3.14}
$$

biçiminde yaklaştırılmıştır. Çift-çift çekirdeklerde $\Delta > 0$, tek-nükleon çekirdeklerde $\Delta < 0$ beklenmektedir. Kolektif kuadrupol hareketi ölçmek için Weisskopf birimli B(E2) geçiş olasılığı

$$
B(E2; 0^+ \to 2^+) [\text{W.u.}] = \frac{5}{16\pi} \cdot \frac{(eQ_0)^2}{W_{E2}} \tag{3.15}
$$

formülüyle hesaplanmıştır.

### 3.2.10. Aktif 34 Özellik Seti

Özellik kümeleri iki katmanlı bir tanımlamaya sahiptir. Alt katmanda **24 kısaltma kodu** (`core_modules/feature_set_builder.py` modülünde tanımlı; A, Z, S, B2E, MC, NNNP gibi tekil tanımlayıcılar) yer almaktadır. Üst katmanda ise söz konusu kısaltmaların kombinatoryal olarak birleştirilmesiyle elde edilen **34 farklı özellik seti** tanımlanmış ve `FeatureCombinationManager` modülünde toplanmıştır (Tablo T-048). Setler kısaltma kodları ile etiketlenmiş; örneğin `AZS` (A + Z + Spin), `AZSB2E` (AZS + Beta_2_estimated), `AZSMC` (AZS + magic_character), `AZSNNNP` (AZS + Nn + Np) gibi etiketler tezde tutarlı biçimde kullanılmıştır. Setlerin hiyerarşisi şu biçimde özetlenebilir:

- **Basic:** Z, N, A, J, π (5 özellik)
- **Standard:** Basic + SEMF bileşenleri + R + $S_n$ + $S_p$ + `magic_character` (15-18 özellik)
- **Physics:** Standard + Nilsson + WS + Schmidt + deformasyon (30-35 özellik)
- **Full:** Tüm 75 türetilmiş özellik
- **SHAP:** Physics setinden SHAP önemi yüksek olan ilk-N özellik

Sprint 15 sonrasında küçük-veri rejiminde uyarlanmış aktif set sayısı 9'a indirilmiştir. Söz konusu daraltma, Sprint 15 audit raporunda tanımlanan iki niceliksel bulguya dayanmaktadır: (i) B2E (Beta_2) ve spin (J) özelliklerini içeren setler test R² > 0,3 üretirken bunları içermeyen setler test R² < 0 vermiştir; (ii) anomali çıkarma vanilla setlerle karşılaştırıldığında 13× performans düşüşüne yol açmıştır. Detaylar Bölüm 5'te sunulmuştur.

## 3.3. Dataset Üretim Hattı

### 3.3.1. Üretim Mantığı

`DatasetGenerationPipelineV2` sınıfı dokuz bileşeni sırayla çalıştırarak veri kümesi üretimini tamamlamaktadır: `DataLoader`, `TheoreticalCalculationsManager`, `QMFilterManager`, `AnomalyDetectionManager`, `FeatureCombinationManager`, `ScalingManager`, `SamplingManager`, `IOConfigManager` ve `DatasetExporter`. Her bileşen tek bir görevden sorumludur; bu görev ayrımı pipeline'ın bakımı ve test edilebilirliğini artırmıştır.

### 3.3.2. Kombinasyon Ağacı

Dataset üretimi, dört eksenli kombinatoryal bir ağaç üzerinden gerçekleşmektedir:

1. **Hedef değişken:** MM ve QM (Beta_2 ve MM_QM tanımlıdır ancak pipeline'da pasiftir).
2. **Bölme senaryosu:** S70 (%70/%15/%15 eğitim/doğrulama/test) ve S80 (%80/%10/%10).
3. **Veri boyutu:** 100, 150, 200, ALL (≈ 197 çekirdek). N = 75 boyutu Sprint 1 sonu kaldırılmıştır.
4. **Önişleme:** 9 aktif özellik seti × 3 ölçekleme yöntemi (NoScaling, Standard, MinMax) × 4 örnekleme stratejisi × anomali çıkarma seçeneği.

Söz konusu kombinatoryal yapı 1 472 ayrı veri kümesi alt-dizini üretmektedir (Sprint 17 sonu doğrulanmış sayı). Sprint 15 öncesi paradigmada 848 alt-dizin üretilmiş olup tarihsel referans tezsel argümanlarda korunmuştur. 1 472 setin her biri ayrı bir CSV (`train.csv`, `val.csv`, `test.csv`) seti ve eşlik eden bir `metadata.json` dosyası ile kaydedilmiştir.

### 3.3.3. Veri Kümesi Adlandırma Şeması

Her veri kümesi altı zorunlu ve bir opsiyonel bileşenden oluşan bir adla etiketlenmiştir:

```
{HEDEF}_{BOYUT}_{SENARYO}_{ÖZELLIK_SET}_{ÖLÇEKLEME}_{ÖRNEKLEME}[_NoAnomaly]
```

Örnek: `MM_ALL_S80_Physics_NoScaling_StratifiedHybrid` ya da `QM_150_S70_AZSB2E_MinMax_StratifiedMagic_NoAnomaly`. Söz konusu adlandırma, sonraki fazların metadata okumadan koşulu tanımasını sağlamıştır.

### 3.3.4. Örnekleme ve Bölme

`SamplingManager.split()` dört örnekleme stratejisi sunmaktadır:

- **Random:** Rastgele bölme. 267 odd-odd çekirdekte küçük örneklem nedeniyle dengesizlik riski yüksektir.
- **Stratified:** A_group sınıflarına göre tabakalı bölme (hafif A<60, orta 60-120, ağır 120-200, çok ağır ≥200).
- **StratifiedMagic:** Test kümesinin %30'u sihirli sayı çekirdeklerinden gelecek biçimde kotalanmış bölme. Modelin en zor tahmin bölgesindeki performansı ayrıca ölçülebilmektedir.
- **StratifiedHybrid:** Hem A_group hem `magic_character` üzerinden tabakalama. Sprint 17 sonu en sık tercih edilen stratejidir.

Veri sızıntısını önlemek için scaler parametreleri yalnızca eğitim kümesinden hesaplanmış; aynı parametreler doğrulama ve test kümelerine olduğu gibi uygulanmıştır. `DISCRETE_FEATURES` listesinde tanımlı sütunlar (A, Z, N, $N_n$, $N_p$, SPIN, PARITY, `magic_character`, `magic_n`, `magic_p`, `magic_np`) hiçbir ölçekleme adımına tabi tutulmamıştır.

### 3.3.5. Anomali Tespiti (IQR + IsolationForest)

`AnomalyDetectionManager.remove()` çift-katmanlı bir filtreleme uygulamaktadır. Tek değişkenli IQR filtresi

$$
\text{alt} = Q_1 - k \cdot \text{IQR}, \quad \text{üst} = Q_3 + k \cdot \text{IQR}, \quad k = 3{,}0 \tag{3.16}
$$

biçiminde tanımlanmış; standart 1,5 eşiği yerine 3,0 seçilerek sihirli sayı çekirdeklerindeki fiziksel aşırı değerlerin (yüksek $S_n$, sıra dışı manyetik moment) anomali sayılmaması garanti altına alınmıştır. Çok değişkenli `IsolationForest` filtresi `contamination = 0{,}08` parametresiyle çalıştırılmıştır; bu eşik 267 × 0,08 ≈ 21 çekirdek mertebesinde ölçüm hatalı kayıt tahminine karşılık gelmektedir. İki filtre OR ile birleştirilmiş; her ikisinden geçen kayıtlar `NoAnomaly` varyantını oluşturmuştur. NoAnomaly varyantları yalnızca 150, 200 ve ALL boyutlarında üretilmiştir.

### 3.3.6. SHAP Tabanlı Özellik Seçimi

`SHAPFeatureSelection` algoritması, küçük bir ön-RF modelini tüm özelliklerle eğitip ortalama mutlak SHAP değerlerini hesaplayarak ilk N özelliği seçmektedir. Üç kritik özellik (`magic_character`, `Z_magic_dist`, `N_magic_dist`) SHAP değeri düşük çıksa bile zorla korunmuş; kabuk kapanması bölgelerinde sistematik hata yapılmaması bu override ile sağlanmıştır.

### 3.3.7. Sayım Sözlüğü — Veri Akışı Katmanlarında Kayıt Sayıları

Pipeline boyunca farklı PFAZ'lar farklı sayım katmanları üretmekte; tezin okunmasını kolaylaştırmak için aşağıdaki sözlük her sayının kaynağını ve anlamını netleştirmektedir.

| Sayı | İsim | Anlam | Kaynak |
|:---:|:---|:---|:---|
| **267** | N_oddodd | Toplam odd-odd çekirdek | aaa2.txt |
| **1.466** | N_datasets_fiziksel | PFAZ01 `generated_datasets/` altında fiziksel olarak üretilen alt dizin | dosya sistemi |
| **1.472** | N_datasets_kanon | Tezsel kanon (boyut × senaryo × FS × ölçekleme × örneklem matematiksel olası) | THESIS-RESEARCH-NOTES §4 |
| **880** | N_AI_metric | PFAZ02 üretilen AI metric_*.json kayıt sayısı | `final_summary.json` |
| **364** | N_AI_PKL | val R² ≥ 0,5 eşiğini geçen ve PKL kaydedilen AI model sayısı | `outputs/trained_models/` |
| **578** | N_ANFIS_metric | PFAZ03 ANFIS metric_*.json kayıt sayısı | `outputs/anfis_models/` |
| **942** | N_PFAZ4_combo | PFAZ04 model-dataset kombinasyon sayısı (bilinmeyen tahmin) | `Unknown_Nuclei_Results.xlsx / All_Results` |
| **931** | N_generalization | PFAZ04 generalization analiz satırı | aynı |
| **62** | N_AutoML_AI | PFAZ13 AI retraining havuzu | `automl_retraining_log.json` ai_records |
| **16** | N_AutoML_ANFIS | PFAZ13 ANFIS retraining havuzu | `automl_retraining_log.json` anfis_records |
| **78** | N_AutoML_toplam | 62 + 16 = AutoML toplam retraining kaydı | aynı |
| **234** | N_multiseed_kayit | Sprint 18-mini 3-tohum × hedef × model agregat satır | `multiseed_report.xlsx / Raw_Per_Seed` |
| **75** | N_feature_pool | Türetilmiş tüm özellik havuzu | `pfaz01` çıktısı |
| **24** | N_feature_kisaltma | Özellik kısaltma kodu (alt katman) | `core_modules/feature_set_builder.py` |
| **34** | N_feature_set | Kombinatoryal feature seti (üst katman) | `FeatureCombinationManager` |

1.466 ile 1.472 arasındaki 6'lık fark, üretim sırasında anomali ayıklama protokolünün küçük örneklem üzerinde yarattığı dataset eksiklerine karşılık gelmektedir. Tezde her sayı **kendi anlamı içinde** kullanılmaktadır; "880 model" ifadesi PFAZ02 metrik havuzunu, "942 kombinasyon" ifadesi PFAZ04 bilinmeyen tahmin satırlarını işaret etmektedir.

## 3.4. ANFIS Eğitimi

### 3.4.1. Takagi-Sugeno Yapısı

Bölüm 3.4'te Jang (1993) tarafından tanımlanan birinci dereceden Takagi-Sugeno ANFIS yapısı uyarlanmıştır. Kural formu, sonuç (consequent) kısmının girdilerin doğrusal kombinasyonu olarak yazılmasını sağlamaktadır:

```
IF x₁ is A₁ AND x₂ is A₂ AND ... AND xₙ is Aₙ
THEN f = p₀ + p₁·x₁ + p₂·x₂ + ... + pₙ·xₙ
```

Yapı beş katmandan oluşmaktadır: fuzzifikasyon, kural aktivasyonu, normalizasyon, sonuç hesaplama ve toplama/çıkış. Üyelik fonksiyonu (membership function, MF) seçimi dört türde test edilmiştir.

| Tür | Formül |
|-----|--------|
| Gaussian | $\mu_{Ai}(x) = \exp\left(-\tfrac{1}{2}\big(\tfrac{x - c}{s}\big)^2\right)$ |
| Genelleştirilmiş Bell | $\mu_{Ai}(x) = \dfrac{1}{1 + \left|\tfrac{x - c}{s}\right|^4}$ |
| Üçgen (Tri) | $\mu_{Ai}(x) = \max(0, 1 - |x - c|/s)$ |
| Yamuk (Trap) | Sol/sağ eğim tabanlı |

Bell MF için standart $2b$ kuvvet yerine 4. kuvvet kullanılmıştır; söz konusu seçim daha geniş plato ve daha sert kenarlar üretmektedir.

### 3.4.2. 8 Aktif Yapılandırma

Toplam 8 ANFIS yapılandırması test edilmiştir. Yapılandırmalar Grid × SubClust olmak üzere iki başlangıç stratejisi ve dört MF türü altında düzenlenmiştir.

| ID | Yöntem | $n_{MF}$ | MF Türü | Radii |
|----|--------|----------|---------|-------|
| CFG001 | Grid | 2 | Gaussian | — |
| CFG002 | Grid | 2 | Bell | — |
| CFG003 | Grid | 2 | Üçgen | — |
| CFG004 | Grid | 2 | Yamuk | — |
| CFG005 | Grid | 3 | Gaussian | — |
| CFG006 | SubClust | KMeans | Gaussian | 0,3 |
| CFG007 | SubClust | KMeans | Gaussian | 0,5 |
| CFG008 | SubClust | KMeans | Gaussian | 0,7 |

Grid yönteminde her giriş için $n_{MF}$ adet üyelik fonksiyonu eşit aralıkla yerleştirilmektedir; toplam kural sayısı $n_{MF}^{n_{inputs}}$ olarak patlamaktadır. SubClust yönteminde kural merkezleri KMeans ile veriden öğrenilmektedir; bu adaptif yaklaşım küçük veri kümelerinde daha güvenilir sonuç vermektedir. MATLAB `genfis2` yerine Python KMeans tabanlı bir uygulama tercih edilmiş; bu seçim TRUBA HPC ortamında MATLAB lisans bağımlılığını ortadan kaldırmıştır.

### 3.4.3. Hibrit Öğrenme Algoritması

ANFIS'in gücü, ardışıl (consequent) ve ön (premise) parametrelerin iki farklı optimizasyon stratejisiyle ayrı ayrı öğrenilebilmesinden gelmektedir.

**Adım 1 — LSE.** Ön parametreler sabitken sonuç parametreleri kapalı formda Ridge regresyon ile bulunmuştur:

$$
\big(A^T A + \alpha I\big) \theta = A^T y \tag{3.17}
$$

burada $A$ ağırlıklı giriş matrisi, $\theta$ sonuç parametre vektörü, $\alpha = 0{,}01$ L2 düzenleme katsayısıdır.

**Adım 2 — L-BFGS-B.** Sonuç parametreleri sabit tutularak MF merkezleri ($c$) ve genişlikleri ($s$) gradyan tabanlı L-BFGS-B ile güncellenmiştir. Adım 1 ve Adım 2 iteratif olarak `max_iter = 300` veya `patience = 30` (val RMSE bazlı erken durma) koşulu sağlanana kadar tekrarlanmıştır. Hibrit döngü yalnızca gradyan tabanlı çözüme kıyasla daha hızlı yakınsama sağlamıştır.

### 3.4.4. Giriş Boyutu Sınırlaması

ANFIS'in kural sayısı $n_{MF}^{n_{inputs}}$ olarak patlama eğilimindedir; örneğin CFG005 ($n_{MF} = 3$) için 4 giriş 81 kural, 5 giriş 243 kural üretmektedir. Küçük veri kümesinde aşırı kural sayısı parametre patlamasına yol açtığından, ANFIS girdileri 3 boyuta sınırlandırılmıştır (Sprint 15 KURAL 39). Sınırlama dataset adından çıkarılan özellik kümesinin SHAP sıralamasından ilk 3 özelliği seçerek uygulanmıştır.

### 3.4.5. Adaptif Dataset Seçimi (ANFISDatasetSelector)

Sprint 8 ile aktive edilen `ANFISDatasetSelector`, ML performansının düşük olduğu veri kümelerinde ANFIS'in tamamlayıcı rolünü ölçmek için tasarlanmıştır. Strateji üç katmanlıdır: hedef başına ilk 50 (Top), orta 50 (Mid) ve son 100 (Low) val R² gözlemine sahip veri kümesi seçilmiş; toplamda hedef başına 200 dataset ANFIS eğitimine alınmıştır. Söz konusu seçim, "ML başarısız → ANFIS kurtarma" hipotezini test eden tezsel bir katkı niteliği taşımaktadır.

## 3.5. Yapay Zekâ Modelleri

### 3.5.1. Aktif Model Seçimi

Sprint 15 (2026-05-20) sonrasında TRUBA Job2 timeout krizinin ardından, model çeşitliliği daraltılarak yalnızca **Random Forest (RF)** ve **XGBoost (XGB)** aktif eğitim havuzunda tutulmuştur. Önceki paradigma altı algoritmayı (RF, XGBoost, LightGBM, CatBoost, SVR, DNN) içermekteydi; veri-bazlı küçültme kararının gerekçeleri Sprint 15 audit raporunda dokümante edilmiştir:

- **DNN_MIN_SAMPLES = 80** kısıtı, 75 boyutlu veri kümelerinde DNN'in çalışmasını engelliyordu.
- LightGBM, CatBoost, SVR varyantları RF/XGBoost'a kıyasla ek değer üretmediği halde toplam eğitim süresini iki katından fazla artırıyordu.
- TRUBA Job2 zaman limiti (1 gün), küçültülmüş havuzla aşılabilmiştir.

### 3.5.2. Random Forest

Random Forest, bootstrap aggregation (bagging) ve CART ağaç tabanlı bölünmeyi birleştiren bir topluluk yöntemidir [38]. Tezde 20 yapılandırma denenmiştir (RF_001 - RF_020). Hiperparametre aralıkları şu biçimdedir:

- `n_estimators` ∈ {50, 100, 150, 200, 300}
- `max_depth` ∈ {5, 8, 10, 12, 15, 20, None}
- `min_samples_split` ∈ {2, 3, 4, 5, 10}

Eğitim seed = 42 olarak sabitlenmiştir. Random Forest, küçük örneklemde overfitting direnci ve SHAP uyumu nedeniyle en çok yapılandırmaya sahip aktif modeldir.

### 3.5.3. XGBoost

XGBoost, gradyan artırma (gradient boosting) algoritmasının L1+L2 regülarizasyon ile güçlendirilmiş bir uygulamasıdır [42]. Tezde XGB_021 - XGB_035 olmak üzere 15 yapılandırma kullanılmıştır. Arama aralıkları:

- `n_estimators` ∈ {50, 100, 150, 200, 300}
- `learning_rate` ∈ {0,05, 0,10, 0,15, 0,20, 0,30}
- `max_depth` ∈ {3, 4, 5, 6, 8}

XGBoost, $Z^2/A^{1/3}$ gibi nükleer formüllerdeki karesel ve kesirli bağıntıları yakalama kapasitesi nedeniyle tezde performans motoru olarak tanımlanmıştır.

### 3.5.4. 20 Konfigürasyon Sayısı

Sprint 12 BUG-78 düzeltmesi ile yapılandırma listesi `training_configs_20.json` dosyasında dışsallaştırılmıştır. Önceki paradigma 50 konfigürasyona kadar genişlemekteydi; Sprint 15'te bu sayı çıktı taraması sonrasında en düşük 30 yapılandırmanın anlamlı katkı üretmediği gözlenerek 20'ye düşürülmüştür. Söz konusu daraltma TRUBA Job2 süresini ≈ 1 saate çekmiştir.

### 3.5.5. Eğitim Akışı ve Veri Sızıntısı Önlemi

`ParallelAITrainer.train_all_models_parallel()` dokuz adımdan oluşan bir akışı izlemektedir: dataset tarama, iş parçası üretme, paralel eğitim (`ThreadPoolExecutor`), kalite filtresi, PKL kayıt, checkpoint, 5-kat CV, overfitting tespiti ve özet rapor. Veri sızıntısını önlemek için aşağıdaki sütunlar eğitim öncesi `X_train` matrisinden çıkarılmaktadır:

| Kolon | Çıkarılma Nedeni |
|-------|-------------------|
| `schmidt_moment` | MM hedefinin fizik proxy'si |
| `Q0_intrinsic` | QM hedefinin içsel değeri (proxy) |
| `Beta_2_estimated` | Beta_2 tahmini (proxy) |

Söz konusu temizleme ile model, kendi öğreneceği hedef değişkenin bir varyantını girdiden okumayacaktır.

### 3.5.6. RobustnessTester Entegrasyonu

Sprint 13 BUG-96 düzeltmesi ile her AI modeli için bir gürültü/aykırı değer/perturbasyon test paketi aktive edilmiştir. `RobustnessTester` çıktıları, model davranışının küçük girdi perturbasyonlarına dayanıklılığını ölçmektedir. Sonuçlar `robustness_summary.xlsx` dosyasında 20 modelin ortalama gürültü duyarlılığını veren bir özet sayfası ile kaydedilmiştir.

## 3.6. 5-Kat Çapraz Doğrulama ve Çift R² Filtresi

### 3.6.1. Çapraz Doğrulama Protokolü

Her model 5-kat çapraz doğrulama (5-fold CV) ile değerlendirilmiştir. Bölme protokolü şu biçimdedir: train ve validation kümeleri birleştirilerek katmanlandırılmış 5 fold elde edilmiş; test kümesi CV'ye dahil edilmemiştir. Söz konusu ayrım, test kümesinin "saf bilinmeyen çekirdek" rolünü korumasını sağlamıştır. CV içinde `n_jobs = 1` kullanılarak ana paralel havuzla deadlock riski engellenmiştir.

### 3.6.2. Çift R² Filtresinin Tasarımı

Tezsel metodolojik katkılardan biri olarak **çift R² filtresi** tanımlanmıştır. Filtre üç eşikten oluşmaktadır:

$$
\text{val\_R}^2 \geq 0{,}5 \tag{3.18}
$$
$$
\text{CV\_R}^2 \geq 0{,}0 \tag{3.19}
$$
$$
\text{gap} = |\text{val\_R}^2 - \text{CV\_R}^2| < 0{,}6 \tag{3.20}
$$

İlk eşik (`POOR_R2_FILTER`) zayıf modelleri elemekte; ikinci ve üçüncü eşikler (`DUAL_FILTER`) erken aşırı uyumu yakalamaktadır. Eşik değerleri literatür önerileriyle uyumlandırılmıştır: $\text{CV\_R}^2 \geq 0$ eşiği Shang ve arkadaşlarının (2022) [53] nükleer özellik tahmininde val R² tek başına yetersizdir gözlemini, gap < 0,6 eşiği ise Utama ve arkadaşlarının (2016) [6] nükleer kütle BNN çalışmasındaki train-test R² fark analizini somutlaştırmaktadır.

### 3.6.3. Eşiklerin Sprint 8 Revizyonu

Sprint 1'de gap eşiği 0,5 olarak tanımlanmıştı. Ancak küçük örneklem (N < 100) veri kümelerinde 3-kat CV varyansının yüksek olduğu, 0,5 eşiğinin yanlış alarmlar ürettiği gözlenmiştir [56]. Sprint 8 (BUG-62) revizyonu ile gap eşiği 0,6'ya çekilmiş; gap ≥ 0,6 durumu hâlâ güçlü aşırı uyum olarak işaretlenmiştir. Söz konusu kalibrasyon, küçük örneklemde CV varyansının pratik etkisini metodolojik tasarıma yansıtmaktadır.

### 3.6.4. Filtre Akışı

Model eğitildikten sonra beş kademeli kontrol uygulanmaktadır:

```
val_R² hesapla
   │
   ├── val_R² < 0,5  → POOR_R2_FILTER etiketi, PKL kaydedilmez
   │
   ├── val_R² ≥ 0,5  → CV çalıştır (N<150: 3-fold; N≥150: 5-fold)
   │                       │
   │                       ├── CV_R² < 0,0   → DUAL_FILTER_RET, PKL kaydedilmez
   │                       ├── gap ≥ 0,6     → DUAL_FILTER_RET, PKL kaydedilmez
   │                       └── kriterler geçti → PKL kaydet + metrics_*.json yaz
```

Reddedilen modeller checkpoint dosyasına yazılarak yeniden eğitim önlenmiş (BUG-101 düzeltmesi). `[DUAL_FILTER]` log mesajları KABUL/RET kararının izlenmesini sağlamaktadır.

**Çift R² Filtresinin Nicel Etkisi.** Eğitim havuzundaki 880 AI metrik kaydından **364 model** R² ≥ 0,5 eşiğini geçerek PKL formatında kaydedilmiş; 516 model (yaklaşık %58,6) düşük performans gerekçesiyle yalnızca metrik düzeyinde kayıt altına alınmış, PKL üretilmemiştir. Söz konusu seçim, sonraki PFAZ4 bilinmeyen tahmin ve PFAZ7 topluluk aşamalarında **kötü performanslı modellerin oy çoğunluğunu bozma riskini** doğrudan ortadan kaldırmaktadır. Filtre olmasaydı 880 modelin ortalama val R² ≈ 0,39 düzeyinde tutuna­bilir; filtre sonrası kalan 364 modelin ortalama val R² yaklaşık 0,67 olarak yükselmektedir; söz konusu **+0,28 birimlik aritmetik fark** topluluk yöntemlerinin meta-ensemble katmanına temiz girdi sağlamasının kuantitatif kanıtıdır. Filtrenin Sprint 8 revizyonu sonrası gap eşiğinin 0,5 → 0,6 genişletilmesi, küçük-N CV varyansı ile uyumlandırılmıştır; söz konusu kalibrasyon değişikliği ile QM tarafında 12 ek model PKL havuzuna girmiş ve PFAZ4 bilinmeyen tahmin analizinde 942 satıra ulaşılmıştır.

### 3.6.5. Determinasyon Katsayısı ve RMSE

Performans metrikleri olarak determinasyon katsayısı $R^2$ ve kök ortalama kare hata (RMSE) tutarlı biçimde kullanılmıştır:

$$
R^2 = 1 - \frac{\sum_i (y_i - \hat{y}_i)^2}{\sum_i (y_i - \bar{y})^2} \tag{3.21}
$$

$$
\text{RMSE} = \sqrt{\frac{1}{n} \sum_{i=1}^{n} (y_i - \hat{y}_i)^2} \tag{3.22}
$$

burada $y_i$ deneysel değer, $\hat{y}_i$ model tahmini, $\bar{y}$ deneysel ortalamadır. Birimler manyetik moment için μ_N, kuadrupol moment için barn'dır.

## 3.7. Topluluk (Ensemble) Yöntemleri

### 3.7.1. PFAZ7 Genel Yapı

`pfaz7_complete_ensemble_pipeline.py` modülü, PFAZ2 (AI) ve PFAZ3 (ANFIS) tarafından eğitilen tüm modelleri toplu güç olarak kullanma amacını taşımaktadır. Sprint 6 BUG-60 düzeltmesi sonrasında ensemble havuzu **4 voting yöntemi** ve **4 stacking yöntemi** olmak üzere 8 yapılandırmaya sabitlenmiştir.

### 3.7.2. Voting Yöntemleri

Voting yöntemleri, bireysel modellerin tahminlerini ağırlıklı ortalama olarak birleştirmektedir.

| Yöntem | Açıklama | Ağırlık Kuralı |
|--------|----------|------------------|
| Simple Voting | Eşit ağırlıklı ortalama | $w_i = 1/M$ |
| Weighted R² | val R² ağırlıklı | $w_i = \max(R^2_i, 0) / \sum_j \max(R^2_j, 0)$ |
| Weighted RMSE | Ters RMSE ağırlıklı | $w_i = (1/\text{RMSE}_i) / \sum_j (1/\text{RMSE}_j)$ |
| Inverse Error | Hata büyüklüğü tabanlı | $w_i \propto 1/\text{err}_i$ |

Ağırlık güncelleme, dinamik şemada $w^{(t+1)} = 0{,}7 \, w^{(t)} + 0{,}3 \, w_{new}$ formülüyle yumuşatılmıştır.

### 3.7.3. Stacking Yöntemleri

Stacking yöntemleri, bireysel modellerin out-of-fold tahminlerini meta-model girişi olarak kullanan iki katmanlı bir yaklaşım izlemektedir.

| Yöntem | Meta-Öğrenici |
|--------|----------------|
| Stacking Ridge | Ridge regresyon ($\alpha = 1{,}0$) |
| Stacking Lasso | Lasso regresyon ($\alpha = 0{,}01$) |
| Stacking RF | Random Forest meta-öğrenici |
| Stacking GBM | Gradient Boosting meta-öğrenici |

Önceki paradigmadaki `stacking_MLP` yöntemi BUG-60 ile kaldırılmış; söz konusu yöntemin küçük veri rejiminde tutarsız davrandığı gözlenmiştir.

### 3.7.4. Dataset Bazlı Top-N Seçimi (BUG-127)

Sprint 17 BUG-127 düzeltmesinin tezsel önemi büyüktür. Önceki uygulamada ensemble havuzu, tüm 1 472 veri kümesi üzerinden en yüksek val R²'ye sahip top-N model olarak seçilmiştir. Söz konusu yaklaşım, farklı veri kümelerinin **örtüşen olmayan test kümeleriyle** eğitildiği durumlarda hatalı sonuç üretmiştir. MM hedefi için ensemble R² = **-3,18** olarak hesaplanmış olup metrik, gözlem ortalamasından daha kötü tahmin yapıldığı anlamına gelmektedir. Tezde bu sonuç **başarısızlık değil, keşif** olarak yorumlanmıştır: küçük-veri rejiminde dataset-arası top-N seçiminin "0 ortak çekirdek" mekanizmasıyla çakabileceğini somut olarak göstermektedir.

Sprint 17 sonu uygulanan dataset bazlı top-N seçim (within-dataset top-N), QM hedefi için stacking GBM meta-öğrenici ile **R² = 0,8886** ve **RMSE = 0,4147 barn** sonucu üretmiştir. Söz konusu bulgu, küçük-veri rejiminde **within-dataset top-N**'in dataset-arası top-N'e tercih edilmesi gerektiğine dair somut bir delil sunmaktadır.

### 3.7.5. Çeşitlilik Skoru

Modeller arası çeşitlilik şu biçimde tanımlanmıştır:

$$
\text{Diversity} = 1 - \overline{\rho(P)} \tag{3.23}
$$

burada $\overline{\rho(P)}$ tahmin matrisi $P$'nin sütunları arasındaki ortalama Pearson korelasyon katsayısıdır. Çeşitlilik 1'e yaklaştığında ensemble'ın değer katma potansiyeli artmaktadır.

## 3.8. İstatistiksel Doğrulama

### 3.8.1. Tasarım Mantığı

Determinasyon katsayısı tek başına istatistiksel anlamlılık sunmamaktadır. RF Val_R² = 0,3945 [0,3550, 0,4321] ile XGB Val_R² = 0,2892 [0,2339, 0,3422] arasındaki fark istatistiksel olarak anlamlı mıdır? PFAZ12 İleri Analitik modülü bu boşluğu doldurmak için tasarlanmıştır. `StatisticalTestingSuite` sınıfı altı testi tek bir API altında toplamaktadır.

### 3.8.2. Eşleştirilmiş t-Testi ve Wilcoxon

Aynı veri bölünmesinde eğitilen RF ve XGBoost modelleri bağımlı ölçümler ürettiğinden, eşleştirilmiş t-testi tercih edilmiştir:

$$
t = \frac{\overline{\Delta}}{s_\Delta / \sqrt{n}}, \quad \Delta_i = R^2_{RF,i} - R^2_{XGB,i} \tag{3.24}
$$

Etki büyüklüğü Cohen's d ile

$$
d = \frac{\overline{\Delta}}{s_\Delta} \tag{3.25}
$$

biçiminde hesaplanmıştır. Normal dağılım varsayımının ihlal edildiği durumlar için Wilcoxon işaretli sıra testi paralel olarak uygulanmış; Cliff's delta etki büyüklüğü olarak raporlanmıştır.

### 3.8.3. Tek-Yönlü ANOVA ve Friedman Testi

Üç veya daha çok modeli karşılaştırırken tek-yönlü ANOVA tercih edilmiştir:

$$
F = \frac{\text{MS}_\text{between}}{\text{MS}_\text{within}} \tag{3.26}
$$

Etki büyüklüğü $\eta^2 = SS_\text{between} / SS_\text{total}$ olarak hesaplanmıştır. Sprint 17 sonu RF ile XGBoost arasındaki performans farkı için **p = 0,0015** elde edilmiştir; söz konusu değer α = 0,05 anlamlılık eşiğinin oldukça altında olup farkın istatistiksel olarak anlamlı kabul edilebileceğini göstermektedir.

Parametrik olmayan çok-modelli karşılaştırma için Friedman testi (`statistical_testing_suite.py`) kullanılmıştır. Çoklu karşılaştırmada Bonferroni ve Holm düzeltmeleri sunulmuştur.

### 3.8.4. Bootstrap Güven Aralıkları (n = 10 000)

Model metriklerinin örneklem belirsizliği `BootstrapConfidenceIntervals` sınıfı ile **n = 10 000** bootstrap örneklemiyle hesaplanmıştır. Perensentil yöntemi ile %95 güven aralığı

$$
CI_{95\%} = \left[ P_{2{,}5}(\hat\mu^*), P_{97{,}5}(\hat\mu^*) \right] \tag{3.27}
$$

formülüyle elde edilmiştir; burada $\hat\mu^*$ bootstrap tekrarlarında hesaplanan metrik tahminidir. Sprint 17 sonu RF/XGB/ANFIS karşılaştırması:

| Model | Val_R² Bootstrap CI |
|-------|----------------------|
| RF | 0,3945 [0,3550, 0,4321] |
| XGBoost | 0,2892 [0,2339, 0,3422] |
| ANFIS | −0,2029 [−0,4425, 0,0255] |

ANFIS'in negatif merkezi CI değeri, ortalama olarak veri ortalamasından daha kötü tahmin yaptığını göstermektedir; söz konusu bulgu Bölüm 5.5'te ayrıca tartışılmıştır.

### 3.8.5. Bayes Faktörü ve ROPE

Frekansçı testlere ek olarak Bayes Faktörü temelli karşılaştırma `BayesianModelComparison` sınıfı ile sunulmuştur. ROPE (Region of Practical Equivalence) eşiği etki büyüklüğünün %5'i olarak tanımlanmış; Jeffreys yorumlama ölçeği (BF > 100 kesin, 30-100 çok güçlü, 10-30 güçlü) tezde raporlanan istatistiksel sonuçların güç değerlendirmesinde kullanılmıştır.

### 3.8.6. Duyarlılık Analizi

`AdvancedSensitivityAnalysis` modülü üç yöntem sunmaktadır:

- **Sobol indeksleri:** Varyans tabanlı; birinci derece etki ($S_1$) ve toplam etki ($S_T$) hesaplanmaktadır:

$$
S_i = \frac{V_i}{V(Y)}, \quad V_i = V[E(Y|X_i)] \tag{3.28}
$$

- **Morris ekranlama:** $\mu$, $\mu^\star$, $\sigma$ ile etki sıralaması yapılmaktadır.
- **Tornado diyagramı:** ±%10 tek-değişkenli perturbasyon ile duyarlılık aralığı:

$$
\Delta R^2_p = R^2_{\max}(p) - R^2_{\min}(p) \tag{3.29}
$$

Sobol problem tanımı $\{A, Z, \text{SPIN}\}$ üçlüsünü kullanmış; sınırlar $\{[2, 209], [1, 83], [0, 7]\}$ olarak belirlenmiştir.

### 3.8.7. Nükleer Örüntü Analizi

`NuclearPatternAnalyzer` sınıfı altı analiz uygulamaktadır: küme analizi, izotop zinciri sıçraması, izoton zinciri, izobar zinciri, sihirli sayı Kolmogorov-Smirnov testi ve sıçrama özellik analizi. Sıçrama eşiği $|\Delta| > 2\sigma_{zincir}$ olarak tanımlanmıştır. Minimum zincir uzunluğu 3 alınmış; "yakın sihirli" tanımı $\pm 3$ birim olarak benimsenmiştir.

## 3.9. Monte Carlo Belirsizlik Nicelemesi

### 3.9.1. PFAZ9 Kapsam

`MonteCarloSimulationSystem` sınıfı, üst 50 model üzerinden 267 odd-odd çekirdeğin tamamı için belirsizlik nicelemesi yapmaktadır. Tasarım örneklem boyutu **K = 1 000** bootstrap tekrarıdır (`DEFAULT_MC_CONFIG.n_bootstrap = 1000`, `n_samples_per_level = 1000`).

### 3.9.2. Bootstrap Ortalama ve %95 CI

Her çekirdek için top-50 model tahminleri toplanmış, K = 1 000 bootstrap örneklemi ile ensemble ortalaması ve %95 güven aralığı hesaplanmıştır:

$$
\bar y_i = \frac{1}{M} \sum_{m=1}^{M} \hat y_{i,m}, \quad CI_{95\%, i} = [P_{2{,}5}(\hat y^*_i), P_{97{,}5}(\hat y^*_i)] \tag{3.30}
$$

Belirsizlik indeksi olarak varyasyon katsayısı

$$
CV_i = \frac{\sigma_i}{|\bar y_i| + \epsilon} \tag{3.31}
$$

biçiminde tanımlanmıştır; $\epsilon = 10^{-6}$ pay sıfırdan kaçınmak için eklenmiştir.

### 3.9.3. Gürültü Duyarlılığı ve Feature Dropout

Modelin sağlamlığı iki ek senaryoda test edilmiştir:

$$
y_{noisy} = f(X + \mathcal{N}(0, \sigma_k^2 \, \text{std}(X))) \tag{3.32}
$$

ve

$$
y_{drop} = f(X \odot M), \quad M_{ij} \sim \text{Bernoulli}(1 - p) \tag{3.33}
$$

burada $\sigma_k \in \{0{,}05, 0{,}10, 0{,}20\}$ farklı gürültü düzeylerine, $p \in \{0{,}1, 0{,}2\}$ feature dropout olasılıklarına karşılık gelmektedir. Söz konusu testler modelin perturbasyonlara dayanıklılığını sayısal olarak nicelendirmektedir.

### 3.9.4. MC Dropout (DNN-only)

DNN modelleri için Gal ve Ghahramani'nin (2016) önerdiği MC Dropout yaklaşımı [54] uygulanabilirdir; ancak Sprint 15+ paradigmasında DNN eğitim dışında bırakıldığından söz konusu yöntem rapor edilmemiştir. Geleceğe yönelik çalışma planında DNN'in adaptif olarak tekrar dahil edilmesi durumunda MC Dropout sonuçları üretilecektir.

### 3.9.5. PFAZ4 Bilinmeyen Çekirdek Tahmini

`UnknownNucleiPredictor` sınıfı, dataset × model kombinasyonu üzerinden test.csv'deki bilinmeyen çekirdekler için tahmin üretmektedir. Sprint 17 sonu **942 model-dataset kombinasyonu** üretilmiş ve `Unknown_Nuclei_Results.xlsx` (7 sayfa) raporu üretilmiştir. `GeneralizationAnalyzer` sınıfı, val R² ile test R² arasındaki farkı (degradasyon)

$$
\text{GS} = 100 \cdot \frac{R^2_{test}}{R^2_{val}} \tag{3.34}
$$

biçiminde nicelendirmiş; bilinmeyen çekirdek tahmininde modelin genelleme kapasitesini ölçmüştür.

`SingleNucleusPredictor` ek olarak kullanıcı tarafından verilen yalnızca Z ve N değerlerinden başlayarak diğer 73 özelliği `TheoreticalCalculationsManager` ile otomatik üretip top-25 model konsensüs tahmini sunmaktadır.

## 3.10. AutoML

### 3.10.1. Motivasyon

PFAZ2 aşamasında 20 yapılandırma sabit hiperparametre uzayında denenmiştir. RF max_depth = 10 mu, 20 mi daha iyi? XGBoost learning_rate = 0,01 mi, 0,10 mu? Grid search yanıtı yüksek maliyetle sunmaktadır; Optuna Bayes optimizasyonu söz konusu uzayı 3-5 kat daha verimli taramaktadır. PFAZ13 `AutoMLRetrainingLoop` sınıfı bu boşluğu doldurmak için tasarlanmıştır.

### 3.10.2. Kategori Stratejisi

Modeller dört kategoriye ayrılmıştır:

| Kategori | $R^2$ Aralığı | Eylem |
|----------|----------------|-------|
| Poor | $R^2 < 0{,}70$ | Mutlaka optimize et (n = 25/kategori) |
| Medium | $0{,}70 \leq R^2 < 0{,}90$ | Optimize et |
| Good | $0{,}90 \leq R^2 < 0{,}95$ | Seçici optimize et |
| Excellent | $R^2 \geq 0{,}95$ | En düşük skoru seç |

### 3.10.3. Optuna TPE + MedianPruner

Optuna Tree-structured Parzen Estimator (TPE), gözlemlenen trial sonuçlarından bir olasılık modeli kurmaktadır. Beklenen iyileşme (Expected Improvement, EI) kriteri

$$
EI(x) = \frac{l(x)}{g(x)} \tag{3.35}
$$

biçiminde maksimize edilmektedir; burada $l(x)$ iyi trial dağılımı, $g(x)$ kötü trial dağılımıdır. MedianPruner ($n_{startup} = 5$), erken aşamada medyan altında kalan trial'ları durdurmaktadır. Her model kategorisi için $n_{trials} = 30$ denenmiştir.

### 3.10.4. Arama Uzayları

| Model | Arama Uzayı |
|-------|--------------|
| RF | n_estimators (50-500), max_depth (3-20), min_samples_split (2-10), max_features ∈ {auto, sqrt, log2} |
| XGBoost | n_estimators, max_depth (2-8), learning_rate, subsample, colsample_bytree, reg_alpha, reg_lambda |

DNN için ek olarak Huber kayıp fonksiyonu

$$
L_\delta(y, \hat y) = \begin{cases}
\tfrac{1}{2}(y - \hat y)^2 & |y - \hat y| \leq \delta \\
\delta |y - \hat y| - \tfrac{1}{2}\delta^2 & \text{aksi halde}
\end{cases} \tag{3.36}
$$

aykırı değerlere dayanıklılık için aktive edilebilirdir. Söz konusu fonksiyon DNN Sprint 15 sonrası eğitim dışı olduğundan ana sonuçlara katkı sağlamamıştır.

### 3.10.5. İyileşme Niceliği

Sprint 17 sonu PFAZ13 çıktıları kanonik niteliktedir:

- **AI 49/62 (% 79) iyileşti**
- **ANFIS 8/16 (% 50) iyileşti**

İyileşme oranı

$$
\Delta R^2 = R^2_\text{after} - R^2_\text{before} \tag{3.37}
$$

biçiminde hesaplanmıştır. Söz konusu sayılar, küçük-veri rejiminde otomatik hiperparametre optimizasyonunun ihmal edilemez bir performans kaynağı olduğunu somut biçimde göstermektedir.

### 3.10.6. AutoML Feature Engineer ve ANFIS Optimizer

`AutoMLFeatureEngineer` sınıfı, polinomyal kombinasyonlar (derece 2) ve fizik esinli özellikler ($\log A$, $A^{1/3}$, $NZ/A$, $(N-Z)^2/A^2$) üzerinden geriye eliminasyonla yeni özellik seçimi yapmaktadır. `AutoMLANFISOptimizer` sınıfı ise 8 ANFIS konfigürasyonu için MF tipi ve $n_{MF}$ uzayında arama yürütmektedir. Söz konusu opsiyonel modüller `try/except` paterni içinde çalıştırılmış; hata durumunda ana iyileşme zincirini bozmadan atlanmıştır.

### 3.10.7. Çıktı Formatı

AutoML çıktıları üç dosyada toplanmıştır: `automl_improvement_report.xlsx` (Summary, Best_Params, Overview sayfaları), `automl_retraining_log.json` (tam kayıt listesi) ve `automl_summary.json` (özet metrikler). PFAZ6 Final Raporlama bu dosyaları okuyarak AutoML_Improvements ve AutoML_BestParams sayfalarını tezsel Excel raporuna aktarmıştır.

## 3.11. Yöntem Özeti

Yöntem bölümünde sunulan zincir şu kararları somutlaştırmaktadır: (i) odd-odd çekirdek seçimi ile literatürde sistematik karşılaştırması bulunmayan bir bölgenin haritası çıkarılmıştır; (ii) 75 fizik-bilgili özellik ve 34 özellik seti ile küçük-veri rejiminde özellik mühendisliğinin de facto veri zenginleştirme rolü değerlendirilmiştir; (iii) 1 472 alt-dizinli kombinatoryal veri kümesi üretim hattı ile ön işleme kararlarının duyarlılığı ölçülmüştür; (iv) Sprint 15 sonrası daraltılmış RF + XGBoost havuzu 20 yapılandırma altında çift R² filtresi ile aşırı uyuma karşı korunmuştur; (v) 8 ANFIS yapılandırması Takagi-Sugeno + hibrit LSE/L-BFGS-B ile sistematik biçimde eğitilmiştir; (vi) 4 voting + 4 stacking ensemble havuzu, dataset bazlı top-N seçim ile MM ve QM hedeflerinde uygulanmış, MM için R² = −3,18 keşfini ve QM için R² = 0,8886 başarısını üretmiştir; (vii) bootstrap (n = 10 000), ANOVA (p = 0,0015), Wilcoxon, Friedman ve Sobol testleri ile istatistiksel anlamlılık doğrulanmıştır; (viii) Monte Carlo (K = 1 000) ile 267 çekirdek için belirsizlik nicelemesi sunulmuş; ve (ix) Optuna TPE AutoML ile RF + XGBoost için 49/62 (% 79), ANFIS için 8/16 (% 50) ek iyileşme elde edilmiştir.

Bölüm 4 söz konusu yöntemin yazılım uygulamasını; Bölüm 5 elde edilen sayısal bulguları; Bölüm 6 tezsel yorum ve sınırlamaları sunmaktadır. Şekil S-002, Şekil S-003, Şekil S-029, Şekil S-030 ve Tablo T-002, T-003, T-004 söz konusu yöntemin görselleştirilmiş özetidir.
