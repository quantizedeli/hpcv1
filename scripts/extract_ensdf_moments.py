# -*- coding: utf-8 -*-
"""
extract_ensdf_moments.py
========================
ENSDF taban-durum manyetik moment (MOMM1) ve kuadrupol moment (MOME2) extractor.

Cikti: docs/research/ensdf_moments.csv
  Kolonlar: z, A, N, element, spin_raw, SPIN, PARITY, tentative, MM, QM, in_nucv2, nucleus_type, source

KURALLAR:
  - Sadece ADOPTED LEVELS dataseti; baska dataset kayitlari yoksayilir.
  - Sadece enerji=0 (taban durum) seviyesinin continuation satirlarindaki MOMM1/MOME2 alinir.
  - 'c' ile baslayan continuation = YORUM kaydi -> deger icermez, atlanir.
  - ASCII log, pathlib, teorik feature yok.
"""

import os
import re
import sys
import csv
import logging
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger("extract_ensdf")

# ---------------------------------------------------------------------------
# Project root
# ---------------------------------------------------------------------------
_THIS = Path(__file__).resolve()
PROJECT_ROOT = _THIS.parent.parent
ENSDF_DIR = PROJECT_ROOT / "datasetlibary" / "ensdf_260601"
NUC_V2_PATH = PROJECT_ROOT / "data" / "aaa2.txt"
OUTPUT_CSV = PROJECT_ROOT / "docs" / "research" / "ensdf_moments.csv"

# ---------------------------------------------------------------------------
# Periodic table: element symbol -> Z
# (A-Z order; symbols upper-case)
# ---------------------------------------------------------------------------
_ELEMENT_Z = {
    "H": 1, "HE": 2, "LI": 3, "BE": 4, "B": 5, "C": 6, "N": 7, "O": 8,
    "F": 9, "NE": 10, "NA": 11, "MG": 12, "AL": 13, "SI": 14, "P": 15,
    "S": 16, "CL": 17, "AR": 18, "K": 19, "CA": 20, "SC": 21, "TI": 22,
    "V": 23, "CR": 24, "MN": 25, "FE": 26, "CO": 27, "NI": 28, "CU": 29,
    "ZN": 30, "GA": 31, "GE": 32, "AS": 33, "SE": 34, "BR": 35, "KR": 36,
    "RB": 37, "SR": 38, "Y": 39, "ZR": 40, "NB": 41, "MO": 42, "TC": 43,
    "RU": 44, "RH": 45, "PD": 46, "AG": 47, "CD": 48, "IN": 49, "SN": 50,
    "SB": 51, "TE": 52, "I": 53, "XE": 54, "CS": 55, "BA": 56, "LA": 57,
    "CE": 58, "PR": 59, "ND": 60, "PM": 61, "SM": 62, "EU": 63, "GD": 64,
    "TB": 65, "DY": 66, "HO": 67, "ER": 68, "TM": 69, "YB": 70, "LU": 71,
    "HF": 72, "TA": 73, "W": 74, "RE": 75, "OS": 76, "IR": 77, "PT": 78,
    "AU": 79, "HG": 80, "TL": 81, "PB": 82, "BI": 83, "PO": 84, "AT": 85,
    "RN": 86, "FR": 87, "RA": 88, "AC": 89, "TH": 90, "PA": 91, "U": 92,
    "NP": 93, "PU": 94, "AM": 95, "CM": 96, "BK": 97, "CF": 98, "ES": 99,
    "FM": 100, "MD": 101, "NO": 102, "LR": 103, "RF": 104, "DB": 105,
    "SG": 106, "BH": 107, "HS": 108, "MT": 109, "DS": 110, "RG": 111,
    "CN": 112, "NH": 113, "FL": 114, "MC": 115, "LV": 116, "TS": 117,
    "OG": 118,
}


