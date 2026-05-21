# Sprint 18-mini — AutoML Multiseed Doğrulama
## Planlama ve Hazırlık Notu

> **Durum:** OPSİYONEL — 22 Mayıs teslim sonrası
> **Önkoşul:** Yol α ile tez teslimi tamamlandıktan sonra
> **Süre:** ~3-4 saat (3 seed × PFAZ13 + PFAZ6/8/10)
> **Tetikleyici:** Bouthillier 2021 MLSys çoklu seed gerekliliği

---

## Amaç

Mevcut AutoML sonuçları (49/62 AI, 8/16 ANFIS iyileşme) tek seed (42) ile elde edildi.
Multiseed doğrulama ile:
1. Sonuçların tekrarlanabilirliği kanıtlanır
2. Seed varyansı nicelleştirilir (± std)
3. Tez §5.13 "Bouthillier güvencesi" kazanır

---

## Kapsam

### Koşacak fazlar
- **PFAZ13** — 3 kez (seed=42, 123, 456)
- **PFAZ6/8/10** — multiseed özet raporu için

### Koşmayacak fazlar
- PFAZ2 (trained_models değişmez)
- PFAZ1 (datasets değişmez)

### Dizin yapısı
```
hpcv1_outputs_multiseed/
  seed_42/automl_results/    (mevcut çıktı kopyası)
  seed_123/automl_results/   (yeni çalıştırma)
  seed_456/automl_results/   (yeni çalıştırma)
  combined_report.xlsx       (3 seed karşılaştırması)
```

---

## Beklenen Sonuçlar

| Seed | AI iyileşme | ANFIS iyileşme |
|---|---|---|
| 42 (baseline) | 49/62 = %79 | 8/16 = %50 |
| 123 | TBD | TBD |
| 456 | TBD | TBD |
| **Ortalama ± std** | **TBD** | **TBD** |

---

## Tez Metni (§5.13 eklentisi)

```markdown
Tekrarlanabilirlik değerlendirmesi amacıyla Optuna optimizasyonu üç farklı
rastgele başlangıç tohumuyla (seed = 42, 123, 456) yinelenmiştir [Bouthillier 2021].
AI modelleri için ortalama iyileşme oranı **%79 ± σ** (n=3), ANFIS modelleri için
**%50 ± σ** olarak elde edilmiştir. Bu sonuç, küçük veri rejiminde (267 çekirdek)
AutoML optimizasyonunun tutarlı ve tekrarlanabilir bir performans artışı sağladığını
göstermektedir.
```

---

## Yeni Atıf

```
[X] X. Bouthillier et al., "Accounting for variance in machine learning benchmarks,"
    Proc. Mach. Learn. Syst., vol. 3, pp. 747-769, 2021.
    arXiv: 2103.03098
```

---

## Sprint 18-mini Sonuç Notu

Bu dosya sprint tamamlandıktan sonra gerçek sayılarla güncellenecek.

*Sprint 18-mini planlama notu | 2026-05-21 | Yol α teslim sonrası çalıştırılacak*
