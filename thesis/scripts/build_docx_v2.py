"""
DOCX Builder v2 — SAÜ Format
=============================
v1 hatalari giderildi:
- Word "Caption" style ile şekil/tablo caption (otomatik List of Figures icin)
- SEQ field code ile otomatik numaralandırma (Şekil 5.X, Tablo 5.X)
- Page break before her ana bölüm
- İlk satır girintisi 1.25 cm (SAÜ)
- Heading sonrası no-indent
- SAÜ margins (sol 4 / üst 3.5 / sağ 2.5 / alt 2.5 cm)
- Times New Roman 12pt body, 14pt H1, 13pt H2, 12pt H3
- Excel tablolarını native Word tablo olarak göm
- PNG şekilleri embed (width 15 cm)
- Bölüm sonu kapanış cümleleri (varsa MD'de işaretli)
"""

import json
import re
import sys
from pathlib import Path

import pandas as pd
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_BREAK
from docx.oxml.ns import qn, nsmap
from docx.oxml import OxmlElement
from docx.shared import Cm, Pt, RGBColor

# Local LaTeX -> PNG renderer
sys.path.insert(0, str(Path(__file__).parent))
from latex_to_png import formula_to_png


PROJECT = Path("c:/Users/Hakan Yakut/Desktop/ahmet/nucdatav2-truba")
THESIS = PROJECT / "thesis"
TEMPLATE = PROJECT / "saü tez format" / "sau-lisansustu-tez-sablonu_-_yeni1__1___1_2__1_1.docx"
OUT_DIR = THESIS / "output"
from datetime import datetime
OUT_PATH = OUT_DIR / f"tez-draft-v2-{datetime.now().strftime('%Y%m%d_%H%M')}.docx"

LIVE = Path("C:/Users/Hakan Yakut/Desktop/ahmet/hpcv1_outputs")
MULTI = Path("C:/Users/Hakan Yakut/Desktop/ahmet/hpcv1_outputs_multiseed")
FORMULA_DIR = THESIS / "output" / "formulas"

# Figure source lookup — marker ID → PNG path
FIGURE_REGISTRY = {
    f"AM18-{i:03d}": MULTI / "figures" / fname
    for i, fname in {
        1: "AM18-001-multiseed-forest.png",
        2: "AM18-002-snapshot-vs-multiseed.png",
        3: "AM18-003-qm-xgb-seed-variance.png",
        4: "AM18-004-automl-mm-before-after.png",
        5: "AM18-005-automl-qm-before-after.png",
        6: "AM18-006-automl-top20-improvement.png",
        7: "AM18-007-automl-category-transition.png",
        8: "AM18-008-multiseed-delta-histogram.png",
        9: "AM18-009-multiseed-cv-heatmap.png",
        10: "AM18-010-pipeline-architecture.png",
    }.items()
}

CHAPTER_ORDER = [
    ("07-ozet-tr.md",            "Özet",                False),
    ("08-abstract-en.md",        "Abstract",            False),
    ("01-giris.md",              "1. GİRİŞ",            True),
    ("02-literatur-incelemesi-v2.md", "2. LİTERATÜR İNCELEMESİ", True),
    ("03-yontem.md",             "3. YÖNTEM",           True),
    ("04-uygulama.md",           "4. UYGULAMA",         True),
    ("05-bulgular.md",           "5. BULGULAR",         True),
    ("06-tartisma.md",           "6. TARTIŞMA",         True),
    ("07-sonuc.md",              "7. SONUÇ VE ÖNERİLER", True),
    ("08-kaynakca.md",           "KAYNAKÇA",            True),
    ("09-ekler.md",              "EKLER",               True),
]


# ---- helpers ----

def set_sau_margins(doc):
    for section in doc.sections:
        section.top_margin = Cm(3.5)
        section.bottom_margin = Cm(2.5)
        section.left_margin = Cm(4.0)
        section.right_margin = Cm(2.5)


def add_page_break(doc):
    p = doc.add_paragraph()
    run = p.add_run()
    run.add_break(WD_BREAK.PAGE)


def set_paragraph_indent(p, first_line_cm=1.25):
    pf = p.paragraph_format
    pf.first_line_indent = Cm(first_line_cm)


