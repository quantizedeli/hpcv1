# AGENT-EMPTY Tarama Raporu — `hpcv1_outputs/` Boş Klasör + Eksik Çıktı Analizi

> **Üretim:** 2026-06-01
> **Yöntem:** Ana shell Python `os.walk` (sub-agent sandbox engellendi, KURAL 52 uygulandı)
> **Kapsam:** Proje-içi `nucdatav2-truba/hpcv1_outputs/` + parent LIVE `Desktop/ahmet/hpcv1_outputs/`
> **Kural referansları:** KURAL 91 (boş klasör = kod hatası), KURAL 75 (sub-agent hallucination), BUG-168

---

## 0. Şema Kanıt Bloğu (kanıtlanan dosya/dizin yapısı)

İki dizin **mirror** — sync sonrası birebir aynı içerik. 19 üst seviye öğe (13 ana alt-dizin + 6 OLD/archive/log):

```
hpcv1_outputs/
├── aaa2_results/         (0.4 MB)
├── advanced_analytics/   (1.2 MB)
├── anfis_models/         (28.4 MB)
├── archive/              (381 MB) — eski sürüm yedeği
├── automl_results/       (0.3 MB)
├── cross_model_analysis/ (~0 MB)
├── ensemble_results/     (0.1 MB)
├── generated_datasets/   (38.5 MB)
├── generated_datasets_OLD/ (38.2 MB) — eski
├── hpcv1_outputs.rar     (1.1 GB) — sıkıştırılmış yedek
├── logs/                 (644 MB)
├── production/           (0 MB) — PFAZ11 disabled
├── reports/              (1.4 MB)
├── submit_scripts/       (0 MB)
├── thesis/               (23.8 MB)
├── trained_models/       (372.9 MB)
├── trained_models_OLD/   (9.0 GB) — eski
├── unknown_predictions/  (1.0 MB)
└── visualizations/       (328.4 MB)
```

**Genel istatistik:**
- 384 boş klasör (her iki konum, çoğu `archive/PRE_FULL_RERUN_20260520_092641/` altında)
- 12 zero-byte dosya (hepsi `logs/job*_*.err` Slurm log artığı, kritik değil)
- 539 sub-200 byte placeholder dosya (çoğu archive içinde, `val.csv` 190B = sadece header)

---

## 1. Boş Klasörler — Severity Tablosu

**ARCHIVE/OLD HARİÇ AKTIF BOŞ KLASÖRLER: 16 adet** (KURAL 91 — silinmeyecek, BUG kaydı)

| # | Klasör | Üretici Faz | Kanon? | Severity | BUG # |
|:-:|:---|:---:|:---:|:---:|:---:|
| 1 | `aaa2_results/monte_carlo_analysis` | PFAZ9 | EVET | ORTA | BUG-169 |
| 2 | `advanced_analytics/band_analysis` | PFAZ12 | EVET | YÜKSEK | **BUG-132** (mevcut) |
| 3 | `anfis_models/selected_datasets` | PFAZ3 | EVET | DÜŞÜK | BUG-169 |
| 4 | `automl_results/anfis_optimization/good` | PFAZ13 | EVET | ORTA | BUG-169 |
| 5 | `automl_results/anfis_optimization/medium` | PFAZ13 | EVET | ORTA | BUG-169 |
| 6 | `automl_results/anfis_optimization/poor` | PFAZ13 | EVET | ORTA | BUG-169 |
| 7 | `automl_results/automl_visualizations` | PFAZ13 | EVET | YÜKSEK | BUG-169 |
| 8 | `production` | PFAZ11 | EVET | — | DEVRE DIŞI (KURAL-AUTO) |
| 9 | `reports/isotope_chain` | PFAZ6 | EVET | DÜŞÜK | BUG-169 |
| 10 | `thesis/tables` | PFAZ10 | EVET | DÜŞÜK | BUG-169 |
| 11 | `visualizations/interactive_html` | PFAZ8 | EVET | DÜŞÜK | BUG-169 |
| 12 | `visualizations/isotope_chains` | PFAZ8 | EVET | ORTA | **BUG-168** (mevcut) |
| 13 | `visualizations/master_report` | PFAZ8 | EVET | YÜKSEK | **BUG-168** (mevcut) |
| 14 | `visualizations/master_report_complete` | PFAZ8 | EVET | YÜKSEK | **BUG-168** (mevcut) |
| 15 | `visualizations/model_comparison_dashboard` | PFAZ8 | EVET | YÜKSEK | **BUG-168** (mevcut) |
| 16 | `visualizations/robustness` | PFAZ8 | EVET | ORTA | BUG-169 |