def _parse_nucid(nucid: str):
    """
    Parse ENSDF NUCID (A + element), e.g. '160TB', '165HO', '  1H', '  4HE'.
    Returns (A_int, element_str_upper, Z_int) or (None, None, None).
    Handles neutron 'NN' / '  N' -> Z=0 (skip).
    """
    s = nucid.strip().upper()
    # Extract leading digits (A)
    m = re.match(r"^(\d+)\s*([A-Z]+)$", s)
    if not m:
        return None, None, None
    a_str, elem = m.group(1), m.group(2)
    try:
        A = int(a_str)
    except ValueError:
        return None, None, None
    if elem in ("NN", "N"):
        return None, None, None  # neutron
    Z = _ELEMENT_Z.get(elem)
    if Z is None:
        return None, None, None
    return A, elem, Z


def _parse_spin_parity(jpi_raw: str):
    """
    Parse Jpi field from ENSDF level record (cols 22-39).
    Examples: '3-', '7/2+', '(5/2+)', '1/2', '0+'
    Returns (spin_float, parity_int_or_None, tentative_bool).
    parity=None if no +/- found.
    tentative=True if original had parentheses.
    """
    if not isinstance(jpi_raw, str):
        return None, None, False
    s = jpi_raw.strip()
    if not s:
        return None, None, False

    tentative = bool(re.search(r"[()]", s))
    s_clean = re.sub(r"[()]", "", s).strip()

    # Take first token (before space or comma)
    token = re.split(r"[\s,]", s_clean)[0].strip()
    if not token:
        return None, None, tentative

    # Match: optional sign prefix, then spin, then optional sign suffix
    # Patterns: '3-', '7/2+', '0+', '1/2'
    m = re.match(r"^([+-]?)(\d+(?:/\d+)?)([+-]?)$", token)
    if not m:
        return None, None, tentative

    sign_pre = m.group(1)
    spin_str = m.group(2)
    sign_post = m.group(3)

    # Parse spin
    if "/" in spin_str:
        parts = spin_str.split("/")
        try:
            spin = float(parts[0]) / float(parts[1])
        except (ValueError, ZeroDivisionError):
            return None, None, tentative
    else:
        try:
            spin = float(spin_str)
        except ValueError:
            return None, None, tentative

    # Parity: prefer suffix sign, else prefix sign
    parity_char = sign_post or sign_pre
    if parity_char == "+":
        parity = 1
    elif parity_char == "-":
        parity = -1
    else:
        parity = None

    return spin, parity, tentative


_RE_MOMM1 = re.compile(r"MOMM1\s*=\s*([+-]?\d+\.?\d*(?:[Ee][+-]?\d+)?)\s*(\d+)?")
_RE_MOME2 = re.compile(r"MOME2\s*=\s*([+-]?\d+\.?\d*(?:[Ee][+-]?\d+)?)\s*(\d+)?")


def _parse_moment(line: str, pattern):
    """Extract moment value from line using compiled regex pattern."""
    m = pattern.search(line)
    if m:
        try:
            return float(m.group(1))
        except ValueError:
            pass
    return None


def _is_comment_continuation(col6: str, col7: str) -> bool:
    """
    ENSDF column layout (1-based col numbers, 0-based Python indices):
      cols 1-5  (idx 0-4): NUCID
      col  6    (idx 5)  : blank=primary, digit/letter=continuation flag
      col  7    (idx 6)  : blank (or continuation type letter for comments)
      col  8    (idx 7)  : record type (L, G, B, E, A, N, P, ...)
      cols 9-80 (idx 8+) : data

    Comment/doc records: col7 (idx 6) is 'c', 'C', 'd', 'D', 't', 'T', etc.
    (The continuation flag in col6 may be blank, digit, or letter.)
    """
    return col7.lower() in ("c", "d", "t", "h")


# ---------------------------------------------------------------------------
# Per-file ENSDF parser
# ---------------------------------------------------------------------------

