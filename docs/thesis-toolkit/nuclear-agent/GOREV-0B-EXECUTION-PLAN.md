# GÖREV 0-B — FİİLİ UYGULAMA PLANI

> **DURUM: PLAN — eğitim YAPILMADI, onay bekliyor (KURAL 29)**
> Üst-düzey strateji: `GOREV-0B-PLAN.md` (v2, onaylı).
> Bu belge o stratejiyi FİİLİ adımlara indirger: somut veri, script iskelet, onay kapıları.
> Tarih: 2026-06-03

---

## 1. Kapsam ve Çıktı Sözleşmesi

### 1.1 Hedefler ve veri tabanı

| Kol | Hedef sütun | Ham satır | Kullanılabilir (dolu) | Dataset kimliği |
|-----|-------------|-----------|----------------------|-----------------|
| MM | `MAGNETIC MOMENT [µ]` | 267 | 264 | A8 — `aaa2_enriched_with_theory.csv` |
| QM | `QUADRUPOLE MOMENT [Q]` | 267 | 199 | A8 — `aaa2_enriched_with_theory.csv` |

Veri dosyası (KURAL 78/BUG-133):
```
C:\Users\Hakan Yakut\Desktop\ahmet\hpcv1_outputs\aaa2_results\aaa2_enriched_with_theory.csv
```
Bu yol `hpcv1_outputs\` altındadır — proje içi `outputs\` DEĞİL. Tüm script'ler bu mutlak yolu kullanır.

### 1.2 Ortam

- **Lokal `.venv-sklearn152`** — TRUBA kuyruğu gerekmez; veri yerel olduğu için.
- Gerektirilen paketler: `scikit-learn`, `xgboost`, `lightgbm` (GBM için), `optuna`, `pandas`, `numpy`.
- TRUBA'ya yeni iş gönderilmez (PFAZ1/2 çıktıları zaten lokalde).

### 1.3 Çıktı dosyaları ve konumları

Tüm çıktılar proje içi `scripts/g0b_outputs/` altına yazılır (hpcv1_outputs'a YAZILMAZ — KURAL 78/BUG-133):

```
scripts/g0b_outputs/
  mm_col/
    mm_inventory_check.csv        # MM ANFIS envanter doğrulama
    mm_gbm_cv_results.csv         # MM GBM yeni koşu sonuçları (gerekirse)
    mm_summary.json               # MM nihai özet
  qm_col/
    qm_tree_optuna_results.csv    # QM ağaç gap-cezalı Optuna sonuçları
    qm_tree_cv_detail.csv         # Per-fold CV detayı
    qm_anfis_bell_subclust.csv    # bell-subclust koşu sonuçları (ANFIS kolu)
    qm_summary.json               # QM nihai özet
  g0b_final_report.md             # Tüm kolların özet raporu
