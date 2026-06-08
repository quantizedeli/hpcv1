"""
mass_region.py -- Kanonik kutle-bolgesi (mass region) binning SSoT.

BUG-QA-8 fix: 3+ farkli binning semasi tez sekil/tablo tutarsizligina yol aciyordu.
Bu modul TEK kanonigi tanimlar; tum PFAZ'lar buradan import eder.

Fizik gerekce:
  A=40: hafif/orta sinir -- kabukcuk modeli kabuk kapanisinin ilk buyuk araligi
        (sd-kabugu biter, pf-kabugu baslar).
  A=100: orta/agir sinir -- deformasyon ve kolektif rezonans belirginlesir
         (nukleer kabarma bolgesine giris).
  A=160: agir/cok-agir sinir -- nadir-toprak (rare-earth) ve aktinitler baslar,
         yuksek N/Z orani + Wigner-Seitz yuzey enerjisi kritik olur.

Kullanim:
    from core_modules.mass_region import assign_mass_region, MASS_REGION_LABELS

    # Series girisi:
    df['mass_region'] = assign_mass_region(df['A'])

    # Skaler girisi:
    label = assign_mass_region(56)  # -> 'Medium (40-100)'

    # Extrapolation semasi:
    df['ext_region'] = assign_mass_region(df['A'], scheme='extrapolation')
"""

from __future__ import annotations

from typing import Union

import numpy as np

try:
    import pandas as pd
    _PANDAS = True
except ImportError:
    _PANDAS = False

# ---------------------------------------------------------------------------
# Kanonik etiket listeleri (siralanmis -- downstream groupby/reindex icin)
# ---------------------------------------------------------------------------
MASS_REGION_LABELS: dict = {
    "standard": [
        "Light (A<40)",
        "Medium (40-100)",
        "Heavy (100-160)",
        "VeryHeavy (>160)",
    ],
    "extrapolation": [
        "Inner (A<70)",
        "Mid (70-150)",
        "Outer (>150)",
    ],
}

# Kanonik renk haritasi (grafik tutarliligi icin)
MASS_REGION_COLORS: dict = {
    "standard": {
        "Light (A<40)":     "#2196F3",   # mavi
        "Medium (40-100)":  "#4CAF50",   # yesil
        "Heavy (100-160)":  "#FF9800",   # turuncu
        "VeryHeavy (>160)": "#F44336",   # kirmizi
    },
    "extrapolation": {
        "Inner (A<70)":  "#4FC3F7",
        "Mid (70-150)":  "#0288D1",
        "Outer (>150)":  "#01579B",
    },
}


def _scalar_standard(a) -> str:
    """Tek sayi icin standard (4-bolge) etiketi dondurur."""
    try:
        v = float(a)
    except (TypeError, ValueError):
        return "Unknown"
    if np.isnan(v):
        return "Unknown"
    if v < 40:
        return "Light (A<40)"
    if v < 100:
        return "Medium (40-100)"
    if v < 160:
        return "Heavy (100-160)"
    return "VeryHeavy (>160)"


def _scalar_extrapolation(a) -> str:
    """Tek sayi icin extrapolation (3-bolge) etiketi dondurur."""
    try:
        v = float(a)
    except (TypeError, ValueError):
        return "Unknown"
    if np.isnan(v):
        return "Unknown"
    if v < 70:
        return "Inner (A<70)"
    if v < 150:
        return "Mid (70-150)"
    return "Outer (>150)"


def assign_mass_region(
    A: Union[int, float, "pd.Series"],  # noqa: F821
    scheme: str = "standard",
) -> Union[str, "pd.Series"]:  # noqa: F821
    """Kutle bolgesi etiketi atar.

    Parametreler
    ------------
    A : int | float | pd.Series
        Kutle numarasi (veya Series).
    scheme : {'standard', 'extrapolation'}
        'standard'       -- 4-bolge kanonik (tez ana gosterimi icin).
        'extrapolation'  -- 3-bolge (PFAZ4 holdout / genelleme analizi icin).

    Dondurur
    --------
    str | pd.Series
        Girisle ayni tipte etiket(ler). NaN/None -> 'Unknown'.
    """
    if scheme not in ("standard", "extrapolation"):
        raise ValueError(f"Bilinmeyen scheme: {scheme!r}. 'standard' veya 'extrapolation' olabilir.")

    _scalar = _scalar_standard if scheme == "standard" else _scalar_extrapolation

    if _PANDAS and isinstance(A, pd.Series):
        return A.apply(_scalar)

    # Skaler yol
    return _scalar(A)
