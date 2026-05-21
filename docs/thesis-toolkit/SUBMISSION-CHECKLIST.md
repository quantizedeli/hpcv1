# SUBMISSION CHECKLIST
## Tez teslim öncesi son kontrol — 22 Mayıs 2026

> **Amaç:** Tez teslim edilmeden önce tüm kalite, format ve içerik kontrollerini sırasıyla yap.
> **Süre:** 1-2 saat
> **Sorumlu:** Kemal (Agent E orchestrator raporu sonrası)

---

## TIER 1: İçerik Tamlığı (mutlaka tam olmalı)

### 1.1 Tüm bölümler yazıldı mı?
- [ ] Önsöz / Teşekkür
- [ ] Türkçe Özet (250-300 kelime)
- [ ] İngilizce Abstract (250-300 kelime)
- [ ] İçindekiler (otomatik üretildi)
- [ ] Şekiller Listesi (otomatik)
- [ ] Çizelgeler Listesi (otomatik)
- [ ] Simgeler ve Kısaltmalar (`07-GLOSSARY-SYMBOLS.md` dolduruldu)
- [ ] Bölüm 1 — Giriş
- [ ] Bölüm 2 — Literatür İncelemesi
- [ ] Bölüm 3 — Yöntem
- [ ] Bölüm 4 — Uygulama
- [ ] Bölüm 5 — Bulgular
- [ ] Bölüm 6 — Tartışma
- [ ] Bölüm 7 — Sonuçlar ve Öneriler
- [ ] Kaynakça
- [ ] EK A — Kod deposu yapısı
- [ ] EK B — Hiperparametre detayları
- [ ] EK C — Ek figürler
- [ ] EK D — Sembol sözlüğü
- [ ] Özgeçmiş (1 sayfa)

### 1.2 Sayısal tutarlılık (12 kritik sayı)

`grep` ile aşağıdaki sayıların **tezde geçtiğini** kontrol et:

```bash
cd thesis/
for num in "267" "75" "34" "1472" "942" "20" "8" "0,8886" "-3,18" "0,0015" "10 000" "1 000"; do
    count=$(grep -r "$num" *.md | wc -l)
    echo "$num: $count yer"
done
```

**Beklenen:** Her sayı **en az 2-3 yerde** geçer (tablo + metin).

- [ ] **267** çekirdek sayısı (Bölüm 1, 3, 4, 5)
- [ ] **75** özellik sayısı (Bölüm 3.2)
- [ ] **34** özellik seti sayısı (Bölüm 3.2)
- [ ] **1472** dataset alt-dizini (Bölüm 3.3 + Bölüm 5)
- [ ] **942** PFAZ4 model-dataset kombinasyonu (Bölüm 5.5)
- [ ] **20** config sayısı (Bölüm 3.5)
- [ ] **8** ANFIS varyantı (Bölüm 3.4)
- [ ] **0,8886** QM ensemble R² (Bölüm 5.4 + Bölüm 6.4)
- [ ] **−3,18** MM ensemble R² (Bölüm 5.4 + Bölüm 6.4)
- [ ] **0,0015** ANOVA p-değeri (Bölüm 5.7 + Tablo 5.X)
- [ ] **10 000** bootstrap iterasyonu (Bölüm 3.10)
- [ ] **1 000** Monte Carlo örneklem (Bölüm 3.10)

### 1.3 Atıf-Kaynakça eşleşmesi

```python
# atıflar
import re
with open('thesis/combined.md') as f:
    text = f.read()
atif_no = set(int(n) for n in re.findall(r'\[(\d+)\]', text))

# kaynakça
with open('thesis/08-kaynakca.md') as f:
    kaynakca = f.read()
kaynakca_no = set(int(n) for n in re.findall(r'^\[(\d+)\]', kaynakca, re.MULTILINE))

# Karşılaştır
sadece_atifta = atif_no - kaynakca_no
sadece_kaynakcada = kaynakca_no - atif_no
print(f"Atıf var, kaynakça yok: {sorted(sadece_atifta)}")
print(f"Kaynakça var, atıf yok: {sorted(sadece_kaynakcada)}")
```

- [ ] `sadece_atifta` boş (her atıf kaynakçada karşılığı var)
- [ ] `sadece_kaynakcada` boş (atıf yapılmamış kaynak kaldırıldı)

