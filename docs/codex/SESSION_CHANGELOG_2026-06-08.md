# Codex Session Changelog - 2026-06-08

## Degisiklik Ozeti

- `main.py`: CatBoost aktif semaya uygun olarak required dependency yapildi.
- `config.json`: nested veri girdisi `nuc_v2.txt` ile hizalandi.
- `phases/faz-01-veri-kumesi-uretimi.md`: aktif PFAZ1 sozlesmesi icin QA notu eklendi.
- `phases/faz-02-yapay-zeka-egitimi.md`: aktif PFAZ2 model/multiseed sozlesmesi icin QA notu eklendi.
- `docs/qa-reports/CODEX_QA_REPORT_2026-06-08.md`: ilk QA raporu yazildi.
- `docs/codex/CODEX_QA_REPORT_2026-06-08.md`: Codex klasorundeki kanonik QA raporu yazildi.
- `docs/codex/SOFTWARE_NOTEBOOK.md`: yazilimci not defteri yazildi.

## Dogrulama

- `python main.py --check-deps` -> PASS.
- `python -m pytest tests/test_integration/test_module_imports.py -q` -> 24 passed.
- `python -m pytest tests/test_smoke tests/test_units -q` -> 21 passed.

## Bilinen Eksikler

- Tam `pytest -q` timeout oldu.
- `ruff check .` 1221 bulgu veriyor; toplu fix uygulanmadi.
- `analysis_modules/model_interpretability.py` hedefli refactor bekliyor.
- `graphify-out` ciktisi stale olabilir.
- Faz dokumanlari ust QA notu disinda hala legacy icerik tasiyor.