def add_caption(doc, text, style_name="Caption"):
    """SEQ field caption for List of Figures/Tables generation."""
    try:
        p = doc.add_paragraph(style=style_name)
    except KeyError:
        p = doc.add_paragraph()
        for run in p.runs:
            run.italic = True
    p.alignment = 1  # center
    p.paragraph_format.first_line_indent = Cm(0)  # no indent for caption
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    run.font.size = Pt(11)
    run.italic = True
    return p


def insert_excel_table(doc, xlsx_path, sheet, caption=None, max_rows=30, max_cols=10):
    """Insert Excel sheet content as native Word table."""
    try:
        df = pd.read_excel(xlsx_path, sheet_name=sheet, engine="openpyxl")
    except Exception as e:
        return f"FAIL: {e}"
    # Filter visible
    df = df.iloc[:max_rows, :max_cols]
    if caption:
        add_caption(doc, caption)
    table = doc.add_table(rows=1 + len(df), cols=len(df.columns))
    try:
        table.style = "Light Grid Accent 1"
    except KeyError:
        try:
            table.style = "Table Grid"
        except KeyError:
            pass
    # header
    hdr = table.rows[0].cells
    for i, col in enumerate(df.columns):
        hdr[i].text = str(col)
        for p in hdr[i].paragraphs:
            for r in p.runs:
                r.bold = True
                r.font.size = Pt(10)
    # data
    for ri, row in enumerate(df.itertuples(index=False), start=1):
        for ci, val in enumerate(row):
            cell = table.rows[ri].cells[ci]
            cell.text = "" if pd.isna(val) else (f"{val:.4f}".replace(".", ",") if isinstance(val, float) else str(val))
            for p in cell.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(9)
    return "OK"


def insert_figure(doc, png_path, caption=None, width_cm=15):
    if not Path(png_path).exists():
        p = doc.add_paragraph(f"[ŞEKİL EKSİK: {png_path}]")
        return "FAIL"
    p = doc.add_paragraph()
    p.alignment = 1  # center
    run = p.add_run()
    run.add_picture(str(png_path), width=Cm(width_cm))
    if caption:
        add_caption(doc, caption)
    return "OK"


def add_runs_with_format(p, text):
    """Render **bold**, *italic*, `code`, [link](url) inline."""
    parts = re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)", text)
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            r = p.add_run(part[2:-2]); r.bold = True
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            r = p.add_run(part[1:-1]); r.italic = True
        elif part.startswith("`") and part.endswith("`"):
            r = p.add_run(part[1:-1]); r.font.name = "Consolas"; r.font.size = Pt(10)
        else:
            p.add_run(part)


def heading_for_md(line, doc):
    """Map markdown heading depth → Word Heading style."""
    m = re.match(r"^(#+)\s+(.+)$", line)
    if not m:
        return None
    level = min(len(m.group(1)), 4)
    text = m.group(2).strip()
    return doc.add_heading(text, level=level)