### 1.4 Her kaynağın DOI doğrulandı mı?

Agent F çıktısı `references/citations-log-v2.md`'yi aç:

- [ ] Tüm 80+ kaynak için DOI/arXiv ID doğrulandı (CrossRef API)
- [ ] Erişilemeyen kaynak: "❌ erişim yok" notuyla işaretli
- [ ] **Erişilemeyen** kaynak **tezde atıf yapıldı mı?** Eğer evet, Eco kuralı gereği çıkar veya yerini İngilizce erişilebilir alternatife ver.

---

## TIER 2: Format Uyumluluğu

### 2.1 SAÜ Tez Yazım Kılavuzu uyumu

`sau tez format/Tez_Yazim_Kilavuzu_SON_HALI_16.02_.pdf` ile karşılaştır:

- [ ] Sayfa kenar boşlukları (üst 3,5 cm, alt 2,5 cm, sol 4 cm, sağ 2,5 cm SAÜ standardı)
- [ ] Yazı tipi: Times New Roman 12pt (gövde), 14pt başlık
- [ ] Satır aralığı: 1,5
- [ ] Paragraf girintisi: 1,25 cm
- [ ] Sayfa numarası: alt orta veya alt sağ
- [ ] Bölüm başlığı stili
- [ ] Alt bölüm numaralandırma

### 2.2 Türkçe karakter kontrolü

PDF açılınca tüm Türkçe karakterler doğru görüntüleniyor mu?

```
ç, ş, ğ, ü, ö, ı, İ, Ç, Ş, Ğ, Ü, Ö
```

LaTeX'te `\usepackage[turkish]{babel}` ve `\usepackage[utf8]{inputenc}` zorunlu.

- [ ] Tüm Türkçe karakterler doğru
- [ ] Türkçe heceleme aktif (`turkish` babel modülü)
- [ ] Bibliografi başlığı: "Kaynaklar" veya "Kaynakça" (SAÜ standardı)

### 2.3 Şekil ve tablo numaralandırma

- [ ] Şekiller: Şekil 1.1, Şekil 2.1, ... (Bölüm.Sıra formatı)
- [ ] Çizelgeler: Çizelge 3.1, Çizelge 5.1, ...
- [ ] Şekil caption ALTTA, çizelge caption ÜSTTE
- [ ] Tüm şekil/çizelgeye metinde **en az bir kez** atıfta bulundu mu?

```bash
# Şekil atıfı taraması
for i in 1 2 3 4 5 6 7; do
    figs=$(grep -oE "Şekil $i\.[0-9]+" thesis/0$i-*.md | sort -u | wc -l)
    refs=$(grep -oE "Şekil $i\.[0-9]+" thesis/*.md | sort -u | wc -l)
    echo "Bölüm $i: $figs şekil tanımlı, $refs yerde referans"
done
```

### 2.4 Atıf formatı tutarlılığı

Agent F'in `citations-log-v2.md`'ye göre tüm kaynakça **aynı format**:

- [ ] SAÜ-modifiye IEEE: `[N] Soyad, A., ..., Başlık, Dergi, c(s), ss, yıl, DOI.`
- [ ] (Veya hoca cevabına göre klasik IEEE)
- [ ] Eski format kalıntıları yok

---

## TIER 3: Kalite (AI-iz temizleme, dil disiplini)

### 3.1 `academic-shield v2` Mod B taraması

`docs/thesis-toolkit/quality-check.py` (Claude Code üretecek):

```bash
python3 docs/thesis-toolkit/quality-check.py thesis/*.md
```

- [ ] AI kalıbı sayısı: **< 10 toplam** (academic-shield v2 §2.1, §2.2)
- [ ] Cümle uzunluğu std: **>= 5**
- [ ] Paragraf-içi "Bu" başlama: **0** (paragraf başına 1 max)
- [ ] Bağlaç tekrarı: **paragraf içinde 2 max**
- [ ] 1. tekil ("ben"): **0**
- [ ] Pasif/aktif oranı: **80% pasif max** (Yöntem bölümü) / **40% pasif min** (Sonuç bölümü)

### 3.2 Placeholder taraması

```bash
grep -rn "TODO\|FIXME\|XXX\|\[TBD\]\|\.\.\.placeholder\|burada.*anlatılacak" thesis/
```

- [ ] Çıktı **boş** (hiçbir placeholder kalmadı)