```

**PKL MODEL KAYDEDİLMEZ** — analiz/doğrulama koşuları, ND-PATTERN-12 uyumu. Sayısal sonuçlar CSV/JSON'a yazılır.

### 1.4 Leakage koruması (sızıntı yasağı)

Aşağıdaki sütunlar hiçbir model feature'ı olamaz (mevcut pipeline kuralı + BAP doğrulaması):

| Sütun | Neden yasak |
|-------|-------------|
| `schmidt_moment` | MM'den türetilmiş, hedef sızıntısı |
| `Q0_intrinsic` | QM'den türetilmiş (*tezde opsiyonel, ama buraya dahil edilmez*) |
| `Beta_2_estimated` | QM'den dolaylı türetilmiş; AI ağaç pipeline'ında QM için çıkarılır. ⚠️ ÇELİŞKİ — aşağı bak |

> ✅ **Q-LEAKAGE ÇÖZÜLDÜ (2026-06-04, Kemal "kesinleştir") — β₂ QM'DE MEŞRU GİRDİ:**
> Kaynak kanıtlandı = Raman 2001 deneysel B(E2)↑-türevli β₂, odd-odd'a (Z−1,N−1) çift-çift komşudan
> atanmış (medyan |fark|=0.0023, `beta2-source-verification-SONUC.md`). β₂ ≠ spektroskopik Q (farklı
> gözlemlenebilir + farklı çekirdek) → dairesel DEĞİL (β₂↔QM r=0.18). **QM kolu β₂ KULLANIR.**
> Hâlâ DIŞARIDA (gerçek leakage): `Q0_intrinsic` (β₂'den hesaplanır, Q'ya çok yakın) + `schmidt_moment`.
> Yani CLAUDE.md "Beta_2_estimated removed" kuralı **QM için gevşetilir** (β₂ dahil); Q0_intrinsic/schmidt kalır.

> **Not:** `Q0_intrinsic` feature önem analizinde yüksek (RF 0.17) ama QM hedef sızıntısı riski taşır.
> GÖREV 0-B QM modellerinde KULLANILMAZ. (MM kolunda da gerekmez.)

---

## 2. MM Kolu — Yeni Eğitim mi, Envanter mi?

### 2.1 Mevcut durum

- **8 CV-tutarlı ağaç modeli PFAZ2 envanterinde** mevcut (GOREV-0B-PLAN §0).
- **ANFIS: 8 katı-tutarlı model** (gaussian-subclust, en iyi: `MM_ALL_S80_AZSNNNP` → train/val/test 0.73/0.76/0.76, gap=0.03; `anfis-fair-comparison-SONUC.md` §4a).
- BAP reçete doğrulaması: GBM N-Z-I → train 0.89 / interp_cv 0.62 / test 0.60 (`bap-recipe-validation-SONUC.md`).

### 2.2 Karar ağacı

```
MM PFAZ2 envanterinde CV-tutarlı model var mı?
├── EVET (8 model) → Envanteri doğrula + GBM eklemek için kısa koşu
│     ADIM M-1: Envanter doğrulama (analiz, eğitim YOK)
│     ADIM M-2: GBM ekleme koşu (onay sonrası)
└── HAYIR → Tam yeniden eğitim (bu plan gerekli değil — envanter mevcut)
```

### 2.3 ADIM M-1 — Envanter doğrulama (onay gerekmez, analiz)

**Amaç:** PFAZ2 MM CV-tutarlı 8 modelin gerçek interp_cv ve extrap_cv değerlerini hesapla.

**Girdi:** `hpcv1_outputs/trained_models/` altındaki MM PKL'leri + metadata.json (BUG-123: headerless CSV, metadata'dan kolon adı okunur).

**Çıktı:** `scripts/g0b_outputs/mm_col/mm_inventory_check.csv`

**Kriter:** interp_cv_mean ≥ 0.55 ∧ gap (train−cv) < 0.30 olan model sayısını say.

### 2.4 ADIM M-2 — GBM ekleme (>>> ONAY KAPISI 1 <<<)

> **BAP kanıtı:** GBM > RF ≈ XGB, küçük set, her iki hedefte (`bap-recipe-validation-SONUC.md` Bulgu 4).
> Sprint-15 kapsamında sadece RF+XGB var; GBM eklenmesi önerilir.

**Bu onay bekleniyor — Kemal onaylar.**

Eğer Kemal onaylarsa:

| Parametre | Değer | Gerekçe |
|-----------|-------|---------|
| Girdi feature seti | N-Z-I (BAP minimal) | BAP kanıt + minimal-feature prensibi |
| Alternatif | A-Z-I | A-Z-I interp_cv 0.64 (BAP'tan +0.02, `bap-recipe-validation-SONUC.md`) |
| Model | GBM (sklearn GradientBoostingRegressor) | BAP doğrulamasındaki aynı sınıf |
| Hiperparametre aralığı | n_estimators: 100-500, max_depth: 2-5, lr: 0.01-0.1 | standart |
| Config sayısı | **~5-10 el-seçimi config** (öneri — Kemal onaylar) | "az ama doğru" direktifi |
| CV | stratified 5-fold (strata: A bölgesi × |MM| bandı) | GOREV-0B-PLAN §2 |
| Ekstrapolasyon | LORO (kütle bölgeleri) | eş zamanlı |
| Seed | 42 | pipeline standardı |

**MM kolu tahmini koşu sayısı (öneri):**
- Envanter doğrulama: 0 eğitim (sadece yükleme+değerlendirme)
- GBM ek koşu: ~10 config × 5-fold = ~50 fit (birkaç dakika, lokal)

---

## 3. QM Kolu — Ana İş

QM kolu iki alt-kol içerir: ağaç modelleri (Optuna) ve ANFIS.

### 3.1 QM-A: Ağaç Modelleri — Gap-Cezalı Optuna

#### 3.1.1 Feature seti kararı

| Seti | Feature'lar | Temel | interp_cv (bilinen) |
|------|-------------|-------|---------------------|
| AZS | A, Z, SPIN | Baz | ~0.39 (`feature-impact-analizi.md`) |
| AZS+β2 | A, Z, SPIN, Beta_2_estimated | ZIRVE (incremental) | ~0.46 |
| AZB2EMCS | A, Z, Beta_2_estimated, magic_char, SPIN | mevcut en iyi PFAZ2 | PFAZ2 envantere göre |
| N-I-β2 | N, SPIN(I), Beta_2_estimated | BAP | ~0.44 GBM (`bap-recipe-validation-SONUC.md`) |

**Önerilen başlangıç feature seti:** `AZS+β2` (peak incremental) ve `N-I-β2` (BAP).
`Q0_intrinsic` QM kolunda feature değil (leakage).

#### 3.1.2 Gap-cezalı Optuna objektifi

GOREV-0B-PLAN §3'ten (aynen):

```
max(interp_cv_mean - λ * |train_r2 - interp_cv_mean| - μ * interp_cv_std)
```

| Parametre | Başlangıç değeri | Gerekçe |
|-----------|-----------------|---------|
| λ | 0.5 | Cawley-Talbot 2010: gap cezası orta-ağırlık; `tutarlilik-ceza-metodolojisi.md` §3 |
| μ | 0.3 | CV std cezası (varyans kontrolü); kısmen literatür, kısmen ampirik |

> Bu λ/μ değerleri başlangıç önerisidir — Kemal onaylar; gerekirse λ=0.3/μ=0.2 ile duyarlılık testi yapılır.

#### 3.1.3 Optuna deneme sayısı (>>> ONAY KAPISI 2 <<<)

> **"Az ama doğru" (Kemal direktifi, GOREV-0B-PLAN §4).**

Öneri (Kemal onaylar):

| Model | n_trials | Gerekçe |
|-------|----------|---------|
| RF | **30** | Hiperparametre uzayı küçük (n_est, max_depth, min_samples); 30 yeterli |
| XGBoost | **30** | Benzer; learning_rate + depth + subsample |
| GBM | **20** | Daha basit uzay; BAP koşusunda zaten iyi çalıştı |
| Toplam | **~80 trial** | Her trial 5-fold = ~400 fit; lokal ~10-15 dk |

**Neden 30 (RF/XGB)?** QM interp_cv tavanı ~0.46 (feature-impact). 200 trial farkı minimize etmez — "az ama doğru". Optuna TPE 30 trial'da üst bölgeye yaklaşır (Bergstra 2011 — `tutarlilik-ceza-metodolojisi.md`'deki atıf grubu).

#### 3.1.4 Stratifikasyon (strata tanımı)

```python
# Interpolasyon stratası: |QM| bandı (küçük/orta/büyük) × kütle bölgesi × işaret
qm_band = pd.cut(df["QM"].abs(), bins=[0, 1, 3, np.inf], labels=["small","medium","large"])
mass_region = pd.cut(df["A"], bins=[0,40,90,150,200,999], labels=["light","sd","fp","heavy","SHE"])
sign = (df["QM"] >= 0).astype(int)
strata = qm_band.astype(str) + "_" + mass_region.astype(str) + "_" + sign.astype(str)
```

Bu strata QM'nin hem büyüklük hem işaret dağılımını korur (QM: 45 negatif, 26 |QM|>2 — `GOREV-0B-PLAN §0`).

#### 3.1.5 Ekstrapolasyon (LORO)

```python
REGION_BINS = [0, 40, 90, 150, 200, 400]
# Her koşu: bir bölge test, kalan eğitim
# 5 bölge × 5 model-config × trial sayısı DEĞİL — sadece nihai seçilmiş N modele uygulanır
```

LORO nihai raporlama için seçilmiş top-K (öneri: K=3) modele uygulanır; her trial'da değil.

### 3.2 QM-B: ANFIS — Bell-Subclust Tamamlama (>>> ONAY KAPISI 3 <<<)

#### 3.2.1 Mevcut boşluk (ND-PATTERN-14)

`anfis-fair-comparison-SONUC.md` §1 pivot:

| MF | Method | QM model sayısı | Katı-tutarlı |
|----|--------|----------------|-------------|
| gaussian | grid | 54 | 0 |
| gaussian | subclust | 142 | 4 |
| bell | grid | 54 | 3 |
| **bell** | **subclust** | **0** | **—** |

Bell-subclust QM tamamen eksik → tam-çapraz tasarım yok → "kazanan MF" iddiası yapılamaz.

#### 3.2.2 Hedef konfigürasyonlar

BAP reçetesi ve envanter analizi ışığında (öneri — Kemal onaylar):

**QM için önerilen bell-subclust konfigürasyonları:**

| # | Feature seti | MF | Method | n_mfs (başlangıç) | Dataset |
|---|-------------|----|---------|--------------------|---------|
| 1 | A-Z-SPIN (AZS) | bell | subclust | 8 | QM_150_S80_AZS_* |
| 2 | A-Z-SPIN (AZS) | bell | subclust | 5 | QM_ALL_S80_AZS_* |
| 3 | A-Z-β2-magic-SPIN (AZB2EMCS) | bell | subclust | 8 | QM_150_S80_AZB2EMCS_* |
| 4 | A-Z-β2-magic-SPIN (AZB2EMCS) | bell | subclust | 5 | QM_ALL_S80_AZB2EMCS_* |

**ANFIS toplam ek koşu sayısı (öneri): 4 config × 2-3 scaling = ~8-12 model**

Karşılaştırma: mevcut bell-grid 54 model — bu 8-12 ile bell-subclust boşluğu kapatılır.

#### 3.2.3 ANFIS pipeline lokal çalıştırma gereksinimleri

PFAZ3 ANFIS modülü:
- Dosya: `pfaz_modules/pfaz03_anfis_training/`
- Config: `config.json` → `pfaz03.*`
- Lokal koşu: `python main.py --pfaz 3 --mode update` (PFAZ1 çıktıları mevcut)
- **Araştırılacak adım (eğitim öncesi):** ANFIS "fail" kök-neden lokalde geçerli mi?
  - `anfis-fair-comparison-SONUC.md`'de bahsedilen fail'ların TRUBA yol hatasından kaynaklandığı tespit edildi (ND-PATTERN-13).
  - Lokal koşu: `hpcv1_outputs/generated_datasets/` altında QM_150/ALL_S80 dataset'leri mevcut mu kontrol et.
  - Eğer dataset eksikse PFAZ1'i `--mode update` ile kısmi koşu gerekebilir (ayrı onay).

> **ANFIS bell-subclust koşusu KURAL 29 kapsamında — eğitim öncesi ayrı Kemal onayı gerekir.**

---

## 4. Çift-Rejim CV Protokolü

Her model (ağaç ve ANFIS) her iki rejimde raporlanır:

### 4.1 İnterpolasyon rejimi (stratified 5-fold)

```
train_r2 | interp_cv_mean | interp_cv_std | gap = |train_r2 - interp_cv_mean|
```

Strata tanımı: §3.1.4'teki QM stratası; MM için `|MM| band × A bölgesi`.

### 4.2 Ekstrapolasyon rejimi (LORO — kütle bölgeleri)

Bölgeler (GOREV-0B-PLAN §2 + REGION_BINS):

| Bölge | A aralığı | QM sayısı (tahmini) |
|-------|-----------|---------------------|
| light | ≤ 40 | ~15 |
| sd | 41-90 | ~50 |
| fp | 91-150 | ~60 |
| heavy | 151-200 | ~50 |
| SHE | > 200 | ~24 |

Her bölge sırayla test, kalan eğitim → 5 extrap_cv skoru → `extrap_cv_mean ± std`.

### 4.3 Raporlama sözleşmesi (her model satırı)

```
model | feature_set | mf | method | train_r2 | interp_cv_mean | interp_cv_std |
gap | extrap_cv_mean | extrap_cv_std | katı_tutarlı
```

`katı_tutarlı`: interp_cv_mean ≥ 0.50 ∧ gap < 0.25 (GOREV-0B-PLAN §5'ten).

---

## 5. Veri Kaynağı + Sızıntı Koruması

### 5.1 Dataset kimliği (A8)

```python
DATA_PATH = Path(r"C:\Users\Hakan Yakut\Desktop\ahmet\hpcv1_outputs\aaa2_results\aaa2_enriched_with_theory.csv")
MM_COL = "MAGNETIC MOMENT [µ]"
QM_COL = "QUADRUPOLE MOMENT [Q]"
```

### 5.2 BUG-123 uyumu (headerless CSV)

PFAZ2 `generated_datasets/` altındaki train/val/test CSV'leri headerless'tır.
Kolon sırası `metadata.json` → `"feature_columns"` + `"target_column"` okunarak alınır.

```python
meta = json.loads((dataset_dir / "metadata.json").read_text())
feat_cols = meta["feature_columns"]
target_col = meta["target_column"]
df = pd.read_csv(dataset_dir / "train.csv", header=None,
                 names=feat_cols + [target_col])
