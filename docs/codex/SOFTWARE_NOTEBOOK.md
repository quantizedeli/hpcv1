# Codex Yazilimci Not Defteri

## Oturum

- Tarih: 2026-06-08
- Repo: `nucdatav2-truba`
- Amac: Genis QA kontrolu, dogrudan fixlenebilen kritik uyumsuzluklarin duzeltilmesi, kalan risklerin raporlanmasi.

## Zihinsel Model

Bu repo artik iki anlatinin ayni anda bulundugu bir noktada:

- Eski/genis sema: `aaa2.txt`, 848 dataset, 6 model, tek seed 42, LightGBM/SVR/DNN bilgileri.
- Aktif nuc_v2/TRUBA semasi: `data/nuc_v2.txt`, PFAZ1 smoke 1537 dataset, PFAZ2 modelleri RF/XGBoost/CatBoost, multiseed `[42, 7, 123, 456, 789]`.

QA'da asil risk, kodun tamamen kirik olmasindan cok bu iki anlatinin dokumanlarda ve config notlarinda karismasi. Bu karisim TRUBA submit oncesi yanlis dependency, yanlis veri dosyasi veya yanlis model beklentisi yaratabilir.

## Yapilan Degisiklikler

### `main.py`

- CatBoost artik zorunlu dependency.
- Gerekce: `config.json` PFAZ2 icin CatBoost'u aktif ediyor. `--check-deps` CatBoost eksikken yesil donerse TRUBA oncesi false OK verir.
- Bos `OPTIONAL_PACKAGES` listesi icin optional kontrol blogu guard'lendi.

### `config.json`

- `data.input_file`: `aaa2.txt` -> `nuc_v2.txt`.
- `_data_file_note`: aktif kaynak `data/nuc_v2.txt`, `aaa2.txt` sadece referans A/B olacak sekilde duzeltildi.
- Gerekce: top-level `data_file` ile nested `data.input_file` arasinda drift vardi.

### Faz Dokumanlari

- `phases/faz-01-veri-kumesi-uretimi.md` basina guncel QA notu eklendi.
- `phases/faz-02-yapay-zeka-egitimi.md` basina guncel QA notu eklendi.
- Gerekce: dosyalarda cok fazla legacy icerik var; tum dosyayi tek hamlede rewrite etmek riskli. Ust not, okuyucuya aktif sozlesmeyi hemen gosteriyor.

### Raporlar

- Ilk rapor: `docs/qa-reports/CODEX_QA_REPORT_2026-06-08.md`.
- Kanonik Codex klasoru: `docs/codex/`.
- Bu not defteri: `docs/codex/SOFTWARE_NOTEBOOK.md`.

## Calistirilan Kontroller

- `python main.py --check-deps`
  - Sonuc: PASS, 16/16 dependency mevcut.
  - CatBoost zorunlu listeye alininca mevcut ortamda sorun cikmadi.

- `python -m pytest tests/test_integration/test_module_imports.py -q`
  - Sonuc: 24 passed.

- `python -m pytest tests/test_smoke tests/test_units -q`
  - Sonuc: 21 passed.

- `python -m pytest -q`
  - Sonuc: 124 sn sonra timeout.
  - Yorum: Tam suite daha uzun sure veya parcalama istiyor.

- `python -m ruff check .`
  - Sonuc: 1221 bulgu.
  - Yorum: Toplu `--fix` uygulanmadi; blast radius cok genis.

## Kalan Teknik Borc

### 1. `analysis_modules/model_interpretability.py`

Ruff ciktisindaki en ciddi dosya. Ornek riskler:

- duplicate import bloklari,
- duplicate class tanimlari,
- `datetime` undefined,
- unused local variable/import yogunlugu.

Bu dosya ayri refactor task'i olmali. QA onceligi yuksek, cunku import/test disinda runtime'da gec patlayabilecek turden hatalar var.

### 2. Faz dokumanlari tam senkron degil

Ust QA notlari eklendi ama dosya icinde hala eski bilgiler var:

- PFAZ1: `aaa2.txt`, 848 dataset, eski boyut/scaling/senaryo anlatimi.
- PFAZ2: 6 model, 50 config, LightGBM/SVR/DNN, seed=42 anlatimi.

Bir sonraki dokuman QA'da bu dosyalar bolum bolum guncellenmeli.

### 3. `main.py` icinde legacy `aaa2.txt` fallback'leri

Hepsi bug olmayabilir. Bazilari PFAZ9/AAA2 control group veya tek dosya tahmin akisinda kasitli referans olabilir. Ancak su ayrim yapilmali:

- Kasitli referans A/B fallback'i.
- Eski default olarak kalmis ve nuc_v2 sozlesmesini bozan fallback.

### 4. Graphify ciktisi stale olabilir

`graphify-out/GRAPH_REPORT.md` commit `b1ca937b` ustunden uretilmis gorunuyor. Kod degistikten sonra graph raporu guncellenmeli.

### 5. Tam test stratejisi

Tam `pytest -q` timeout oldu. Onemli sonraki adim:

- testleri integration/smoke/unit disinda parcalara ayir,
- uzun kosan testleri belirle,
- gerekirse `pytest --durations` ile yavas testleri raporla.

## Calisma Kurallari

- Kullanici degisikliklerini geri alma.
- `graphify-out/*`, `pfaz_status.json`, `graphify-out/converted/` benden once dirty idi; dokunulmamali.
- Genis lint auto-fix yapmadan once dosya bazli risk analizi yap.
- TRUBA submit veya egitim kosusu icin Kemal onayi sart oldugu dokumanlarda yaziyor; submit islemi otomatik baslatilmamali.

## Kisa Sonuc

Bu oturumda dogrudan uretilen asil deger:

- CatBoost dependency false-green riski kapandi.
- nuc_v2 veri sozlesmesindeki nested config drift'i kapandi.
- Faz dokumanlarinda okuyucuyu ilk satirda uyaran aktif sema notlari eklendi.
- QA raporu ve Codex not defteri `docs/codex/` altinda toplandi.