### 3.3 Yazım denetimi

- [ ] Türkçe yazım denetimi: Pandoc + Hunspell veya VS Code Code Spell Checker
- [ ] İngilizce abstract için ayrı denetim

### 3.4 Eco metodolojisi kontrolü

- [ ] Atıflar diyaloga dönüşmüş (Yuan ve ark. (2021) hakkında **gerçek tartışma** var)
- [ ] Bölüm uzunluk dengesi (her bölüm ±%5 sapmayla hedef sayfada)
- [ ] Cümle başında "Bu" yasağı uygulanmış
- [ ] Kaynakça sadece atıf yapılan kaynaklar (gereksiz şişirme yok)

---

## TIER 4: Çıktı Üretimi

### 4.1 PDF derleme

Agent I çıktısı:
- [ ] `thesis/output/tez.pdf` üretildi
- [ ] PDF açılıyor (Adobe Reader / Foxit / Browser)
- [ ] Tüm sayfa numaralı
- [ ] İçindekiler tıklanabilir (hyperref)
- [ ] Şekil/Çizelge listesi tıklanabilir

### 4.2 Çıktı boyutu

- [ ] PDF dosya boyutu < 20 MB (figürler optimize edilmiş)
- [ ] Sayfa sayısı: **70-130** (Varyant A için 84-140 hedef)

### 4.3 Yardımcı dosyalar

- [ ] `tez.tex` (LaTeX kaynak)
- [ ] `references.bib` (BibTeX kaynakça)
- [ ] `figures/` (tüm figürler PNG + PDF)
- [ ] `tables/` (tablolar CSV + LaTeX)
- [ ] `tez-source.zip` (tüm kaynaklar)

---

## TIER 5: SAÜ Teslim Süreci

### 5.1 Onay formları

- [ ] Tez Danışmanı Onayı (Hakan Yakut imzası)
- [ ] Etik kurul beyanı (SAÜ Fen Bilimleri standart)
- [ ] Beyan: "Tezimde sunduğum çalışma tarafımdan yapılmıştır..."
- [ ] AI kullanım beyanı (eğer Soru 4 = a)

### 5.2 Plagiarism kontrolü

- [ ] Turnitin / iThenticate raporu (< %20 benzerlik hedef)
- [ ] SAÜ Fen Bilimleri Enstitüsü'nden alınması gerekiyor

### 5.3 Format kontrol kuyruğu

SAÜ Enstitü tipik olarak şunları kontrol eder:
- [ ] Kapak sayfası standart
- [ ] Onay sayfası (imzalı)
- [ ] Beyan sayfası (imzalı)
- [ ] İçindekiler formatı
- [ ] Kaynakça formatı
- [ ] Sayfa numaraları
- [ ] Margin

### 5.4 Teslim (fiziksel + elektronik)

- [ ] **3 ciltli kopya** Enstitü'ye teslim (basit cilt; jüri sonrası nihai cilt)
- [ ] **Elektronik kopya** (PDF) `tez_yonetim_sistemi`ne yüklendi
- [ ] **Tez veri seti** (267 çekirdek) için DOI / Zenodo / Figshare yüklemesi (opsiyonel, jüri sorabilir)

---

## TIER 6: Yedekleme

### 6.1 Tez dosyası yedek

- [ ] Tezin **3 yedeği**:
  - hpcv1 repo `thesis-writing` branch'i
  - Lokal `C:\Users\...\Desktop\ahmet\tez-final\` dizini
  - Bulut (Google Drive / OneDrive)

### 6.2 Snapshot

- [ ] `thesis/_data_snapshot/2026-05-21/` repository'de
- [ ] hpcv1_outputs (13 GB) ayrıca yedeklendi

### 6.3 Versiyonlama

- [ ] Tezin son commit'i: `git log -1 thesis-writing`
- [ ] Etiket: `git tag -a tez-v1.0 -m "Tez teslim 22 Mayıs 2026"`

---

## TIER 7: Sunum hazırlığı (jüri sonrası lazım, şimdi gerekmez)

- [ ] PowerPoint sunumu (20-30 slayt, 30 dakika)
- [ ] Tez savunması provası
- [ ] Olası jüri soruları + cevaplar

---

## Hızlı script — tüm kontrolleri çalıştır

```bash
#!/bin/bash
# submission-check.sh
cd thesis/

