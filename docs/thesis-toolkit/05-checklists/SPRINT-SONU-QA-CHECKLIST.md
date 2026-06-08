# Sprint Sonu QA Checklist

> Amaç: Her sprint sonunda tekrarlanan, geçmiş BUG/KURAL paternlerinden türetilmiş denetim listesi.
> Kaynak desenler: `00-canon/claude-hatalarim-ve-dersler.md` (KURAL 1-92), `00-canon/pipeline-hatalari.md` (BUG-001..169), `07-reports/AGENT-EMPTY-SCAN-REPORT.md`.
> Kullanım: Her sprint kapanışında bu listeyi baştan sona uygula; her madde için PASS / FAIL / N/A işaretle ve kanıt (komut çıktısı / dosya:satır) ekle.

---

## 0. Ön Koşul (KURAL 92 — backup before risk)
- [ ] Sprint başında temiz `git commit` (geri-alınabilir nokta).
- [ ] Riskli işlem (toplu silme, dosya taşıma, pipeline rerun) öncesi ayrı checkpoint commit.

## 1. Üretici-Tüketici Sağlığı (BUG-123/126/127/168/169 paterni)
- [ ] `find <output_dir> -type d -empty` çalıştır; aktif boş klasörleri listele (archive/OLD hariç).
- [ ] Her boş klasör için: üretici faz + kök neden (sessiz-skip / gerçek hata / tasarım) belirle.
- [ ] KURAL 91: boş klasör SİLİNMEZ → BUG kaydı aç/güncelle.
- [ ] Üretici fazların `try/except` blokları `get_tracker().warn(...)` çağırıyor mu (sessiz skip yok)?
- [ ] `outputs/pipeline_warnings.json` yeni WARNING'leri içeriyor mu, beklenmeyen ERROR var mı?

## 2. Stale Artifact / Şema Uyumu (KURAL 71, BUG-124/128/130 paterni)
- [ ] Üretici faz (PFAZ1/2/3) değiştiyse, tüketici fazlar (PFAZ4/6/7/8/10/12/13) güncel şemayla okuyor mu?
- [ ] headerless CSV / metadata.json sözleşmesi korunuyor mu (BUG-123)?
- [ ] pandas MultiIndex sütunları Excel'e yazmadan flatten ediliyor mu (KURAL 48)?

## 3. Çoklu-Tohum / İstatistiksel Geçerlilik (feedback: multiseed zorunlu)
- [ ] ML sonuçları tek-tohum değil; çoklu-tohum (multiseed) ortalama + std ile raporlanıyor.
- [ ] PFAZ12 istatistiksel testler (ANOVA/bootstrap/paired) çalıştı ve anlamlı sonuç üretti.

## 4. Faz-Faz Çalıştırma Doğrulaması
- [ ] Değişen fazları `python main.py --pfaz N --mode update` ile çalıştır; exit kodu 0.
- [ ] `python scripts/check_pfaz_completeness.py` — beklenen çıktı dosyaları mevcut.
- [ ] `python scripts/health_check.py` — import + veri + modül erişilebilirliği.

## 5. Test Paketi
- [ ] `pytest tests/ -m smoke` PASS.
- [ ] `pytest tests/ -m "not slow"` PASS (veya bilinen skip'ler dokümante).
- [ ] Yeni kod için en az smoke testi eklendi mi?

## 6. Doküman-Kod Senkronu (KURAL 65 — eş zamanlı commit)
- [ ] Kod değişikliği + ilgili belge (`pipeline-hatalari.md`, `claude-hatalarim-ve-dersler.md`, faz docs) AYNI commit'te.
- [ ] CLAUDE.md'deki "wrong/outdated" notları güncel mi (örn. constants.py scaling, BUG-60/61)?
- [ ] Yeni KURAL/BUG numaraları kanona eklendi, footer versiyonu artırıldı.

## 7. Sub-Agent Çıktı Doğrulama (KURAL 75 — %5-10 hata payı)
- [ ] Sub-agent bulgularının en az 3'ü ana shell'den spot-check edildi (çelişki var mı?).
- [ ] Sub-agent "yapamadı/yok" dediğinde ana shell'den teyit (sandbox asimetrisi, KURAL 52).
- [ ] Üretilen kodun söz dizimi: `python -c "import ast; ast.parse(open(f).read())"`.

## 8. Bilgi Grafiği Tazeleme (graphify)
- [ ] Yapısal değişiklik sonrası `/graphify <yol> --update` (artımlı) veya tam regen.
- [ ] Yeni god-node / sürpriz bağlantı tezsel açıdan anlamlı mı, yanlış-pozitif (ilkel tip) gürültü ayıklandı mı?
- [ ] Boş klasör BUG'ları grafta canon zinciriyle eşleşiyor mu?

## 9. Tezsel Etki Değerlendirmesi
- [ ] Sprint çıktısı tez metnini etkiliyor mu (yeni bulgu / değişen sayı / yeni figür)?
- [ ] Etkileniyorsa: ilgili tez bölümü + figür/tablo kataloğu güncellendi.

## 10. Kapanış
- [ ] QA raporu üretildi (`07-reports/QA-REPORT-<sprint>.md`).
- [ ] Reliability self-assessment skoru /3 verildi.
- [ ] Açık kalan riskler bir sonraki sprint backlog'una yazıldı.
- [ ] Onay sonrası tek/anlamlı commit (kod + belge birlikte).

---

## Otomasyon Notu
Bu checklist'in 1, 4, 5 numaralı maddeleri (boş klasör tarama, faz completeness, smoke test) `scripts/` altında tek komuta bağlanabilir. Her sprint sonu bir QA agent'ı bu listeyi girdi alıp `07-reports/QA-REPORT-<sprint>.md` üretmek için görevlendirilir (bkz. sprint18 örneği).
