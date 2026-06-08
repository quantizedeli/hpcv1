# PFAZ 4B: Extrapolation Evaluator
# ==================================
# Standalone module — NOT wired into main.py pipeline.
# Run via: python -m pfaz_modules.pfaz04b_extrapolation.extrapolation_evaluator [--quick]

try:
    from .extrapolation_evaluator import ExtrapolationEvaluator
    EXTRAPOLATION_AVAILABLE = True
except Exception as _e:
    ExtrapolationEvaluator = None
    EXTRAPOLATION_AVAILABLE = False
    import logging as _logging
    _logging.getLogger(__name__).warning(
        f"[PFAZ4B] ExtrapolationEvaluator could not be imported: {_e}"
    )

__all__ = ['ExtrapolationEvaluator', 'EXTRAPOLATION_AVAILABLE']
