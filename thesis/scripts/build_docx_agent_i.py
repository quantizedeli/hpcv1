# -*- coding: utf-8 -*-
"""
Agent I - DOCX builder (python-docx fallback)
Birlestirilen siralama:
  Ozet TR -> Abstract EN -> Icindekiler placeholder ->
  Bolum 1..7 -> Kaynakca -> Ekler

SAU formati:
  Times New Roman 12pt, satir araligi 1.5,
  Kenar bosluklari: sol 4 / sag 2.5 / ust 3.5 / alt 2.5 cm.
"""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path

try:
    from docx import Document
    from docx.shared import Pt, Cm, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
except Exception as exc:  # pragma: no cover
    print("[ERR] python-docx import failed:", exc)
    sys.exit(2)


PROJECT = Path(r"c:/Users/Hakan Yakut/Desktop/ahmet/nucdatav2-truba")
THESIS = PROJECT / "thesis"
OUT_DIR = THESIS / "output"
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_FILE = OUT_DIR / "tez-draft-20260521.docx"

# Template (optional) -- TR character "u" with umlaut in folder name
TEMPLATE = PROJECT / "saü tez format" / "sau-lisansustu-tez-sablonu_-_yeni1__1___1_2__1_1.docx"

# Merge order matches user spec
SECTIONS = [
    ("OZET", "07-ozet-tr.md"),
    ("ABSTRACT", "08-abstract-en.md"),
    ("ICINDEKILER", None),  # placeholder page
    ("BOLUM 1 - GIRIS", "01-giris.md"),
    ("BOLUM 2 - LITERATUR INCELEMESI", "02-literatur-incelemesi-v2.md"),
    ("BOLUM 3 - YONTEM", "03-yontem.md"),
    ("BOLUM 4 - UYGULAMA", "04-uygulama.md"),
    ("BOLUM 5 - BULGULAR", "05-bulgular.md"),
    ("BOLUM 6 - TARTISMA", "06-tartisma.md"),
    ("BOLUM 7 - SONUC", "07-sonuc.md"),
    ("KAYNAKCA", "08-kaynakca.md"),
    ("EKLER", "09-ekler.md"),
]


# --------------------------------------------------------------- helpers
def set_page(section, top=3.5, bottom=2.5, left=4.0, right=2.5):
    section.top_margin = Cm(top)
    section.bottom_margin = Cm(bottom)
    section.left_margin = Cm(left)
    section.right_margin = Cm(right)


def apply_default_style(doc):
    """SAU normal style: Times New Roman 12pt, 1.5 line spacing."""
    style = doc.styles["Normal"]
    font = style.font
    font.name = "Times New Roman"
    font.size = Pt(12)
    # East-Asian font name override
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    rfonts.set(qn("w:ascii"), "Times New Roman")
    rfonts.set(qn("w:hAnsi"), "Times New Roman")
    rfonts.set(qn("w:cs"), "Times New Roman")

    pf = style.paragraph_format
    pf.line_spacing = 1.5
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.space_after = Pt(6)
    pf.space_before = Pt(0)

    # Heading styles -- Times New Roman, bold
    for name, sz in (("Heading 1", 16), ("Heading 2", 14),
                     ("Heading 3", 13), ("Heading 4", 12)):
        try:
            st = doc.styles[name]
            st.font.name = "Times New Roman"
            st.font.size = Pt(sz)
            st.font.bold = True
            st.font.color.rgb = RGBColor(0, 0, 0)
            st_pf = st.paragraph_format
            st_pf.line_spacing = 1.5
            st_pf.space_before = Pt(12)
            st_pf.space_after = Pt(6)
        except KeyError:
            pass


def add_pagebreak(doc):
    p = doc.add_paragraph()
    run = p.add_run()
    br = OxmlElement("w:br")
    br.set(qn("w:type"), "page")
    run._r.append(br)


# Inline regex: bold **x**, italic *x*, code `x`, links [text](url)
INLINE_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
INLINE_BOLD_RE = re.compile(r"\*\*([^*]+)\*\*")
INLINE_ITAL_RE = re.compile(r"(?<!\*)\*([^*\n]+)\*(?!\*)")
INLINE_CODE_RE = re.compile(r"`([^`]+)`")