```

### 5.3 Leakage kural özeti

| Sütun | MM kolunda | QM kolunda |
|-------|-----------|-----------|
| `schmidt_moment` | YASAK | YASAK |
| `Q0_intrinsic` | izin var (ama EKLEME — MM'i düşürür; feature-impact) | YASAK |
| `Beta_2_estimated` | izin var (MM'i düşürdüğü gözlendi; dikkat) | YASAK |
| `Beta_2` (hesaplanan) | MM minimal prensibi gereği YOK | QM'de kullanılabilir |

---

## 6. Başarı Ölçütü + Durma Koşulu

GOREV-0B-PLAN §5'ten somutlaştırılmış:

### 6.1 Geçer koşullar (en az 1 model karşılamalı)

| Kol | Kriter |
|-----|--------|
| MM | interp_cv_mean ≥ 0.60 ∧ gap < 0.30 ∧ test_r2 > 0.55 |
| QM | interp_cv_mean ≥ 0.50 ∧ gap < 0.25 ∧ test_r2 > 0.45 |

> **Mevcut tavan:** QM interp_cv ~0.46 (feature-impact); 0.50 hedefi zorlayıcı ama dürüst.

### 6.2 Negatif sonuç durumu

Eğer QM ağaç modelleri 0.50 eşiğine ulaşamazsa:
- Bu "başarısızlık" değil, **tezsel bulgu**: "küçük-veri (199 çekirdek) QM ekstrapolasyonuna izin vermiyor; ANFIS bazı konfigürasyonlarda daha kararlı (test ≤ 0.64)"
- Sonuç dürüstçe yazılır (GOREV-0B-PLAN §5: "negatif sonuç da savunulabilir").

### 6.3 Durma koşulları

- Optuna 80 trial tamamlandı → durdur (λ/μ duyarlılık testi gerekirse +20 trial, onay ile).
- ANFIS bell-subclust koşu tamamlandı → envanter güncelle, adil karşılaştırmayı yap.
- interp_cv > 0.65 herhangi bir modelde görülürse → leakage şüphesi, log tut, kontrol et.

---

## 7. Onay Kapıları (KURAL 29)

| # | Kapı | Açıklama | Onay gerekli mi? |
|---|------|----------|-----------------|
| KAPI 0 | Envanter doğrulama (M-1) | PKL yükleme, değerlendirme, kayıt yok | HAYIR (analiz) |
| **KAPI 1** | **MM GBM ekleme koşu** | Yeni eğitim, GBM config | **EVET** |
| **KAPI 2** | **QM Optuna ağaç eğitimi** | gap-cezalı Optuna, n_trials onayı | **EVET** |
| **KAPI 3** | **QM ANFIS bell-subclust** | PFAZ3 koşu (yeni model üretimi) | **EVET** |
| KAPI 4 | Nihai raporlama | g0b_final_report.md yazımı | HAYIR (belge) |

---

## 8. Tahmini Koşu Sayısı + Süre + Risk

### 8.1 Koşu özeti (öneri — Kemal onaylar)

| Bileşen | Koşu sayısı | Tahmini süre (lokal) |
|---------|-------------|----------------------|
| MM envanter doğrulama | 0 (yükleme) | ~2-5 dk |
| MM GBM ek (~10 config) | 10 × 5-fold = 50 fit | ~5-10 dk |
| QM RF Optuna (30 trial) | 30 × 5-fold = 150 fit | ~10-15 dk |
| QM XGB Optuna (30 trial) | 30 × 5-fold = 150 fit | ~10-15 dk |
| QM GBM Optuna (20 trial) | 20 × 5-fold = 100 fit | ~5-10 dk |
| QM ANFIS bell-subclust (8-12 config) | 8-12 ANFIS eğitim | ~15-30 dk |
| **TOPLAM** | **~500 fit + 8-12 ANFIS** | **~50-85 dk** |

### 8.2 Risk listesi

| Risk | Olasılık | Azaltma |
|------|---------|---------|
| QM ANFIS bell-subclust PFAZ3 koşuda dataset eksik | Orta | KAPI-3 öncesi dataset varlık kontrolü |
| Optuna trial'larında interp_cv > 0.65 (leakage sinyali) | Düşük | Otomatik leakage log + dur |
| GBM lokal bellek aşımı (büyük ALL dataset) | Düşük | `subsample=0.8` + `max_features` limit |
| ANFIS lokal Python fallback (MATLAB yok) | Yüksek (MATLAB lokalde yok) | Python ANFIS fallback'i zaten mevcut (PFAZ3) |
| hpcv1_outputs veri yolu değişikliği | Düşük | ROOT sabiti her script başında kontrol |

---

## 9. Script İskeleti

Aşağıdaki iskeletler `bap_recipe_validation.py` + `g0d_honest_residuals.py` stilini izler.
**Gerçek kod değil — fonksiyon imzaları + sözde-kod.**

### 9.1 g0b_mm_inventory.py — MM envanter doğrulama (KAPI 0)

```python
"""GÖREV 0-B -- MM envanter doğrulama (KURAL 29: kayıt yok, analiz).
Mevcut 8 CV-tutarlı PFAZ2 MM modelini yükler, interp_cv + extrap_cv hesaplar.
"""
ROOT = Path(r"C:\Users\Hakan Yakut\Desktop\ahmet\hpcv1_outputs")
OUT  = Path(__file__).parent / "g0b_outputs" / "mm_col"

