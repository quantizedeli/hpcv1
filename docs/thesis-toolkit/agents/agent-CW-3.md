# AGENT CW-3 — Bölüm 3: Yöntem

---
model: sonnet
agent_id: CW-3
group: 1-parallel
priority: 1
depends_on: [A, C]
---

> **Görev tipi:** Tez bölümü yazımı (sıfırdan veya LaTeX snapshot'tan)
> **Tahmini süre:** 90-120 dk
> **Girdi:** PFAZ modül belgeleri + LaTeX snapshot

---

## Zorunlu Okumalar

1. `docs/thesis-toolkit/THESIS-RESEARCH-NOTES.md` §4 — sayısal sözlük
2. `docs/thesis-toolkit/phases/` — faz-01..04.md (dataset, AI, ANFIS, prediction)
3. `thesis/_data_snapshot/2026-05-21/` — özet Excel/JSON dosyaları
4. `hpcv1_outputs/` (proje kökü) — tam pipeline çıktıları (generated_datasets, trained_models, anfis_models, visualizations vb.)
4. `docs/thesis-toolkit/UMBERTO-ECO-METODOLOJI.md` §5 — yazım kuralları
5. Mevcut LaTeX (varsa): `thesis/output/chapters/chapter3_metodoloji.tex`

---

## Bölüm Yapısı

```
§3 Yöntem ve Materyal
  §3.1 Veri Kümesi
  §3.2 Özellik Mühendisliği
  §3.3 Dataset Üretim Hattı
  §3.4 Uyarlamalı Dataset Seçimi
  §3.5 Yapay Zekâ Modelleri
  §3.6 Çift R² Filtresi ve Çapraz Doğrulama
  §3.7 ANFIS Modelleri
  §3.8 Topluluk Yöntemleri (Ensemble)
  §3.9 Bilinmeyen Çekirdek Tahmini
  §3.10 İleri Analiz Yöntemleri
```

---

## §3.1 Veri Kümesi (100-150 kelime)

- 267 odd-odd çekirdek (Z, N tekil, A = Z+N çift)
- Kaynak: AME2020 + NuDat 2.8 + Stone 2021 IAEA (QM) + Stone 2019 (MM)
- Özellik sayısı: 75 (ham + türetilmiş)
- Hedef değişkenler: manyetik moment (μ_N), elektrik kuadrupol moment (barn)
- Odd-odd seçiminin gerekçesi: Schmidt formülü geçersiz; literatürde boşluk

## §3.2 Özellik Mühendisliği (150-200 kelime)

- Temel özellikler: Z (proton), N (nötron), A (kütle), I (spin)
- Türetilmiş özellikler: Jπ (spin-parite), B2E (quadrupole deformasyon), S (kabuğa uzaklık)
- Feature grupları ve kısaltmalar: AZS, AZSB2E, AZSNNNP, ... (34 set)
- Shell closure proximity hesabı
- 75 özellik: nasıl seçildi (varyans threshold + fiziksel motivasyon)

## §3.3 Dataset Üretim Hattı (100-150 kelime)

- PFAZ1: 34 özellik seti × çeşitli ölçekleme = 1472 alt-veri kümesi
- Train/val/test split (80/10/10 veya uygun split)
- Header-less CSV formatı (PFAZ2 standardı)
- metadata.json: özellik adları, hedef adları, split boyutları

## §3.4 Uyarlamalı Dataset Seçimi (100-150 kelime)

- PFAZ3 ANFISDatasetSelector: Layered Top=50/Mid=50/Low=100
- "ML başarısız → ANFIS kurtarma" hipotezi
- Target sütunu: dataset adından çıkarma (_target_from_dataset_name helper)
- Tezsel katkı: Düşük performanslı ML setleri için ANFIS odaklanması

## §3.5 Yapay Zekâ Modelleri (200-250 kelime)

Modeller:
- Random Forest (RF): ağaç sayısı, max_depth, KURAL 1 config
- XGBoost (XGB): n_estimators, learning_rate, subsample
- Eğitim konfigürasyonu: 20 yapılandırma (Sprint 15 sonrası)
- Hiperparametre aralıkları: training_configs_20.json'dan
- İyi özellik setleri (whitelist, Sprint 15): B2E+S içeren 9 set

## §3.6 Çift R² Filtresi (150-200 kelime)

**Tezsel metodolojik katkı:**
- val_R² filtresi + 5-kat CV R² gap filtresi
- Eşikler: val_R²≥0, CV_R²≥0, gap<0,5
- Erken overfit tespiti (Shang 2022, Utama 2016 önerileri somutlaştırıldı)
- Rejekte modeller checkpoint'e yazılır (BUG-101 fix, her resume tekrar eğitmez)

## §3.7 ANFIS Modelleri (150-200 kelime)

- 8 yapılandırma: Grid × SubClust × 4 MF tipi (Gaussian, Triangular, Trapezoidal, Bell)
- Giriş sayısı: 3 (kural patlaması önlemi, Sprint 15)
- Eğitim: hibrid algoritma (LSE + backpropagation)
- Python ANFIS implementasyonu (MATLAB fallback yok)

## §3.8 Topluluk Yöntemleri (150-200 kelime)

- PFAZ7: stacking (GBM meta-learner) + voting
- Dataset bazlı top-N seçimi (BUG-127 fix: within-dataset)
- QM başarısı: stacking_gbm_meta R²=0,8886
- MM bulgusu: −3,1821 (keşif — dataset-arası top-N sınırı)

## §3.9 Bilinmeyen Çekirdek Tahmini (100-150 kelime)

- PFAZ4: 942 model-dataset kombinasyonu
- Headerless CSV → metadata.json kolon adları
- Generalization score hesabı

## §3.10 İleri Analiz Yöntemleri (150-200 kelime)

- Bootstrap CI: n=10.000 iterasyon, RF/XGB/ANFIS karşılaştırması
- Monte Carlo simülasyonu: K=1.000 örneklem
- ANOVA (tek yönlü): RF vs XGB, p=0,0015
- AutoML: Optuna TPE + MedianPruner, 30 trial/kategori

---

## Çıktı Dosyaları

```
thesis/03-yontem.md  — tam bölüm metni (~3000-4000 kelime)
```

---

## Kalite Kontrol (COORDINATOR doğrular)

- [ ] Tüm sayısal değerler §4 sözlüğüyle tutarlı
- [ ] 1472 dataset (PFAZ1), 20 config (PFAZ2), 8 ANFIS (PFAZ3) doğru
- [ ] BUG-101 çift R² filtresi tezsel katkı olarak sunuldu
- [ ] Denklemler var (RF, XGB formülleri, ANFIS membership function)
- [ ] SAÜ-IEEE atıf formatı

---

*Agent CW-3 | Bölüm 3 Yöntem | model: sonnet | 2026-05-21*
