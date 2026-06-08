# Pre-Sprint 12 Aktif BUG Fix Checklist

> Üretim: 2026-06-01 · Kaynak: `07-reports/QA-REPORT-sprint18-cleanup-reorg.md` + canlı PFAZ12/10 run bulguları.
> Amaç: Tez teslimi öncesi 12 aktif BUG'ı kapatmak. Her BUG sub-agent ile düzeltilir, ana model spot-check + canlı run ile doğrular, belgeler güncellenir, onay sonrası commit.

## Durum tablosu

| # | BUG | Öncelik | Faz | Durum | Sahip |
|:-:|---|---|---|---|---|
| 1 | BUG-132/141/173 band_analysis NUCLEUS şema | DÜŞÜK | PFAZ12 | ✅ ÇÖZÜLDÜ (önceki commit 317f0e7f3) | — |
| 2 | BUG-171 bootstrap nan/inf → sahte significant | **KRİTİK** | PFAZ12 | 🔄 agent | A |
| 3 | BUG-170 ANOVA/Friedman API imza | ORTA | PFAZ12 | 🔄 agent | A |
| 4 | BUG-172 automl Summary sheet eksik | ORTA | PFAZ13/10 | 🔄 agent | B |
| 5 | BUG-138 PFAZ4 NUCLEUS generic ID | DÜŞÜK | PFAZ4 | 🔄 agent | C |
| 6 | BUG-168 PFAZ8 4 boş viz klasörü | ORTA | PFAZ8 | 🔄 agent | D |
| 7 | BUG-169 8 ek boş klasör | ORTA | çoklu | 🔄 agent | D |
| 8 | BUG-133 config output_dir mutlak yol | ORTA | Config | 🔄 agent | E |
| 9 | BUG-139 matplotlib mathtext render | DÜŞÜK | Tez script | 🔄 agent | F |
| 10 | BUG-136 §3.4 sayım sözlüğü | ORTA | Tez doc | 🔄 ana model | — |

## Her BUG için kapanış kriteri (DoD)
- [ ] Kök neden dosya:satır ile belgelendi (tahmin değil, kanıt).
- [ ] Fix uygulandı, AST geçti.
- [ ] Mümkünse izole test veya `--mode update` canlı run ile doğrulandı.
- [ ] Spot-check (KURAL 75): sub-agent iddiası ana shell'den teyit edildi.
- [ ] `pipeline-hatalari.md` durumu güncellendi (KAPANDI/KISMI).
- [ ] Kod + belge aynı commit (KURAL 65), onay sonrası.

## Risk notları
- BUG-171 en kritik: nan/inf'in "significant=True" üretmesi tez Bulgular'ına yanlış istatistik sızdırabilir.
- BUG-168/169: bazı klasörler gerçek üretici hatası, bazıları eksik üst-faz girdisi — ikisi ayrılmalı (KURAL 91: gerçek hata fix, girdi-yok dokümante).
- BUG-133/136/138: kısmen tasarım/doküman kararı olabilir — kod fix yerine dokümante uygun olabilir.
