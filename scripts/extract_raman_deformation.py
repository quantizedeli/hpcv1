"""
extract_raman_deformation.py
Extract Table I deformation data (beta2, Q0) from Raman et al. 2001 PDF.
Scope: even-even nuclei Z=58-96, A=140-250 (rare-earth + actinide region).

Usage:
    python scripts/extract_raman_deformation.py

Output:
    docs/research/raman_deformation.csv

Column layout (from x-coordinate analysis):
    x~100: Nuclide (ElementN format, e.g. Sm90 = Z=62 N=90 A=152)
    x~134: E(level) keV
    x~191: B(E2) e2b2
    x~237: tau (ps)
    x~287: beta (fl) = beta2
    x~337: beta/beta_sp
    x~383: Q0(b)
    x~428: EWSR I (%)
    x~474: EWSR II (%)

Each data value is followed by its uncertainty (next word); we take only the value.
"""

import pathlib
import csv
import re
import sys

try:
    import pdfplumber
except ImportError:
    print("ERROR: pdfplumber not installed. Run: pip install pdfplumber")
    sys.exit(1)

# ---------------------------------------------------------------------------
# Element symbol -> Z mapping
# ---------------------------------------------------------------------------
ELEMENT_Z = {
    'H': 1, 'He': 2, 'Li': 3, 'Be': 4, 'B': 5, 'C': 6, 'N': 7, 'O': 8,
    'F': 9, 'Ne': 10, 'Na': 11, 'Mg': 12, 'Al': 13, 'Si': 14, 'P': 15,
    'S': 16, 'Cl': 17, 'Ar': 18, 'K': 19, 'Ca': 20, 'Sc': 21, 'Ti': 22,
    'V': 23, 'Cr': 24, 'Mn': 25, 'Fe': 26, 'Co': 27, 'Ni': 28, 'Cu': 29,
    'Zn': 30, 'Ga': 31, 'Ge': 32, 'As': 33, 'Se': 34, 'Br': 35, 'Kr': 36,
    'Rb': 37, 'Sr': 38, 'Y': 39, 'Zr': 40, 'Nb': 41, 'Mo': 42, 'Tc': 43,
    'Ru': 44, 'Rh': 45, 'Pd': 46, 'Ag': 47, 'Cd': 48, 'In': 49, 'Sn': 50,
    'Sb': 51, 'Te': 52, 'I': 53, 'Xe': 54, 'Cs': 55, 'Ba': 56, 'La': 57,
    'Ce': 58, 'Pr': 59, 'Nd': 60, 'Pm': 61, 'Sm': 62, 'Eu': 63, 'Gd': 64,
    'Tb': 65, 'Dy': 66, 'Ho': 67, 'Er': 68, 'Tm': 69, 'Yb': 70, 'Lu': 71,
    'Hf': 72, 'Ta': 73, 'W': 74, 'Re': 75, 'Os': 76, 'Ir': 77, 'Pt': 78,
    'Au': 79, 'Hg': 80, 'Tl': 81, 'Pb': 82, 'Bi': 83, 'Po': 84, 'At': 85,
    'Rn': 86, 'Fr': 87, 'Ra': 88, 'Ac': 89, 'Th': 90, 'Pa': 91, 'U': 92,
    'Np': 93, 'Pu': 94, 'Am': 95, 'Cm': 96, 'Bk': 97, 'Cf': 98,
}

# Nuclide pattern: ElementSymbol + NeutronNumber (as used in Raman Table I)
# e.g. Sm90, Gd96, U146, Nd90
NUCLIDE_PAT = re.compile(r'^([A-Z][a-z]?)(\d+)$')

# Column x-ranges (center +/- tolerance) derived from header word analysis
# Using generous windows since exact x varies slightly page-to-page
COL_RANGES = {
    'nuclide': (88, 132),    # x 88-132
    'E_keV':   (132, 185),   # x 132-185
    'BE2':     (185, 230),   # x 185-230
    'tau':     (230, 280),   # x 230-280
    'beta2':   (280, 330),   # x 280-330
    'beta_sp': (330, 375),   # x 330-375
    'Q0':      (375, 420),   # x 375-420
    'EWSR1':   (420, 465),   # x 420-465
    'EWSR2':   (465, 510),   # x 465-510
}

def in_col(x, col_name):
    lo, hi = COL_RANGES[col_name]
    return lo <= x <= hi

def parse_float(s):
    """Parse float, return None on failure."""
    try:
        return float(s)
    except (ValueError, TypeError):
        return None