def parse_ensdf_file(filepath: Path) -> list:
    """
    Parse one ENSDF file (one mass chain A).
    Returns list of dicts: {A, Z, N, element, spin_raw, SPIN, PARITY, tentative, MM, QM, source}
    Only entries where at least one of MM, QM is non-None.
    """
    results = {}  # key=(nucid_str) -> dict; overwrite if ADOPTED LEVELS found

    try:
        with open(filepath, encoding="latin-1") as fh:
            lines = fh.readlines()
    except Exception as e:
        logger.warning(f"Cannot read {filepath.name}: {e}")
        return []

    # State machine: find ADOPTED LEVELS datasets
    # An ENSDF file is divided into datasets separated by blank lines or new dataset headers.
    # Dataset header format: cols 1-5 NUCID, col 6 blank, cols 7-8 blank, rest = dataset name (cols 9+).
    # We only process ADOPTED LEVELS datasets.

    i = 0
    n_lines = len(lines)

    while i < n_lines:
        line = lines[i]

        # Check for ADOPTED LEVELS dataset header
        # Header lines: col6=' ', col7=' ', rest contains 'ADOPTED LEVELS'
        if len(line) >= 40 and line[5] == ' ' and line[6] == ' ' and "ADOPTED LEVELS" in line[9:]:
            nucid_raw = line[:5]
            A, elem, Z = _parse_nucid(nucid_raw)
            if A is None:
                i += 1
                continue

            # Parse this dataset
            entry = _parse_adopted_levels_dataset(lines, i, nucid_raw.strip(), A, elem, Z)
            if entry is not None and (entry["MM"] is not None or entry["QM"] is not None):
                key = nucid_raw.strip()
                results[key] = entry

        i += 1

    return list(results.values())


def _parse_adopted_levels_dataset(lines, start_idx, nucid_key, A, elem, Z):
    """
    Parse ADOPTED LEVELS dataset starting at line start_idx.
    Find ground state (energy == 0) L record and extract MOMM1/MOME2 from
    its continuation lines.

    Returns dict or None.
    """
    n_lines = len(lines)

    # The dataset ends when we see a blank line followed by a different dataset header,
    # or when the NUCID changes, or at end of file.
    # We scan lines that start with the same NUCID.

    gs_jpi_raw = None
    gs_spin = None
    gs_parity = None
    gs_tentative = False
    gs_mm = None
    gs_qm = None

    in_gs = False  # Are we currently in the ground state level's continuation block?

    i = start_idx + 1  # skip dataset header line itself

    while i < n_lines:
        line = lines[i]

        # End of dataset: blank line or different NUCID (that isn't a continuation)
        if len(line.rstrip('\n\r')) == 0:
            break  # blank line = dataset separator

        # Col 1-5: NUCID
        line_nucid = line[:5]

        # If NUCID doesn't match our target, it might be a new dataset -> stop
        if line_nucid.strip() != "" and line_nucid.strip().upper() != nucid_key.upper():
            # Could be continuation with numeric prefix in col 6 but same NUCID?
            # Actually ENSDF col 1-5 always contains the NUCID (padded with spaces).
            # Different NUCID = new dataset.
            break

        if len(line) < 7:
            i += 1
            continue

        # ENSDF column layout (0-based indices):
        #   idx 5  = col6: blank=primary, digit/letter=continuation flag
        #   idx 6  = col7: 'c'/'d'/'t'/'h' = comment; blank = data
        #   idx 7  = col8: record type character (L, G, B, E, A, N, P, Q, X ...)
        col6 = line[5]   # continuation flag
        col7 = line[6]   # comment flag or blank
        col8 = line[7]   # record type

        # Skip comment/documentation records (col7 = 'c','d','t','h' in any case)
        if _is_comment_continuation(col6, col7):
            i += 1
            continue
        # Skip cross-reference records (col8='X' when col6=' ')
        if col6 == ' ' and col8 == 'X':
            i += 1
            continue

        # PRIMARY L record: col6=' ', col7=' ', col8='L'
        if col6 == ' ' and col7 == ' ' and col8 == 'L':
            # Energy in cols 10-21 (0-indexed: 9-21)
            energy_str = line[9:21].strip() if len(line) > 21 else ""
            energy = _parse_energy(energy_str)

            if energy is not None and abs(energy) < 1e-6:
                in_gs = True
                # Jpi in cols 22-39 (0-indexed: 21-38) -- but ENSDF uses cols 22-39 for J
                # Actually: col22-39 = J field; but energy ends at col21, so:
                # ENSDF L record: E(cols9-19), DE(20-21), J(22-39), T(40-49), ...
                jpi_raw = line[21:39].strip() if len(line) > 39 else ""
                gs_jpi_raw = jpi_raw
                sp, pa, tent = _parse_spin_parity(jpi_raw)
                gs_spin = sp
                gs_parity = pa
                gs_tentative = tent
            else:
                in_gs = False

        # CONTINUATION L record: col6=digit/letter (not X), col7=' ', col8='L'
        elif col8 == 'L' and col7 == ' ' and col6 != ' ':
            if in_gs and col6.upper() not in ("X",):
                if "MOMM1" in line:
                    val = _parse_moment(line, _RE_MOMM1)
                    if val is not None:
                        gs_mm = val
                if "MOME2" in line:
                    val = _parse_moment(line, _RE_MOME2)
                    if val is not None:
                        gs_qm = val

        i += 1

    if gs_mm is None and gs_qm is None:
        return None

    N = A - Z
    return {
        "A": A, "Z": Z, "N": N, "element": elem,
        "spin_raw": gs_jpi_raw or "",
        "SPIN": gs_spin,
        "PARITY": gs_parity,
        "tentative": gs_tentative,
        "MM": gs_mm,
        "QM": gs_qm,
        "source": "ENSDF_ADOPTED",
    }


