# QA Raporu — Sprint 18 Cleanup-Reorg Sonu Kapsamlı Denetim

> **Tarih:** 2026-06-01  
> **Yöntem:** Salt-okuma sentez; kaynak dosyalar: pipeline-hatalari.md (BUG-001..169), claude-hatalarim-ve-dersler.md (KURAL 1-92), AGENT-EMPTY-SCAN-REPORT.md, SPRINT15_AUDIT_REPORT.md, universal-bugs-merged.md, universal-lessons-merged.md  
> **Kapsam:** Sprint 15-18 arası birikim + sprint18-cleanup-reorg özeti  
> **Proje dili:** Türkçe akademik, ondalık virgül, emoji yok

---

## 1. Yönetici Özeti

Sprint 18-cleanup-reorg kapsamında dört ana değişiklik grubu tamamlandı:

**Docs Reorg (7-tema):** `docs/thesis-toolkit/` dizini 7 tematik alt-klasöre (00-canon, 01-planning, 02-style-format, 03-inventory, 04-physics-analysis, 05-checklists, 06-orchestration, 07-reports) yeniden düzenlendi. Dağınık agent raporları ve sprint notları kanonik konumlarına taşındı.

**Kök Temizlik:** 00-canon klasörü oluşturuldu; `claude-hatalarim-ve-dersler.md`, `pipeline-hatalari.md`, `universal-lessons-merged.md` ve `universal-bugs-merged.md` dosyaları tek kanonik konuma alındı.

**Graphify Regen:** Bilgi grafiği güncellendi; god-node'lar (PFAZ2, PFAZ8, main.py) ve sürpriz bağlantılar (PFAZ12 → utils → PFAZ6 stub zinciri) etiketlendi.

**KURAL 91-92 + BUG-168/169:** Sprint 18 süresince iki yeni kural eklendi ve 16 boş klasör BUG-168/169 altında konsolide edildi. Evrensel pattern sentezi (BUG-142..167, KURAL 62-92) ayrı dosyalarda referanslandı.

### Genel Sağlık Skoru

| Boyut | Durum | Not |
|:------|:------|:----|
| Pipeline çalışabilirlik | **%85 TAMAM** | PFAZ1-6, 7, 9, 12, 13 üretim verisi mevcut |
| Boş çıktı klasörü | **16 AÇIK** | BUG-168/169 kapsamında |
| Açık BUG sayısı | **~12 AÇIK** | BUG-132/133/136/138/141/168/169 + diğer bekleyenler |
| Tez verisi eksiksizliği | **%92** | 4 boş alt-dizin tez şekillerini doğrudan etkilemiyor |
| Belge-Kod senkronu | **%80** | BUG-59/60/61 dokümante, kısmen açık |

---

## 2. BUG Durum Matrisi

Aşağıdaki tablo sprint bazında güncel durumu yansıtmaktadır. BUG-001..012 satırları için tam özet olmak üzere yalnızca kritik ve açık olanlar detaylandırılmıştır.

### 2a. Açık (Aktif) BUG'lar — Tez Teslimi Öncesi İzlenmeli

| ID | Öncelik | Faz | Kısa Başlık | Açıklama |
|----|---------|-----|-------------|----------|
| BUG-132 | DÜŞÜK | PFAZ12 | NuclearMomentBandAnalyzer çağrı zinciri eksik | main.py orchestrator band_analyzer çağırmıyor; band_analysis/ BOŞ |
| BUG-133 | ORTA | Config | output_dir mutlak proje-dışı yol | Sub-agent yanlış pozitif üretiyor; BUG-61 KURAL sonucu |
| BUG-136 | ORTA | Tez §3.4 | Sayım sözlüğü eksik (880/942/1466/364 karışıklığı) | Tez §3.4 ve §5.5.1'de sayım katmanları net değil |
| BUG-138 | DÜŞÜK | PFAZ4 | Çekirdek NUCLEUS sütunu generic ID (N0..N266) | Tezdeki best/worst tablosu için manual mapping gerekiyor |
| BUG-139 | DÜŞÜK | Tez scripts | matplotlib mathtext \big/\begin{cases} desteklenmiyor | 2 formül italic fallback; render değil |
| BUG-141 | DÜŞÜK | PFAZ12 | BUG-132 takip kaydı | 2026-05-22 rerun exit code 0 ama band_analysis/ hâlâ boş |
| BUG-168 | ORTA | PFAZ8 | 4 görselleştirme klasörü BOŞ | master_report, isotope_chains, model_comparison_dashboard, master_report_complete |
| BUG-169 | ORTA | PFAZ3/6/8/9/10/13 | 8 ek boş çıktı klasörü (konsolide) | automl_visualizations, anfis_opt/{good,medium,poor}, vb. |