def load_mm_candidates(trained_models_dir: Path) -> list[dict]:
    """trained_models/ altındaki MM PKL'leri tarar.
    Her model için: pkl_path, metadata_path, feature_cols döner.
    BUG-123: metadata.json'dan kolon adı okunur (headerless CSV).
    """
    ...

def eval_interp_cv(model, X: np.ndarray, y: np.ndarray, strata: np.ndarray,
                   n_folds: int = 5) -> dict:
    """Stratified K-fold CV. Döner: {train_r2, cv_mean, cv_std, gap}."""
    ...

def eval_extrap_loro(model, X: np.ndarray, y: np.ndarray,
                     A: np.ndarray, region_bins: list) -> dict:
    """Leave-One-Region-Out. Döner: {extrap_cv_mean, extrap_cv_std, n_regions}."""
    ...

def main():
    candidates = load_mm_candidates(ROOT / "trained_models")
    rows = []
    for cand in candidates:
        X, y, A = load_data(cand)               # BUG-123 uyumlu yükleme
        interp = eval_interp_cv(cand["model"], X, y, strata=make_strata(y, A))
        extrap = eval_extrap_loro(cand["model"], X, y, A, REGION_BINS)
        rows.append({**cand["meta"], **interp, **extrap})
    pd.DataFrame(rows).to_csv(OUT / "mm_inventory_check.csv", index=False)
    print(f"[MM] {len(rows)} model degerlendirildi -> {OUT / 'mm_inventory_check.csv'}")