def _parse_energy(energy_str: str):
    """
    Parse level energy from ENSDF cols 10-21.
    May contain 'AP', 'SY', '?', 'X', 'W' markers -> return None.
    Pure numeric (possibly with decimal) -> return float.
    Special: blank or '0.0' etc.
    """
    s = energy_str.strip()
    if not s:
        return 0.0  # blank energy in first L record = ground state (assumed)
    # Remove trailing uncertainty markers that are purely letters appended after digits
    # e.g. '0.0' '0' '10.5+X' 'AP 0' -> try to parse numeric part
    # Reject if contains 'AP', 'SY', '?'
    if any(marker in s.upper() for marker in ("AP", "SY", "?", "X+", "X-")):
        return None
    # Remove letters that are uncertainty flags (e.g., '+X' at end)
    s_clean = re.sub(r"[A-WYZa-wyz]", "", s).strip()
    if not s_clean:
        return None
    try:
        return float(s_clean)
    except ValueError:
        return None


# ---------------------------------------------------------------------------
# Load nuc_v2 for overlap check
# ---------------------------------------------------------------------------

def load_nucv2_keys(path: Path):
    """
    Load nuc_v2.txt, return set of (Z, A) tuples and DataFrame.
    """
    import pandas as pd
    df = pd.read_csv(path, sep="\t", encoding="utf-8", on_bad_lines="skip")
    df.columns = [c.strip() for c in df.columns]
    df["A"] = pd.to_numeric(df["A"], errors="coerce")
    df["Z"] = pd.to_numeric(df["Z"], errors="coerce")
    df = df[df["A"].notna() & df["Z"].notna()].copy()
    keys = set(zip(df["Z"].astype(int), df["A"].astype(int)))
    return keys, df


# ---------------------------------------------------------------------------
# Nucleus type classification
# ---------------------------------------------------------------------------

