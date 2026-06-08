# AGENT A — phases/ ve eski dokümanları güncelle

---
model: sonnet
agent_id: A
group: support
priority: 1
depends_on: []
---

> **Görev tipi:** Sayısal düzeltme + Sprint 17 senkronizasyon
> **Tahmini süre:** 30-45 dk
> **Bağımsız:** Diğer agent'ları beklemiyor

---

## Kimlik

Sen Claude Code'sun. Görevin: `phases/faz-01..13.md` dosyalarını ve diğer Sprint 14/15 dönemi yazılmış dokümanları **Sprint 17 sonu güncel verisiyle** senkronize etmek.

**Önce zorunlu okumalar:**
1. `docs/thesis-toolkit/THESIS-RESEARCH-NOTES.md` — özellikle §1.3 (kritik sayılar) ve §1.4 (yanlış sayılar listesi). Bu sayılar `phases/` dosyalarında nerede yanlış yazılmış olabilir, kontrol edeceksin.
2. `thesis/_data_snapshot/2026-05-21/README.md` — snapshot envanteri (özet Excel + JSON)
   Ek olarak: `hpcv1_outputs/` (proje kökünde) — TRUBA tam çıktıları (~13 GB; aaa2_results, advanced_analytics, anfis_models, automl_results, cross_model_analysis, ensemble_results, generated_datasets, reports, thesis, trained_models, unknown_predictions, visualizations)
3. `pfaz_status.json` — gerçek faz durumları
4. `docs/thesis-toolkit/pipeline-hatalari.md` — Sprint 17 sonu BUG-131'e kadar (her bug'ın hangi faza ait olduğu)

---

## Girdi dosyaları

```
phases/README.md                          (346 satır)
phases/faz-01-veri-kumesi-uretimi.md      (968 satır)
phases/faz-02-yapay-zeka-egitimi.md       (445 satır)
phases/faz-03-anfis-egitimi.md            (422 satır)
phases/faz-04-bilinmeyen-cekirdek.md      (421 satır)
phases/faz-05-capraz-model.md             (646 satır)
phases/faz-06-final-raporlama.md          (583 satır)
phases/faz-07-topluluk-modeller.md        (474 satır)
phases/faz-08-gorsellestirme.md           (660 satır)
phases/faz-09-monte-carlo.md              (468 satır)
phases/faz-10-tez-derleme.md              (326 satır)
phases/faz-12-ileri-analitik.md           (438 satır)
phases/faz-13-automl.md                   (357 satır)
```

`phases/faz-11-production.md` **yok** (PFAZ11 kasıtlı devre dışı).

---

## Görev maddeleri

### Görev A.1 — Sayısal düzeltmeler (RESEARCH-NOTES §1.4'teki yanlış sayılar)

Aşağıdaki **eski sayıları** tüm `phases/` dosyalarında ara ve düzelt. **Bulduğun her yerde** rapor üret:

| Eski yanlış | Doğru | Aciliyet |
|---|---|---|
| "25 sheet THESIS_COMPLETE" | "18 sheet (gerçek THESIS_COMPLETE_RESULTS.xlsx; 25 sheet de var ama Sprint 17 sonrası 18)" → **doğrusunu xlsx'ten teyit et!** (snapshot README "18 sheet" diyor; ama Claude Desktop "25 sheet" gördü. PYTHON ile aç ve **kesin sayı**ı yaz) | KRİTİK |
| "Ensemble R² = 0.9794" | "Ensemble R² = 0.8886 (QM stacking_gbm_meta, MM ensemble -3.18)" | KRİTİK |
| "MM ensemble başarılı" / "MM R² > 0.96" | "MM ensemble R² = -3.18 (PFAZ7 BUG-127 dataset-arası top-N sorunu)" | KRİTİK |
| "50 config" | "20 config (Sprint 15 sonrası)" | YÜKSEK |
| "6 model (RF, XGB, DNN, BNN, PINN, LightGBM)" | "2 ana model (RF, XGBoost) + 8 ANFIS varyantı (Sprint 15 sonrası DNN/BNN/PINN/LightGBM/CatBoost/SVR çıkarıldı)" | YÜKSEK |
| "848 dataset" | "1472 dataset" (PFAZ1 alt dizin sayısı) | YÜKSEK |
| "Hedef: R² > 0.96" | "Sprint 15 sonrası hedef revizyonu: gerçekçi R² aralığı 0.85-0.92 (küçük veri sınırı)" | ORTA |

