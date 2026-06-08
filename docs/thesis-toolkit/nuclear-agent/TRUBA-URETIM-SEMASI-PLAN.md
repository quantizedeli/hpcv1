# TRUBA ÜRETİM ŞEMASI v2-FINAL — Kapsamlı Plan (nuclear-data-revision)

> **Tarih:** 2026-06-05  
> **Branch:** `nuclear-data-revision`  
> **Sürüm:** v2-FINAL (v2'den güncellendi; Kemal kanıt-temelli kararlar işlendi)  
> **Bağlam:** FAZ-LOKAL-DENEME koşuldu (sonuçlar JOURNAL 2026-06-05); nuc_v2 iyileşmesi +
> QM ekstrapolasyon çöküşü doğrulandı. Bu belge TRUBA üretimine geçmeden önceki kapsamlı plandır.  
> **KRİTİK:** EĞİTİM / TRUBA SUBMIT = KEMAL ONAYI ŞART (KURAL 29). Bu belge TASLAK;
> kod değişimi + submit ayrı oturum + onay.  
> **Yedekleme kuralı (Kemal direktifi):** Her kod dosyası değiştirilmeden ÖNCE aslı yedeklenir
> (`dosya.py.bak` veya `archive/` klasörüne kopya).

---

## 1. VERİ

| Alan | Karar | Gerekçe |
|---|---|---|
| **ANA veri** | `data/nuc_v2.txt` (düzeltilmiş, QA'lı) | FAZ-LOKAL-DENEME: MM +0.05, QM +0.084 pozitif delta (tutarlı) |
| **Referans A/B** | `data/aaa2.txt` — 1 karşılaştırma koşusu | Tez için "düzeltme faydasını" kanıtlayan A/B kanıtı |
| **Provenance** | `data/nuc_v2_provenance.csv` | 13 planlı değişiklik kayıtlı; Sb-124/Cl-44/Cs-118/Au-182/Pm-148 düzeltmeler + As-76 QM boşaltma |

---

## 2. HEDEFLER

Her iki hedef birlikte eğitilir:

- **MM** (manyetik dipol moment)
- **QM** (elektrik kuadrupol moment)

---

## 3. MODELLER

| Model | Durum | Not |
|---|---|---|
| RF (Random Forest) | Aktif (Sprint 15+) | Kanıtlı; MM+QM her ikisinde kullanılır |
| XGBoost | Aktif (Sprint 15+) | Kanıtlı; MM+QM her ikisinde kullanılır |
| **CatBoost** | **Kemal kararı (v2-FINAL)** | Geçmiş 33k model havuzu (S1) verisi CatBoost'u LightGBM'e üstün gösterdi; aşağıdaki gerekçe tablosuna bak |
| ANFIS | PFAZ3 (ayrı pipeline) | ~7 dk/config tek-çekirdek → TRUBA paralel zorunlu; MM+QM; Python fallback var |

### 3.1 Model Seçimi Gerekçe Tablosu (S1 — 33k model havuzu)

| Model | MM median R² | MM max R² | QM median R² | QM max R² | Karar |
|---|---|---|---|---|---|
| **RF** | **0.39** | — | — | **0.96** | ✅ Seçildi — MM+QM en iyi |
| **CatBoost** | **0.28** | — | — | **0.85** | ✅ Seçildi — 2. en iyi genel |
| XGBoost | 0.10 | — | — | 0.92 | ✅ Seçildi — QM güçlü |
| LightGBM | 0.09 | — | — | — | ❌ Zayıf — seçilmedi |
| SVR | zayıf | — | — | — | ❌ Zayıf — seçilmedi |

> **Not:** Kemal "LightGBM hatırlıyordum" dedi; ancak S1 havuz verisi CatBoost'u net üstün gösterdi → **CatBoost seçildi, LightGBM/GBM DIŞARIDA.**

🔧 **KOD:** `pfaz_modules/pfaz02_ai_training/` → CatBoost modeli ekle (models listesi + CatBoost-özgü hyperparams). **Önce yedekle.**  
⚠️ **NOT:** CatBoost eski pipeline'da zaten vardı (`trained_models_OLD`) → kod altyapısı kısmen mevcut olabilir; önce kontrol et. RF/XGB grid'i CatBoost'a uymaz (num_leaves/learning_rate/depth farklı) → **CatBoost için ayrı ~8 config gerekir** (bkz §9).  
⚠️ **KEMAL ONAYI:** CatBoost config sayısı/aralığı kesin (~8 öneri; Bölüm 14).

---

## 4. FEATURE SETLERİ — FOCUSED (~5-6, hedef-AYRIK)

### 4.1 MM Feature Setleri (Schmidt tek-nükleon; B2E HARİÇ)

| Set Adı | Feature'lar | Gerekçe |
|---|---|---|
| `AZS` | A, Z, SPIN | 8 MM CV-tutarlı modelin HEPSİ bu set (B1 kanıtı) |
| `AZNS` | A, Z, N, SPIN | Ek nötron sayısı; FAZ-LOKAL-DENEME'de AZNS/RF stratified iyi performans |
| `AZSMC` | A, Z, SPIN, magic_character, shell_closure_effect | Kabuk kapanması eklentisi |

**EKLENMEZ (MM'de):** Beta_2/deformasyon — B2E içeren setler ortalama cv 0.428 vs B2E'siz 0.522; B2E MM'i düşürür (T5).

### 4.2 QM Feature Setleri (β₂ MEŞRU girdi — Raman 2001, dairesel değil)

| Set Adı | Feature'lar | Gerekçe |
|---|---|---|
| `ZNIB` | Z, N, SPIN, Beta_2 | FAZ-LOKAL-DENEME best QM: nuc_v2 random test=0.759 |
| `NIB` | N, SPIN, Beta_2 | BAP N-I-β2 reçetesiyle örtüşüyor |
| `NIB_BM` | N, SPIN, Beta_2, bm_spin | BM spin faktörü eklentisi |

**Not:** β₂ = Raman 2001 B(E2)-türevli deneysel deformasyon (Pearson(β₂,QM)=0.18 → dairesel DEĞİL). BAP QM SHAP: β₂,N,I öncelikli (T7, T8).

### 4.3 Yeni Limitli Kombolar (GÖREV 0-B diagnostician, hedef-odaklı)

| Feature | Açıklama | Hedef | Durum |
|---|---|---|---|
| `bm_spin` | I(2I−1)/((I+1)(2I+3)) — Bohr-Mottelson spin faktörü | QM öncelikli | 🔧 KOD gerekli |
| `odd_odd_indicator` | (Z%2)·(N%2) | Kavramsal (tüm dataset odd-odd = sabit 1, var=0 → kullanılamaz) | ❌ Sabit özellik, eklenmez |
| `magic_character` | Mevcut (`AZSMC`'de zaten var) | MM+QM | Mevcut pipeline'da var |

> **Not:** `odd_odd_indicator` tüm 267 çekirdek odd-odd olduğu için sabit=1, varyans=0 → feature olarak değeri yok (B3 kanıtı).

🔧 **KOD:** `core_modules/feature_set_builder.py` → `bm_spin` yeni feature kombinasyonu ekle. **Önce yedekle.**  
⚠️ **KEMAL ONAYI:** Yeni feature kombo tam listesi (bm_spin'e ek: N_subshell_transition_flag / Z_subshell_dist / shape_coexistence_flag dahil mi?).

### 4.4 nn/np (Valans Nükleon) ÖN-DENEME — ✅ KOŞULDU, KARAR: REDDEDİLDİ (2026-06-05)

**Probe koşuldu** (`scripts/faz_lokal_nnnp_probe.py`, nuc_v2 × MM+QM × baseline-vs-+Nn,Np × 2 split × RF/XGB/CatBoost × 3 tohum × 5-fold). Çıktı: `outputs_lokal_deneme/nnnp_probe_sonuc.csv`.

**SONUÇ (random split, en iyi model, test_R²):**

| Hedef | baseline | +Nn,Np | Δ | Hüküm |
|---|---|---|---|---|
| MM | 0.571 (AZS) | 0.575 | **+0.004** | ZARARSIZ (ihmal) |
| QM | 0.794 (ZNIB) | 0.669 | **−0.125** | **DÜŞÜRÜYOR** (CV de düşer 0.50→0.45) |

→ **nn/np faydasız.** Geçmiş 33k havuz bulgusunu (S4: MM 0.256<0.428, QM −0.149) lokal olarak doğruladı. **TRUBA şemasına EKLENMEYECEK.** Feature_set_builder kod değişikliği GEREKMEZ (iptal).

**🎁 Bonus bulgu — CatBoost lokalde en güçlü:** MM random cv=0.608 (RF 0.531, XGB 0.599); QM random test=0.794 (RF 0.759, XGB 0.740). CatBoost'u 3. model seçmek lokalde de doğrulandı.

---

## 5. DATASET BOYUTLARI

**Kemal kararı (v2-FINAL):** Boyutlar SADECE **[150, 267]**. 100 ve 200 ÇIKARILDI.

| Boyut | Karar | Gerekçe |
|---|---|---|
| **150** | ✅ Dahil — ANA | S2 kanıtı: MM/150 mean R²=0.205, max=0.850, başarı=%17.9 vs MM/100 mean=0.064, başarı=%11 → 150 net üstün |
| **267 (ALL)** | ✅ Dahil | Tüm çekirdekler; kapsamlı; CV stabilitesi yeterli (N≥150 kuralı sağlanır) |
| 200 | ❌ DIŞARIDA | Kemal kararı: "150 ve ALL" → 200 gereksiz |
| 100 | ❌ DIŞARIDA | S2 verisi: %11 başarı, yüksek varyans (fold başı ~12 örnek); DNN_MIN_SAMPLES=80 riski |
| 75 | ❌ DIŞARIDA | Sprint 15'te zaten kaldırıldı |

### S2 Özet Tablo (MM performansı, boyuta göre)

| Boyut | Mean R² | Max R² | Başarı (R²>0) oranı |
|---|---|---|---|
| **150** | **0.205** | **0.850** | **%17.9** |
| 100 | 0.064 | — | %11 |

🔧 **KOD:** `config.json` → `dataset_sizes: [150, 267]` (100 ve 200 çıkarıldı).

---

## 6. SCALING

| Ölçekleme | Model Grubu | Karar | Gerekçe |
|---|---|---|---|
| **NoScaling** | RF / XGBoost / CatBoost | **ANA** | Sprint 15 kanıtı: NoScaling 0.046 > Standard −0.001 > MinMax −0.043. Ağaç modelleri scale-invariant. |
| **Standard (Z-score)** | **ANFIS** | **HEM Standard HEM NoScaling dene** | Kemal kararı (v2-FINAL): Gaussian/Bell MF ölçeğe duyarlı → Standard genelde yardımcı; iki sürüm de koşulacak, sonuç karşılaştırılacak |

---

## 7. SENARYO ve ANOMALİ

| Parametre | Karar | Gerekçe |
|---|---|---|
| **Senaryo** | **S80** (80/10/10 split) | Sprint 15 Bulgu 6: QM S80 +0.17 vs S70 −0.20 |
| **Anomali** | **vanilla** (anomali çıkarma YOK) | Sprint 15 Bulgu 5 (karşı-sezgisel): NoAnomaly performansı DÜŞÜRÜR; anomaliler fiziksel sinyal |

---

## 8. SPLIT / ROBUSTLUK — ÜÇ AYRI KAVRAM (KRİTİK)

> **⚠️ UYARI — v2'de bu kavramlar karıştırılıyordu; v2-FINAL'de netleştirildi.**  
> "Stratified iyi" (§8.1) ile "QM stratified çöker" (§8.3) FARKLI ŞEYLERDİR, ÇELİŞMEZLER.

### 8.1 (a) ÖRNEKLEME (Sampling): Random vs Stratified

**Amaç:** Datasete HANGİ çekirdekler girecek → TEMSİLİYET kontrolü.

| Yöntem | Açıklama | Karar |
|---|---|---|
| **Stratified (katmanlı)** | Kütle_grubu + spin_bin + parite + nucleus_type oransal seçim (kod: `dataset_generator.py:31 create_stratification_key`) → temsili örnek | ✅ **KULLAN** |
| Random | Rastgele seçim → bazı bölgeler altında/üstünde temsil edilebilir | Karşılaştırma için koşulur |

**KANIT (S5 — 33k model havuzu):** Stratified > Random her hedefte:
- MM mean: Stratified +0.05 üstün
- QM mean: Stratified +0.04 üstün

> Bu adım **interpolasyon / ekstrapolasyon testi DEĞİL**; örneklem temsililiyeti için yapılır. Eğitim dataseti nasıl oluşturuluyor sorusuna cevap verir.

### 8.2 (b) ÇOKLU-TOHUM (Robustluk): 5 Tohum

**Amaç:** Tek koşunun şansa bağlı olmadığını kanıtla.

| Parametre | Karar |
|---|---|
| **Tohum sayısı** | **5** (Kemal kararı v2-FINAL) |
| Gerekçe | Multiseed zorunlu kuralı (KURAL 75); TRUBA paralel → 5 tohum ek maliyet minör |

Aynı kurulum 5 farklı rastgele tohumla koşulur → ortalama ± std raporlanır.

### 8.3 (c) EKSTRAPOLASYON TEŞHİSİ — FAZ-LOKAL BULGUSU

**Amaç:** Model hiç görmediği kütle bölgesinde ne yapıyor? → Dürüstlük ölçümü.

| Yöntem | Açıklama |
|---|---|
| Kütle bölgesi bölünmesi | A<70 / 70–150 / >150 (FAZ-LOKAL-DENEME'de kullanıldı) |
| Test seti | İlgili kütle bölgesi **komple test'e ayrılır** — model o bölgeyi hiç görmez |

**FAZ-LOKAL-DENEME Sonuçları:**
- **MM:** Genelleşiyor → test R²=0.51–0.62 (pozitif, başarılı)
- **QM:** ÇÖKÜYOR → test R²=−0.36…−0.53 (negatif, başarısız)

> **Bu bir EĞİTİM split'i DEĞİL** — ayrı bir DEĞERLENDİRME/RAPOR adımı. QM çöküşü gizlenmez; "küçük-veri sınırı + interpolasyon/ekstrapolasyon dürüstlüğü" olarak TEZ BULGUSU şeklinde raporlanır.

---

> **⚠️ UYARI KUTUSU:**  
> - §8.1 Stratified (örnekleme) = datasete hangi çekirdekler girer → temsiliyet → S5'te "Stratified iyi"  
> - §8.3 Ekstrapolasyon teşhisi (FAZ-LOKAL) = kütle bölgesi komple test → genelleme dürüstlüğü → "QM stratified çöker"  
> - **FARKLI ŞEYLER, ÇELİŞMEZLER.** Önceki plan versiyonu (v2) bunları karıştırıyordu → v2-FINAL'de düzeltildi.

---

### 8.4 CV

5-fold CV (150 ve ALL ikisi de N≥150 → cv_large_n_threshold=150 kuralı tutarlı).

### 8.5 Dual-split Raporlama

🔧 **KOD:** `pfaz_modules/pfaz02_ai_training/` → metrik raporuna stratified kolon ekle (random + stratified yan yana). **Önce yedekle.**

### 8.6 Dual Filter (korunur)

- `cv_R2 >= 0` (Shang 2022 gerekçesiyle)
- `gap < 0.6` (Utama 2016 gerekçesiyle; gap = cv_mean − test)
- QM için ek gap-cezası: PFAZ13 Optuna'da gap-cezalı seçim (GÖREV 0-B) — lokal kanıtla artık gerekli.

---

## 9. CONFIG SAYISI ve TOP CONFIGLER

| Parametre | Karar |
|---|---|
| Config dosyası | `training_configs_20.json` (20 config) — korunur |
| **CatBoost config** | **Ayrı ~8 config** (Kemal teyidi gerekli; bkz §14) |

### RF Top-5 Configler (S3 havuzu — korunur)

| Config | MM Median R² |
|---|---|
| RF_010 | 0.454 |
| RF_004 | 0.454 |
| RF_015 | 0.451 |
| RF_019 | 0.449 |
| RF_005 | 0.445 |

### XGBoost Top-5 Configler (S3 havuzu — korunur)

| Config | MM Median R² |
|---|---|
| XGB_025 | 0.430 |
| XGB_021 | 0.426 |
| XGB_022 | 0.387 |
| XGB_026 | 0.381 |
| XGB_030 | 0.376 |

> **Not:** `training_configs_20.json` içindeki bu top configler korunur. CatBoost için ayrı 8 config oluşturulacak (RF/XGB grid'i CatBoost'a uymaz: `num_leaves` / `learning_rate` / `depth` parametreleri farklı; eski `trained_models_OLD` CatBoost konfigleri referans alınabilir).

---

## 10. OUTPUT DIZINI

| Parametre | Değer | Gerekçe |
|---|---|---|
| **Yeni output_dir** | `C:\Users\Hakan Yakut\Desktop\ahmet\hpcv1_outputs_nucv2\` | BUG-133 mutlak-yol kuralı; eski `hpcv1_outputs\` ile çakışma önleme |
| `pfaz_status.json` | Sıfırla (tüm fazlar pending) | Yeni şema, temiz başlangıç |

🔧 **KOD:** `config.json` → `paths.output_dir` + kök `output_dir` güncelle. Ayrıca:
- `data_file` → `data/nuc_v2.txt`
- `model_types` → RF + XGBoost + **CatBoost** ekle
- `dual_split` bayrağı (stratified destek için)
- `dataset_sizes` → `[150, 267]`

**Önce `config.json.bak` al.**

---

## 11. PFAZ AKIŞI (TRUBA)

```
PFAZ 1 → PFAZ 2 → PFAZ 3 → PFAZ 4 → PFAZ 5 → PFAZ 7 → PFAZ 9 → PFAZ 12 → PFAZ 13 → PFAZ 6 → PFAZ 8
```

- **PFAZ 10 (tez derleme): ATLA** — lokalde pdflatex ile derlenecek.
- **PFAZ 11: disabled** (web/API/Docker) — kalsın.

### Tahmini Süre (v2-FINAL — gerçek log ölçümlerine dayalı)

| Bileşen | Referans / Ölçüm |
|---|---|
| **Sprint 15 referans (TRUBA log ölçümü)** | job2 (PFAZ2 AI + PFAZ3 ANFIS): **~4.5 dk** (13:59:26→14:04:04); 880 AI + 578 ANFIS model, 100 worker |
| ANFIS tek-çekirdek | ~7 dk/config → darboğaz; TRUBA paralel ile örtüşür |
| Sprint 15 scope | RF+XGB, 36 dataset, 20 config → ~1 saat toplam (tüm PFAZ akışı) |
| **Yeni şema (v2-FINAL)** | 3 model × ~6-8 FS × 2 boyut × 5 tohum × Random+Stratified örnekleme + CatBoost ~8 config → iş hacmi Sprint 15'ten ~5-10× büyük |
| **TRUBA paralel tahmini** | **30-90 dk (AI) + ANFIS** — net rakam ilk koşuda ölçülecek |

> **Not:** Tahmin aralığı geniş çünkü CatBoost config sayısı ve nn/np probe sonucu kesin değil. İlk koşu sonrası tahmin güncellenir.

---

## 12. 2-AŞAMA UYGULAMA STRATEJİSİ (TRUBA sonrası)

### Aşama 1 — Belge B: DOĞRULAMA

- **Ne:** aaa2-dışı, bölge-içi, hem-MM-hem-QM bilinen odd-odd çekirdekler (`datasetlibary/` ENSDF+XUNDL hedefli parse).
- **Nasıl:** Eğitilmiş modeller bu çekirdeklerde test → genelleme kanıtı.
- **YAKIN/UZAK bölge** ayrı raporlanır.

### Aşama 2 — Belge A: GAP-FILL

- **Ne:** Hiç ölçülmemiş bölge-içi odd-odd + tek-moment çekirdeklerin eksik momenti tahmin.
- **Feature:** β₂ Raman-komşu (mevcut yaklaşım), bm_spin (yeni).
- **Amaç:** Literatür boşluğu doldurma — "önce bilinen-görülmemişlerde doğrulandı, sonra tahmin yapıldı" tez anlatısı.

---

## 13. KOD DEĞİŞİMİ GEREKEN YERLER (Her birinden önce aslını yedekle)

| # | Dosya / Modül | Değişiklik | Öncelik |
|---|---|---|---|
| 1 | `config.json` | data_file=nuc_v2, output_dir=hpcv1_outputs_nucv2, models+CatBoost, dual-split bayrağı, dataset_sizes=[150,267] | Zorunlu |
| 2 | `core_modules/feature_set_builder.py` | bm_spin yeni feature kombinasyonu (QM). nn/np REDDEDİLDİ → eklenmez | Orta (sadece bm_spin) |
| 3 | `pfaz_modules/pfaz01_dataset_generation/` | Stratified mass-region split + multiseed realizasyon (5 tohum) | Zorunlu |
| 4 | `pfaz_modules/pfaz02_ai_training/` | CatBoost modeli ekle (models listesi + CatBoost-özgü hyperparams + ~8 config) — trained_models_OLD'da mevcut altyapı önce kontrol | Zorunlu |
| 5 | `pfaz_modules/pfaz02_ai_training/` (raporlama) | Dual-split (random+stratified) metrik raporu | Zorunlu |
| 6 | `pfaz_status.json` | Sıfırla (tüm pending) | Yeni koşum öncesi |

**Yedekleme yöntemi (Kemal kuralı):** `cp dosya.py dosya.py.bak` VEYA `archive/` klasörüne kopyala. Yedek COMMIT'lenir.

---

## 14. AÇIK KARAR NOKTALARI ⚠️ KEMAL ONAYI

Çözülenler işaretlendi; geriye kalanlar Kemal'in onayı olmadan ilerlenemez.

| # | Karar | Durum | Not |
|---|---|---|---|
| 1 | **Boyutlar: 150 + ALL(267) kesin** | ✅ KARAR (v2-FINAL) | 100 ve 200 ÇIKARILDI; S2 kanıtı: MM/100 %11 < MM/150 %17.9 |
| 2 | **Çoklu-tohum: 5 tohum** | ✅ KARAR (v2-FINAL) | Multiseed zorunlu; TRUBA paralel → 5 ek maliyet minör |
| 3 | **3. model: CatBoost** | ✅ KARAR (v2-FINAL) | S1 kanıtı: CatBoost MM median 0.28 > LightGBM 0.09; LightGBM/GBM DIŞARIDA |
| 4 | **nn/np: REDDEDİLDİ** | ✅ KARAR (2026-06-05, probe koşuldu) | MM +0.004 zararsız, QM −0.125 düşürüyor → TRUBA'ya alınmaz (§4.4) |
| 5 | **Stratified bin sınırları: A<70/70-150/>150** | ✅ KARAR (v2-FINAL) | FAZ-LOKAL-DENEME'de kullanıldı; ekstrapolasyon teşhisi ayrı kavram (§8.3) |
| 6 | **ANFIS scaling: Standard + NoScaling ikisi de** | ✅ KARAR (v2-FINAL) | Gaussian/Bell MF ölçeğe duyarlı → her ikisi koşulur, karşılaştırılır |
| 7 | **CatBoost config sayısı/aralığı** | ⚠️ AÇIK | ~8 config önerisi; Kemal teyidi gerekli (RF/XGB'den ayrı grid: depth/learning_rate/iterations/l2_leaf_reg) |
| 8 | **nn/np ön-deneme dataset seçimi** | ⚠️ AÇIK | 5 mi 10 mu dataset? Hangi FS kombinasyonları probe'a alınacak? |

---

## 15. ÖZET: Bir Bakışta Üretim Şeması (v2-FINAL)

```
Veri: nuc_v2.txt (+ aaa2 A/B karşılaştırması)
Hedefler: MM + QM
Modeller: RF + XGBoost + CatBoost + ANFIS
  [Seçim gerekçesi — S1 havuzu: RF MM median 0.39, CatBoost 0.28, LightGBM 0.09 → LightGBM/GBM dışarıda]
Feature setleri:
  MM: AZS / AZNS / AZSMC                     (B2E yok)
  QM: ZNIB / NIB / NIB_BM                    (β₂ meşru, Raman 2001)
  Ek: bm_spin kombinasyonu                   (KEMAL ONAYI ile)
  Probe: nn/np setleri (AZSNNNP / AZNNP / NNPMC) — lokal 5-10 dataset ön-deneme
Boyutlar: 150, 267 (100 ve 200 DIŞARIDA)
  [S2 kanıtı: MM/150 başarı %17.9 vs MM/100 %11]
Scaling:
  Ağaç modelleri (RF/XGB/CatBoost): NoScaling
  ANFIS: Standard + NoScaling (her ikisi denenecek)
Senaryo: S80 | Anomali: vanilla
Örnekleme: Random + Stratified (§8.1 — temsiliyet; NOT ekstrapolasyon testi)
Çoklu-tohum: 5 tohum (§8.2 — robustluk)
Ekstrapolasyon teşhisi: A<70/70-150/>150 kütle bölgesi split (§8.3 — ayrı değerlendirme adımı)
CV: 5-fold (N≥150, her iki boyut tutarlı)
Config:
  RF+XGB: training_configs_20.json (top configler korunur)
  CatBoost: ayrı ~8 config (KEMAL ONAYI)
Output: hpcv1_outputs_nucv2\
PFAZ akışı: 1→2→3→4→5→7→9→12→13→6→8 (PFAZ10 ATLA)
Tahmini süre: 30-90 dk TRUBA paralel (AI) + ANFIS (net ölçüm ilk koşuda)
  [Sprint 15 referans: job2 ~4.5 dk; yeni şema ~5-10× büyük]
```

---

*TRUBA ÜRETİM ŞEMASI v2-FINAL | 2026-06-05 | nuclear-data-revision | Kemal kanıt-temelli kararlar işlendi; 2 açık karar kaldı (CatBoost config + nn/np probe dataset sayısı). Kemal onayı alınmadan submit yapılmaz.*