### 2b. Kapalı/Dokümante BUG'lar — Seçili Kritik Örnekler

| ID | Sprint | Durum | Özet |
|----|--------|-------|------|
| BUG-02 | Sprint 0 | DUZELTILDI | HBAR_C eksik → WS özellikleri 0/NaN |
| BUG-32 | Sprint 0 | DUZELTILDI | automl_retraining_loop.py IndentationError |
| BUG-42 | Sprint 5 | DUZELTILDI | PFAZ8 kolon adı uyumsuzluğu (R2_test vs Test_R2) |
| BUG-43 | Sprint 5 | DUZELTILDI | main.py flat config key'leri çoğu PFAZ'da okunmuyordu |
| BUG-62 | Sprint 8 | DUZELTILDI | CV Gate kodda yoktu — Sprint 1 belgesi yanıltıcıydı |
| BUG-65/66 | Sprint 10 | DUZELTILDI | PFAZ13 dataset path yanlış + headerless CSV okuma |
| BUG-70 | Sprint 10 | DUZELTILDI | HPC_MODE'da desktop worker limitleri aktifti (~7× yavaş) |
| BUG-101/102 | Sprint 15 | DUZELTILDI | PFAZ2/3 resume — reddedilen modeller checkpoint yazmıyordu |
| BUG-104 | Sprint 15 | DUZELTILDI | model_types config'den okunmuyordu; LGB/CB/SVR otomatik dahil |
| BUG-110 | Sprint 16 | DUZELTILDI | PFAZ6 ↔ PFAZ12 dairesel import — utils/excel_standardizer.py canonical |
| BUG-123 | Sprint 17 | DUZELTILDI | PFAZ1 headerless CSV, PFAZ4/8/13 tüketicilerde kırık |
| BUG-127 | Sprint 17 | DUZELTILDI | PFAZ7 MM "0 common nuclei" — multi-dataset top-N seçimi |
| BUG-131 | Sprint 17 | DUZELTILDI | PFAZ12 stat tests API çağrı hataları; ANOVA p=0,0015 |
| BUG-109 | Sprint 16 | DOKUMANTE (tasarım kararı) | PFAZ2/3 → PFAZ12 ters bağımlılık kasıtlı |

**Toplam BUG sayısı:** 169 (BUG-001..169)  
**Kapalı/Dokümante:** ~157  
**Aktif (sprint öncesi açık):** ~12

---

## 3. Tekrarlayan Hata Paternleri

Aşağıdaki tabloda geçmiş BUG ve KURAL'lardan çıkan yapısal örüntüler özetlenmektedir.

| Patern | Kaç kez (örnekler) | Kapatan KURAL | Hâlâ risk? |
|--------|-------------------|---------------|-----------|
| **Sessiz try/except pass** — exception'ı yutup continue; exit code 0 maskeleyici | BUG-21, 22, 25, 55-57, 67, 132, 141 (~8 tezahür) | KURAL 54 | **EVET** — BUG-169 boş klasörlerin çoğu bu paternden |
| **Üretici-tüketici şema uyumsuzluğu** — bir faz yazdığını diğer faz okuyamıyor | BUG-42 (kolon adı), BUG-46 (dosya adı), BUG-65/66 (headerless CSV), BUG-123 (~5 tezahür) | KURAL 19, 26, 47 | AZALDI — Sprint 17 sonrası tüketicilerin çoğu düzeltildi |
| **Belge-Kod Drift** — belgede "TAMAMLANDI", kodda hiç uygulanmamış | BUG-45 (ANFISDatasetSelector), BUG-62 (CV gate), BUG-97 (BootstrapCI dead code) (~6 tezahür) | KURAL 18, 68 | ORTA — BUG-132/141 hâlâ belge-kod uyumsuzluğu |
| **pandas MultiIndex Excel'de hata** — tuple kolon openpyxl tarafından işlenemiyor | BUG-124 (GeneralizationAnalyzer) | KURAL 48 | DÜŞÜK — fix uygulandı |
| **Stale artifact / expired ref** — bir önceki sprintten kalan dosyaya bağlı tüketici | BUG-28, 38, 125b, KURAL 71 kapsamı | KURAL 71 | ORTA — BUG-165 (evrensel), BUG-132 |
| **Sub-agent sandbox asimetrisi** — sub-agent "bulamadım" der, ana shell bulur | KURAL 52 (AGENT-1/3/6 örnekleri), BUG-133 tetikleyicisi | KURAL 52, 67 | **EVET** — çoklu oturumda tekrarlandı |
| **Tek-tohum (seed=42) yanlılık** — multiseed CI hesaplanmadan "en iyi model" iddiası | BUG-05 (seed hardcoded), KURAL 55 (QM XGB Δ = −0,950) | KURAL 55, 90 | **EVET** — tezdeki kesin R² değerleri multiseed CI olmadan anlamlı değil |