def add_runs(paragraph, text):
    """Tokenize markdown inline syntax into python-docx runs."""
    # Strip links: keep visible text only
    text = INLINE_LINK_RE.sub(r"\1", text)

    # Simple state machine using a token list
    tokens = []  # list[(kind, text)]
    pos = 0
    pattern = re.compile(
        r"(\*\*[^*]+\*\*)|(`[^`]+`)|(\*[^*\n]+\*)"
    )
    for m in pattern.finditer(text):
        if m.start() > pos:
            tokens.append(("plain", text[pos:m.start()]))
        match = m.group(0)
        if match.startswith("**"):
            tokens.append(("bold", match[2:-2]))
        elif match.startswith("`"):
            tokens.append(("code", match[1:-1]))
        else:
            tokens.append(("italic", match[1:-1]))
        pos = m.end()
    if pos < len(text):
        tokens.append(("plain", text[pos:]))
    if not tokens:
        tokens = [("plain", text)]

    for kind, txt in tokens:
        run = paragraph.add_run(txt)
        if kind == "bold":
            run.bold = True
        elif kind == "italic":
            run.italic = True
        elif kind == "code":
            run.font.name = "Consolas"
            run.font.size = Pt(10)


def render_markdown(doc, md_text, section_title):
    """Append markdown content to doc.

    Supports: ATX headings, paragraphs, lists, code blocks, blockquotes,
    tables (rudimentary), hr.
    """
    lines = md_text.splitlines()
    i = 0
    in_code = False
    code_buf: list[str] = []
    table_buf: list[list[str]] = []

    def flush_table():
        nonlocal table_buf
        if not table_buf:
            return
        # Filter header separator rows like |---|---|
        clean = [r for r in table_buf
                 if not re.match(r"^\s*\|?[\s\-:|]+\|?\s*$", "|".join(r))]
        if not clean:
            table_buf = []
            return
        ncols = max(len(r) for r in clean)
        tbl = doc.add_table(rows=len(clean), cols=ncols)
        tbl.style = "Table Grid"
        for r_idx, row in enumerate(clean):
            for c_idx in range(ncols):
                cell_text = row[c_idx] if c_idx < len(row) else ""
                cell = tbl.cell(r_idx, c_idx)
                cell.text = ""
                p = cell.paragraphs[0]
                add_runs(p, cell_text.strip())
                if r_idx == 0:
                    for run in p.runs:
                        run.bold = True
        table_buf = []

    while i < len(lines):
        line = lines[i]

        # Code fences
        if line.strip().startswith("```"):
            if in_code:
                # close
                p = doc.add_paragraph()
                run = p.add_run("\n".join(code_buf))
                run.font.name = "Consolas"
                run.font.size = Pt(10)
                code_buf = []
                in_code = False
            else:
                flush_table()
                in_code = True
            i += 1
            continue
        if in_code:
            code_buf.append(line)
            i += 1
            continue

        # Tables (very simple: line starts with |)
        if line.lstrip().startswith("|") and "|" in line.lstrip()[1:]:
            parts = [c.strip() for c in line.strip().strip("|").split("|")]
            table_buf.append(parts)
            i += 1
            continue
        else:
            if table_buf:
                flush_table()

        stripped = line.strip()

        # Blank line
        if not stripped:
            i += 1
            continue

        # Horizontal rule
        if re.match(r"^[-*_]{3,}$", stripped):
            doc.add_paragraph("_" * 30).alignment = WD_ALIGN_PARAGRAPH.CENTER
            i += 1
            continue

        # ATX heading
        m = re.match(r"^(#{1,6})\s+(.*)$", stripped)
        if m:
            level = min(len(m.group(1)), 4)
            text = m.group(2).strip()
            text = re.sub(r"\s*#+\s*$", "", text)
            p = doc.add_heading(level=level)
            add_runs(p, text)
            i += 1
            continue

        # Blockquote
        if stripped.startswith(">"):
            content = stripped.lstrip(">").strip()
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(1.0)
            add_runs(p, content)
            for r in p.runs:
                r.italic = True
            i += 1
            continue

        # Unordered list
        if re.match(r"^[-*+]\s+", stripped):
            try:
                p = doc.add_paragraph(style="List Bullet")
            except KeyError:
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Cm(1.0)
            add_runs(p, "• " + re.sub(r"^[-*+]\s+", "", stripped))
            i += 1
            continue

        # Ordered list
        if re.match(r"^\d+\.\s+", stripped):
            try:
                p = doc.add_paragraph(style="List Number")
            except KeyError:
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Cm(1.0)
            add_runs(p, stripped)
            i += 1
            continue

        # Default paragraph (collect continuation lines)
        buf = [stripped]
        j = i + 1
        while j < len(lines):
            nxt = lines[j].rstrip()
            if (not nxt.strip() or
                    nxt.lstrip().startswith("#") or
                    nxt.lstrip().startswith("```") or
                    nxt.lstrip().startswith(">") or
                    re.match(r"^[-*+]\s+", nxt.lstrip()) or
                    re.match(r"^\d+\.\s+", nxt.lstrip()) or
                    nxt.lstrip().startswith("|")):
                break
            buf.append(nxt.strip())
            j += 1
        para_text = " ".join(buf)
        p = doc.add_paragraph()
        p.paragraph_format.first_line_indent = Cm(1.25)
        add_runs(p, para_text)
        i = j

    flush_table()
    if code_buf:
        p = doc.add_paragraph()
        run = p.add_run("\n".join(code_buf))
        run.font.name = "Consolas"
        run.font.size = Pt(10)