**8 yeni vaka konsolide BUG-169 altında kaydedilmektedir** (BUG-168 PFAZ8 viz 4'ünü kapsıyor; BUG-132 PFAZ12 band_analyzer).

---

## 2. Boş/Korupt Belgeler

**Zero-byte dosyalar (12 adet):** Tümü `logs/job*_*.err` Slurm hata log'u. TRUBA job'larında stderr boş kaldı → sorun yok, hatta iyi (hata olmamış). Tezsel etki: yok.

**Sub-200 byte placeholder (539 adet):**
- 537'si `archive/PRE_FULL_RERUN_20260520_092641/generated_datasets/.../val.csv` — eski snapshot val.csv'leri header-only (190 B). Beklenen.
- 1'i: `anfis_models/anfis_visualizations/target_comparison_summary.csv` (130 B) — placeholder, kontrol gerekli
- 1'i: `archive/anfis_models_PRE_SPRINT15.tar.gz` (122 B) — şişman olmalıydı, korupt tar.gz adayı

**Placeholder XLSX sheet (önceden tespit):** `Band_Analizi` 1 satır "Durum: PFAZ12 band analizi henuz calistirilmadi" (BUG-132).

---

## 3. Tamlık Kontrolü — Per Alt-Dizin

| Alt-dizin | Beklenen | Gerçek | Durum |
|---|---|---|---|
| `aaa2_results/` | 3 XLSX (MM, QM, OvP) + Monte Carlo | 3 XLSX ✓, MC boş | KISMI |
| `advanced_analytics/` | 5 alt-dizin dolu | 4 dolu + band_analysis boş | KISMI |
| `anfis_models/` | 578 metric + PKL | tam | TAM |
| `automl_results/` | summary + log + viz + 3 kategori | viz/kategori boş | KISMI |
| `cross_model_analysis/` | MASTER_CROSS_MODEL_REPORT.xlsx | TAM | TAM |
| `ensemble_results/` | latest .xlsx + comprehensive.json + evaluation/ | TAM | TAM |
| `reports/` | THESIS_COMPLETE_RESULTS.xlsx (25 sheet) + final_summary.json | TAM ama isotope_chain boş | KISMI |
| `thesis/` | LaTeX bölümleri + compile.bat | TAM ama tables/ boş | KISMI |
| `trained_models/` | ~880 metric + 364 PKL + robustness/ | TAM | TAM |
| `unknown_predictions/` | Unknown_Nuclei + OvP | TAM | TAM |
| `visualizations/` | 22-26 alt-dizin | 6 boş (BUG-168 + BUG-169) | KISMI |

**TAM:** 4 / 11
**KISMI:** 7 / 11 (her birinde 1-6 boş alt-klasör)

---

## 4. Proje-İçi vs Parent Drift

İki konum **birebir mirror** (2026-06-01 sync sonrası). Hash farkı yok. Boş klasörler her iki tarafta da aynı.

**Tarihsel kayıt (referans):** Parent'ta tarihsel olarak `archive/` ve `OLD/` daha büyük, proje-içine bu oturumda kopyalandı. Sync'den önce proje-içi snapshot kalmıştı; sync ile parent'tan güncellendi.

---

## 5. Önerilen Yeni BUG: **BUG-169** (Konsolide)

**Başlık:** PFAZ üretici modüllerinde **8 aktif boş alt-klasör** (BUG-168 ve BUG-132 dışında) — üretim aşaması atlandı veya başarısız

**Dosya:** Çeşitli `pfaz_modules/`:
- `pfaz09_aaa2_monte_carlo/` — monte_carlo_analysis/ üretmiyor (orta)
- `pfaz03_anfis_training/` — selected_datasets/ üretmiyor (düşük)
- `pfaz13_automl/` — anfis_optimization/{good,medium,poor}/ + automl_visualizations/ üretmiyor (yüksek + orta)
- `pfaz06_final_reporting/` — reports/isotope_chain/ üretmiyor (düşük)
- `pfaz10_thesis_compilation/` — thesis/tables/ üretmiyor (düşük)
- `pfaz08_visualization/` — interactive_html/ + robustness/ üretmiyor (BUG-168 dışı 2 ek)

**Etki:** Tezsel kullanım için **kritik değil** — alternatif veri yerleri mevcut (örneğin AutoML viz yerine direkt log JSON). Ancak kod kalitesi göstergesi ve sonraki sprint'lerde takip edilmeli.

**Düzeltme önerisi:** Her boş klasörün üretici modülünü tara, silent skip yapan try/except blokları belirle, WARNING log + `pipeline_warnings.json` kayıt ekle (KURAL 54).

**KURAL 91 uygulaması:** Söz konusu 16 klasörün hiçbiri SİLİNMEYECEK; her biri BUG kaydında işaretli.

---

## 6. SİLİNMEYECEK Klasör Listesi (KURAL 91)

Bu klasörlerin **HİÇBİRİ silinmemeli**. Her biri BUG-168, BUG-169 veya mevcut BUG-132 kapsamında izlenmektedir:

```
aaa2_results/monte_carlo_analysis/
advanced_analytics/band_analysis/
anfis_models/selected_datasets/
automl_results/anfis_optimization/good/
automl_results/anfis_optimization/medium/
automl_results/anfis_optimization/poor/
automl_results/automl_visualizations/
production/                                    [PFAZ11 devre dışı — KURAL-AUTO]
reports/isotope_chain/
thesis/tables/
visualizations/interactive_html/
visualizations/isotope_chains/
visualizations/master_report/
visualizations/master_report_complete/
visualizations/model_comparison_dashboard/
visualizations/robustness/
```

---

## 7. Reliability Self-Assessment

**Skor: 2.5 / 3**
- ✅ Çıktı dosyası fiziksel olarak üretildi (+1)
- ✅ Şema kanıt bloğu dolduruldu (+1)
- ✅ Spot-check 3/3 (16 boş klasörün hepsi `find -empty` ile doğrulandı; severity atamaları kanon docs ile uyumlu)
- ⚠ Sub-agent sandbox engellendi, ana shell ile manuel tarama yapıldı (sub-agent çıkışı: 0/3, ana shell tarama: 3/3)

**Karar:** Reliability yeterli, BUG-169 doğrudan kaydedilebilir.

---

*Üretici: Ana Opus (ana shell tarama) | 2026-06-01 | Sub-agent (AGENT-EMPTY) sandbox engellendi → KURAL 52*