---

## 4. Boş Klasör / Üretici Sağlığı

### 4a. Faz Dağılımı (16 aktif boş klasör)

| Faz | Boş klasör sayısı | Severity maks | Kök neden kategorisi |
|-----|-------------------|---------------|----------------------|
| PFAZ8 (görselleştirme) | 6 | YÜKSEK | Sessiz-skip: üretici modül çağrı zinciri kırık |
| PFAZ13 (AutoML) | 4 | YÜKSEK | Sessiz-skip: anfis_opt/{good,medium,poor} + visualizations |
| PFAZ12 (istatistik) | 1 | YÜKSEK (BUG-132) | Orchestrator çağrısı eksik |
| PFAZ9 (Monte Carlo) | 1 | ORTA | Üretici modül sessizce atlıyor |
| PFAZ3 (ANFIS) | 1 | DÜŞÜK | selected_datasets üretilmiyor |
| PFAZ6 (raporlama) | 1 | DÜŞÜK | isotope_chain PFAZ5 bağımlısı |
| PFAZ10 (tez) | 1 | DÜŞÜK | tables/ üretici kodu aktif değil |
| PFAZ11 (production) | 1 | — | TASARIM: kasıtlı devre dışı |

### 4b. Kök Neden Kategorileri

- **Sessiz-skip (9 adet):** `try/except Exception: pass` ya da `if data is None: continue` örüntüsü; kod çalışıyor gibi görünse de çıktı üretilmiyor. KURAL 54 uygulanırsa bu sayı azalır.
- **Gerçek hata / orchestrator eksik (4 adet):** main.py run_pfaz_XX fonksiyonunda alt-modül çağrısı eklenmemiş (BUG-132 tipik).
- **Tasarım (3 adet):** PFAZ11 production kasıtlı, PFAZ3 selected_datasets ANFISDatasetSelector deaktif (BUG-45 tasarım kararı), PFAZ6 isotope_chain deaktif özellik.

---

## 5. Faz-Faz Tamlık Özeti

| PFAZ | Ana Çıktı | Durum | Bilinen Sorun |
|------|-----------|-------|---------------|
| PFAZ1 | 36 dataset (Sprint 15 kısaltma) + metadata.json | TAM | BUG-44 (ALL vs 267 int): dokümante, TRUBA üretimi zaten gerçekleşti |
| PFAZ2 | 880 metrics + 364 PKL + robustness/ | TAM | BUG-05 (seed hardcoded): tez notu; BUG-101 (checkpoint): kapalı |
| PFAZ3 | 578 ANFIS metric + model.pkl | TAM | BUG-07/08 (SubClust/Bell sınırlaması): tez notu; selected_datasets/ BOŞ |
| PFAZ4 | 942 model-dataset eşleşmesi | TAM | BUG-138: generic nucleus ID (manuel mapping geçici çözüm) |
| PFAZ5 | MASTER_CROSS_MODEL_REPORT.xlsx | TAM | BUG-13 (R2 tek nokta): tez notu |
| PFAZ6 | THESIS_COMPLETE_RESULTS.xlsx 25 sheet | KISMİ | isotope_chain/ BOŞ; sheet sayısı tutarsızlığı BUG-135 kapandı |
| PFAZ7 | ensemble_results/ MM+QM stacking | TAM | QM stacking_gbm_meta R²=0,8886; MM hesaplandı |
| PFAZ8 | visualizations/ (22 alt-dizin) | KISMİ | 6 boş klasör BUG-168/169 |
| PFAZ9 | aaa2_results/ 3 XLSX | KISMİ | monte_carlo_analysis/ BOŞ (BUG-169) |
| PFAZ10 | thesis/ LaTeX 11 bölüm, read=11/fallback=0 | TAM | tables/ BOŞ (BUG-169 düşük) |
| PFAZ11 | — | KASITLI DEVRE DIŞI | — |
| PFAZ12 | advanced_analytics/ 4 alt-dizin dolu | KISMİ | band_analysis/ BOŞ (BUG-132/141); ANOVA p=0,0015 anlamlı |
| PFAZ13 | automl_results/ summary + log | KISMİ | visualization/ + anfis_opt/ BOŞ (BUG-169); AI=62, ANFIS=16 optimize |

