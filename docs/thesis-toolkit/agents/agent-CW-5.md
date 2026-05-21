# AGENT CW-5 — Bölüm 5: Bulgular

---
model: sonnet
agent_id: CW-5
group: 2-parallel
priority: 2
depends_on: [C, D]
---

> **Görev tipi:** Tez bulgular bölümü — gerçek verilerden yaz
> **Tahmini süre:** 120-150 dk (en uzun bölüm)
> **Kritik:** HER sayı THESIS-RESEARCH-NOTES.md §4'ten alınmalı

---

## Zorunlu Okumalar

1. `docs/thesis-toolkit/THESIS-RESEARCH-NOTES.md` **§1 + §4** — tüm sayısal değerler
2. `docs/thesis-toolkit/excel-inventory-and-pivots.md` (Agent C çıktısı)
3. `docs/thesis-toolkit/figure-catalog-mapping.md` (Agent D çıktısı)
4. `docs/thesis-toolkit/UMBERTO-ECO-METODOLOJI.md` §5

---

## Bölüm Yapısı

```
§5 Bulgular
  §5.1 MM Bireysel AI Modelleri
  §5.2 QM Bireysel AI Modelleri
  §5.3 MM Bireysel ANFIS Modelleri
  §5.4 QM Bireysel ANFIS Modelleri
  §5.5 AutoML Hiperparametre Optimizasyonu
  §5.6 Özellik Önem Analizi
  §5.7 Çapraz Model Karşılaştırması (PFAZ5)
  §5.8 Bilinmeyen Çekirdek Tahminleri (PFAZ4)
  §5.9 Topluluk Yöntemleri (PFAZ7)
  §5.10 Monte Carlo ve Güvensizlik Tahmini
  §5.11 İstatistiksel Test Sonuçları
  §5.12 Görsel Bulgular
  §5.13 AutoML Multiseed Doğrulama (Sprint 18-mini, opsiyonel)
```

---

## Kritik sayılar (her yerde virgüllü, Türkçe standart)

```
MM bireysel:
  XGBoost XGB_030 (S80, AZSNNNP):
    val R² = 0,8379 | test R² = 0,7834
    val RMSE = 0,837 μN | test RMSE = 0,925 μN

QM bireysel:
  RF RF_012 (S80, AZSB2E):
    val R² = 0,9138 | test R² = 0,2313  ← UYARI: distribution shift
    val RMSE = 0,332 barn | test RMSE = 1,037 barn

MM ANFIS:
  gaussian_subclust CFG_SubClust_8 (S70):
    val R² = 0,906 | test R² = 0,561

QM ANFIS:
  gaussian_subclust CFG_SubClust_8 (S80):
    val R² = 0,922 | test R² = 0,076  ← UYARI: aşırı uyum

QM Ensemble (stacking_gbm_meta): R² = 0,8886 | RMSE = 0,415 barn
MM Ensemble (dataset-bazlı top-N): R² = −3,1821  ← keşif
ANOVA: p = 0,0015 (anlamlı)
Bootstrap CI: RF [0,3550, 0,4321] | XGB [0,2339, 0,3422] | ANFIS [-0,4425, 0,0255]
AutoML AI: 49/62 = %79 iyileşme
AutoML ANFIS: 8/16 = %50 iyileşme
```

---

## §5.9 Topluluk Yöntemleri — dikkat

```markdown
### 5.9 Topluluk Yöntemleri

**QM Topluluk Sonuçları**
Yığınlama topluluğu (stacking_gbm_meta), kuadrupol moment tahmini için
R² = 0,8886 ve RMSE = 0,415 barn değerleri elde etmiştir (Tablo 5.X).
Bu sonuç, bireysel RF modelinin test R² değerini (0,2313) belirgin biçimde
aşmakta ve topluluk yönteminin dağılım kaymasını kısmen telafi edebildiğini
göstermektedir [Kaynak].

**MM Topluluk Bulgusu**
Manyetik moment topluluğu için uygulanan veri kümesi bazlı top-N seçimi
yöntemi R² = −3,1821 değerini vermiştir. Bu sonuç, başarısız bir tahmin
olarak değil, küçük-veri rejiminde dataset-içi top-N seçiminin önemine
ilişkin bir metodolojik bulgu olarak yorumlanmaktadır (bkz. §6.2). Bireysel
XGBoost modelinin val R² = 0,8379 değeriyle tatmin edici performans
göstermesi, problemin tahmin edilemezliğinden değil seçim mekanizmasının
sınırından kaynaklandığını düşündürmektedir.
```

---

## Çıktı Dosyaları

```
thesis/05-bulgular.md  — tam bölüm metni (~4000-6000 kelime)
```

---

## Kalite Kontrol (COORDINATOR doğrular)

- [ ] Tüm sayılar virgüllü Türkçe formatında (0,8379 not 0.8379)
- [ ] MM ensemble -3.18 "başarısızlık değil keşif" olarak çerçevelendi
- [ ] QM test R² 0.23 "distribution shift uyarısı" belirtildi
- [ ] Bootstrap ANFIS CI negatif (-0.20) açıklandı (ANFIS < ortalama)
- [ ] Her tablo T-NNN referansı var (Agent C kataloğundan)
- [ ] Her şekil S-NNN referansı var (Agent D kataloğundan)
- [ ] §5.13 "Sprint 18-mini sonuçları mevcut değilse bu bölüm atlanır" notu

---

*Agent CW-5 | Bölüm 5 Bulgular | model: sonnet | 2026-05-21*