def extract_table_rows(pdf_path, page_start, page_end, z_min=58, z_max=96, a_min=140, a_max=250):
    """
    Extract Table I rows from given page range (0-indexed).
    Returns list of dicts.
    """
    records = []

    with pdfplumber.open(pdf_path) as pdf:
        for page_idx in range(page_start, page_end + 1):
            if page_idx >= len(pdf.pages):
                break
            page = pdf.pages[page_idx]
            words = page.extract_words()

            # Group words by y-coordinate (row clustering)
            # Tolerance: 3 points
            rows_by_y = {}
            for w in words:
                y_key = round(w['top'] / 3) * 3  # bucket to nearest 3pt
                if y_key not in rows_by_y:
                    rows_by_y[y_key] = []
                rows_by_y[y_key].append(w)

            # Sort rows by y
            for y_key in sorted(rows_by_y.keys()):
                row_words = sorted(rows_by_y[y_key], key=lambda w: w['x0'])

                # Find nuclide word in this row
                nuclide_word = None
                for w in row_words:
                    if in_col(w['x0'], 'nuclide'):
                        m = NUCLIDE_PAT.match(w['text'])
                        if m:
                            nuclide_word = (w['text'], m)
                            break

                if nuclide_word is None:
                    continue

                text, m = nuclide_word
                elem = m.group(1)
                neutron = int(m.group(2))

                if elem not in ELEMENT_Z:
                    continue

                Z = ELEMENT_Z[elem]
                N = neutron
                A = Z + N

                # Filter by scope
                if not (z_min <= Z <= z_max and a_min <= A <= a_max):
                    continue

                # Assign values by x-column
                # Each value word is typically followed by uncertainty word
                # We take only the value (skip uncertainty)
                col_vals = {
                    'E_keV': None, 'BE2': None, 'tau': None,
                    'beta2': None, 'beta_sp': None, 'Q0': None,
                    'EWSR1': None, 'EWSR2': None
                }

                # Track which column we already assigned to avoid double-assign
                col_filled = {k: False for k in col_vals}

                for w in row_words:
                    x = w['x0']
                    val = parse_float(w['text'])
                    if val is None:
                        continue

                    for col in col_vals:
                        if col == 'nuclide':
                            continue
                        lo, hi = COL_RANGES[col]
                        if lo <= x <= hi and not col_filled[col]:
                            col_vals[col] = val
                            col_filled[col] = True
                            break

                # Only record if we have at least beta2 or Q0
                if col_vals['beta2'] is None and col_vals['Q0'] is None:
                    continue

                records.append({
                    'Z': Z,
                    'A': A,
                    'N': N,
                    'element': elem,
                    'E2_keV': col_vals['E_keV'],
                    'BE2_e2b2': col_vals['BE2'],
                    'beta2': col_vals['beta2'],
                    'Q0_b': col_vals['Q0'],
                    'source': 'Raman2001',
                })

    return records


def spot_check(records):
    """
    Verify 7 anchor nuclei against known values.
    Returns list of (label, expected, extracted, status) tuples.
    """
    # (Z, A): (label, expected_beta2, tolerance)
    anchors = {
        (62, 152): ('152Sm', 0.306, 0.02),
        (62, 154): ('154Sm', 0.341, 0.02),
        (64, 160): ('160Gd', 0.353, 0.02),
        (68, 166): ('166Er', 0.342, 0.02),
        (92, 238): ('238U',  0.286, 0.02),
        (90, 232): ('232Th', 0.261, 0.02),
        (60, 150): ('150Nd', 0.285, 0.02),
    }

    rec_map = {(r['Z'], r['A']): r for r in records}
    results = []
    all_pass = True

    for (z, a), (label, expected, tol) in anchors.items():
        rec = rec_map.get((z, a))
        if rec is None:
            results.append((label, expected, None, 'MISSING'))
            all_pass = False
        else:
            got = rec['beta2']
            if got is None:
                results.append((label, expected, None, 'NO_BETA2'))
                all_pass = False
            else:
                diff = abs(got - expected)
                status = 'PASS' if diff <= tol else 'FAIL'
                if status == 'FAIL':
                    all_pass = False
                results.append((label, expected, got, f'{status} (diff={diff:.4f})'))

    return results, all_pass


def main():
    project_root = pathlib.Path(__file__).resolve().parent.parent
    pdf_path = project_root / 'docs' / 'research' / 'raman2001.pdf'
    out_csv = project_root / 'docs' / 'research' / 'raman_deformation.csv'

    if not pdf_path.exists():
        print(f'ERROR: PDF not found at {pdf_path}')
        sys.exit(1)

    print(f'Reading: {pdf_path}')
    print('Extracting Table I (pages 39-50, Z=58-96, A=140-250)...')

    # Table I: pages index 38-49 (1-indexed: 39-50), Table II starts at page 51 (index 50)
    records = extract_table_rows(pdf_path, page_start=38, page_end=49,
                                  z_min=58, z_max=96, a_min=140, a_max=250)

    print(f'  Extracted {len(records)} records with beta2 or Q0 data.')

    # Spot check BEFORE writing CSV
    print()
    print('=== SPOT CHECK (7 anchors) ===')
    check_results, all_pass = spot_check(records)
    for label, expected, got, status in check_results:
        got_str = f'{got:.4f}' if got is not None else 'None'
        print(f'  {label:8s}: expected={expected:.3f}, extracted={got_str}  -> {status}')

    print()
    if not all_pass:
        print('SPOT CHECK FAILED -- extraction unreliable, column alignment problem.')
        print('CSV NOT written. Aborting.')
        sys.exit(2)

    print('SPOT CHECK PASSED -- all 7 anchors within tolerance.')
    print()

    # Write CSV
    fieldnames = ['Z', 'A', 'N', 'element', 'E2_keV', 'BE2_e2b2', 'beta2', 'Q0_b', 'source']
    # Sort by Z then A
    records_sorted = sorted(records, key=lambda r: (r['Z'], r['A']))

    with open(out_csv, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records_sorted)

    print(f'Written: {out_csv}')
    print(f'  Total rows: {len(records_sorted)}')

    # Summary by element
    from collections import Counter
    elem_counts = Counter(r['element'] for r in records_sorted)
    print('  Per-element counts:')
    for el, cnt in sorted(elem_counts.items(), key=lambda x: ELEMENT_Z.get(x[0], 999)):
        Z = ELEMENT_Z.get(el, '?')
        print(f'    Z={Z:3} {el:3}: {cnt} nuclei')

    return records_sorted


if __name__ == '__main__':
    main()
