# Proje Değerlendirme Raporu — Codex QA Işığında (2026-06-08)

Değerlendiren: Claude (Opus 4.8). Kaynak: `docs/codex/` + canlı filesystem doğrulaması (HEAD `b1ca937b4`).

---

## 1. Codex'in Bulduğu Ama Benim Bulamadığım Bug'lar

Codex 3 gerçek uyumsuzluk (contract/consistency bug) yakaladı. Üçü de **runtime crash değil**, deklarasyon-uyumsuzluğu; tam da bu yüzden benim "çalışıyor mu / çıktı üretiyor mu" odaklı QA'mdan kaçtılar.

| Kod | Bulgu | Etki | Codex Fix | Doğrulama (benim) |
|-----|-------|------|-----------|-------------------|
| **QA-1** | `config.json` PFAZ2'de CatBoost aktif ama `main.py` onu **opsiyonel** sayıyordu → `--check-deps` CatBoost yokken **yeşil** dönebilir | TRUBA submit öncesi false-OK; PFAZ2 CatBoost job'ı sessizce atlanır/kırılır | `catboost` → `AutoInstaller.REQUIRED_PACKAGES` | DOĞRULANDI: `main.py:85-86` `'catboost': 'catboost'` zorunlu listede |
| **QA-2** | Top-level `data_file=nuc_v2.txt` iken nested `data.input_file=aaa2.txt` (drift) | Nested config okuyan script eski veriye döner | `data.input_file` → `nuc_v2.txt` | DOĞRULANDI: `config.json:13` `"input_file": "nuc_v2.txt"` |
| **QA-3** | PFAZ1 belgesi hâlâ 848/aaa2; PFAZ2 hâlâ 6 model/50 config/seed=42 | QA yapan yanlış model/veri/robustluk varsayımını izler | Faz dosyaları başına güncel QA notu | DOĞRULANDI: `faz-01...md:3` ve `faz-02...md` üst notları var |

**Ek olarak Codex'in işaret ettiği, henüz kapanmamış teknik borç:**
- `analysis_modules/model_interpretability.py`: duplicate import/class blokları + `datetime` undefined → **runtime'da geç patlayabilecek** gerçek hata (sadece o dosya import edilmediği için testler yakalamadı).
- `ruff check .` → 1221 bulgu (repo-geneli lint borcu).
- Tam `pytest -q` 124 sn'de timeout (suite parçalanmalı).

---

## 2. Neden Ben Bulamadım? (Kök-neden + Kendini Geliştirme)

Bunlar geçmiş Claude oturumlarının **sistematik kör noktaları**. Dürüst öz-eleştiri:

1. **"Çalışıyor mu" yanlılığı (runtime > contract).** QA'mı PFAZ çıktısı/şeması/pytest üzerine kurdum. CatBoost'u config'e ekledim, hatta "wiring gerekli" diye **not bıraktım** — ama `--check-deps`'i çalıştırıp dependency-gate'in onu zorunlu sayıp saymadığını **doğrulamadım**. Riski koda kapatmak yerine "DOĞRULANMALI" notu yazdım (KURAL-I deseni — kendi zaafım).

2. **Rename'i tek yönlü uyguladım.** `aaa2 → nuc_v2` geçişinde top-level anahtarı değiştirdim ama **eski değeri repo-geneli grep'leyip** nested config + faz belgeleri + memory'deki tüm kalıntıları uzlaştırmadım. Drift bu yüzden kaldı.

3. **Whole-repo statik analiz yapmıyorum.** `ruff` / `--check-deps`'i QA ritüelime almadım; hedefli pytest'e güvendim. `model_interpretability.py` gibi import edilmeyen dosyalar test radarına hiç girmedi.

### Kalıcı düzeltmeler (kendimi geliştirme — bu oturumdan itibaren)
- **Contract-consistency sweep:** Her şema/rename değişikliğinden sonra **eski değeri** (`aaa2`, `848`, `seed=42`, `6 model`) repo-geneli grep'le; config nested + docs + memory hepsini uzlaştır.
- **QA ritüeline ekle:** `python main.py --check-deps` + `ruff check .` (en azından değişen dosyalarda) — yalnız pytest değil.
- **"DOĞRULANMALI" notu yasağı (ucuz doğrulamalar için):** 1 komutla teyit edilebilen şeyi not bırakıp geçme; komutu çalıştır.
- Bu dersler `~/.claude/AGENT-PATTERN-HATALARI.md`'ye işlendi.

---

## 3. "848 → 1537 Dataset" Şoku — Gerçek Açıklama

**Kısa cevap: İşlem süresi neredeyse iki katına ÇIKMADI. Yanılgı, "848" sayısının baştan beri yanlış/idealize edilmiş olmasından geliyor.**

### Üç katmanlı gerçek

**(a) 848 hiçbir zaman gerçek dosya sayısı değildi.**
848, faz belgesinde "geçerli kombinasyonların kesişimi" diye yazılmış **idealize/dokümantasyon** sayısı (`faz-01:963` → "≈ 848"). PFAZ1'in **fiilen ürettiği** dosya sayısı her zaman ~1400-1500'dü. Canlı kanıt:
- Eski aaa2 çıktısı: `hpcv1_outputs/generated_datasets/` → **1472 dosya**
- Yeni nuc_v2 çıktısı: `hpcv1_outputs_nucv2/generated_datasets/` → **1544 dosya**