```

### 9.2 g0b_qm_optuna.py — QM gap-cezalı Optuna (KAPI 2)

```python
"""GÖREV 0-B -- QM gap-cezalı Optuna ağaç modelleri (KURAL 29: PKL kaydedilmez).
Objektif: max(interp_cv_mean - lambda*gap - mu*interp_cv_std)
lambda=0.5, mu=0.3 (öneri -- Kemal onaylar).
"""
import optuna
optuna.logging.set_verbosity(optuna.logging.WARNING)

LAMBDA = 0.5   # gap cezası -- Cawley-Talbot 2010
MU     = 0.3   # std cezası
N_TRIALS = {"RF": 30, "XGB": 30, "GBM": 20}   # onay kapısı 2 sonrası

def penalized_objective(trial, X: np.ndarray, y: np.ndarray,
                         strata: np.ndarray, model_type: str) -> float:
    """Optuna trial -> gap-cezalı CV skoru (maksimize).
    Hiperparametre önerileri trial'dan alınır.
    """
    params = suggest_params(trial, model_type)    # RF/XGB/GBM uzayı
    model  = build_model(model_type, params)
    interp = eval_interp_cv(model, X, y, strata)
    score  = interp["cv_mean"] - LAMBDA * interp["gap"] - MU * interp["cv_std"]
    return score

