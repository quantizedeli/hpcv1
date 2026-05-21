# AGENT CW-2-revize — Bölüm 2 Literatür İncelemesi Atıf Güncellemesi

---
model: sonnet
agent_id: CW-2-revize
group: 2-parallel
priority: 2
depends_on: [F]
---

> **Görev tipi:** Mevcut Bölüm 2'ye 8 yeni kaynak entegrasyonu
> **Tahmini süre:** 40-50 dk
> **Girdi:** `thesis/02-literatur-incelemesi-v2.md` + Agent F citations-log-v2.md

---

## Zorunlu Okumalar

1. `thesis/02-literatur-incelemesi-v2.md` — mevcut Bölüm 2
2. `docs/thesis-toolkit/references/citations-log-v2.md` (Agent F çıktısı — DOI doğrulanmış)
3. `docs/thesis-toolkit/THESIS-RESEARCH-NOTES.md` §3 — literatür düzeltme listesi

---

## Görevler

### CW2-1 — Yanlış sayı düzeltmeleri

THESIS-RESEARCH-NOTES.md §1.4'ten:

```
DÜZELT: Ensemble R² = 0.9794 → 0,8886 (QM stacking_gbm_meta)
DÜZELT: "MM ensemble başarılı" → MM ensemble R²=-3,1821 (keşif olarak çerçevele)
DÜZELT: "267 çekirdek" → "267 odd-odd çekirdek (Z, N tekil)" — hep bu şekilde
```

### CW2-2 — 8 yeni kaynağı entegre et

Agent F'nin doğruladığı kaynakları uygun yerlere ekle:

**§2.2 Makine Öğrenmesi ile Nükleer Özellik Tahmini:**
- Yuan 2021 ekle: "Yuan ve ark. (2021) [80], Bayesian sinir ağlarıyla odd-A çekirdekler
  için RMSE=0,036 μ_N elde etmiştir. Bu çalışma, odd-A çekirdeklere odaklanmakta olup
  Schmidt değerini girdi özelliği olarak kullanmaktadır. Odd-odd çekirdekler için
  sistematik bir ML benchmark ise literatürde bulunmamaktadır."

- Knöll 2025 ekle: "Knöll ve ark. (2025) [71], ab initio hesaplamaların elektromanyetik
  momentlerle korelasyonunu makine öğrenmesiyle modellemiştir."

**§2.3 Deneysel Nükleer Moment Ölçümleri:**
- Stone 2024 ekle (güncel derleme): "[49]"
- Karthein 2024 ekle (¹⁰⁰Sn): "[70]"
- Lechner 2023 ekle (antimon izotopları): "[60]"
- Stone 2021 IAEA ekle (QM referans tablosu): "[50]"

**§2.X YENİ ALT BÖLÜM — SAÜ Grubu Çalışmaları:**
```markdown
### 2.X Sakarya Üniversitesi Nükleer Fizik Grubu

Sakarya Üniversitesi bünyesinde yürütülen çalışmalarda Yakut ve
Tabar ve ark. (2017) [95], Ho izotoplarının manyetik momentleri ve
g-çarpanlarını QPNM çerçevesinde incelemiştir. Hoşgör ve ark.
(2017) [101] ise ¹⁵³ˈ¹⁵⁵Eu çekirdeklerinde spin polarizasyonunun
manyetik dipol moment üzerindeki etkisini araştırmıştır. Bu
çalışmalar, teorik nükleer yapı hesaplamalarındaki SAÜ grubunun
birikimini ortaya koymaktadır. Mevcut tez, söz konusu teorik
yaklaşımları tamamlayan veri güdümlü bir perspektif sunmaktadır.
```

**Bouthillier 2021 ekle** (§3 veya §2.7 ML metodoloji):
- "[X] Bouthillier ve ark. (2021), makine öğrenmesi kıyaslamalarında
  rastgele başlangıç tohumuna bağlı varyansın göz ardı edilmesinin
  yanıltıcı sonuçlara yol açabileceğini göstermiştir. Bu öneri
  doğrultusunda mevcut çalışmada AutoML optimizasyonu üç farklı
  başlangıç tohumuyla tekrarlanmıştır."

### CW2-3 — Yeni §2.X — Odd-Odd Çekirdekler için ML Boşluğu

Yeni alt bölüm ekle:

```markdown
### 2.X Odd-Odd Çekirdekler için Sistematik ML Benchmark'ın Yokluğu

Literatür incelemesi, ML+ANFIS tabanlı manyetik ve kuadrupol moment
tahminlerinin büyük ölçüde tek-tek (odd-A) çekirdeklere odaklandığını
ortaya koymaktadır. Yuan ve ark. (2021) [80] ve Niu ve Liang (2018)
[XX] gibi çalışmalar tek valens nükleonu esas alan Schmidt sınırlı
modellerden yararlanmaktadır; ancak bu yaklaşım, iki valens nükleonun
birleşik etkisine sahip odd-odd çekirdeklere doğrudan uygulanamamaktadır.

267 odd-odd çekirdekten oluşan mevcut veri kümesi, söz konusu boşluğu
sistematik biçimde ele alan ilk ML+ANFIS çalışmasını temsil etmektedir.
```

### CW2-4 — Kaynakça bölümü güncelle

Bölüm 2 sonundaki kaynakça listesine yeni kaynakları SAÜ-IEEE formatında ekle:
```
[80] Z. Yuan, D. Tian, J. Li ve Z. M. Niu, "Magnetic moment predictions of odd-A
     nuclei with the Bayesian neural network approach," Chin. Phys. C, c. 45,
     s. 12, s. 124107, 2021, doi: 10.1088/1674-1137/ac28f9.
```

---

## Çıktı Dosyaları

```
thesis/02-literatur-incelemesi-v2.md  — revize (yeni kaynaklar + düzeltmeler)
```

---

## Kalite Kontrol

- [ ] Ensemble R² 0.9794 → 0,8886 düzeltildi
- [ ] Yuan 2021 eklendi ve odd-A vs odd-odd farkı açıklandı
- [ ] SAÜ grubu makalelerine atıf yapıldı (§2.X yeni bölüm)
- [ ] Bouthillier 2021 multiseed mantığıyla eklendi
- [ ] Tüm DOI'ler Agent F'nin doğrulamasından geçti

---

*Agent CW-2-revize | Bölüm 2 Atıf Güncellemesi | model: sonnet | 2026-05-21*