Yani **gerçekte 1472 → 1544**'e geçtin (~%5 artış), 848 → 1537'ye değil. "848" rakamı belgedeki bir kabuldü; gerçek üretim hep daha yüksekti. Belge zaten kendi içinde bunu söylüyor: `faz-01:813` → "Toplam ham: 1408 (çakışan kombinasyonlar düşüldükten sonra 848+)".

**(b) Dataset SAYISI ≠ İşlem SÜRESİ.**
PFAZ1 her dataset için iki amaçlı dosya yazar — saf I/O, **2-5 dakika** (`faz-01:840`):
- **train/val/test.csv** → BAŞLIKSIZ saf sayı, `NUCLEUS` sütunu düşürülmüş → **model eğitim girdisi** (PFAZ2/PFAZ9 bunu okur).
- **train/val/test.xlsx** → BAŞLIKLI + ilk sütun `NUCLEUS` çekirdek ismi (ör. `3 Li 6`, `17 Cl 36`) → **izlenebilirlik/denetim** (hangi çekirdek hangi split'te).
- + `dataset.mat` (MATLAB) + `metadata.json` (feature_names sözleşmesi).

(Düzeltme: önceki "PFAZ1 sadece CSV yazar" ifadem YANLIŞTI — CSV eğitim formatı, XLSX isimli denetim formatıdır.) 1544 dataset yazmak yine de ucuz I/O. Asıl maliyet PFAZ2 eğitiminde ve **damıtma senin düşündüğün yerde, PFAZ2'de** oluyor:

PFAZ2 `_discover_datasets` o 1544 dosyayı **filtreler** ve yalnız aktif sözleşmeyi eğitir:
- S80 (S70 elenir) × vanilla (NoAnomaly elenir) × NoScaling (Standard/MinMax elenir) × 7 feature set × {RF, XGB, CatBoost} × 20 config.
- Toplam iş hacmi ≈ **1440 model-fit ≈ ~1 saat** (110 worker, `config.json:114`).

Yani PFAZ1 her şeyi üretir (ucuz), PFAZ2 azı eğitir (pahalı kısım). 1544 sayısı eğitim yükün değil.

**(c) Damıtma gerçekten oldu — ama eğitim eksenlerinde, üretim sayısında değil.**
Sprint 15 + nuc_v2 ADIM 1 ile iş hacmi **~360k → ~1440 model (250×)** düştü (`config.json:114`). Sadece bu düşüş PFAZ1'in dosya sayısında görünmez, çünkü PFAZ1 hâlâ tüm kombinasyonları (S70+S80, 3 scaling, anomaly modları, QM filtreleme stratejileri) üretip diske yazar; eleme bir sonraki fazda yapılır.

### (c) DOĞRULANDI — Bug değil, kasıtlı tasarım (kesin kanıtla)

Şüphelendiğim "legacy/stale" ihtimalini canlı kanıtla çözdüm:

1. **Taze, bayat değil:** metadata `generation_timestamp` = `2026-06-08T01:59–02:03` → bugün üretildi, aaa2 kalıntısı DEĞİL. Veri nuc_v2.
2. **Tam-kombo, kasıtlı:** PFAZ1 tüm eksenleri üretir — S70=768/S80=768, MinMax=512/NoScaling=512/Standard=512, ~27 feature set. Bu, "PFAZ1 hep üretir, PFAZ2 filtreler" tasarımının (config notları) gereği.
3. **PFAZ2 filtresi çalışıyor — kod doğrulandı:** `parallel_ai_trainer.py:2140-2151` `_discover_datasets` her ekseni whitelist'e karşı eler (FS/scaling/scenario/anomaly). config: S80 + NoScaling + vanilla + 7 FS.
4. **0-model riski YOK:** config'in beklediği 7 FS'in hepsi çıktıda mevcut (AZS=96, AZNS=48, AZSMC=48, ZB2EMCS=48, AZSB2E=96, AZSBMS=48, AZSMCBMS=48).

**Damıtmanın somut kanıtı (asıl cevap):**
| Aşama | Sayı | Maliyet |
|-------|------|---------|
| PFAZ1 üretim (disk, tüm kombo) | **1536 dataset** | I/O, 2-5 dk |
| PFAZ2 whitelist sonrası (S80×NoScaling×vanilla×7FS) | **36 dataset** | — |
| Eğitim yükü (36 × {RF,XGB,CatBoost} × 20 config × 5 seed) | ~hedef ≈ binlerce fit | ~1 saat / 110 worker |

Yani gerçek damıtma **1536 → 36 (≈43× azalma)** ve tam da senin beklediğin yerde — PFAZ2 filtresinde. 1537 sadece üretim havuzu; eğitilen 36. Süre artmadı; aksine eğitim yükü hâlâ minimal.

---

## 4. Genel Proje Durumu

- **Sağlık:** İskelet sağlam. `--check-deps` 16/16 PASS, hedefli testler (24+21) geçiyor, import grafiği temiz.
- **Açık risk (öncelik sırası):**
  1. `model_interpretability.py` duplicate class + `datetime` undefined (runtime risk) — hedefli refactor.
  2. PFAZ1 nuc_v2 çıktısında legacy S70/MinMax dataset varlığı (§3 uyarı) — TRUBA öncesi doğrula.
  3. Faz belgeleri üst-not dışında hâlâ legacy (848/6-model) anlatım taşıyor — bölüm-bölüm güncelle.
  4. `graphify-out` HEAD `b1ca937b` üstünden; kod değişti → `graphify update .` gerekli.
  5. Tam pytest timeout — suite parçalanmalı.
- **TRUBA:** Submit Kemal onayına bağlı; otomatik başlatılmaz (doğru tasarım).