def run_qm_optuna(feature_set_name: str, feature_cols: list,
                  n_trials_override: dict | None = None) -> pd.DataFrame:
    """Verilen feature seti için tüm model türlerini Optuna ile koşar.
    n_trials_override: test/debug için küçük sayı (ör. {"RF":5}).
    Döner: sonuç DataFrame (interp + extrap + penalized_score).
    """
    ...

def main():
    # Feature setleri
    FEAT_SETS = {
        "AZS_B2": ["A", "Z", "SPIN", "Beta_2"],          # incremental peak
        "BAP_N_I_b2": ["N", "SPIN", "Beta_2"],            # BAP reçete
    }
    all_rows = []
    for fs_name, feat_cols in FEAT_SETS.items():
        df_res = run_qm_optuna(fs_name, feat_cols)
        all_rows.append(df_res)
    pd.concat(all_rows).to_csv(OUT / "qm_tree_optuna_results.csv", index=False)
```

### 9.3 g0b_anfis_bell_subclust.py — ANFIS bell-subclust wrapper (KAPI 3)

```python
"""GÖREV 0-B -- QM ANFIS bell-subclust koşu wrapper (KURAL 29: PFAZ3 modülü kullanır).
PFAZ3'ü doğrudan import eder; çıktılar PFAZ3 konumuna yazılır, g0b_outputs'a özet kopyalanır.
"""
from pfaz_modules.pfaz03_anfis_training import ANFISParallelTrainerV2, ANFIS_TRAINING_AVAILABLE