def nucleus_type(Z: int, N: int) -> str:
    z_odd = Z % 2 == 1
    n_odd = N % 2 == 1
    if z_odd and n_odd:
        return "odd-odd"
    elif z_odd or n_odd:
        return "odd-A"
    else:
        return "even-even"


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    import pandas as pd

    logger.info(f"ENSDF dir: {ENSDF_DIR}")
    logger.info(f"nuc_v2: {NUC_V2_PATH}")
    logger.info(f"Output: {OUTPUT_CSV}")

    if not ENSDF_DIR.exists():
        logger.error(f"ENSDF directory not found: {ENSDF_DIR}")
        sys.exit(1)

    # Load nuc_v2 keys
    if NUC_V2_PATH.exists():
        nucv2_keys, nucv2_df = load_nucv2_keys(NUC_V2_PATH)
        logger.info(f"nuc_v2 loaded: {len(nucv2_keys)} unique (Z,A) pairs")
    else:
        nucv2_keys = set()
        logger.warning("nuc_v2.txt not found; in_nucv2 will be False for all")

    # Gather all ENSDF files
    ensdf_files = sorted(ENSDF_DIR.glob("ensdf.*"))
    logger.info(f"Found {len(ensdf_files)} ENSDF files")

    all_records = []
    for filepath in ensdf_files:
        records = parse_ensdf_file(filepath)
        all_records.extend(records)

    logger.info(f"Total extracted records (MM or QM non-null): {len(all_records)}")

    if not all_records:
        logger.error("No records extracted. Check ENSDF directory and format.")
        sys.exit(1)

    # Build DataFrame
    df = pd.DataFrame(all_records)
    df = df.sort_values(["Z", "A"]).reset_index(drop=True)

    # Add derived columns
    df["in_nucv2"] = df.apply(
        lambda r: (int(r["Z"]), int(r["A"])) in nucv2_keys, axis=1
    )
    df["nucleus_type"] = df.apply(
        lambda r: nucleus_type(int(r["Z"]), int(r["N"])), axis=1
    )

    # Deduplicate: same (Z, A) -> keep first (already ADOPTED LEVELS preferred by parser)
    before_dedup = len(df)
    df = df.drop_duplicates(subset=["Z", "A"], keep="first")
    logger.info(f"After dedup (Z,A): {len(df)} (removed {before_dedup - len(df)} duplicates)")

    # Column order
    cols = ["z", "A", "N", "element", "spin_raw", "SPIN", "PARITY", "tentative",
            "MM", "QM", "in_nucv2", "nucleus_type", "source"]
    df = df.rename(columns={"Z": "z"})
    # Ensure all columns exist
    for c in cols:
        if c not in df.columns:
            df[c] = None
    df = df[cols]

    # Save
    OUTPUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_CSV, index=False, encoding="utf-8")
    logger.info(f"Saved: {OUTPUT_CSV}  ({len(df)} rows)")

    # ---------------------------------------------------------------------------
    # Report
    # ---------------------------------------------------------------------------
    print("\n" + "="*60)
    print("ENSDF EXTRACTION REPORT")
    print("="*60)
    print(f"Total records (MM or QM): {len(df)}")
    print(f"  MM non-null: {df['MM'].notna().sum()}")
    print(f"  QM non-null: {df['QM'].notna().sum()}")
    print(f"  Both MM+QM:  {(df['MM'].notna() & df['QM'].notna()).sum()}")
    print(f"  tentative:   {df['tentative'].sum()}")
    print()

    # By nucleus type
    for ntype in ["odd-odd", "odd-A", "even-even"]:
        sub = df[df["nucleus_type"] == ntype]
        sub_mm = sub["MM"].notna().sum()
        sub_qm = sub["QM"].notna().sum()
        in_nv2 = (sub["in_nucv2"] & sub["MM"].notna()).sum()
        out_nv2 = (~sub["in_nucv2"] & sub["MM"].notna()).sum()
        print(f"  {ntype:12s}: total={len(sub):4d}  MM={sub_mm:4d}  QM={sub_qm:4d}"
              f"  MM-in-nucv2={in_nv2}  MM-out-nucv2={out_nv2}")

    print()
    # A>=150 sub-counts
    heavy = df[df["A"] >= 150]
    for ntype in ["odd-odd", "odd-A", "even-even"]:
        sub = heavy[heavy["nucleus_type"] == ntype]
        sub_mm = sub["MM"].notna().sum()
        sub_qm = sub["QM"].notna().sum()
        in_nv2 = (sub["in_nucv2"] & sub["MM"].notna()).sum()
        out_nv2 = (~sub["in_nucv2"] & sub["MM"].notna()).sum()
        print(f"  A>=150 {ntype:12s}: total={len(sub):4d}  MM={sub_mm:4d}  QM={sub_qm:4d}"
              f"  MM-in-nucv2={in_nv2}  MM-out-nucv2={out_nv2}")

    print()
    print("SPOT-CHECK (known nuclei):")
    spot = [("160TB", 65, 160), ("165HO", 67, 165), ("175LU", 71, 175)]
    for name, z, a in spot:
        row = df[(df["z"] == z) & (df["A"] == a)]
        if len(row) > 0:
            r = row.iloc[0]
            print(f"  {name}: MM={r['MM']}  QM={r['QM']}  spin_raw={r['spin_raw']}"
                  f"  in_nucv2={r['in_nucv2']}")
        else:
            print(f"  {name}: NOT FOUND in output")

    print("="*60)
    return df


if __name__ == "__main__":
    main()