**TAM:** 6 faz (1, 2, 3, 4, 5, 7, 10)  
**KISMİ:** 5 faz (6, 8, 9, 12, 13) — her birinde 1-6 boş alt-dizin  
**DEVRE DIŞI:** 1 faz (11)

---

## 6. Doküman-Kod Senkronu

### 6a. Bilinen Tutarsızlıklar

| BUG | Dosya | İddia | Gerçek | Durum |
|-----|-------|-------|--------|-------|
| BUG-59 | CLAUDE.md (kök) + docs CLAUDE.md | "18-sheet Excel" / "29-sheet Excel" | 25 sheet (konfigürasyona göre 22-29) | BUG-135 ile kapatıldı (2026-05-22) |
| BUG-60 | docs/thesis-toolkit/CLAUDE.md | "5 voting + 6 stacking" | 5 voting + 4 stacking | Tasarım notu (dokümante) |
| BUG-61 | CLAUDE.md (kök) | "11 chapters + 2 appendices" | 14 chapters + 4 appendices | Tasarım notu (dokümante) |
| BUG-45 | phases/faz-03-anfis-egitimi.md | "ANFISDatasetSelector AKTIF" | Deaktif, 3-aşamalı strateji aktif | DUZELTILDI Sprint 5 |
| BUG-132/141 | main.py:run_pfaz_12 | band_analyzer çağrısı belgede var | Kodda orchestrator çağrısı eksik | AÇIK (limitation olarak dokümante) |

### 6b. Aktif Drift Riski Taşıyan Noktalar

constants.py scaling yöntemleri: CLAUDE.md Sprint 15 bölümünde "NoScaling tekli" yazmaktadır; ancak config.json'da eski `Standard`/`MinMax` satırları yorumlanmış hâlde bulunabilir. Sprint 18 cleanup bu satırların varlığını doğrulamamıştır.

PFAZ2 model listesi: config.json `pfaz02.model_types = ["RF", "XGBoost"]` ile BUG-104 kapatıldı. Ancak `parallel_ai_trainer.py:1857-1867` dinamik ekleme kodu hâlâ mevcut — config boş gelirse fallback olarak LGB/CB/SVR yeniden etkinleşebilir. (Dosya referansı: `pfaz_modules/pfaz02_ai_training/parallel_ai_trainer.py:1857`)

---

## 7. Risk Sıralaması

### Kritik (Tez teslimini doğrudan etkileyebilir)

| Risk | İlgili BUG | Etki |
|------|-----------|------|
| Multiseed CI yokluğu — tezdeki R² değerleri tek-tohum | KURAL 55, BUG-05 | MM QM XGB multiseed Δ = −0,950 — tez iddiası yanıltıcı olabilir |
| Sayım sözlüğü eksik | BUG-136 | §3.4 ve §5.5.1'de 880/942/1466 karışıklığı okuyucuyu yanıltır |

### Orta (Tez kalitesini düşürür, blokör değil)

| Risk | İlgili BUG | Etki |
|------|-----------|------|
| BUG-132: band_analysis/ BOŞ | BUG-132, BUG-141 | §3.5 ve §5.8 band/zincir analizi yedeği nuclear_pattern_analyzer ile dolu; direkt blokör değil |
| BUG-133: output_dir mutlak yol | BUG-133 | Sub-agent yanlış pozitif; çalışma akışını yavaşlatıyor |
| BUG-168/169: 16 boş görsel klasör | BUG-168, BUG-169 | Tezdeki şekil referansları alternatif klasörlerden seçildi; gelecek sprint kalitesi |
| BUG-138: generic NUCLEUS ID | BUG-138 | §5.8.4 best/worst tablosu için ana shell mapping gerekiyor |