BELL_SUBCLUST_CONFIGS = [
    {"mf_type": "bell", "method": "subclust", "dataset": "QM_150_S80_AZS_NoScaling_Stratified", "n_mfs": 8},
    {"mf_type": "bell", "method": "subclust", "dataset": "QM_ALL_S80_AZS_NoScaling_Stratified",  "n_mfs": 5},
    {"mf_type": "bell", "method": "subclust", "dataset": "QM_150_S80_AZB2EMCS_NoScaling_Stratified", "n_mfs": 8},
    {"mf_type": "bell", "method": "subclust", "dataset": "QM_ALL_S80_AZB2EMCS_NoScaling_Stratified",  "n_mfs": 5},
]

def check_dataset_exists(config: dict, datasets_root: Path) -> bool:
    """Dataset klasörü ve train.csv varlığını kontrol eder (BUG-133: hpcv1_outputs altında)."""
    ...

def run_bell_subclust(configs: list, dry_run: bool = True):
    """dry_run=True: sadece dataset varlığı kontrol (onay öncesi kullan).
    dry_run=False: gerçek ANFIS eğitim (KAPI-3 sonrası).
    """
    for cfg in configs:
        exists = check_dataset_exists(cfg, DATASETS_ROOT)
        print(f"[{'OK' if exists else 'MISSING'}] {cfg['dataset']}")
        if not dry_run and exists and ANFIS_TRAINING_AVAILABLE:
            # PFAZ3 trainer'ı tek config için çağır
            trainer = ANFISParallelTrainerV2(...)
            trainer.train_single_config(cfg)

def main():
    # Önce dry_run=True (KAPI-3 öncesi dataset kontrolü)
    run_bell_subclust(BELL_SUBCLUST_CONFIGS, dry_run=True)
    # KAPI-3 onayı sonrası: dry_run=False
```

---

## 10. Bağımlılıklar ve Açık Maddeler

Eğitim başlamadan önce:

| Madde | Durum | Sorumlu adım |
|-------|-------|-------------|
| `tutarlilik-ceza-metodolojisi.md` atıflar | TAMAM (9 atıf, master DOI-doğruladı) | — |
| `anfis-fair-comparison-SONUC.md` envanter | TAMAM (482 model, pivot doğrulandı) | — |
| `bap-recipe-validation-SONUC.md` | TAMAM (GBM öneri kanıtlı) | — |
| G0-D: train-only residual taze hesap | AÇIK (GOREV-0B-PLAN §6 son madde) | g0d_honest_residuals.py yeniden koşulacak |
| ANFIS bell-subclust dataset varlığı | AÇIK (dry_run kontrolü — KAPI-3 öncesi) | g0b_anfis_bell_subclust.py dry_run |
| Production eğitim onayı | AÇIK | **KURAL 29 — Kemal onayı bekleniyor** |

---

*Bu plan `GOREV-0B-PLAN.md` v2'ye dayanır. Revize edildiğinde §'ler güncel tutulur.*
*Commit: KURAL 29 gereği sprint sonu QA + Kemal onayı sonrası.*
