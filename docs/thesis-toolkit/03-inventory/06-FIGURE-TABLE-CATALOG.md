# 06 — Figure & Table Catalog (Şekil, Tablo, Formül, Algoritma Merkezi Sicili)

> ⚠️ **Bu dosya araştırma süresince DOLDURULACAK.** Her faz analizi sırasında tespit edilen formül/şekil/tablo/algoritma buraya numaralı kayıt edilir.

> **ID Sistemi:**
> - **F-NNN:** Formula (Formül)
> - **S-NNN:** Şekil (Figure)
> - **T-NNN:** Tablo
> - **A-NNN:** Algoritma
> - **C-NNN:** Kod Referansı (cross-reference için, opsiyonel)

> **Kullanım:** Faz dokümanları (phases/faz-NN-*.md) bu dosyaya ID ile referans verir. Tezde Şekil 3.4 olarak yer alacak görseller burada izlenir.

---

## İçindekiler

1. [Format Kuralları](#format-kuralları)
2. [Bölüm A: Formüller](#bölüm-a-formüller)
3. [Bölüm B: Algoritmalar](#bölüm-b-algoritmalar)
4. [Bölüm C: Şekiller](#bölüm-c-şekiller)
5. [Bölüm D: Tablolar](#bölüm-d-tablolar)
6. [Bölüm E: Tez Bölüm Eşleştirmesi](#bölüm-e-tez-bölüm-eşleştirmesi)
7. [Versiyonlama](#versiyonlama)

---

## Format Kuralları

### Formül Girişi

```markdown
### F-NNN: [Formül Adı]

**Eklendi:** YYYY-MM-DD  
**Faz:** Faz N  
**Kategori:** [Önişleme | İstatistik | Loss | Metrik | Fizik | ...]

**LaTeX:**
$$
y = f(x; \theta)
$$

**Değişkenler:**
- $y$: ... (birim)
- $x$: ... (birim)
- $\theta$: ... (parametre)

**Kaynak:** [Yazar, Yıl, başlık] veya [Repo türetimi]  
**Kod referansı:** `src/path/file.py:LINE`  
**Tezdeki yer:** §3.X / Eq. (3.X)

**Notlar:** [Varyantlar, alternatif yazımlar]
```

### Algoritma Girişi

```markdown
### A-NNN: [Algoritma Adı]

**Eklendi:** YYYY-MM-DD  
**Faz:** Faz N  
**Kaynak:** [Yazar, Yıl] veya "Bu çalışma"

**Pseudocode (özet):**
```
Input: ...
Output: ...

1. ...
2. ...
3. ...
```

**Karmaşıklık:** O(...)  
**Kod referansı:** `src/path/file.py:LINE`  
**Tezdeki yer:** §3.X / Algoritma 3.X

**Bağlı formüller:** F-NNN, F-NNN
```

### Şekil Girişi

```markdown
### S-NNN: [Şekil Adı]

**Eklendi:** YYYY-MM-DD  
**Faz:** Faz N  
**Tip:** [diyagram | grafik | spektrum | ısı haritası | mimari | konfüzyon matrisi | ...]

**Caption (TR):**
"Şekil 3.X: [Başlık]. [1-3 cümle açıklama]."

**Kaynak (kod):** `src/path/visualize.py:LINE`  
**Veri:** [hangi run, ne tarih, ne sample]  
**Çıktı format:** [PNG, PDF, SVG]  
**Çözünürlük:** [DPI]

**Tezdeki yer:** Şekil 3.X (§3.X)

**Bağlı formüller:** F-NNN
**Bağlı tablolar:** T-NNN
```

### Tablo Girişi

```markdown
### T-NNN: [Tablo Adı]

**Eklendi:** YYYY-MM-DD  
**Faz:** Faz N  
**Tip:** [hiperparametre | metrik | karşılaştırma | sabit | konfigürasyon | ...]

**Caption (TR):**
"Tablo 3.X: [Başlık]"

**Sütunlar:**
| Sütun 1 | Sütun 2 | ... |
|---------|---------|-----|

**Kaynak:** [kod / manuel derleme / paper]  
**Tezdeki yer:** Tablo 3.X (§3.X)
```

---

## Bölüm A: Formüller

> **Doluluk:** ⏳ Faz analizleri sırasında doldurulacak.

> **ID atama kuralı:** Sıralı (F-001, F-002, ...). Aynı formül iki fazda kullanılırsa aynı ID, "Faz" kısmında çoklu listele.

### Formül Index Tablosu

| ID | Ad | Faz | Kategori | Kod Ref | Durum |
|----|-----|-----|----------|---------|-------|
| F-001 | SEMF Toplam Baglanma Enerjisi | Faz 01 | Fizik | `semf_calculator.py:40` | ✅ |
| F-002 | SEMF Hacim Terimi | Faz 01 | Fizik | `semf_calculator.py:40` | ✅ |
| F-003 | SEMF Yuzey Terimi | Faz 01 | Fizik | `semf_calculator.py:41` | ✅ |
| F-004 | SEMF Coulomb Terimi | Faz 01 | Fizik | `semf_calculator.py:42` | ✅ |
| F-005 | SEMF Asimetri Terimi | Faz 01 | Fizik | `semf_calculator.py:43` | ✅ |
| F-006 | SEMF Eslenme Terimi | Faz 01 | Fizik | `semf_calculator.py:44-53` | ✅ |
| F-007 | Nukleon Basina Baglanma Enerjisi | Faz 01 | Fizik | `semf_calculator.py:60` | ✅ |
| F-008 | Nukleer Yaricap | Faz 01 | Fizik | `constants.py:41` | ✅ |
| F-009 | Notron Ayrilma Enerjisi | Faz 01 | Fizik | `tcm.py:161` | ✅ |
| F-010 | Proton Ayrilma Enerjisi | Faz 01 | Fizik | `tcm.py:162` | ✅ |
| F-011 | Sihirli Karakter Skoru | Faz 01 | Fizik | `tcm.py:202` | ✅ |
| F-012 | Beta_2 Deformasyon Parametresi | Faz 01 | Fizik | `semf_calculator.py:259` | ✅ |
| F-013 | Ozsel Kuadrupol Moment Q0 | Faz 01 | Fizik | `tcm.py:258` | ✅ |
| F-014 | Schmidt Momenti j=l+1/2 | Faz 01 | Fizik | `tcm.py:291` | ✅ |
| F-015 | Schmidt Momenti j=l-1/2 | Faz 01 | Fizik | `tcm.py:311` | ✅ |
| F-016 | Woods-Saxon Merkezi Potansiyeli | Faz 01 | Fizik | `woods_saxon.py:38` | ✅ |
| F-017 | Nilsson Tek-Parcacik Enerjisi | Faz 01 | Fizik | `nilsson_model.py:41` | ✅ |
| F-018 | IQR Aykirı Deger Sinirlari | Faz 01 | Istatistik | `pipeline_v2.py:538` | ✅ |
| F-019 | Eslenme Acigi Yaklasimi | Faz 01 | Fizik | `semf_calculator.py:405` | ✅ |
| F-020 | B(E2) Weisskopf Birimi | Faz 01 | Fizik | `semf_calculator.py:282` | ✅ |

### Detaylı Girişler

#### F-001 (ÖRNEK GİRİŞ)

**F-001: Z-skoru Normalizasyonu**

**Eklendi:** 2026-05-02 (yer tutucu — gerçek faz analiziyle güncellenecek)  
**Faz:** Faz 2 (varsayım)  
**Kategori:** Önişleme

**LaTeX:**
$$
z = \frac{x - \mu}{\sigma}
$$

**Değişkenler:**
- $z$: Normalize edilmiş değer (dimensionless)
- $x$: Ham giriş değeri (counts veya keV)
- $\mu$: Eğitim setinin ortalaması
- $\sigma$: Eğitim setinin standart sapması

**Kaynak:** Standart istatistiksel notation (örn: Bishop, 2006).  
**Kod referansı:** `src/preprocess/normalize.py:67` (örnek — gerçek dosya/satır faz analiziyle belirlenecek)  
**Tezdeki yer:** §3.X.X (Veri Önişleme alt-bölümü)

**Notlar:** Eğitim setinin $\mu, \sigma$'sını test setinde uygulamak (data leakage'i önlemek için).

---

<!-- Faz analizleri ilerledikçe yeni F-NNN girişleri buraya eklenecek -->

---

## Bölüm B: Algoritmalar

> **Doluluk:** ⏳ Faz analizleri sırasında doldurulacak.

### Algoritma Index Tablosu

| ID | Ad | Faz | Kaynak | Karmaşıklık | Durum |
|----|-----|-----|--------|-------------|-------|
| A-001 | Dataset Generation Pipeline | Faz 01 | Bu calisma | O(T×Sc×Sz×F) | ✅ |
| A-002 | 8 Adimli Nukleer Veri Temizleme | Faz 01 | Bu calisma | O(N×K) | ✅ |
| A-003 | IQR Tabanlı Aykirı Deger Kaldirma | Faz 01 | Bu calisma | O(N×D) | ✅ |
| A-004 | Tabakali Ornekleme (Kutle Bolgesi) | Faz 01 | Bu calisma | O(N log N) | ✅ |
| A-005 | Fizik Ozellik Zenginlestirme | Faz 01 | Bu calisma | O(N) | ✅ |

### Detaylı Girişler

<!-- Faz analizinde tespit edilen her algoritma buraya eklenecek -->

---

## Bölüm C: Şekiller

> **Doluluk:** ⏳ Faz analizleri sırasında doldurulacak.

> **Önemli:** Tezde geçecek görseller `thesis/figures/` klasörüne ayrıca konulacak. Burası master index.

### Şekil Index Tablosu

| ID | Ad | Faz | Tip | Caption Özeti | Tez | Durum |
|----|-----|-----|-----|---------------|-----|-------|
| S-001 | Sistem mimarisi | Faz 0 | Mimari | Üst-düzey faz akışı | Şekil 1.1 | örnek |
| S-002 | PFAZ 01 Veri Akisi Diyagrami | Faz 01 | Mermaid akis | Ham veri -> 1472 veri kumesi akisi | Sekil 3.1 | ✅ |
| S-003 | Fizik Ozellik Muhendisligi Diyagrami | Faz 01 | Mermaid bilesen | TheoreticalCalculationsManager 7 modulu | Sekil 3.2 | ✅ |
| S-010 | Model tipi başına R² kutu grafiği | PFAZ 08 | Boxplot | RF/XGB doğrulama R² dağılımı | Şekil 5.1 | ✅ |
| S-011 | MM-QM hedef R² karşılaştırması | PFAZ 08 | Bar | Hedef bazlı R² | Şekil 5.2 | ✅ |
| S-012 | Train-Val-Test R² gruplu çubuk | PFAZ 08 | Grouped bar | Üç set karşılaştırma | Şekil 5.3 | ✅ |
| S-013 | AI vs ANFIS hedef bazlı | PFAZ 05/08 | Bar | YZ-ANFIS karşılaştırma | Şekil 5.42 | ✅ |
| S-014 | MM doğrulama R² model boxplot | PFAZ 08 | Boxplot | MM model tipi | Şekil 5.4 | ✅ |
| S-015 | QM doğrulama R² model boxplot | PFAZ 08 | Boxplot | QM model tipi | Şekil 5.5 | ✅ |
| S-016 | R² eşik başarı oranı | PFAZ 08 | Bar | Eşik üstü model oranı | Şekil 5.13 | ✅ |
| S-017 | ANFIS MF tipi karşılaştırması | PFAZ 03/08 | Bar | 4 MF tipi × 2 init | Şekil 5.21 | ✅ |
| S-018 | Val vs Test R² overfitting scatter | PFAZ 08 | Scatter | Aşırı uyum görseli | Şekil 5.31 | ✅ |
| S-019 | MM overfitting interaktif | PFAZ 08 | Scatter | MM aşırı uyum | Şekil 5.32 | ✅ |
| S-020 | QM overfitting interaktif | PFAZ 08 | Scatter | QM aşırı uyum | Şekil 5.33 | ✅ |
| S-021 | MM gerçek-tahmin scatter | PFAZ 04/08 | Scatter | MM predikte | Şekil 5.51 | ✅ |
| S-022 | QM gerçek-tahmin scatter | PFAZ 07/08 | Scatter | QM predikte | Şekil 5.52 | ✅ |
| S-023 | Veri kümesi boyutu vs R² | PFAZ 08 | Scatter | Boyut etkisi | Şekil 5.41 | ✅ |
| S-024 | ANFIS kural sayısı vs R² | PFAZ 03/08 | Scatter | n_rules etkisi | Şekil 5.24 | ✅ |
| S-025 | İzotop zinciri MM trendleri | PFAZ 08 | Çizgi | Z sabitinde MM | Şekil 5.61 | ✅ |
| S-026 | Hedef-model R² ısı haritası | PFAZ 08 | Heatmap | Matriks görüntü | Şekil 5.6 | ✅ |
| S-027 | Nükleer harita MM dağılımı | PFAZ 01/08 | Heatmap | Z-N MM | Şekil 5.62 | ✅ |
| S-028 | Nükleer harita QM dağılımı | PFAZ 01/08 | Heatmap | Z-N QM | Şekil 5.63 | ✅ |
| S-029 | Özellik korelasyon matrisi | PFAZ 01/08 | Heatmap | 44+ özellik | Şekil 3.1 | ✅ |
| S-030 | Segrè çizelgesi kütle bölgeleri | PFAZ 01/08 | Heatmap | Kütle bölge sınıfı | Şekil 3.11 | ✅ |
| S-031 | R² dağılım histogramları | PFAZ 02/08 | Histogram | n=942 model | Şekil 5.7 | ✅ |
| S-032 | Hedef-model violin doğrulama R² | PFAZ 08 | Violin | Yoğunluk yapı | Şekil 5.8 | ✅ |
| S-033 | MM artık analiz panelleri | PFAZ 08 | Multi-panel | Histogram+QQ | Şekil 5.53 | ✅ |
| S-034 | QM artık analiz panelleri | PFAZ 07/08 | Multi-panel | Histogram+QQ | Şekil 5.54 | ✅ |
| S-035 | Sihirli sayı bölgesi performans | PFAZ 08/12 | Bar | N=50/82/126 | Şekil 5.64 | ✅ |
| S-036 | Spin-parite dağılımı | PFAZ 01/08 | Histogram | Veri özelliği | Şekil 3.12 | ✅ |
| S-037 | Kütle bölgesi özellik özeti | PFAZ 01/08 | Multi-panel | Veri özelliği | Şekil 3.13 | ✅ |
| S-038 | Eğitim süresi analizi | PFAZ 08 | Histogram | Süre dağılım | Şekil 5.81 | ✅ |
| S-039 | Top-25 model doğrulama R² | PFAZ 02/08 | Bar | İlk 25 sıralama | Şekil 5.9 | ✅ |
| S-040 | CV kararlılık grafiği | PFAZ 02/08 | Boxplot | 5-fold std | Şekil 5.82 | ✅ |
| S-041 | ANFIS konfigürasyon karşılaştırma | PFAZ 03/08 | Bar | 8 yapı | Şekil 5.22 | ✅ |
| S-042 | Özellik kümesi sıralaması | PFAZ 01/08 | Bar | 9 FS sıralama | Şekil 5.43 | ✅ |
| S-043 | 3B nükleer MM yüzey | PFAZ 01/08 | 3D surface | Z,N,MM | Şekil 5.65 | ✅ |
| S-044 | 3B nükleer QM yüzey | PFAZ 01/08 | 3D surface | Z,N,QM | Şekil 5.66 | ✅ |
| S-045 | 3B MM belirsizlik bulutu | PFAZ 09/08 | 3D point | MC K=1000 | Şekil 5.91 | ✅ |
| S-046 | 3B Val-Test-Süre | PFAZ 08 | 3D scatter | Üç eksen | Şekil 5.83 | ✅ |
| S-047 | 3B hedef-model R² bar | PFAZ 08 | 3D bar | Hedef-model | Şekil 5.14 | ✅ |
| S-048 | A,Z,N - Beta_2 3B | PFAZ 01/08 | 3D scatter | Veri özellik | Şekil 3.14 | ✅ |
| S-049 | Veri boyutu optimizasyon | PFAZ 08 | Çizgi | Doygunluk | Şekil 5.44 | ✅ |
| S-050 | S70-S80 senaryo karşılaştırma | PFAZ 01/08 | Bar | Senaryo etkisi | Şekil 5.45 | ✅ |
| S-051 | Top-20 konfigürasyon | PFAZ 08 | Bar | İlk 20 | Şekil 5.15 | ✅ |
| S-052 | Model tipi optimizasyon | PFAZ 08 | Bar | Hedef × model | Şekil 5.16 | ✅ |
| S-053 | Model bazlı val-test metrik | PFAZ 08 | Multi-panel | Model-eğitim | Şekil 5.10 | ✅ |
| S-054 | Aşırı uyum eğitim metriği | PFAZ 02/08 | Multi-panel | Train-test farkı | Şekil 5.34 | ✅ |
| S-055 | Boyut-R² ilerleme | PFAZ 08 | Çizgi | Öğrenme eğrisi | Şekil 5.46 | ✅ |
| S-056 | Top-50 MM modeli | PFAZ 08 | Bar | MM sıralama | Şekil 5.17 | ✅ |
| S-057 | Top-50 QM modeli | PFAZ 08 | Bar | QM sıralama | Şekil 5.18 | ✅ |
| S-058 | Nihai model sıralaması | PFAZ 08 | Bar | Genel sıralama | Şekil 5.11 | ✅ |
| S-059 | Proje genel dashboard | PFAZ 08 | Multi-panel | Özet panel | Şekil 6.1 | ✅ |
| S-060 | MM XGB-030 SHAP bar | PFAZ 08/SHAP | Bar | Özellik önemi | Şekil 5.47 | ✅ |
| S-061 | MM XGB-030 SHAP beeswarm | PFAZ 08/SHAP | Beeswarm | Yön + büyüklük | Şekil 5.48 | ✅ |
| S-062 | MM XGB-030 SHAP dependence | PFAZ 08/SHAP | Scatter | Bağımlılık | Şekil 5.85 | ✅ |
| S-063 | QM RF-012 SHAP bar | PFAZ 08/SHAP | Bar | Özellik önemi | Şekil 5.49 | ✅ |
| S-064 | QM RF-012 SHAP beeswarm | PFAZ 08/SHAP | Beeswarm | Yön + büyüklük | Şekil 5.50 | ✅ |
| S-065 | QM RF-012 SHAP dependence | PFAZ 08/SHAP | Scatter | Bağımlılık | Şekil 5.86 | ✅ |
| S-066 | Birleşik MM SHAP önemi | PFAZ 08 | Bar | Tüm modeller MM | Şekil 5.55 | ✅ |
| S-067 | Birleşik QM SHAP önemi | PFAZ 08 | Bar | Tüm modeller QM | Şekil 5.56 | ✅ |
| S-068 | MM özellik sıralaması | PFAZ 08 | Bar | Val R² ağırlıklı | Şekil 5.57 | ✅ |
| S-069 | QM özellik sıralaması | PFAZ 08 | Bar | Val R² ağırlıklı | Şekil 5.58 | ✅ |
| S-070 | Tüm hedef özellik sıralaması | PFAZ 08 | Bar | Birleşik | Şekil 5.59 | ✅ |
| S-071 | MM boyut-R² | PFAZ 08 | Çizgi | MM eğrisi | Şekil 5.60 | ✅ |
| S-072 | QM boyut-R² | PFAZ 08 | Çizgi | QM eğrisi | Şekil 5.61b | ✅ |
| S-073 | MM en iyi top-25 | PFAZ 04/08 | Bar | İyi tahminler | Şekil 5.71 | ✅ |
| S-074 | MM en kötü top-25 | PFAZ 04/08 | Bar | Kötü tahminler | Şekil 5.72 | ✅ |
| S-075 | QM en iyi top-25 | PFAZ 04/08 | Bar | İyi tahminler | Şekil 5.73 | ✅ |
| S-076 | QM en kötü top-25 | PFAZ 04/08 | Bar | Kötü tahminler | Şekil 5.74 | ✅ |
| S-077 | MM tahmin kalite haritası | PFAZ 04/08 | Heatmap | Z-N hata | Şekil 5.75 | ✅ |
| S-078 | QM tahmin kalite haritası | PFAZ 04/08 | Heatmap | Z-N hata | Şekil 5.76 | ✅ |
| S-079 | ANFIS MF tipi MM | PFAZ 03/08 | Bar | MM MF | Şekil 5.23 | ✅ |
| S-080 | ANFIS MF tipi QM | PFAZ 03/08 | Bar | QM MF | Şekil 5.24b | ✅ |
| S-081 | ANFIS öğrenme eğrisi MM | PFAZ 03/08 | Çizgi | MM iterasyon | Şekil 5.25 | ✅ |
| S-082 | ANFIS öğrenme eğrisi QM | PFAZ 03/08 | Çizgi | QM iterasyon | Şekil 5.26 | ✅ |
| S-083 | ANFIS top-25 MM | PFAZ 03/08 | Bar | MM config | Şekil 5.27 | ✅ |
| S-084 | ANFIS top-25 QM | PFAZ 03/08 | Bar | QM config | Şekil 5.28 | ✅ |
| S-085 | Aykırı değer yöntem karşılaştırma | PFAZ 01/08 | Multi-panel | IsolForest+IQR+LOF | Şekil 3.21 | ✅ |
| S-086 | Anomali yöntem uzlaşı | PFAZ 01/08 | Bar | Yöntem örtüşmesi | Şekil 3.22 | ✅ |
| S-087 | MM ilk 20 anormallik | PFAZ 12/08 | Bar | Anomali ilk 20 | Şekil 5.67 | ✅ |
| S-088 | QM ilk 20 anormallik | PFAZ 12/08 | Bar | Anomali ilk 20 | Şekil 5.68 | ✅ |
| S-089 | Z=47 Ag MM zinciri | PFAZ 08 | Çizgi | İzotop trend | Şekil 5.69 | ✅ |
| S-090 | Z=69 Tm MM zinciri | PFAZ 08 | Çizgi | İzotop trend | Şekil 5.69b | ✅ |
| S-091 | Z=55 Cs QM zinciri | PFAZ 08 | Çizgi | İzotop trend | Şekil 5.69c | ✅ |
| S-092 | Z=87 Fr QM zinciri | PFAZ 08 | Çizgi | İzotop trend | Şekil 5.69d | ✅ |
| S-093 | Z=69 Tm QM zinciri | PFAZ 08 | Çizgi | İzotop trend | Şekil 5.69e | ✅ |
| S-094 | MM-QM ortak scatter (magic) | PFAZ 08 | Scatter | MM-QM ilişkisi | Şekil 5.69f | ✅ |
| S-095 | Aşırı uyum bozulma profili | PFAZ 08 | Çizgi | Test düşüşü | Şekil 5.35 | ✅ |
| S-096 | ANFIS R² hedef dağılımı | PFAZ 03/08 | Histogram | MM/QM ANFIS | Şekil 5.29 | ✅ |
| S-097 | RF hedef bazlı val R² | PFAZ 08 | Bar | RF profil | Şekil 5.19 | ✅ |
| S-098 | XGBoost hedef bazlı val R² | PFAZ 08 | Bar | XGB profil | Şekil 5.20 | ✅ |
| S-099 | AI-ANFIS en iyi val R² | PFAZ 05/08 | Bar | En iyi karşılaştırma | Şekil 5.36 | ✅ |
| S-100 | Model-hedef özet metrik | PFAZ 08 | Multi-panel | Eğitim metriği | Şekil 5.12 | ✅ |

### Detaylı Girişler

#### S-001 (ÖRNEK)

**S-001: Sistem Üst-Düzey Mimarisi**

**Eklendi:** 2026-05-02 (yer tutucu)  
**Faz:** Faz 0 (Repo Keşfi)  
**Tip:** Mimari diyagramı (mermaid)

**Caption (TR):**
> Şekil 1.1: Önerilen yapay zeka destekli nükleer veri analiz sisteminin üst-düzey mimarisi. Sistem N adet ardışık fazdan oluşmaktadır; her faz bir veya daha fazla Python modülü ile uygulanmıştır.

**Kaynak (kod):** Mermaid (manuel oluşturulmuş)  
**Çıktı format:** SVG (Mermaid'den)  
**Tezdeki yer:** Şekil 1.1 (§1.4 Tezin Düzeni)

**Bağlı formüller:** -  
**Bağlı tablolar:** T-001 (Faz Listesi)

```mermaid
flowchart TD
    A[Veri Toplama] --> B[Önişleme]
    B --> C[Özellik Çıkarımı]
    C --> D[Model Eğitimi]
    D --> E[Değerlendirme]
    E --> F[Sonuç Üretimi]
```

---

<!-- Yeni S-NNN girişleri faz analizleri sonucu buraya eklenecek -->

#### S-010..S-100 (Agent D — Görsel Kataloğu, 2026-05-21)

**Eklendi:** 2026-05-21 (Agent D)
**Faz:** PFAZ 08 ana çıktısı (+PFAZ 02/03/04/05/07/09/12 destekli)
**Tip:** Boxplot, scatter, heatmap, histogram, 3D yüzey, SHAP, multi-panel
**Kaynak (kod):** `pfaz_modules/pfaz08_visualization/visualization_system.py`
**Kaynak veri:** TRUBA hpcv1 koşusu — `hpcv1_outputs/visualizations/` (PNG 300 dpi + Plotly HTML)
**Veri kapsamı:** 267 odd-odd çekirdek, MM ve QM hedefleri, 942 model-veri kümesi kombinasyonu
**Tezdeki yer:** §3.1, §5.1..§5.11, §6 (ayrıntı için `figure-catalog-mapping.md` tablosu)

**Caption örnekleri:**
- S-018 (Şekil 5.31): "Doğrulama R² ve test R² değerleri arasındaki saçılım (n=267 odd-odd çekirdek). Yatay eksen doğrulama R² değerini, dikey eksen test R² değerini göstermektedir. Diyagonal çizgi, aşırı uyum olmadığı varsayımındaki ideal davranışı temsil etmektedir. (Kaynak: PFAZ-08)"
- S-022 (Şekil 5.52): "Kuadrupol moment için gerçek-tahmin saçılım grafiği. Ensemble stacking_gbm_meta tahminleri için artıklar düşük bulunmuştur (R²=0,8886). (Kaynak: PFAZ-07, PFAZ-08)"
- S-045 (Şekil 5.91): "Manyetik moment tahminlerinde üç boyutlu belirsizlik bulutu (Monte Carlo bootstrap, K=1000). %95 güven aralığı renklendirme ile sunulmuştur. (Kaynak: PFAZ-09, PFAZ-08)"

**Bağlı tablolar:** T-002 (SEMF), T-003 (Veri kümesi boyut), T-004 (Özellik kümeleri)
**Detaylı eşleştirme ve öncelik:** `docs/thesis-toolkit/figure-catalog-mapping.md`

---

## Bölüm D: Tablolar

> **Doluluk:** ⏳ Faz analizleri sırasında doldurulacak.

### Tablo Index Tablosu

| ID | Ad | Faz | Tip | Tez | Durum |
|----|-----|-----|-----|-----|-------|
| T-001 | Faz listesi | Faz 0 | Yapı | Tablo 1.1 | örnek |
| T-002 | SEMF Katsayilari | Faz 01 | Sabit | Tablo 2.1 | ✅ |
| T-003 | Veri Kumesi Boyut Konfigurasyonu | Faz 01 | Yapisal | Tablo 3.1 | ✅ |
| T-004 | Ozellik Kumeleri Katalogu | Faz 01 | Konfigürasyon | Tablo 3.2 | ✅ |

### Detaylı Girişler

#### T-001 (ÖRNEK)

**T-001: Sistem Fazları ve Sorumlulukları**

**Eklendi:** 2026-05-02 (yer tutucu)  
**Faz:** Faz 0  
**Tip:** Yapısal özet

**Caption (TR):**
> Tablo 1.1: Önerilen sistemin fazları, sorumlulukları ve repo'daki ana dosyaları.

**Sütunlar:**

| Faz | Ad | Sorumluluk | Ana Dosyalar |
|-----|-----|------------|---------------|
| 0 | Repo Keşfi | Yapı analizi | (analiz değil, doc) |
| 1 | (Faz 1 adı) | ... | `src/...` |
| 2 | ... | ... | ... |

**Kaynak:** Faz 0 keşif raporu (`reports/faz-0-repo-kesfi.md`)  
**Tezdeki yer:** Tablo 1.1 (§1.4 Tezin Düzeni)

---

<!-- Yeni T-NNN girişleri faz analizleri sonucu buraya eklenecek -->

---

## Bölüm E: Tez Bölüm Eşleştirmesi

> Bu bölüm tüm fazlar tamamlandığında doldurulur.

### §1. Giriş

| ID | Tip | Ad | Tezdeki Numara |
|----|-----|-----|----------------|
| S-001 | Şekil | Sistem mimarisi | Şekil 1.1 |
| T-001 | Tablo | Faz listesi | Tablo 1.1 |

### §2. Kuramsal Çerçeve

(Faz dışı — manuel literatür)

### §3. Yöntem

| ID | Tip | Ad | Tezdeki Numara | Faz |
|----|-----|-----|----------------|-----|
| F-001 | Formül | Z-skoru | Eq. (3.1) | Faz 2 |
| F-002 | Formül | ... | Eq. (3.2) | ... |
| A-001 | Algoritma | ... | Algoritma 3.1 | ... |
| S-002 | Şekil | Faz 1 akışı | Şekil 3.1 | Faz 1 |

### §4. Uygulama

| ID | Tip | Ad | Tezdeki Numara |
|----|-----|-----|----------------|
| T-002 | Tablo | Hiperparametreler | Tablo 4.2 |

### §5. Bulgular

| ID | Tip | Ad | Tezdeki Numara |
|----|-----|-----|----------------|
| S-... | Şekil | Konfüzyon matrisi | ... |
| T-... | Tablo | Karşılaştırma | ... |

### §6. Tartışma

(Cross-faz analiz)

### §7. Sonuç

(Önemli sonuçların özet referansı)

---

## Versiyonlama

```
v0.1 (2026-05-02) — Catalog iskeleti oluşturuldu (örnek girişlerle)
v0.2 — Faz 0 tamamlandı: S-001, T-001 eklendi
v0.3 (2026-05-02) — Faz 01 tamamlandi: F-001..F-020, A-001..A-005, S-002, S-003, T-002..T-004 eklendi
v0.9 (2026-05-04) — PFAZ 09/12/13 tamamlandi: F-054..F-064, A-032..A-041, S-018..S-025, T-032..T-039 eklendi
v1.0 (2026-05-04) — PFAZ 10 tamamlandi: A-042..A-043, T-040..T-041 eklendi; tum fazlar belgelendi
v1.1 (2026-05-04) — Sprint bug-fix: F-016 (WS potansiyel) spin-orbit parametreleri tamamlandi
                     HBAR_C = 197.3269804 MeV*fm constants.py'e eklendi (BUG-02 fix)
                     WOODS_SAXON_PARAMS: V_so=6.0, r_so=1.25, a_so=0.67 eklendi (BUG-03 fix)
                     07-GLOSSARY-SYMBOLS.md'de ℏc, V_so, r_so, a_so sembolleri eklendi
```

---

## Kullanım Örnekleri (Yeni Faz Eklerken)

### Yeni Formül Eklendiğinde

```markdown
### F-005: [Yeni Formül Adı]

**Eklendi:** 2026-05-15  
**Faz:** Faz 4 (Risk Yönetimi)  
**Kategori:** Loss

**LaTeX:**
$$
\mathcal{L} = -\sum_{i} y_i \log(\hat{y}_i)
$$

**Değişkenler:**
- $\mathcal{L}$: Cross-entropy loss
- $y_i$: True label (one-hot)
- $\hat{y}_i$: Predicted probability

**Kaynak:** Standard cross-entropy (Goodfellow et al., 2016, Deep Learning, §5.5)  
**Kod referansı:** `src/train.py:142`  
**Tezdeki yer:** Eq. (3.7) (§3.4 Model Eğitimi)
```

### Yeni Şekil Eklendiğinde

```markdown
### S-007: Eğitim Kayıp Eğrisi

**Eklendi:** 2026-05-15  
**Faz:** Faz 6  
**Tip:** Grafik (matplotlib)

**Caption (TR):**
> Şekil 5.3: Eğitim ve doğrulama setlerindeki çapraz-entropi kayıp eğrileri (100 epoch).

**Kaynak (kod):** `src/visualize.py:plot_loss:24`  
**Veri:** run_id=20260515-1432  
**Çözünürlük:** 300 DPI

**Tezdeki yer:** Şekil 5.3 (§5.1 Faz Bazında Sonuçlar)

**Bağlı formüller:** F-005 (CE Loss)
```

---

*Catalog v0.3 | Son güncelleme: 2026-05-02 (Faz 01 eklendi)*



## PFAZ 05: Capraz Model Analizi

### Formuller

| ID | Formul | Aciklama | Kaynak |
|----|--------|----------|--------|
| F-040 | MAE_cekirdek = (1/N_m) * sum|y_exp - y_hat_m| | Cekirdek duzeyinde ortalama mutlak hata | cross_model_evaluator.py:177 |
| F-041 | S_agreement = 1/(1 + sigma_error) | Model uzlasma puani, (0,1] | cross_model_evaluator.py:223 |
| F-042 | Score = 0.35*acc + 0.20*spd + 0.15*eff + 0.15*stab + 0.15*gen | BestModelSelector bilesite puan | best_model_selector.py:80 |
| F-043 | SDI = delta / sigma_zincir | Ani degisim indeksi; SDI>1.5 flaglenir | isotope_chain_analyzer.py:241 |
| F-044 | R2_approx = 1 - (err/|y|)^2 | Tek-nokta R2 yaklasimi (BUG-13 notu) | cross_model_evaluator.py:204 |

### Algoritmalar

| ID | Algoritma | Aciklama | Dosya |
|----|-----------|----------|-------|
| A-019 | CROSS_MODEL_EVALUATION_PIPELINE | Tahmin toplama + Good/Med/Poor + Excel | faz5_cross_model_analysis.py:293 |
| A-020 | BEST_MODEL_SELECTION | 5-kriter normalize + composite skor + filtrele | best_model_selector.py:80 |
| A-021 | ISOTOPE_CHAIN_SUDDEN_CHANGE | SDI hesabi + sihirli sayi korelasyonu | isotope_chain_analyzer.py:123 |

### Tablolar

| ID | Tablo | Icerik | Hedef Bolum |
|----|-------|--------|-------------|
| T-022 | Good/Medium/Poor Cekirdek Sayilari | Her hedef icin kategori dagilimi | Tez Bolum 4.2 |
| T-023 | Model Karsilastirma Tablosu | MAE/RMSE/R2/composite per model | Tez Bolum 4.2 |
| T-024 | BestModelSelector Siralamalari | Composite score + task-specific oneri | Tez Bolum 4.2 |

### Sekiller

| ID | Sekil | Icerik | Dosya |
|----|-------|--------|-------|
| S-012 | MM 4-panel Capraz Model Gorseli | Kategori+Hata+Agreement+ModelStats | cross_model_visualization_MM.png |
| S-013 | QM 4-panel Capraz Model Gorseli | Kategori+Hata+Agreement+ModelStats | cross_model_visualization_QM.png |
| S-014 | Izotop Zinciri SDI Haritasi | SDI>1.5 noktalar + sihirli sayi isaretleri | isotope_chain_analyzer ciktisi |


## PFAZ 06: Final Raporlama

### Formuller

| ID | Formul | Aciklama | Kaynak |
|----|--------|----------|--------|
| F-045 | CI95 = [P2.5(mu*), P97.5(mu*)] | Val_R2 icin %95 bootstrap guven araligi (B=5000) | pfaz6_final_reporting.py BootstrapCI |
| F-046 | delta_R2_p = R2_max(p) - R2_min(p) | Hiperparametre p duyarlilik araligi; tornado diyagrami | pfaz6_final_reporting.py SensitivityAnalysis |

### Algoritmalar

| ID | Algoritma | Aciklama | Dosya |
|----|-----------|----------|-------|
| A-022 | FINAL_REPORTING_PIPELINE | collect->thesis_tables->charts->latex->bootstrap->sensitivity | pfaz6_final_reporting.py:run_complete_pipeline |

### Tablolar (Tez icin)

| ID | Tablo | Kaynak Sayfa | Hedef Tez Bolumu |
|----|-------|-------------|------------------|
| T-025 | En Iyi Modeller (hedef bazinda) | Best_Models_Per_Target | Tez Bolum 4.1 |
| T-026 | ANFIS Konfigurasyon Karsilastirmasi | ANFIS_Config_Comparison | Tez Bolum 4.2 |
| T-027 | AI vs ANFIS Karsilastirma | AI_vs_ANFIS_Comparison | Tez Bolum 4.2 |
| T-028 | Anomali Temizleme Etkisi | Anomaly_vs_NoAnomaly | Tez Bolum 3.3 |
| T-029 | Hedef Istatistikleri (R2 dagilim) | Target_Statistics | Tez Bolum 4.1 |

### Sekiller

| ID | Sekil | Icerik | Dosya |
|----|-------|--------|-------|
| S-015 | Tornado Diyagrami (RF/XGB) | Hiperparametre duyarlilik sirasi | tornado_diagram.png |


---

## PFAZ 07 Ekleri

### Formuller

| ID | Tur | Aciklama | LaTeX Kodu | Bolum |
|----|-----|---------|------------|-------|
| F-047 | Formul | Weighted Voting R2-tabanli | w_i = max(R2_i,0) / sum(max(R2,0)) | 4.1 |
| F-048 | Formul | Inverse Error Weighting | w_i = (1/RMSE_i) / sum(1/RMSE) | 4.1 |
| F-049 | Formul | Dynamic Weight Guncelleme | w^(t+1) = 0.7*w^(t) + 0.3*w_new | 4.1 |
| F-050 | Formul | Cesitlilik Skoru | Diversity = 1 - avg_corr(P) | 4.4 |

### Algoritmalar

| ID | Tur | Aciklama | Kaynak |
|----|-----|---------|--------|
| A-023 | Algoritma | Simple Voting Ensemble | pfaz7_complete_ensemble_pipeline.py:113-132 |
| A-024 | Algoritma | Weighted Voting R2-tabanli | pfaz7_complete_ensemble_pipeline.py:134-157 |
| A-025 | Algoritma | Weighted Voting Inverse Error | pfaz7_complete_ensemble_pipeline.py:159-182 |
| A-026 | Algoritma | Dynamic Weight Adjustment (10 iter) | pfaz7_complete_ensemble_pipeline.py:212-256 |
| A-027 | Algoritma | Stacking OOF Meta-Ogrenme (5-fold) | pfaz7_complete_ensemble_pipeline.py:306-402 |
| A-028 | Algoritma | Diversity Analysis (korelasyon/disagreement) | pfaz7_complete_ensemble_pipeline.py:516-579 |

### Tablolar

| ID | Tur | Aciklama | Kaynak |
|----|-----|---------|--------|
| T-030 | Tablo | 12 Ensemble Yontem Sonuclari (R2/RMSE/MAE) | comprehensive_report.json |
| T-031 | Tablo | Stacking Meta-Model Parametreleri | pfaz7_complete_ensemble_pipeline.py:345-350 |

### Semalar

| ID | Tur | Aciklama |
|----|-----|---------|
| S-016 | Sema | Ensemble Pipeline: Voting+Stacking baglanti diyagrami |


---

## PFAZ 08 Ekleri

### Formuller

| ID | Tur | Aciklama | Kaynak |
|----|-----|---------|--------|
| F-051 | Formul | Normalize Renk Kodlamasi (R2-tabanli colormap) | visualization_master_system.py:895 |
| F-052 | Formul | Standardize Residual (Q-Q grafigi icin) | PredictionVisualizer:793 |
| F-053 | Formul | Normalized Ozellik Onem Karsilastirma | FeatureImportanceVisualizer:1255 |

### Algoritmalar

| ID | Tur | Aciklama | Kaynak |
|----|-----|---------|--------|
| A-029 | Algoritma | MasterVisualizationSystem Ana Is Akisi | visualization_master_system.py:1386,4108 |
| A-030 | Algoritma | ThesisChartGenerator Kaydetme Protokolu (PNG+HTML) | pfaz8_thesis_charts.py:244-263 |
| A-031 | Algoritma | SHAP Aciklanabilirlik Is Akisi | visualization_master_system.py:299-420 |

### Semalar

| ID | Tur | Aciklama |
|----|-----|---------|
| S-017 | Sema | PFAZ 08 grafik kategorileri ve tezdeki yerleri haritasi |


### PFAZ 08 -- Duzeltilmis Grafik ID'leri (VISUALIZATIONS_INDEX.md kaynakli)

| ID | Dosya | Aciklama | Tezdeki Yer |
|----|-------|---------|------------|
| S70/S80 | s70/s80_r2_comparison_bar.png | Val R2 bar (S70 ve S80) | 4.1 |
| S71 | s71_r2_heatmap.png | Model x Hedef R2 isi haritasi | 4.1 |
| S72 | s72_rmse_comparison.png | RMSE AI vs ANFIS | 4.1 |
| S73 | s73_feature_set_impact.png | Ozellik seti R2 etkisi | 3.2 |
| S74 | s74_scaling_impact.png | Scaling yontemi etkisi | 3.2 |
| S75 | s75_sampling_impact.png | Sampling yontemi etkisi | 3.2 |
| S76 | s76_model_type_comparison.png | Model tipi R2 kutu grafigi | 4.1 |
| S77 | s77_train_val_test_r2.png | Overfitting tespiti | 4.1 |
| S85 | s85_pred_vs_actual_MM.png | MM actual vs pred scatter | 4.2 |
| S86 | s86_pred_vs_actual_QM.png | QM actual vs pred scatter | 4.2 |
| S89 | s89_residual_distribution.png | Residual dagilimi | 4.2 |
| S90 | s90_unknown_predictions_MM.png | Bilinmeyen cekirdek MM | 5.2 |
| S92 | s92_unknown_nuclear_chart.png | Nukleer harita (N-Z) | 5.1 |
| S93 | s93_cross_model_consensus.png | Konsensus guven bandi | 4.3 |
| S94 | s94_ensemble_weights.png | Ensemble agirliklari | 4.1 |


---

## PFAZ 09 Ekleri

### Formuller

| ID | Tur | Aciklama | LaTeX / Formul | Bolum |
|----|-----|---------|----------------|-------|
| F-054 | Formul | Coefficient of Variation (Belirsizlik Indeksi) | CV_i = sigma_i / (|y_bar_i| + eps) | 4.4 |
| F-055 | Formul | Percentile 95% CI | CI_95 = [P_2.5(y_hat), P_97.5(y_hat)] | 4.4 |
| F-056 | Formul | Noise Sensitivity Tahmin | y_noisy = f(X + N(0, sigma_k^2 * std(X))) | 4.4 |
| F-057 | Formul | Feature Dropout Maskesi | y_drop = f(X odot M), M_ij ~ Bernoulli(1-p) | 4.4 |

### Algoritmalar

| ID | Tur | Aciklama | Kaynak |
|----|-----|---------|--------|
| A-032 | Algoritma | Top-50 Model Secim ve Ensemble CI Hesabi (Katman 1) | aaa2_control_group_complete_v4.py:673-752 |
| A-033 | Algoritma | Bootstrap CI (BootstrapSimulator) -- n=100, percentile | monte_carlo_simulation_system.py:191-277 |
| A-034 | Algoritma | MC Dropout Bayesci Yaklasim (DNN-only) | monte_carlo_simulation_system.py:124-184 |
| A-035 | Algoritma | Teorik Feature Zenginlestirme (WS+Nilsson+Shell) | aaa2_control_group_complete_v4.py:111-202 |

### Tablolar

| ID | Tablo | Icerik | Excel Sayfasi | Hedef Tez Bolumu |
|----|-------|--------|---------------|-----------------|
| T-032 | Top-50 Ensemble Tahminleri | Predictions sayfasi: nükleon, MM/QM ortalama, std, CI | Predictions | Tez Bolum 5.2 |
| T-033 | Model Bazli Belirsizlik | Uncertainty sayfasi: per-model Std_Prediction, CV, CI_Width | Uncertainty | Tez Bolum 4.4 |
| T-034 | Model Siralamalari (MC Skorlari) | Model_Ranking sayfasi: guvenilirlik+performans skoru | Model_Ranking | Tez Bolum 4.4 |

### Semalar (MC Grafikleri -- PFAZ08 ikinci geciste uretilir)

| ID | Sekil | Dosya | Aciklama | Tezdeki Yer |
|----|-------|-------|---------|------------|
| S-018 | MC9-A: Belirsizlik Haritas (Std) | supplemental/MC9-A_uncertainty_std.png | N-Z duzleminde her cekirdek icin renk kodlu Std_Prediction | Sekil 4.7 |
| S-019 | MC9-B: Varyasyon Katsayisi Dagilimi | supplemental/MC9-B_cv_distribution.png | CV > 0.3 cekirdekler vurgulu histogram | Sekil 4.8 |
| S-020 | MC9-C: CI Genisligi vs Tahmin Degeri | supplemental/MC9-C_ci_width_scatter.png | ci_width vs |y_hat| scatter (buyuk ci = belirsiz) | Sekil 4.9 |


---

## PFAZ 12 Ekleri

### Formuller

| ID | Tur | Aciklama | Formul | Bolum |
|----|-----|---------|--------|-------|
| F-058 | Formul | Cohen's d (Eslestirilmis Ornekler) | d = Delta_bar / std(Delta) | 4.5 |
| F-059 | Formul | Cliff's Delta (Parametrik-Olmayan Etki Buyuklugu) | delta = (|A>B| - |A<B|) / (n_A * n_B) | 4.5 |
| F-060 | Formul | Eta-Squared (ANOVA Etki Buyuklugu) | eta2 = SS_between / SS_total | 4.5 |
| F-061 | Formul | Sobol S1 Birinci Derece Duyarlilik | S_i = V_i / V(Y) | 4.5 |

### Algoritmalar

| ID | Tur | Aciklama | Kaynak |
|----|-----|---------|--------|
| A-036 | Algoritma | Eslestirilmis t-testi ile Model Karsilastirma | statistical_testing_suite.py:87-144 |
| A-037 | Algoritma | Friedman Testi Cok Modelli Siralama | statistical_testing_suite.py:~380 |
| A-038 | Algoritma | Izotop Zinciri Sicrama Tespiti | nuclear_pattern_analyzer.py:~200 |
| A-039 | Algoritma | Sobol Varyans Analizi (SALib) | advanced_sensitivity_analysis.py:~100 |

### Tablolar

| ID | Tablo | Icerik | Excel Dosyasi | Hedef Tez Bolumu |
|----|-------|--------|---------------|-----------------|
| T-035 | Model Istatistiksel Karsılastirma | paired_t_test + Wilcoxon sonuclari, p-deger, Cohen d | pfaz12_statistical_tests.xlsx | Tez Bolum 4.5 |
| T-036 | Izotop Zinciri Sicrama Tablosu | Z, N, delta_MM, sigma_rank, sicrama tespiti | nuclear_patterns.xlsx | Tez Bolum 5.1 |
| T-037 | Sobol Duyarlilik Siralamasi | S1, ST per ozellik | sobol_indices.xlsx | Tez Bolum 4.5 |

### Semalar (PFAZ08 ST12 grafikleri)

| ID | Sekil | Dosya | Aciklama | Tezdeki Yer |
|----|-------|-------|---------|------------|
| S-021 | ST12-A: Izotop Zinciri Sicrama Haritasi | supplemental/ST12-A_isotope_jumps.png | N-Z duzleminde sicrama noktalari | Sekil 5.3 |
| S-022 | ST12-B: Sihirli Sayi MM/QM Dagilimi | supplemental/ST12-B_magic_number_dist.png | Magic N/Z cevresinde violin plot | Sekil 5.4 |

---

## PFAZ 13 Ekleri

### Formuller

| ID | Tur | Aciklama | Formul | Bolum |
|----|-----|---------|--------|-------|
| F-062 | Formul | Optuna TPE Posterior (basitlestirilmis) | EI = l(x)/g(x) maximize | 4.6 |
| F-063 | Formul | AutoML Iyilesme Orani | improvement = after_r2 - before_r2 | 4.6 |
| F-064 | Formul | DNN Huber Loss | L_delta(y, y_hat) = 0.5*(y-y_hat)^2 if small, else delta*|y-y_hat| - delta^2/2 | 4.6 |

### Algoritmalar

| ID | Tur | Aciklama | Kaynak |
|----|-----|---------|--------|
| A-040 | Algoritma | AutoML Kategori Tespiti (Poor/Medium/Good/Excellent) | automl_retraining_loop.py:~310 |
| A-041 | Algoritma | Optuna TPE Hiperparametre Optimizasyonu | automl_optimizer.py:68-150 |

### Tablolar

| ID | Tablo | Icerik | Excel Dosyasi | Hedef Tez Bolumu |
|----|-------|--------|---------------|-----------------|
| T-038 | AutoML Iyilesme Ozeti | Onceki/Sonraki R2, iyilesme, en iyi parametreler | automl_improvement_report.xlsx:Summary | Tez Bolum 4.6 |
| T-039 | En Iyi Hiperparametreler | Uzun format per (target, dataset, model, param) | automl_improvement_report.xlsx:Best_Params | Tez Bolum 4.6 |

### Semalar (PFAZ08 AM13 grafikleri)

| ID | Sekil | Dosya | Aciklama | Tezdeki Yer |
|----|-------|-------|---------|------------|
| S-023 | AM13-A: Optuna Optimizasyon Gecmisi | supplemental/AM13-A_optuna_history.png | Trial R2 gelisim cizgisi | Sekil 4.10 |
| S-024 | AM13-C: AutoML Arama Uzayi Haritasi | supplemental/AM13-C_search_space.png | Parametre kombinasyonu scatter | Sekil 4.11 |
| S-025 | AM13-D: Oncesi/Sonrasi R2 Karsilastirma | supplemental/AM13-D_before_after.png | Her dataset icin bar/scatter | Sekil 4.12 |

### PFAZ 10 Algoritma Kayitlari

| ID | Tip | Ad | Kaynak |
|----|-----|----|--------|
| A-042 | Algoritma | MasterThesisIntegration 8-Adim Pipeline | pfaz10_master_integration.py:199-245 |
| A-043 | Algoritma | _pfaz_path Dizin Cozumleme (inject + fallback) | pfaz10_master_integration.py:162-174 |

### PFAZ 10 Tablo Kayitlari

| ID | Ad | Icerik | Kaynak | Tez Yeri |
|----|-----|--------|--------|---------|
| T-040 | Tez Bolum Katalogu | 14 bolum + 4 ek; dosya adi + baslik | MasterThesisIntegration._step2_generate_chapters() | Tez Son Kisim |
| T-041 | PFAZ 10 Modul Listesi | 10 sinif; AVAILABLE flag; sorumluluk | pfaz10/__init__.py | Tez Ek D |


---

## Agent C — Excel Envanteri (2026-05-21, Sprint 17 sonu)

**Eklendi:** 2026-05-21 (Agent C, sonnet, Group 1)
**Kaynak doküman:** `docs/thesis-toolkit/excel-inventory-and-pivots.md` (tam envanter + pivot önerileri)
**Snapshot:** `thesis/_data_snapshot/2026-05-21/` (donmuş)
**Çapraz doğrulama:** THESIS-RESEARCH-NOTES.md §1, §4 sayısal sözlüğü

### Yeni T-NNN Kayıtları (T-042 .. T-079)

| ID | Başlık (TR) | Kaynak dosya / sheet | Tez bölümü | Pivot? | Durum |
|----|---|---|---|---|---|
| T-042 | PFAZ6 Genel Özet İstatistikleri | THESIS_COMPLETE_RESULTS.xlsx / `Özet` | §4 giriş | Hayır | aday |
| T-043 | Target Bazlı Tüm Sonuçlar (MM/QM) | THESIS_COMPLETE_RESULTS.xlsx / `MM_Sonuçlar`, `QM_Sonuçlar` | §4.1 | Hayır | aday |
| T-044 | Hedef Bazlı R² İstatistikleri | THESIS_COMPLETE_RESULTS.xlsx / `Hedef_İstatistikleri` | §4.1 | Pivot | aday |
| T-045 | Konfigürasyon Bazlı R² İstatistikleri | THESIS_COMPLETE_RESULTS.xlsx / `Config_İstatistikleri` | §4.2 | Pivot | aday |
| T-046 | En İyi 20 Model (Tüm Pipeline) | THESIS_COMPLETE_RESULTS.xlsx / `En_İyi_20` | §4.1 | Hayır | aday |
| T-047 | Kısaltmalar Tablosu | THESIS_COMPLETE_RESULTS.xlsx / `Kısaltmalar` | Ek A | Hayır | aday |
| T-048 | Target × FeatureSet En İyi Konfigürasyon | THESIS_COMPLETE_RESULTS.xlsx / `Best_FeatureSet_Per_Target` | §3.2 / §5.1 | Hayır | aday |
| T-049 | Monte Carlo Robustness Özeti | THESIS_COMPLETE_RESULTS.xlsx / `MC_Robustness_Summary` | §4.4 | Hayır | aday |
| T-050 | AutoML İyileşme Tablosu (Konsolide) | THESIS_COMPLETE_RESULTS.xlsx / `AutoML_Improvements` | §4.6 | Hayır | aday |
| T-051 | Feature Set Sözlüğü (34 set × 75 feature) | THESIS_COMPLETE_RESULTS.xlsx / `Feature_Abbreviations` | Ek A | Hayır | aday |
| T-052 | PFAZ4 Bilinmeyen Tahmin Tam Matris (942) | Unknown_Nuclei_Results.xlsx / `All_Results` | §5.8 | Hayır | aday |
| T-053 | PFAZ4 Dataset Başına En İyi Test R² | Unknown_Nuclei_Results.xlsx / `Best_Per_Dataset` | §5.8 | Hayır | aday |
| T-054 | PFAZ4 Degradasyon (Val−Test) Analizi | Unknown_Nuclei_Results.xlsx / `Degradation_Analysis` | §5.6 | Hayır | aday |
| T-055 | PFAZ4 Pivot: Target × Model Kategorisi | Unknown_Nuclei_Results.xlsx / `Pivot_By_Target` | §5.1 | Pivot | aday |
| T-056 | PFAZ4 Pivot: Model Tipi Ortalama R² | Unknown_Nuclei_Results.xlsx / `Pivot_By_ModelType` | §5.1 | Pivot | aday |
| T-057 | PFAZ4 Örnek Çekirdek Tahminleri | Unknown_Nuclei_Results.xlsx / `Per_Nucleus_Predictions` | §5.8 | Hayır | aday |
| T-058 | AAA2 Orjinal vs Tahmin Özeti | AAA2_Original_vs_Predictions.xlsx / `Summary` | §5.8 | Hayır | aday |
| T-059 | PFAZ5 Çapraz Model Özeti | MASTER_CROSS_MODEL_REPORT.xlsx / `Summary` | §4.3 | Hayır | aday |
| T-060 | Model Anlaşma Matrisi | MASTER_CROSS_MODEL_REPORT.xlsx / `Model_Agreement_Matrix` | §4.3 | Pivot | aday |
| T-061 | Model İstatistikleri (PFAZ5) | MASTER_CROSS_MODEL_REPORT.xlsx / `Model_Statistics` | §4.3 | Hayır | aday |
| T-062 | AutoML ANFIS Özeti (16 model, 8 iyileşti) | automl_improvement_report.xlsx / `ANFIS_Summary` | §4.6 | Hayır | aday |
| T-063 | AutoML Genel Bakış (Overview) | automl_improvement_report.xlsx / `Overview` | §4.6 | Hayır | aday |
| T-064 | Bootstrap CI Özet Metrikleri | bootstrap_ci_results.xlsx / `Summary` | §4.5 | Hayır | aday |
| T-065 | Bootstrap CI Model Performansı (RF/XGB/ANFIS, n=10000) | bootstrap_ci_results.xlsx / `Model_Performance` | §5.5 | Hayır | aday — **kritik** |
| T-066 | Bootstrap CI Model Karşılaştırma (paired delta) | bootstrap_ci_results.xlsx / `Model_Comparison` | §5.5 | Hayır | aday |
| T-067 | İstatistiksel Testler Özeti | pfaz12_statistical_tests.xlsx / `Summary` | §4.5 | Hayır | aday |
| T-068 | Paired t-test Sonuçları (RF/XGB/ANFIS) | pfaz12_statistical_tests.xlsx / `paired_t_test` | §4.5 | Hayır | aday |
| T-069 | ANOVA RF vs XGBoost (p=0,0015 anlamlı) | pfaz12_statistical_tests.xlsx / `anova` | §4.5 | Hayır | aday — **kritik** |
| T-070 | Friedman Çoklu Model Sıralama Testi | pfaz12_statistical_tests.xlsx / `friedman` | §4.5 | Hayır | aday |
| T-071 | Noise Sensitivity Aggregat (20 model) | robustness_summary.xlsx / `noise_sensitivity` | §4.4 | Hayır | aday |
| T-072 | Top-25 Model × 267 Çekirdek MC Matrisi | AAA2_Complete_{MM,QM}.xlsx / `PerModel_Top25` | §4.4 / Ek B | Hayır | aday |
| T-073 | PFAZ9 Pivot: Model × Target Performans | AAA2_Complete_{MM,QM}.xlsx / `Pivot_ModelPerformance` | §4.4 | Pivot | aday |
| T-074 | PFAZ9 Pivot: Mass Region (A bins) | AAA2_Complete_{MM,QM}.xlsx / `Pivot_MassRegion` | §5.6 | Pivot | aday |
| T-075 | PFAZ9 Pivot: Magic Numbers vs Non-Magic | AAA2_Complete_{MM,QM}.xlsx / `Pivot_MagicNumbers` | §5.7 | Pivot | aday |
| T-076 | PFAZ9 En Yüksek Hatalı Çekirdekler (Worst-N) | AAA2_Complete_{MM,QM}.xlsx / `Pivot_WorstNuclei` | §5.8 | Pivot | aday |
| T-077 | PFAZ7 Ensemble 24 Satır Birleşik Özet | ensemble_report_20260521_043151.xlsx / `Summary` | §5.9 | Hayır | aday |
| T-078 | ANFIS Top Performers (Ayrıntılı) | ANFIS_Comprehensive_Report_…xlsx / `10_Top_Performers` | §4.2 | Hayır | aday |
| T-079 | Magic Number Etkisi (PFAZ12 nuclear_pattern) | nuclear_pattern_analysis_20260521_044544.xlsx / `MagicNumber_Effect` | §5.7 | Hayır | aday |

**Toplam yeni T-NNN: 38** (T-042 .. T-079). Detaylı kolon/satır bilgileri + caption güncelleme önerileri için `docs/thesis-toolkit/excel-inventory-and-pivots.md` §6, §11.

### Mevcut T-022..T-041 için Caption Güncelleme Notları

T-025, T-026, T-027, T-028, T-030, T-032, T-035, T-038 caption'larına Sprint 17 sayısal sonuçları (0,8886; −3,18; 49/62; 8/16; vanilla 728 vs NoAnomaly 55; vb.) eklenecek. Tam liste: `excel-inventory-and-pivots.md` §11.

### Önerilen Pivotlar (Tezde Yeni Üretilecek — P-1..P-7)

| ID | Pivot | Kaynak | Hedef Bölüm |
|----|---|---|---|
| P-1 | Feature Set × Target ort. val_R² | `Tüm_Sonuçlar` | §5.1 |
| P-2 | Anomaly_Filter × R²_bin | `Tüm_Sonuçlar` | §5.7 |
| P-3 | Size × Mean_test_R² | Unknown_Nuclei `All_Results` | §5.6 |
| P-4 | Scenario × Target × Best Val R² | `Tüm_Sonuçlar` | §3.1 / §5.4 |
| P-5 | Sampling × Target | `Tüm_Sonuçlar` | §3.1 |
| P-6 | Improvement_Bucket × Model | `AutoML_Improvements` | §4.6 |
| P-7 | Magic_Z + Magic_N × Mean_CV | `PerModel_Top25` + aaa2.txt | §5.7 |