# --------------------------------------------------------------- main
def main():
    print(f"[INFO] Output: {OUT_FILE}")
    use_template = TEMPLATE.exists()
    if use_template:
        try:
            doc = Document(str(TEMPLATE))
            # Clear template body (keep styles)
            body = doc.element.body
            for child in list(body):
                if child.tag.endswith("}sectPr"):
                    continue
                body.remove(child)
            print(f"[INFO] Loaded template: {TEMPLATE.name}")
        except Exception as exc:
            print(f"[WARN] Template load failed: {exc}; using blank doc")
            doc = Document()
            use_template = False
    else:
        print(f"[WARN] Template not found at {TEMPLATE}; using blank doc")
        doc = Document()

    apply_default_style(doc)
    for sec in doc.sections:
        set_page(sec)

    # Title page
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("YAPAY ZEKÂ DESTEKLİ NÜKLEER VERİ ANALİZİ")
    run.bold = True
    run.font.size = Pt(16)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Tek-Tek Çekirdekler için Manyetik ve Kuadrupol Moment Tahmini")
    run.italic = True
    run.font.size = Pt(14)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run("\nDoktora Tezi\n\nAhmet Kemal Acar\n\n2026 - Sakarya Üniversitesi").bold = True

    add_pagebreak(doc)

    for title, fname in SECTIONS:
        if fname is None:
            # ICINDEKILER placeholder
            doc.add_heading("İçindekiler", level=1)
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(
                "[Otomatik içindekiler -- Word: Başvurular > "
                "İçindekiler Tablosu üzerinden oluşturulacak]"
            )
            r.italic = True
            add_pagebreak(doc)
            continue

        path = THESIS / fname
        if not path.exists():
            print(f"[WARN] Missing: {path}")
            doc.add_heading(title, level=1)
            doc.add_paragraph(f"[Eksik dosya: {fname}]")
            add_pagebreak(doc)
            continue

        text = path.read_text(encoding="utf-8")
        # Convert "windows-1254" mojibake if any (no-op for utf-8)
        # Strip front-matter blockquote metadata starting with "> **Tez ..." is fine.

        # Force a top heading if file has no leading H1
        first_meaningful = next((l for l in text.splitlines() if l.strip()), "")
        if not first_meaningful.lstrip().startswith("#"):
            doc.add_heading(title, level=1)

        render_markdown(doc, text, title)
        add_pagebreak(doc)
        print(f"[OK] Appended {fname} ({len(text.splitlines())} lines)")

    doc.save(str(OUT_FILE))
    size_mb = OUT_FILE.stat().st_size / (1024 * 1024)
    print(f"[DONE] Wrote {OUT_FILE} ({size_mb:.2f} MB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