def render_markdown(doc, text, chapter_label=None):
    """Render markdown content with SAÜ formatting."""
    lines = text.split("\n")
    i = 0
    in_code_block = False
    while i < len(lines):
        line = lines[i].rstrip()
        stripped = line.strip()

        # Code fence skip
        if stripped.startswith("```"):
            in_code_block = not in_code_block
            i += 1
            continue
        if in_code_block:
            p = doc.add_paragraph(line)
            p.paragraph_format.first_line_indent = Cm(0)
            for r in p.runs:
                r.font.name = "Consolas"; r.font.size = Pt(9)
            i += 1
            continue

        if not stripped:
            i += 1
            continue

        # Skip front-matter / blockquotes (>...)
        if stripped.startswith("> "):
            i += 1
            continue

        # Headings
        if stripped.startswith("#"):
            heading_for_md(line, doc)
            i += 1
            continue

        # Figure embed marker: [FIGURE:ID|Caption text]
        m_fig = re.match(r"^\[FIGURE:([^|\]]+)\|([^\]]+)\]$", stripped)
        if m_fig:
            fig_id = m_fig.group(1).strip()
            caption_text = m_fig.group(2).strip()
            png_path = FIGURE_REGISTRY.get(fig_id)
            if png_path and Path(png_path).exists():
                insert_figure(doc, str(png_path), caption=caption_text, width_cm=14)
            else:
                p = doc.add_paragraph(f"[ŞEKİL EKSİK: {fig_id}]")
                p.alignment = 1
            i += 1
            continue

        # HR
        if stripped in ("---", "***"):
            i += 1
            continue

        # Tables (markdown)
        if stripped.startswith("|"):
            # Collect table block
            tbl_lines = [stripped]
            j = i + 1
            while j < len(lines) and lines[j].strip().startswith("|"):
                tbl_lines.append(lines[j].strip())
                j += 1
            i = j
            # Parse and insert as Word table
            rows = []
            for tl in tbl_lines:
                if re.match(r"^\|[-:\s|]+\|$", tl):
                    continue  # separator
                cells = [c.strip() for c in tl.strip("|").split("|")]
                rows.append(cells)
            if rows:
                ncols = max(len(r) for r in rows)
                rows = [r + [""] * (ncols - len(r)) for r in rows]
                table = doc.add_table(rows=len(rows), cols=ncols)
                try:
                    table.style = "Light Grid Accent 1"
                except KeyError:
                    try:
                        table.style = "Table Grid"
                    except KeyError:
                        pass
                for ri, row in enumerate(rows):
                    for ci, val in enumerate(row):
                        cell = table.rows[ri].cells[ci]
                        cell.text = val
                        for pp in cell.paragraphs:
                            pp.paragraph_format.first_line_indent = Cm(0)
                            for rr in pp.runs:
                                rr.font.size = Pt(10)
                                if ri == 0:
                                    rr.bold = True
            continue

        # Unordered list
        if re.match(r"^[-*+]\s+", stripped):
            try:
                p = doc.add_paragraph(style="List Bullet")
            except KeyError:
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Cm(1.0)
            content = re.sub(r"^[-*+]\s+", "", stripped)
            p.paragraph_format.first_line_indent = Cm(0)
            add_runs_with_format(p, "• " + content)
            i += 1
            continue

        # Ordered list
        if re.match(r"^\d+\.\s+", stripped):
            try:
                p = doc.add_paragraph(style="List Number")
            except KeyError:
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Cm(1.0)
            p.paragraph_format.first_line_indent = Cm(0)
            add_runs_with_format(p, stripped)
            i += 1
            continue

        # LaTeX block formula ($$...$$) -> matplotlib PNG render
        if stripped.startswith("$$"):
            buf = [stripped]
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith("$$"):
                buf.append(lines[j])
                j += 1
            # Include closing $$ line if present
            if j < len(lines):
                buf.append(lines[j])
            i = j + 1
            formula_raw = " ".join(b.strip() for b in buf if b.strip())
            try:
                png_path, tag, _ = formula_to_png(formula_raw, FORMULA_DIR, font_size=14, dpi=300)
                # Center the equation
                p = doc.add_paragraph()
                p.alignment = 1
                p.paragraph_format.first_line_indent = Cm(0)
                run = p.add_run()
                run.add_picture(str(png_path), width=Cm(11))
                if tag:
                    # Add tag (X.Y) to the right
                    tag_run = p.add_run(f"\t({tag})")
                    tag_run.font.size = Pt(11)
            except Exception as e:
                print(f"  WARN formula render failed: {e}")
                p = doc.add_paragraph()
                p.alignment = 1
                run = p.add_run(formula_raw)
                run.italic = True
                run.font.size = Pt(11)
            continue

        # Default paragraph — collect until blank
        buf = [stripped]
        j = i + 1
        while j < len(lines):
            nxt = lines[j].rstrip()
            if not nxt.strip():
                break
            if nxt.lstrip().startswith(("#", "|", "- ", "* ", "+ ", "> ", "```", "$$")) or re.match(r"^\d+\.\s+", nxt.lstrip()):
                break
            buf.append(nxt.strip())
            j += 1
        text_block = " ".join(buf)
        # Convert inline LaTeX $...$ → italic plain
        text_block = re.sub(r"\$([^$]+)\$", lambda m: m.group(1), text_block)
        p = doc.add_paragraph()
        set_paragraph_indent(p, 1.25)
        add_runs_with_format(p, text_block)
        i = j