**Bağlama dikkat:** Bazı dosyalar Sprint 14 zamanında yazıldığı için tarihsel olarak doğru olabilir. Bu durumda **silme**, ama **not düş**: `> [Sprint 17 güncellemesi: Bu sayı Sprint 15 öncesi paradigma içindir; güncel değer için THESIS-RESEARCH-NOTES.md §1.3'e bakın]`

### Görev A.2 — Yeni alt-bölüm ekle: "Odd-odd çekirdek bağlamı"

Aşağıdaki dosyalara **kısa bir alt-bölüm** ekle (özellikle PFAZ1 ve PFAZ4 için kritik):

`phases/faz-01-veri-kumesi-uretimi.md` — En sona:
```markdown
## Sprint 17 Bağlam Notu — Odd-Odd Çekirdek Veri Kümesi

aaa2.txt veri kümesinde yer alan 267 çekirdeğin **tamamı odd-odd** karakterdedir
(Z mod 2 = 1 ∧ N mod 2 = 1, A çift). Bu özel veri kümesi, klasik tek-parçacık
Schmidt manyetik moment formülünün doğrudan uygulanmadığı bir rejimi temsil eder
(Bölüm 2.8 ayrıntılı). Bu bağlam, feature engineering kararlarında **Schmidt
değerinin neden eklenmediğini** açıklar.

Schmidt eklenmesi gelecek çalışma kapsamındadır (`Sprint 18` planı, Hakan Yakut
hocanın onayına tabi). Bkz. `docs/thesis-toolkit/HAKAN-HOCA-SORULAR.md` §1.
```

`phases/faz-04-bilinmeyen-cekirdek.md` — En sona:
```markdown
## Sprint 17 Sonuç Notu

PFAZ4 toplam 942 model-dataset kombinasyonu üretti
(`unknown_predictions/Unknown_Nuclei_Results.xlsx`).
Sprint 17 BUG-123, BUG-124 fix'leri sonrası bu sayı stabilize edildi.

Tüm tahminler odd-odd çekirdekler içindir.
```

### Görev A.3 — `phases/README.md`'yi güncelle

Mevcut README, faz durumlarını liste halinde sunuyor. Sprint 17 sonu duruma göre güncelle:

```markdown
## Faz durumları (Sprint 17 sonu, 2026-05-21)

| PFAZ | Durum | Son güncelleme | Çıktı dizini |
|---|---|---|---|
| 0 | Repo keşfi (yapıldı) | - | - |
| 1 | ✅ TRUBA'da koştu (1472 dataset üretti) | 14-20 May | generated_datasets/ |
| 2 | ⚠ TRUBA timeout (Sprint 15 paradigması) | 20 May | trained_models/ |
| 3 | ✅ ANFIS lokal | 14 May | anfis_models/ |
| 4 | ✅ Sprint 17 BUG-123,124 fix | 21 May 03:33 | unknown_predictions/ |
| 5 | ✅ Cross-model | 20 May | cross_model_analysis/ |
| 6 | ✅ Sprint 17 fix | 21 May 02:57 | reports/ |
| 7 | ✅ Sprint 17 BUG-126,127 fix (MM ensemble -3.18 keşif) | 21 May 04:31 | ensemble_results/ |
| 8 | ✅ Visualization | 21 May 03:02 | visualizations/ |
| 9 | ✅ Monte Carlo AAA2 | 14 May | aaa2_results/ |
| 10 | ✅ LaTeX derleme (read=11/fallback=0) | 21 May 04:46 | thesis/ |
| 11 | ❌ Kasıtlı devre dışı | - | - |
| 12 | ✅ Sprint 17 BUG-128,129,130,131 fix | 21 May 04:46 | advanced_analytics/ |
| 13 | ✅ Sprint 17 BUG-118,119,120,121,122 fix | 21 May 02:34 | automl_results/ |
```

### Görev A.4 — `07-GLOSSARY-SYMBOLS.md`'ye eksik kısaltma/sembolleri ekle

