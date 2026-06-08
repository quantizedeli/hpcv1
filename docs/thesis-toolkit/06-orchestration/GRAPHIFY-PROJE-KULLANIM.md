# Graphify — Proje İçi Kullanım Rehberi

> Üretim: 2026-06-01 · Kapsam: nucdatav2-truba bilgi grafiği
> İlgili çıktı: `graphify-out/` (graph.html, graph.svg, architecture-thesis.svg, GRAPH_REPORT.md, graph.json)

Graphify, projenin kod + doküman + kanon yapısını gezilebilir bir bilgi grafiğine çevirir. Düğümler (sınıf, faz, KURAL, BUG, tema) ve kenarlar (çağrı, referans, veri-paylaşımı) kalıcı `graph.json` içinde saklanır; sorgular oturumlar arası korunur. Her kenar EXTRACTED / INFERRED / AMBIGUOUS olarak etiketlenir, yani üretilen ile çıkarsanan ayrılır.

## 1. Tez için doğrudan değer

| Kullanım | Komut / çıktı | Tez katkısı |
|---|---|---|
| Mimari figürü | `architecture-thesis.svg` (25 düğüm, sade) | Yöntem bölümüne PFAZ 1→13 pipeline diyagramı |
| Tam bağımlılık haritası | `graph.svg` (4875 düğüm) | Ek/Appendix görsel; modül-içi yoğunluk |
| Faz↔kod izlenebilirlik | `graphify query "..."` | "Hangi kod hangi fazı üretiyor" — tez metni doğrulaması |
| Kanon zinciri görünürlüğü | KURAL 1-92 + BUG 001-169 düğümleri | Metodoloji/öz-değerlendirme bölümü kanıtı |

## 2. Boş çıktı klasörü tespiti (sistematik sorun)

Graf, üretici fazları çıktı klasörleriyle eşleştirir. AGENT-EMPTY-SCAN ile birleşince sistematik boş kalan klasörlerin kök fazı çıkar:

| Faz | Boş klasör sayısı | Şiddet |
|---|:-:|---|
| **PFAZ8 Görselleştirme** | 6 | En yüksek (master_report, model_comparison_dashboard, isotope_chains, robustness, interactive_html, master_report_complete) |
| **PFAZ13 AutoML** | 5 | Yüksek (anfis_optimization/{good,medium,poor}, automl_visualizations) |
| PFAZ9 / PFAZ3 / PFAZ6 / PFAZ10 / PFAZ12 | 1'er | Orta-Düşük |

PFAZ8 + PFAZ13 toplam 11 boş klasörle sistematik üretici hatasının ana kaynağı. KURAL 91 gereği hiçbiri silinmez; BUG-168 (PFAZ8 dört viz) + BUG-169 (sekiz ek) + BUG-132 (PFAZ12 band) altında izlenir.

## 3. Gürültü düğümleri nedir?

AST çıkarımı kodu fonksiyon/sınıf seviyesinde tarar ve tip anotasyonlarını da düğüm sayar. Bunların bir kısmı gerçek mimari öğe değil — **gürültü düğümü**:

- **İlkel tipler:** `str`, `int`, `bool`, `float`, `Any`, `ndarray`, `DataFrame` — fonksiyon imzalarında geçtiği için yüksek dereceli görünür ama mimari anlam taşımaz.
- **Yardımcı semboller:** `datetime`, `main()`, `__init__()` — her modülde tekrarlanır, sahte köprü oluşturur.
- **Docstring parçaları:** uzun açıklama metinleri ayrı düğüm olarak kaydedilir (örn. "Bayesian Model Comparison ===…").

Tam grafta (`graph.svg`) bunlar bilinçli korunur — kod-içi gezinme için faydalı. Ancak **tez figüründe** çıkarılır; bu yüzden `architecture-thesis.svg` yalnız faz + modül + tema + canon düğümleri içerir.

## 4. Komut repertuvarı

```
/graphify <yol>                         # tam yeniden üretim
/graphify <yol> --update                # sadece değişen dosyaları yeniden işle (ucuz)
/graphify query "soru"                  # BFS gezinme — geniş bağlam
/graphify query "soru" --dfs            # DFS — belirli zincir izleme
/graphify path "PFAZ8" "trained_models" # iki düğüm arası en kısa yol
/graphify explain "MasterVisualizationSystem"  # tek düğüm açıklaması
```

## 5. Önerilen iş akışı

1. Kod/doküman değişti → `/graphify <yol> --update` (tam regen yerine artımlı, token tasarrufu).
2. Yeni boş klasör şüphesi → graf + `find -empty` çapraz kontrol → BUG kaydı (KURAL 91).
3. Tez figürü güncelle → `architecture-thesis.svg` yeniden üret.
4. "Bu modül nereyi etkiler" → `/graphify query` veya `/graphify explain`.

## 6. Sınırlar

- AST çağrı yönü bazen INFERRED kalır; god-node listesindeki ilkel tipler yanlış-pozitiftir (bkz. bölüm 3).
- `outputs/` ve `hpcv1_outputs/` graf kapsamına alınmaz (veri klasörleri, kod değil) — kasıtlı.
- Memory entry'leri (`.claude/.../memory/`) grafta görünmez; proje dışı.