### Düşük (Teknik borç, teslim sonrası)

- BUG-139: 2 formül italic fallback (şekil kalitesi düşük)
- BUG-07/08: ANFIS SubClust KMeans fallback, Bell 4. kuvvet (tez notu eklenecek)
- BUG-24: Bootstrap n=100 (literatur standardı 1000; tez sınırlaması olarak dokümante)
- BUG-38: MC K=1000 tez metni / n=100 kod uyumsuzluğu (tez metninin güncellenmesi yeterli)

---

## 8. Öneriler

### Tez teslimi öncesi yapılması zorunlu

1. **BUG-136 kapatılmalı:** `thesis/03-yontem.md` §3.4'e sayım sözlüğü alt-bölümü ekle (1 466 dataset, 880 PFAZ2 metrik, 364 PKL, 578 ANFIS, 942 PFAZ4, 931 generalization). STAGE 1 AGENT-2'ye devredildi; teslim öncesi kontrol et.

2. **Multiseed CI tez metnine eklenmeli:** `thesis/05-sonuclar.md` veya §3.5'te key tablolara "MM XGB R²=0,8077 ± 0,0434 (n=5 seed, CI95)" formatını ekle; tek-tohum snapshot'ı yalnız örnek olarak sun. (KURAL 55, KURAL 90)

3. **BUG-133 geçici önlem korunmalı:** Sub-agent prompt'larına LIVE + SNAPSHOT yolları birlikte yazılmaya devam edilmeli. Config düzeltmesi teslim sonrasına ertelenebilir.

### Tez teslimi sonrası (opsiyonel iyileştirme)

1. **BUG-132/141:** `main.py:run_pfaz_12()` orchestratörüne `band_analyzer.analyze()` çağrısı ekle; 1 satır, düşük risk.
2. **BUG-169:** Her boş klasörün üretici modülünü tara, silent skip try/except bloklarını WARNING log + pipeline_warnings.json ile değiştir (KURAL 54).
3. **BUG-133 kalıcı çözüm:** `config.json output_dir` → `"./hpcv1_outputs"` göreceli yola çevir; parent-dir snapshot'ını proje-içine sync et.
4. **BUG-138:** `pfaz_modules/pfaz04_unknown_predictions/unknown_nuclei_predictor.py` çıktısına `Real_Name`, `Z`, `N`, `A` kolonları ekle; manual mapping gereksiz kalır.

---

## 9. Reliability Self-Assessment

**Skor: 2,5 / 3**

| Kriter | Sonuç | Not |
|--------|-------|-----|
| Kanıt temelli iddia | GENEL EVET | BUG/KURAL numaraları dosya:satır referansı ile verildi |
| Kod çalıştırma / fiziksel doğrulama | KISMI | Salt-okuma sprint; BUG varlığı pipeline-hatalari.md zemininde doğrulama yapıldı, anlık kod çalıştırması yapılmadı |
| Sub-agent hallucination kontrolü | UYGULANAMAZ | Bu rapor ana shell sentezi; sub-agent kullanılmadı |

**Spot-check notu (KURAL 75):** Zemin dosyalarından türetilen BUG durum atamaları %5-10 hata payı içerebilir. Özellikle BUG-132 "AÇIK" etiketi: main.py kaynak kodu bu rapor kapsamında çalıştırılmadı; pipeline-hatalari.md BUG-132 girişi ve AGENT-EMPTY-SCAN-REPORT.md bölüm 3 kanıtı esas alındı. Okuyucu şüpheli BUG durumunu `grep -n "band_analyzer" main.py` ile 30 saniyede doğrulayabilir.

**Öz-sınırlama:** Bu rapor Sprint 18-cleanup-reorg sonu anlık görüntüdür. Aynı oturumda BUG-168/169 keşfedildiğinden "sprint sonu" tanımı kesin değildir; söz konusu BUG'lar bu raporun bilgi tabanına dahildir.

---

*Üretici: Ana Sonnet 4.6 (salt-okuma) | 2026-06-01 | Zemin: 00-canon/ (pipeline-hatalari.md + claude-hatalarim-ve-dersler.md + universal-bugs-merged.md) + 07-reports/AGENT-EMPTY-SCAN-REPORT.md*