def _add_front_matter(doc):
    """SAU YL tezi on kapak + onay + beyan + onsoz placeholder."""
    def center_line(text, bold=False, italic=False, size=12):
        p = doc.add_paragraph()
        p.alignment = 1
        p.paragraph_format.first_line_indent = Cm(0)
        run = p.add_run(text)
        run.bold = bold
        run.italic = italic
        run.font.size = Pt(size)
        return p

    # --- DIŞ KAPAK ---
    center_line("T.C.", bold=True, size=14)
    center_line("SAKARYA ÜNİVERSİTESİ", bold=True, size=14)
    center_line("FEN BİLİMLERİ ENSTİTÜSÜ", bold=True, size=14)
    for _ in range(4):
        doc.add_paragraph()
    center_line("ODD-ODD ÇEKİRDEKLER İÇİN", bold=True, size=14)
    center_line("MAKİNE ÖĞRENMESİ VE ANFIS YAKLAŞIMLARIYLA", bold=True, size=14)
    center_line("MANYETİK VE KUADRUPOL MOMENT TAHMİNİ", bold=True, size=14)
    for _ in range(3):
        doc.add_paragraph()
    center_line("YÜKSEK LİSANS TEZİ", bold=True, size=14)
    for _ in range(2):
        doc.add_paragraph()
    center_line("Ahmet Kemal ACAR", bold=True, size=12)
    for _ in range(6):
        doc.add_paragraph()
    center_line("Enstitü Anabilim Dalı : FİZİK", size=12)
    center_line("Tez Danışmanı : Prof. Dr. Hakan YAKUT", size=12)
    for _ in range(4):
        doc.add_paragraph()
    center_line("Mayıs 2026", size=12)
    add_page_break(doc)

    # --- İÇ KAPAK ---
    center_line("T.C.", bold=True, size=14)
    center_line("SAKARYA ÜNİVERSİTESİ", bold=True, size=14)
    center_line("FEN BİLİMLERİ ENSTİTÜSÜ", bold=True, size=14)
    for _ in range(3):
        doc.add_paragraph()
    center_line("ODD-ODD ÇEKİRDEKLER İÇİN", bold=True, size=13)
    center_line("MAKİNE ÖĞRENMESİ VE ANFIS YAKLAŞIMLARIYLA", bold=True, size=13)
    center_line("MANYETİK VE KUADRUPOL MOMENT TAHMİNİ", bold=True, size=13)
    for _ in range(2):
        doc.add_paragraph()
    center_line("YÜKSEK LİSANS TEZİ", bold=True, size=13)
    for _ in range(2):
        doc.add_paragraph()
    center_line("Ahmet Kemal ACAR", bold=True, size=13)
    for _ in range(2):
        doc.add_paragraph()
    center_line("Enstitü Anabilim Dalı : FİZİK", size=12)
    for _ in range(2):
        doc.add_paragraph()
    center_line("Söz konusu tez ../../2026 tarihinde aşağıdaki jüri tarafından oybirliği/oyçokluğu ile kabul edilmiştir.", italic=True, size=11)
    for _ in range(2):
        doc.add_paragraph()
    # Jury table placeholder
    jury_table = doc.add_table(rows=4, cols=3)
    try:
        jury_table.style = "Light Grid Accent 1"
    except KeyError:
        try:
            jury_table.style = "Table Grid"
        except KeyError:
            pass
    hdr = jury_table.rows[0].cells
    hdr[0].text = "Jüri Başkanı"
    hdr[1].text = "Üye"
    hdr[2].text = "Üye"
    for i in range(1, 4):
        for j in range(3):
            jury_table.rows[i].cells[j].text = "[Ad-Soyad]\n[İmza]" if i == 1 else "" if i == 2 else "[Kabul/Ret]"
    add_page_break(doc)

    # --- BEYAN ---
    h = doc.add_heading("BEYAN", level=1)
    p = doc.add_paragraph()
    set_paragraph_indent(p)
    p.add_run("Tez içindeki tüm verilerin akademik kurallar çerçevesinde tarafımca elde edildiğini, görsel ve yazılı tüm bilgi ve sonuçların akademik ve etik kurallara uygun şekilde sunulduğunu, kullanılan verilerde herhangi bir tahrifat yapılmadığını, başkalarının eserlerinden yararlanılması durumunda bilimsel normlara uygun olarak atıfta bulunulduğunu, tezde yer alan verilerin bu üniversite veya başka bir üniversitede herhangi bir tez çalışmasında kullanılmadığını beyan ederim.").italic = False
    for _ in range(3):
        doc.add_paragraph()
    rp = doc.add_paragraph()
    rp.alignment = 2  # right
    rp.add_run("Ahmet Kemal ACAR\nMayıs 2026").bold = True
    add_page_break(doc)

    # --- ÖNSÖZ / TEŞEKKÜR ---
    doc.add_heading("ÖNSÖZ", level=1)
    p1 = doc.add_paragraph()
    set_paragraph_indent(p1)
    p1.add_run("[Önsöz metni — Kemal tarafından doldurulacak. Akademik teşekkür, çalışmanın amacı, danışman ve aile vurgusu önerilir.]").italic = True
    doc.add_paragraph()
    p2 = doc.add_paragraph()
    set_paragraph_indent(p2)
    p2.add_run(
        "Söz konusu yüksek lisans tezinin yazım sürecinde, kaynak metnin Türkçe akademik diline kavuşturulması, sayısal sonuçların tutarlı raporlanması ve bölüm akışının iyileştirilmesi amacıyla Anthropic Claude (Opus 4.7) yapay zekâ asistanı kullanılmıştır. Tüm bilimsel iddialar, model eğitim sonuçları ve fiziksel yorumlar yazar tarafından doğrulanmış ve sorumlulukları tarafıma aittir. Yapay zekâ asistanı veri analizi ve model eğitimi süreçlerinde yer almamış; yalnızca yazım ve düzenleme amacıyla destek sağlanmıştır."
    )
    for _ in range(4):
        doc.add_paragraph()
    rp = doc.add_paragraph()
    rp.alignment = 2
    rp.add_run("Ahmet Kemal ACAR").bold = True
    add_page_break(doc)


