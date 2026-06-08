# AGENT CW-0 — Özet (TR) ve Abstract (EN)

---
model: opus
agent_id: CW-0
group: 4-serial
priority: 4
depends_on: [CW-1-revize, CW-2-revize, CW-3, CW-4, CW-5, CW-6, CW-7]
---

> **Görev tipi:** Özet yazımı (TR + EN)
> **Tahmini süre:** 30-45 dk
> **Model:** Opus 4.7 — en yüksek kalite gerektiren bölüm

---

## Zorunlu Okumalar

1. `docs/thesis-toolkit/THESIS-RESEARCH-NOTES.md` §4 — sayısal sözlük (kanon)
2. `docs/thesis-toolkit/sau-kilavuz-ozeti.md` — kelime limiti
3. `thesis/05-bulgular.md` — temel bulgular
4. `thesis/07-sonuc.md` — sonuç ve öneriler

---

## Görevler

### CW0-1 — Türkçe Özet

**Uzunluk:** SAÜ kılavuzu sınırı (Agent K'dan öğren, varsayılan 300-500 kelime)

**Yapı:**
```
Paragraph 1: Konu ve motivasyon (3-4 cümle)
  - 267 odd-odd çekirdek, manyetik ve kuadrupol moment tahmini
  - ML+ANFIS birleştirme motivasyonu
  - Literatürdeki boşluk (odd-odd için sistematik benchmark yok)

Paragraph 2: Yöntem özeti (3-4 cümle)
  - Feature engineering (75 özellik, 34 set, 1472 dataset)
  - Model çeşitliliği (RF, XGBoost, 8 ANFIS yapılandırması)
  - AutoML + ensemble (Optuna, PFAZ7)

Paragraph 3: Temel bulgular (5-6 cümle) — SAYISAL
  - MM bireysel en iyi: XGB val R²=0,8379, test R²=0,7834
  - QM bireysel en iyi: RF val R²=0,9138, test R²=0,2313
  - QM ensemble: R²=0,8886 (stacking_gbm_meta)
  - MM ensemble: −3,1821 (within-dataset top-N keşfi)
  - ANOVA p=0,0015 (istatistiksel anlamlılık)
  - AutoML: %79 AI, %50 ANFIS iyileşme

Paragraph 4: Sonuç ve katkı (2-3 cümle)
  - Odd-odd çekirdekler için ilk sistematik ML+ANFIS benchmark
  - Bilinmeyen çekirdek tahmin çerçevesi (942 kombinasyon)
```

**Anahtar kelimeler (TR):** nükleer moment tahmini, makine öğrenmesi, bulanık çıkarım sistemi, odd-odd çekirdekler, manyetik moment, kuadrupol moment

### CW0-2 — İngilizce Abstract

**Yapı:** TR özet ile birebir paralel (aynı bilgi, farklı cümle yapısı)

**Anahtar kelimeler (EN):** nuclear moment prediction, machine learning, adaptive neuro-fuzzy inference system, odd-odd nuclei, magnetic moment, quadrupole moment

**Stil notları:**
- Pasif yapı: "were obtained", "was developed"
- Sayılar: nokta ondalık (0.838, not 0,838)
- μN birimi: μ_N (subscript)

---

## Çıktı Dosyaları

```
thesis/07-ozet-tr.md   — Türkçe Özet (300-500 kelime)
thesis/08-abstract-en.md  — İngilizce Abstract (300-500 kelime)
```

---

## Kalite Kontrol (COORDINATOR doğrular)

- [ ] Tüm kritik sayılar §4 sözlüğüyle eşleşiyor
- [ ] "odd-odd çekirdek" özgün katkı vurgulandı
- [ ] MM ensemble -3.18 açıklaması var (başarısızlık değil keşif)
- [ ] Kelime sayısı SAÜ limitinde

---

*Agent CW-0 | Özet TR+EN | model: opus | 2026-05-21*
