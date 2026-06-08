# Oturum Changelog — 2026-06-01 (Pre-Teslim BUG Temizliği + Graphify)

> Kanonik kaynak: Bu belge, 2026-06-01 oturumunda yapılan tüm değişikliklerin tek doğruluk noktasıdır. Durum belgeleri bundan beslenir.

## Commit Zinciri (branch: sprint18-cleanup-reorg)
```
4035ada94  fix(pfaz9): monte_carlo_analysis legacy supersede -- BUG-169 kapanış
eb4fda552  fix(presprint): 10 aktif BUG kapanışı (138/139/168/169/170/171/172 + 133/136)
317f0e7f3  fix(sprint18): boş klasör fix -- BUG-132 + tables + Tier A WARNING
9be417675  chkpt(sprint18): yedek + graphify regen
```

## Canlı Çalıştırılan + Doğrulanan Fazlar (`--mode update`, exit 0)
PFAZ4, PFAZ8, PFAZ9, PFAZ10, PFAZ12 — hepsi gerçek üst-faz verisiyle (parent `hpcv1_outputs/`) çalıştırıldı, çıktılar fiziksel kanıtla doğrulandı.

## Kapatılan BUG'lar (kod fix + canlı kanıt)
| BUG | Faz | Fix | Kanıt |
|---|---|---|---|
| BUG-132/141/173 | PFAZ12 | band_analyzer NUCLEUS şema türetme + _nucleus_detail key | nuclear_band_analysis.xlsx (54K) + 4 PNG |
| BUG-170 | PFAZ12 | Friedman 2-model guard (INFO atlama) | ANOVA p=0,0015 çalışıyor |
| BUG-171 (KRİTİK) | PFAZ12 | bootstrap nan/inf guard + score-level bootstrap | R²=0,39/−0,20 sonlu, gerçek significant CI=[0,35;0,83] |
| BUG-172 | PFAZ10 | read_automl fallback AI_Summary→Overview | izole test 62 model |
| BUG-138 | PFAZ4 | aaa2 lookup ile NUCLEUS gerçek isim | 14.779 gerçek / 211 generic |
| BUG-168 (3) | PFAZ8 | sütun normalizasyonu (Model_Type/Val_R2; BUG-42 patern) | interactive_html(5)+master_report_complete(1)+model_comparison_dashboard(8) doldu |
| BUG-139 | Tez script | latex_to_png _cases_to_substack | 3 formül (3.2/3.6/3.36) PNG render |
| tables/ | PFAZ10 | _write_standalone_tables() | 3 .tex (gerçek R² verisi) |
| monte_carlo | PFAZ9 | legacy MC alt-çağrı CSV-koşullu (supersede) | AAA2_Complete üretildi, boş klasör oluşmadı |

## Dokümante Edilen (kod hatası değil)
| BUG | Karar |
|---|---|
| BUG-133 | config output_dir parent hpcv1_outputs'a kasıtlı işaret eder (TRUBA scratch); CLAUDE.md + config not |
| BUG-136 | Sayım sözlüğü tezde zaten mevcut (§3.3.4); canlı doğrulandı (364 PKL/578 ANFIS/1466 dataset); §5.5.1 çapraz ref |
| BUG-169 (kalan) | orphan dizinler (automl_visualizations, anfis_optimization/{good,medium,poor}, reports/isotope_chain) producer'sız; monte_carlo supersede; master_report/robustness supplemental pass; isotope_chains <2 izotop/Z veri sınırı |

## Yeni Belgeler / Artefaktlar
- `05-checklists/SPRINT-SONU-QA-CHECKLIST.md` — her sprint tekrarlanır
- `05-checklists/PRESPRINT-BUG-FIX-CHECKLIST.md`
- `07-reports/QA-REPORT-sprint18-cleanup-reorg.md`
- `06-orchestration/GRAPHIFY-PROJE-KULLANIM.md`
- `graphify-out/` regen (4875 düğüm, 9242 kenar, 200 topluluk) + `architecture-thesis.svg` (25 düğüm tez figürü)
- Claude Desktop MCP kurulumu (nucdatav2-thesis filesystem) — `06-orchestration/MCP-CLAUDE-DESKTOP-SETUP.md`

## Tezsel Önemli Sonuç
- **BUG-171 kritik:** bootstrap sahte "significant=True" düzeltildi → teze yanlış istatistik sızma riski ortadan kalktı. RF gerçekten ANFIS'ten anlamlı üstün (CI sıfırı kesmiyor).
- band_analysis (moment bant analizi) artık üretiliyor — tez Bulgular için ek nicel içerik.
- Monte Carlo belirsizliği AAA2_Complete_{MM,QM}.xlsx'ten alınır (Uncertainty/Ensemble_Std_Pred).

## Genel Durum
169 BUG'lık projede **çözülebilir kod-hatası BUG'ı kalmadı.** Geriye yalnızca veri/tasarım sınırı kategori-B durumlar (hepsi dokümante). Pipeline tez teslimine hazır.

---

## Ek Tur: monte_carlo + Kategori-B Kapanış (aynı gün, sonraki turlar)

### monte_carlo (commit 4035ada94)
PFAZ9 legacy `MonteCarloSimulationSystem` alt-çağrısı `performance_summary_*.csv` koşuluna bağlandı (CSV yok → boş klasör oluşmaz, supersede log). Gerçek MC belirsizliği `AAA2_Complete_{MM,QM}.xlsx` (Uncertainty/Ensemble_Std_Pred). Legacy yol YENİDEN YAZILMADI.

### Kategori-B (commit 2e9b7bcea) — 2 gizli gerçek bug + 6 vestigial
Ampirik teşhis (canlı PFAZ6/8/13) agent D'nin "orphan" sınıfını düzeltti (KURAL 75 spot-check):
- **BUG-175 (KAPANDI):** `isotope_chain_analyzer.py:103` `sep=r'\s+'` tab-ayrımlı çok-kelimeli başlıkları (`MAGNETIC MOMENT [µ]`) parçalıyordu → `sep='\t'`. Sonuç: IsoChain_SuddenChanges (3) + IsoChain_Detail (131 satır) `THESIS_COMPLETE_RESULTS.xlsx`'e yazıldı. Tezsel yeni veri.
- **BUG-174 (KAPANDI):** PFAZ6 `_write_automl_improvements` 'str'.get — Sprint17'de `automl_retraining_log.json` formatı liste→dict (`{ai_records, anfis_records}`). Fix: tip kontrolü. Sonuç: master AutoML_Improvements(78)/BestParams(336)/Overview(7).
- **6 vestigial/veri-sınırı (dokümante, KURAL 91):** `isotope_chains` viz = fizik sınırı (odd-odd→tek Z→çift sihirli sayı yok, kalıcı boş); `reports/isotope_chain`+`automl_visualizations`+`master_report`+`robustness`+`anfis_optimization` gerçek verisi master xlsx'lerde.

### Güncel BUG aralığı
BUG-001..175. **Aktif çözülebilir kod-hatası: 0.** Tüm boş klasörlerin verisi başka yerde veya fizik gereği boş — hepsi belgeli.
