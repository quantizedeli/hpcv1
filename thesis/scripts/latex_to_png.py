"""
LaTeX formul -> PNG render (matplotlib mathtext).
Word'e embedding icin transparent background, yuksek DPI.
"""

import hashlib
import re
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt

mpl.rcParams.update({
    "mathtext.fontset": "cm",  # Computer Modern (LaTeX gibi)
    "mathtext.default": "regular",
})


LATEX_REPLACEMENTS = [
    (r"\\tfrac", r"\\frac"),       # tfrac yok
    (r"\\dfrac", r"\\frac"),       # dfrac yok
    (r"\\text\{([^}]+)\}", r"\\mathrm{\1}"),  # \text -> \mathrm
    (r"\\;|\\,|\\!|\\qquad", " "), # spacing artikleri (\quad korunur: substack'te kullanilir)
    (r"\\tag\{[^}]+\}", ""),       # tag silinir
    (r"\\notag", ""),
    (r"\\nonumber", ""),
    # NOT: r"\\\\" (newline) burada YOK -- substack icindeki \\ satirlarini korumak icin
    # \left( ve \right) basitlestirilir; \left\{ ve \right. substack icin KORUNUR
    (r"\\left\(", "("),
    (r"\\right\)", ")"),
    (r"\\left\[", "["),
    (r"\\right\]", "]"),
    (r"\\boldmath", ""),
    (r"\\mathbf\{([^}]+)\}", r"\1"),  # bold simplify
]


def _cases_to_substack(s: str) -> str:
    r"""Convert \begin{cases}...\end{cases} to \left\{\substack{...}\right.

    matplotlib mathtext does not support LaTeX environments, so we convert the
    piecewise notation to a substack form that mathtext can parse.
    Example:
      \begin{cases} a & b \\ c & d \end{cases}
      -> \left\{\substack{a \quad b \\ c \quad d}\right.
    """
    import re as _re
    pattern = r"\\begin\{cases\}(.*?)\\end\{cases\}"

    def _replacer(m):
        inner = m.group(1).strip()
        # Split rows on \\ (two backslashes) — in the string these are literal \\
        rows = _re.split(r"\s*\\\\\s*", inner)
        new_rows = []
        for row in rows:
            row = row.strip()
            if not row:
                continue
            # Replace & (column separator) with \quad so both columns are visible
            row = _re.sub(r"\s*&\s*", r" \\quad ", row)
            new_rows.append(row)
        # Join rows back with \\ for substack
        inner_new = r" \\ ".join(new_rows)
        return r"\left\{\substack{" + inner_new + r"}\right."

    return _re.sub(pattern, _replacer, s, flags=_re.DOTALL)


def normalize_latex(formula: str) -> str:
    """matplotlib mathtext uyumlu hale getir."""
    s = formula.strip()
    # Strip $$ ... $$ or $ ... $ delimiters
    s = re.sub(r"^\$+\s*|\s*\$+$", "", s)
    # BUG-139 FIX: \begin{cases}...\end{cases} mathtext'te desteklenmiyor;
    # substack formuna donustur (ornek: \left\{\substack{...}\right.)
    s = _cases_to_substack(s)
    for pattern, replacement in LATEX_REPLACEMENTS:
        s = re.sub(pattern, replacement, s)
    return s.strip()


def extract_tag(formula: str) -> str:
    """\tag{X.Y} icinden numarayi cek."""
    m = re.search(r"\\tag\{([^}]+)\}", formula)
    if m:
        return m.group(1)
    return ""


def formula_to_png(formula: str, out_dir: Path, font_size: int = 14, dpi: int = 300):
    """Single formula -> PNG. Returns (png_path, tag, fingerprint)."""
    out_dir.mkdir(parents=True, exist_ok=True)
    raw = formula
    tag = extract_tag(raw)
    norm = normalize_latex(raw)
    fingerprint = hashlib.md5(norm.encode("utf-8")).hexdigest()[:10]
    fname = f"eq_{fingerprint}.png"
    out_path = out_dir / fname
    if out_path.exists():
        return out_path, tag, fingerprint

    # Estimate figure width from formula length (rough)
    width = max(4, min(14, 0.10 * len(norm)))
    height = 0.9
    fig, ax = plt.subplots(figsize=(width, height))
    # Wrap in $...$
    try:
        ax.text(0.5, 0.5, f"${norm}$", ha="center", va="center",
                fontsize=font_size, transform=ax.transAxes)
    except Exception as e:
        # Fallback: plain text
        ax.text(0.5, 0.5, norm, ha="center", va="center",
                fontsize=font_size - 2, family="serif", style="italic")
        print(f"  WARN render fallback: {e}")
    ax.axis("off")
    plt.savefig(out_path, dpi=dpi, bbox_inches="tight", transparent=True,
                pad_inches=0.1)
    plt.close()
    return out_path, tag, fingerprint


if __name__ == "__main__":
    # Test cases
    out = Path("test_formulas")
    tests = [
        r"$$\mu_s(j = l + \tfrac{1}{2}) = (j - \tfrac{1}{2}) g_l + \tfrac{1}{2} g_s \tag{3.10}$$",
        r"$$Q_0 = \frac{3}{\sqrt{5\pi}} Z R^2 \beta_2 \tag{3.9}$$",
        r"$$V_{WS}(r) = \frac{-V_0}{1 + \exp\!\left(\dfrac{r - R}{a}\right)} \tag{3.12}$$",
        r"$$\Delta(Z,N) = \tfrac{1}{2} \left[BE(Z, N+1) + BE(Z, N-1) - 2 \cdot BE(Z,N) \right] \tag{3.14}$$",
        # BUG-139: \begin{cases} formulleri
        (r"$$" + r"\delta(A,Z) = \begin{cases}" +
         r" +a_p / A^{1/2} & \text{cift-cift} \\" +
         r" 0 & \text{tek-A} \\" +
         r" -a_p / A^{1/2} & \text{tek-tek}" +
         r" \end{cases} \tag{3.2}$$"),
        (r"$$" + r"\chi_{magic}(Z,N) = \begin{cases}" +
         r" 1, & Z \in \mathcal{M} \vee N \in \mathcal{M} \\" +
         r" 0, & \text{aksi halde}" +
         r" \end{cases} \tag{3.6}$$"),
        (r"$$" + r"L_\delta(y, \hat y) = \begin{cases}" +
         r" \tfrac{1}{2}(y - \hat y)^2 & |y - \hat y| \leq \delta \\" +
         r" \delta |y - \hat y| - \tfrac{1}{2}\delta^2 & \text{aksi halde}" +
         r" \end{cases} \tag{3.36}$$"),
    ]
    for f in tests:
        p, tag, fp = formula_to_png(f, out)
        print(f"OK [{tag or '-'}] {p.name} ({p.stat().st_size/1024:.1f} KB)")