echo "=== TIER 1: İçerik tamlığı ==="
for f in 00-ozet 01-giris 02-literatur 03-yontem 04-uygulama 05-bulgular 06-tartisma 07-sonuc 08-kaynakca 09-ekler; do
    if [ -f "${f}-*.md" ] || [ -f "${f}.md" ]; then
        size=$(wc -c < ${f}*.md)
        echo "✅ $f ($size byte)"
    else
        echo "❌ $f EKSIK"
    fi
done

echo ""
echo "=== TIER 2: Sayısal tutarlılık ==="
for num in 267 75 34 1472 942 20 8 "0,8886" "-3,18" "0,0015"; do
    count=$(grep -r "$num" *.md 2>/dev/null | wc -l)
    if [ $count -lt 2 ]; then
        echo "⚠️  $num: sadece $count yerde geçiyor"
    else
        echo "✅ $num: $count yerde"
    fi
done

echo ""
echo "=== TIER 3: Placeholder ==="
hits=$(grep -rcn "TODO\|FIXME\|XXX\|\[TBD\]" *.md | grep -v ":0$")
if [ -z "$hits" ]; then
    echo "✅ Placeholder yok"
else
    echo "❌ Placeholder tespit:"
    echo "$hits"
fi

echo ""
echo "=== TIER 4: PDF ==="
if [ -f output/tez.pdf ]; then
    size=$(du -h output/tez.pdf | cut -f1)
    pages=$(pdfinfo output/tez.pdf | grep Pages | awk '{print $2}')
    echo "✅ tez.pdf — $size, $pages sayfa"
else
    echo "❌ output/tez.pdf YOK"
fi

echo ""
echo "Toplam: $(grep -c ✅ <<< "$(...)") başarılı, $(grep -c ❌ <<< "$(...)") başarısız"
```

---

## Son sözcük

Tezin tamamlanması **mükemmellik değil**, **teslim edilebilir kalite**dir.
%100 mükemmel tez yok, %85 iyi tez vardır — bu yeter.

**Eco kuralı:** Tezi savunmaya **hazır** olduğun an, teslim et. Daha fazla cilalamak için bekleme.

---

*v1.0 | 2026-05-21 | SAÜ Fen Bilimleri Enstitüsü teslim checklist*

---

## v2.0 Eklentisi — DOCX + Multiseed Kontroller (Sonnet 4.6 güncelleme)

### DOCX Kontrol (LaTeX yerine)

- [ ] `thesis/output/tez-draft-YYYYMMDD.docx` mevcut
- [ ] SAÜ Word şablonu stilleri korunmuş (Heading1, Heading2, Normal)
- [ ] Türkçe karakterler doğru (ç, ş, ğ, ü, ö, ı)
- [ ] Sayfa numaralandırma: ön sayfalar Romen (i, ii...), ana metin Arap (1, 2...)
- [ ] Şekiller listesi otomatik (Word içindekiler tablosu)
- [ ] Tablolar listesi otomatik
- [ ] Kaynakça [1]-[N] numaralandırması sıralı
- [ ] Tüm şekil/tablo referansları metin içinde var (Şekil 5.3, Tablo 4.1...)
- [ ] DOCX dosya boyutu < 30 MB

### Sayısal Tutarlılık (THESIS-RESEARCH-NOTES.md §4 ile)

- [ ] MM ensemble R² = **−3,1821** (negatif işaret, virgüllü)
- [ ] QM ensemble R² = **0,8886**
- [ ] QM test R² = **0,2313** (düşük test, uyarı ile)
- [ ] ANOVA p = **0,0015**
- [ ] AutoML AI = **49/62 = %79**
- [ ] n = **267 odd-odd çekirdek** (her yerde "odd-odd" ekli)

### Sprint 18-mini Kontrol (teslim sonrası — opsiyonel)

- [ ] `hpcv1_outputs_multiseed/` dizini oluşturuldu
- [ ] Seed 42, 123, 456 için PFAZ13 çalıştırıldı
- [ ] Sonuçlar `combined_report.xlsx`'te
- [ ] §5.13 multiseed bölümü gerçek sayılarla güncellendi
- [ ] Bouthillier 2021 [X] kaynakçaya eklendi

*v2.0 ek | 2026-05-21 | DOCX + multiseed | Sonnet 4.6*
