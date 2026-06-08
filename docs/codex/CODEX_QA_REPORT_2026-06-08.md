# Codex QA Report - 2026-06-08

## Kapsam

- Kod: `main.py`, `config.json`, `core_modules/`, `pfaz_modules/`, `analysis_modules/`, `visualization_modules/`, `scripts/`, `tests/`.
- Belgeler: `docs/thesis-toolkit/nuclear-agent/`, `phases/`, `graphify-out/GRAPH_REPORT.md`, mevcut QA raporlari.
- Odak: import/compile/test sagligi, PFAZ arasi sozlesmeler, nuc_v2/TRUBA semasi ile dokuman uyumu, CatBoost/bm_spin/mass_region gecisleri.

## Otomatik Kontroller

- `python main.py --check-deps` -> PASS. `catboost` dahil 16/16 dependency mevcut.
- `python -m pytest tests/test_integration/test_module_imports.py -q` -> 24 passed.
- `python -m pytest tests/test_smoke tests/test_units -q` -> 21 passed.
- `python -m pytest -q` -> 124 sn sonra timeout; tam kosu bitmedi, hedefli testler gecti.
- `python -m ruff check .` -> 1221 bulgu. Buyuk kismi repo geneline yayilmis stil/unused-import/legacy lint borcu; bu QA turunda toplu auto-fix uygulanmadi.

## Bulgular ve Duzeltmeler

### QA-2026-06-08-1 - CatBoost aktifken dependency check yanlis yesil donebilir

- Bulgu: `config.json` PFAZ2 modellerinde `CatBoost` aktifken `main.py` CatBoost'u opsiyonel ve "egitime dahil degil" diye raporluyordu.
- Etki: TRUBA/on-kosul kontrolu CatBoost eksikken basarili gorunebilir; PFAZ2 job'lari daha sonra kirilir veya CatBoost sessiz disarida kalir.
- Fix: `catboost` `AutoInstaller.REQUIRED_PACKAGES` listesine alindi; opsiyonel rapor bos liste guard'i ile korundu.

### QA-2026-06-08-2 - `config.json` icinde nuc_v2 ve aaa2 sozlesmesi celisiyordu

- Bulgu: top-level `data_file` `data/nuc_v2.txt` iken `data.input_file` ve notlar eski `aaa2.txt` semasini aktif kaynak gibi anlatiyordu.
- Etki: yeni scriptler nested `data.input_file` okursa eski veriye donebilir; belge/kod uyumu bozulur.
- Fix: `data.input_file` `nuc_v2.txt` yapildi; not aktif kaynak olarak `data/nuc_v2.txt`, `aaa2.txt` referans A/B olacak sekilde guncellendi.

### QA-2026-06-08-3 - Faz belgeleri eski uretim semasini anlatiyordu

- Bulgu: PFAZ 01 hala `data/aaa2.txt` ve 848 dataset; PFAZ 02 hala 6 model, 50 config ve seed=42 sabit diyordu.
- Etki: TRUBA uygulama plani ile faz belgeleri celisiyor; QA/review yapan kisi yanlis modeli, yanlis veri kaynagini ve yanlis robustluk varsayimini takip eder.
- Fix: `phases/faz-01-veri-kumesi-uretimi.md` ve `phases/faz-02-yapay-zeka-egitimi.md` basina guncel QA notu eklendi. Genis legacy metin rewrite'i ayri ve kontrollu yapilmali.

## Degisen Dosyalar

- `main.py`: CatBoost zorunlu dependency yapildi; opsiyonel paket blogu bos liste icin guard'lendi.
- `config.json`: `data.input_file` `nuc_v2.txt` oldu; veri kaynagi notu nuc_v2 aktif/aaa2 referans olarak duzeltildi.
- `phases/faz-01-veri-kumesi-uretimi.md`: PFAZ1 aktif nuc_v2 girdisi ve 1537 dataset smoke notu eklendi.
- `phases/faz-02-yapay-zeka-egitimi.md`: PFAZ2 aktif model listesi ve multiseed sozlesmesi notu eklendi.
- `docs/qa-reports/CODEX_QA_REPORT_2026-06-08.md`: Ilk QA raporu yazildi.
- `docs/codex/`: Codex'e ait kanonik rapor ve not defteri klasoru.

## Kalan Riskler

- `graphify-out/GRAPH_REPORT.md` commit `b1ca937b` ustunden uretilmis gorunuyor; mevcut HEAD farkliysa graph stale. Kod degisikliklerinden sonra `graphify update .` tekrar calistirilmali.
- `ruff` borcu yuksek. En kritik ornek: `analysis_modules/model_interpretability.py` icinde duplicate class/import bloklari ve `datetime` undefined bulgusu var. Hedefli refactor ayri task olmali.
- `main.py` icinde legacy `aaa2.txt` fallback'leri hala var; bazilari PFAZ9/tek-tahmin referans akisi icin kasitli olabilir. Yeni kod yazilirken top-level `data_file` sozlesmesi tercih edilmeli.
- Tam test kosusu timeout oldu. Hedefli testler iyi sinyal verdi ama tum suite icin daha uzun timeout veya bolunmus test stratejisi gerekli.

## Sonraki Isler

1. `analysis_modules/model_interpretability.py` icin hedefli refactor: duplicate import/class bloklari, `datetime` undefined ve unused degiskenleri temizle.
2. Faz dokumanlarini sadece ust notla degil, tum eski aaa2/848/6-model/seed=42 anlatimini sistematik guncelle.
3. `main.py` legacy `aaa2.txt` fallback'lerini amacina gore siniflandir: referans A/B mi, eski default mu?
4. `graphify update .` ile graph raporunu mevcut HEAD'e yenile.
5. Tam `pytest` kosusunu parcalara bol veya timeout'u artirarak bitir.