Mevcut glossary'de "⏳" işaretli olan boş alanları doldur. Özellikle:
- `AutoML` (Otomatik Makine Öğrenmesi — Automated Machine Learning)
- `MC` (Monte Carlo) — zaten var mı kontrol et
- `CI` (Confidence Interval — Güven Aralığı)
- `RMSE` (Root Mean Square Error)
- `MAE` (Mean Absolute Error)
- `BUG-N` (Pipeline hata numarası — N. bug)
- `Sprint N` (Geliştirme döngüsü — N. sprint)

### Görev A.5 — `pfaz_completeness_report.json`'u oku, güncel duruma göre kontrol et

Bu dosya PFAZ çıktı doluluğunu raporluyor. Sprint 17 sonrası gerçek durum eşleşiyor mu? Eşleşmiyorsa **eski raporu** `pfaz_completeness_report_OLD.json`'a taşı, yeni raporu `scripts/check_pfaz_completeness.py` ile üret.

### Görev A.6 — Tez konumlandırma satırlarını **yumuşat**

Bazı eski dokümanlar "R² > 0.96 hedeflenmektedir" gibi iddialı sayılar içeriyor. Sprint 15 paradigma değişikliği sonrası gerçekçi hedef R² ~ 0.85-0.92. Bu tip cümleleri yumuşat:

❌ "R²>0.96 hedefine ulaşılmıştır"
✅ "Hedef değişkenin doğasına göre R² 0.85-0.92 aralığında değişen sonuçlar elde edilmiştir; QM ensemble için 0.8886, MM bireysel modeller için 0.84 düzeyinde performans gözlemlenmiştir."

---

## Çıktı dosyaları

```
phases/README.md                  (güncellendi)
phases/faz-01..13-*.md            (12 dosya güncellendi)
docs/thesis-toolkit/07-GLOSSARY-SYMBOLS.md  (güncellendi)
pfaz_completeness_report.json     (güncellendi, eski `_OLD` olarak yedeklendi)
docs/thesis-toolkit/AGENT-A-REPORT.md  (★ rapor — ne değişti, kaç sayısal hata düzeltildi)
```

---

## Onay kuralları

- ✅ MD dosyası düzenleme — otomatik, onay gerekmez
- ✅ Eski dosyaları `_archive/`'e taşıma — otomatik
- ✅ Lokal commit + push (`agent-A-phases-update` branch) — otomatik
- ⛔ `pfaz_status.json` değiştirme — ZORUNLU değil; sadece okuma
- ⛔ Ana `thesis-writing` branch'e doğrudan push — yasak

---

## Kalite kontrol — Bitirmeden önce

- [ ] 12 faz md dosyası okundu mu?
- [ ] Görev A.1 — kaç sayısal hata bulundu? Listeyi `AGENT-A-REPORT.md`'de
- [ ] Görev A.2 — odd-odd bağlam notu PFAZ1 ve PFAZ4'e eklendi mi?
- [ ] Görev A.3 — README güncel sürüm mü?
- [ ] Görev A.4 — Glossary doluluk artırıldı mı? (önceki ⏳ sayısı vs şimdi)
- [ ] Görev A.6 — "R²>0.96" iddia satırları yumuşatıldı mı?
- [ ] Tüm değişiklikler git commit'lendi mi?

---

## Kullanılacak skill ve araçlar

- `superpowers:writing-plans` — Her dosya değişikliği öncesi mini-plan
- `superpowers:verification-before-completion` — Bitiş kontrolü
- ECC `code-explorer` — Pipeline kod yapısını okuma (PFAZ modüllerine bakma)
- `Read`, `Edit`, `Write`, `Bash`, `Glob`, `Grep` — standart araçlar

---

## Başlatma promtu

```
Sen Claude Code'sun. agents/agent-A-phases-update.md prompt'unu oku.
İlk olarak THESIS-RESEARCH-NOTES.md §1.3 ve §1.4'ü oku.
Sonra phases/ dizinindeki 12 md dosyasını incele.
Sırayla 6 görev maddesini tamamla.
Bitirdiğinde AGENT-A-REPORT.md yaz, agent-A-phases-update branch'ine commit + push et.
```

---

*Agent A v1.0 | 2026-05-21*
