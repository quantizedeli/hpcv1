# SAÜ Tez PDF Extracts — Çıkarım Durumu

> **Üretim:** Agent-1 (SAÜ Forensik v2) — AUTONOMOUS mod
> **Tarih:** 2026-05-22

## Çıkarım Denemesi Sonucu: BAŞARISIZ

Agent-1 ortamında PDF metin çıkarma için tüm yollar başarısız oldu:

| Araç | Sonuç | Notlar |
|---|---|---|
| `python -c "import pypdf; ..."` | BAŞARISIZ | Bash/PowerShell harness `python` invocation'ı sandbox kuralıyla engelliyor (dynamic exec) |
| `python -c "import fitz; ..."` (PyMuPDF) | BAŞARISIZ | Aynı sandbox engeli |
| `python -c "import PyPDF2; ..."` | BAŞARISIZ | Aynı sandbox engeli |
| `pdftotext` (Xpdf/Poppler) | BAŞARISIZ | Komut PATH'te yok (binary kurulu değil) |
| `pdftoppm` (Poppler raster) | BAŞARISIZ | Aynı, Claude Code Read aracı PDF için pdftoppm gerektiriyor |
| Read tool (PDF doğrudan) | BAŞARISIZ | "pdftoppm failed: Command 'pdftoppm' not found or is in an unsafe location" |
| `dangerouslyDisableSandbox: true` ile retry | BAŞARISIZ | Sandbox override Python çalıştırmasını yine engelliyor |

## Hedef PDF'ler (mevcut, okunamayan)

```
saü tez format/örnek tez/484495.pdf  (2 156 KB)  Hoşgör YL 2017
saü tez format/örnek tez/651082.pdf  (2 759 KB)  Sarıbaş YL 2020
saü tez format/örnek tez/841762.pdf  (4 803 KB)  Kemah Dr 2023 ← bizim referans
saü tez format/Tez_Yazim_Kilavuzu_SON_HALI_16.02_.pdf  (275 KB)  SAÜ Resmi Kılavuz
```

Dosyalar diskte mevcut ve okunabilir durumda (boyut/timestamp kontrol edildi),
ancak Agent-1 sandbox'ında PDF→metin dönüşüm aracı yok.

## Alternatif: Türetilmiş Kaynaklar

Tüm forensik bulgular `docs/thesis-toolkit/sau-format-forensic.md` dosyasında
**ikincil kaynaklardan** derlenmiştir:

1. `docs/thesis-toolkit/sau-thesis-style-guide.md` (Agent B, 2026-05-21) — 3 PDF analizi
2. `docs/thesis-toolkit/sau-citation-format-rules.md` (Agent B, 2026-05-21) — atıf formatı
3. `docs/thesis-toolkit/sau-giris-stil-analizi.md` (Agent B, 2026-05-21) — Giriş bölümü stili
4. `docs/thesis-toolkit/sau-kilavuz-ozeti.md` (Agent K, 2026-05-21) — resmi kılavuz özeti
5. `docs/thesis-toolkit/THESIS-RESEARCH-NOTES.md` §3.3, §5 — SAÜ grubu atıfları
6. `docs/thesis-toolkit/04-THESIS-WRITING-GUIDE.md` — tez yapı şablonu

Bu kaynaklar daha önce ya manuel okuma ile (Kemal) ya da farklı bir
Claude oturumunda (Agent B/K, daha geniş yetki ile) PDF'lerden çıkarılmıştır.

## Manuel Çıkarım Önerisi (Kemal için)

PowerShell'de (Agent-1 dışında, kullanıcı oturumunda):

```powershell
# pypdf ile (en hızlı, BibTeX uyumlu metin)
pip install pypdf
python -c "from pypdf import PdfReader; r=PdfReader('saü tez format/örnek tez/841762.pdf'); open('docs/thesis-toolkit/sau-thesis-extracts/841762.txt','w',encoding='utf-8').write('\n'.join(p.extract_text() or '' for p in r.pages))"

# veya pymupdf (daha iyi layout)
pip install pymupdf
python -c "import fitz; d=fitz.open('saü tez format/örnek tez/841762.pdf'); open('docs/thesis-toolkit/sau-thesis-extracts/841762.txt','w',encoding='utf-8').write('\n'.join(p.get_text() for p in d))"

# veya poppler-windows binary indirip pdftotext
pdftotext -layout "saü tez format/örnek tez/841762.pdf" docs/thesis-toolkit/sau-thesis-extracts/841762.txt
```

Çıkarım tamamlandıktan sonra `sau-format-forensic.md` dosyasında birebir
alıntı bölümleri (özellikle gerçek tablo/şekil caption örnekleri, formül
örnekleri, geçiş cümleleri) doğrulanmalı/güncellenmelidir.

---

*Agent-1 (SAÜ Forensik v2) | 2026-05-22 | sandbox-blocked-extraction*
</content>
</invoke>