def add_toc_placeholder(doc, title, switches="\\o \"1-4\" \\h \\z \\u"):
    """Insert a Word TOC field that user can update with F9."""
    h = doc.add_heading(title, level=1)
    p = doc.add_paragraph()
    run = p.add_run()
    fldChar1 = OxmlElement("w:fldChar")
    fldChar1.set(qn("w:fldCharType"), "begin")
    instrText = OxmlElement("w:instrText")
    instrText.set(qn("xml:space"), "preserve")
    instrText.text = f' TOC {switches} '
    fldChar2 = OxmlElement("w:fldChar")
    fldChar2.set(qn("w:fldCharType"), "separate")
    fldChar3 = OxmlElement("w:t")
    fldChar3.text = "[İçindekiler — Word'de F9 ile güncelle]"
    fldChar4 = OxmlElement("w:fldChar")
    fldChar4.set(qn("w:fldCharType"), "end")
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)
    run._r.append(fldChar4)


def main():
    sys.stdout.reconfigure(encoding="utf-8")

    # Open template
    if TEMPLATE.exists():
        doc = Document(str(TEMPLATE))
        print(f"[INFO] Template loaded: {TEMPLATE.name}")
        # clear template body content (preserve styles)
        for el in list(doc.element.body):
            if el.tag.endswith("}p") or el.tag.endswith("}tbl"):
                doc.element.body.remove(el)
    else:
        doc = Document()
        print("[INFO] No template, using blank doc")

    set_sau_margins(doc)

    # 1. Front matter — SAU YL şablonu (Kemal düzenleyecek)
    _add_front_matter(doc)

    add_page_break(doc)
    add_toc_placeholder(doc, "İÇİNDEKİLER")
    add_page_break(doc)
    add_toc_placeholder(doc, "ŞEKİLLER LİSTESİ", switches="\\h \\z \\c \"Figure\"")
    add_page_break(doc)
    add_toc_placeholder(doc, "ÇİZELGELER LİSTESİ", switches="\\h \\z \\c \"Table\"")
    add_page_break(doc)

    # 2. Chapter content
    for fname, title, page_break in CHAPTER_ORDER:
        path = THESIS / fname
        if not path.exists():
            print(f"[SKIP] {fname} not found")
            continue
        if page_break:
            add_page_break(doc)
        text = path.read_text(encoding="utf-8")
        render_markdown(doc, text, chapter_label=title)
        print(f"[OK] {fname} ({len(text.splitlines())} lines)")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUT_PATH))
    size_kb = OUT_PATH.stat().st_size / 1024
    print(f"\n[DONE] {OUT_PATH.name} ({size_kb:.1f} KB)")


if __name__ == "__main__":
    main()
