"""
Smoke Tests -- Sprint 18-mini AutoML Multiseed Runner
======================================================

`MultiSeedAutoMLRunner` ve seed parametresinin patch'lendigi
PFAZ13 modulleri icin basit yapilandirma testleri.

Bu testler PFAZ13'u gercek veriyle CALISTIRMAZ -- sadece sinif kontratini
ve seed parametre yayilimini dogrular.
"""

import pytest
from pathlib import Path


@pytest.mark.smoke
def test_multiseed_runner_import():
    """MultiSeedAutoMLRunner import edilebilmeli."""
    from pfaz_modules.pfaz13_automl.multiseed_runner import MultiSeedAutoMLRunner
    assert MultiSeedAutoMLRunner is not None


@pytest.mark.smoke
def test_multiseed_runner_available_flag():
    """__init__.py'da MULTISEED_RUNNER_AVAILABLE flag bulunmali."""
    from pfaz_modules import pfaz13_automl
    assert hasattr(pfaz13_automl, 'MULTISEED_RUNNER_AVAILABLE')
    # Flag True olmali (modul mevcut)
    assert pfaz13_automl.MULTISEED_RUNNER_AVAILABLE is True
    assert pfaz13_automl.MultiSeedAutoMLRunner is not None


@pytest.mark.smoke
def test_multiseed_default_seeds():
    """Default seed listesi [42, 123, 456] olmali."""
    from pfaz_modules.pfaz13_automl.multiseed_runner import MultiSeedAutoMLRunner
    assert MultiSeedAutoMLRunner.DEFAULT_SEEDS == [42, 123, 456]


@pytest.mark.smoke
def test_multiseed_init_with_tmp_path(tmp_path: Path):
    """MultiSeedAutoMLRunner geriye uyumlu init -- output_dir olusur."""
    from pfaz_modules.pfaz13_automl.multiseed_runner import MultiSeedAutoMLRunner

    base = tmp_path / 'ms_test'
    runner = MultiSeedAutoMLRunner(base_output_dir=base)

    assert base.exists()
    assert runner.seeds == [42, 123, 456]
    assert runner.n_trials == 30
    assert runner.n_per_category == 25


@pytest.mark.smoke
def test_multiseed_custom_seeds(tmp_path: Path):
    """Ozel seed listesi gecirilebilmeli."""
    from pfaz_modules.pfaz13_automl.multiseed_runner import MultiSeedAutoMLRunner

    runner = MultiSeedAutoMLRunner(
        base_output_dir=tmp_path / 'ms_custom',
        seeds=[1, 2, 3, 4, 5],
        n_trials=10,
        n_per_category=5,
    )
    assert runner.seeds == [1, 2, 3, 4, 5]
    assert runner.n_trials == 10
    assert runner.n_per_category == 5


@pytest.mark.smoke
def test_aggregate_results_empty_no_crash(tmp_path: Path):
    """Hicbir seed sonucu yokken aggregate_results crash etmemeli."""
    from pfaz_modules.pfaz13_automl.multiseed_runner import MultiSeedAutoMLRunner

    runner = MultiSeedAutoMLRunner(base_output_dir=tmp_path / 'ms_empty')
    result = runner.aggregate_results()
    # Bos durumda None doner ama exception atmaz
    assert result is None
    # Bos summary dosyasi yazilmali
    assert (tmp_path / 'ms_empty' / 'multiseed_summary.json').exists()


@pytest.mark.smoke
def test_automl_optimizer_seed_param():
    """AutoMLOptimizer.__init__'in seed parametresini kabul ettigini dogrula.

    Optuna kurulu olmayabilir, o yuzden gercek optimize cagrilmiyor;
    sadece kurucu imzasi kontrolu.
    """
    import inspect
    from pfaz_modules.pfaz13_automl.automl_optimizer import AutoMLOptimizer

    sig = inspect.signature(AutoMLOptimizer.__init__)
    assert 'seed' in sig.parameters, \
        "AutoMLOptimizer.__init__ icinde 'seed' parametresi olmali (Sprint 18-mini)"
    assert sig.parameters['seed'].default == 42, \
        "AutoMLOptimizer.seed default'u 42 olmali (geriye uyumluluk)"


@pytest.mark.smoke
def test_retraining_loop_seed_param():
    """AutoMLRetrainingLoop.__init__'in seed parametresini kabul ettigini dogrula."""
    import inspect
    from pfaz_modules.pfaz13_automl.automl_retraining_loop import AutoMLRetrainingLoop

    sig = inspect.signature(AutoMLRetrainingLoop.__init__)
    assert 'seed' in sig.parameters, \
        "AutoMLRetrainingLoop.__init__ icinde 'seed' parametresi olmali (Sprint 18-mini)"
    assert sig.parameters['seed'].default == 42


@pytest.mark.smoke
def test_anfis_optimizer_seed_param():
    """AutoMLANFISOptimizer.__init__'in seed parametresini kabul ettigini dogrula."""
    import inspect
    from pfaz_modules.pfaz13_automl.automl_anfis_optimizer import AutoMLANFISOptimizer

    sig = inspect.signature(AutoMLANFISOptimizer.__init__)
    assert 'seed' in sig.parameters, \
        "AutoMLANFISOptimizer.__init__ icinde 'seed' parametresi olmali (Sprint 18-mini)"
    assert sig.parameters['seed'].default == 42
