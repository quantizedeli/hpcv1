# AGENT CW-9 — Ekler (A-D)

---
model: sonnet
agent_id: CW-9
group: 1-parallel
priority: 1
depends_on: [A, C, D]
---

> **Görev tipi:** Ekler oluşturma
> **Tahmini süre:** 45-60 dk
> **Bağımsız:** Grup 1'de paralel çalışır

---

## Zorunlu Okumalar

1. `docs/thesis-toolkit/THESIS-RESEARCH-NOTES.md`
2. `docs/thesis-toolkit/07-GLOSSARY-SYMBOLS.md`
3. `docs/thesis-toolkit/excel-inventory-and-pivots.md` (Agent C)
4. `docs/thesis-toolkit/figure-catalog-mapping.md` (Agent D)

---

## EK A — Kod Deposu Yapısı

```markdown
## EK A. Kaynak Kod Deposu

Bu tezin tüm kaynak kodları ve veri işleme betikleri GitHub deposunda
mevcuttur. Depo yapısı aşağıda özetlenmiştir:

hpcv1/
├── main.py                     # Ana pipeline giriş noktası
├── pfaz_modules/               # 13 faz modülü
│   ├── pfaz01_dataset/         # PFAZ1: Dataset üretimi
│   ├── pfaz02_ai_training/     # PFAZ2: AI eğitimi
│   ├── pfaz03_anfis/           # PFAZ3: ANFIS eğitimi
│   └── ...                     # PFAZ4-13
├── truba/                      # TRUBA HPC betikleri
│   └── slurm_jobs/             # 4 Slurm betik dosyası
├── training_configs_20.json    # 20 eğitim konfigürasyonu
└── docs/                       # Belgeleme
    └── thesis-toolkit/         # Tez yazım araç seti

Depo URL: github.com/quantizedeli/hpcv1 (özel erişim)
```

## EK B — Eğitim Konfigürasyonu Detayları

`training_configs_20.json`'dan tüm 20 konfigürasyonu tablo olarak:

| Config ID | Model | n_estimators | max_depth | learning_rate | Ölçekleme |
|---|---|---|---|---|---|
| RF_001 | Random Forest | ... | ... | — | StandardScaler |
| RF_002 | Random Forest | ... | ... | — | RobustScaler |
| ... | | | | | |
| XGB_001 | XGBoost | ... | ... | 0.1 | StandardScaler |
| ... | | | | | |

**Not:** `training_configs_20.json` dosyasından gerçek değerleri oku.

## EK C — Ek Görselleştirmeler

Agent D'nin Öncelik 2 şekillerini listele:

```
Şekil A.1. [...] (dosya yolu)
Şekil A.2. [...]
...
```

(Öncelik 1 şekiller ana metinde; Öncelik 2 buraya)

## EK D — Semboller ve Kısaltmalar Sözlüğü

`docs/thesis-toolkit/07-GLOSSARY-SYMBOLS.md`'den tam listeyi al + EK formatına dönüştür:

| Sembol/Kısaltma | Açıklama | Birim |
|---|---|---|
| μ_N | Nükleer magneton | J/T |
| Q | Elektrik kuadrupol moment | barn |
| R² | Determinasyon katsayısı | — |
| ANFIS | Adaptive Neuro-Fuzzy Inference System | — |
| ... | ... | ... |

---

## Çıktı Dosyaları

```
thesis/09-ekler.md  — EK A + B + C + D (~200-400 satır)
```

---

## Kalite Kontrol

- [ ] EK A'da repo yapısı gerçek dizin yapısından alındı
- [ ] EK B'de training_configs_20.json gerçek değerleri var
- [ ] EK D sembol listesi tez metnindeki tüm kısaltmaları kapsıyor

---

*Agent CW-9 | Ekler | model: sonnet | 2026-05-21*
