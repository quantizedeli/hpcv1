# AGENT CW-4 — Bölüm 4: Uygulama

---
model: sonnet
agent_id: CW-4
group: 1-parallel
priority: 1
depends_on: [A]
---

> **Görev tipi:** Tez bölümü yazımı — hesaplama altyapısı ve pipeline
> **Tahmini süre:** 60-90 dk

---

## Zorunlu Okumalar

1. `docs/thesis-toolkit/THESIS-RESEARCH-NOTES.md`
2. `docs/thesis-toolkit/phases/` — tüm faz md'ler
3. `docs/thesis-toolkit/UMBERTO-ECO-METODOLOJI.md` §5

---

## Bölüm Yapısı

```
§4 Uygulama
  §4.1 Hesaplama Ortamı ve Altyapısı
  §4.2 Pipeline Mimarisi (13 faz)
  §4.3 TRUBA HPC Konfigürasyonu
  §4.4 Veri Akış Mimarisi
  §4.5 Kalite Güvencesi ve Test Prosedürleri
  §4.6 AutoML Optimizasyonu
  §4.7 Tez Derleme Sistemi (PFAZ10)
```

---

## §4.1 Hesaplama Ortamı (100-150 kelime)

- Python 3.x, TensorFlow, scikit-learn, XGBoost, pandas, matplotlib, openpyxl
- Geliştirme: VS Code + Claude Code
- Üretim: TRUBA HPC (TÜBITAK)
  - Partition: orfoz (110 CPU, 256 GB RAM, maks. 3 gün)
  - Slurm iş çizelgeleyicisi, Weka dosya sistemi
  - n_workers=100, CPU-only

## §4.2 Pipeline Mimarisi (200-250 kelime)

13 faz, yürütme sırası:

```
[1] → [2] → [3] → [4] → [5] → [7] → [9] → [12] → [13] → [6] → [8] → [10] → [11]
```

Her faz: giriş/çıkış, bağımlılık, süre tahmini (tablo olarak)

| Faz | İsim | Girdi | Çıktı | HPC Süresi |
|---|---|---|---|---|
| PFAZ1 | Dataset üretimi | aaa2.txt | 1472 alt-veri kümesi | 5 dk |
| PFAZ2 | AI eğitimi | datasets | 51+ PKL modeli | 3 gün (resume) |
| PFAZ3 | ANFIS eğitimi | datasets | ANFIS modelleri | — |
| ... | ... | ... | ... | ... |

## §4.3 TRUBA HPC Konfigürasyonu (100-150 kelime)

- 4 Slurm betiği (job1..4)
- `#SBATCH -C weka` zorunlu (dosya sistemi uyuşmazlığı önlemi)
- `#SBATCH -c 112` (56/112 katları zorunlu, 2025-12-15 kural)
- `--account=ahmacar`, 3 günlük zaman sınırı
- Resume mekanizması: job2 timeout → yeniden gönderim

## §4.4 Veri Akış Mimarisi (100-150 kelime)

- PFAZ1 header-less CSV standardı + metadata.json
- PFAZ2 üretici / PFAZ3 tüketici → aynı CSV protokolü
- PFAZ7 within-dataset top-N seçimi (BUG-127 mimarisi)
- PFAZ10 LaTeX chapter üretimi: read=11, fallback=0

## §4.5 Kalite Güvencesi (100-150 kelime)

- Çift R² filtresi (val + CV gap)
- Bootstrap CI (n=10.000): model güvenilirlik sınırları
- ANOVA (RF vs XGB, p=0,0015)
- Anomali tespiti (PFAZ5 cross-model)
- Görselleştirme kalite kontrolü (193 PNG)

## §4.6 AutoML Optimizasyonu (150-200 kelime)

- Optuna TPE sampler + MedianPruner
- 30 trial/kategori, 3 seed (Sprint 18-mini)
- Hiperparametre alanı: PFAZ13 konfigürasyonu
- Convergence kriteri: platolar

## §4.7 Tez Derleme Sistemi (100-150 kelime)

- PFAZ10: veri okuyucu + LaTeX chapter üretimi
- 6 tez bölümü otomatik üretildi
- Fallback=0: tüm veri gerçek kaynaktan

---

## Çıktı Dosyaları

```
thesis/04-uygulama.md  — tam bölüm metni (~2000-3000 kelime)
```

---

## Kalite Kontrol (COORDINATOR doğrular)

- [ ] TRUBA parametreler doğru (112 CPU, 3 gün, weka)
- [ ] Pipeline sırası [1,2,3,4,5,7,9,12,13,6,8,10,11] doğru
- [ ] BUG-127 within-dataset top-N açıklandı (§4.7 veya §4.5)
- [ ] Resume mekanizması anlatıldı (BUG-101 çözümü)

---

*Agent CW-4 | Bölüm 4 Uygulama | model: sonnet | 2026-05-21*
