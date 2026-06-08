# aaa2.txt Veri-Kalite Audit'i — Stone IAEA otoriter kaynağıyla (spin-eşleşmeli)

**Tarih:** 2026-06-04 | Master | Kaynak: `mm qm kaynak.md` = IAEA Stone derlemesi (nds.iaea.org/nuclearmoments,
INDC-NDS-0915 dipol / 0833 kuadrupol / compiled). KURAL 29: salt-analiz, düzeltme ayrı onay.

## Kaynak yapısı (3 blok → temiz CSV)
- `stone_mm.csv` (2357 satır, recommended manyetik dipol), `stone_qm.csv` (1140, recommended kuadrupol),
  `stone_combo.csv` (4595, compiled — hem MM hem QM, ordering/method'lu).
- **Combo TAM DEĞİL:** recommended'da combo'da olmayan 130 MM + 135 QM (z,A) var → combo tek başına
  KULLANILMAZ. **Ana kaynak = recommended MM+QM blokları**; combo ek/çapraz-kontrol.

## Eşleşme yöntemi
aaa2 (z, A, **SPIN**) → Stone (z, A, spin). Stone spin "3/2-"→1.5 numeriğe çevrildi. **Spin eşleşmesi ŞART**
çünkü aaa2 bazı çekirdeklerde GROUND değil İZOMER kullanıyor (ör. Ga-80 spin-3 izomer, ground spin-6 değil).
(z,A)-only eşleşme yanlış-pozitif üretir.

## Kapsam
- MM: 251 spin-eşleşti, 7 spin-farklı, **6 Stone'da YOK.**
- QM: 184 spin-eşleşti, 9 spin-farklı, **6 Stone'da YOK** (As-76 dahil).

## GERÇEK VERİ HATALARI (spin-eşleşmeli, kategorize)

### Kritik (işaret/çarpan/büyük)
| Çekirdek | spin | aaa2 | Stone | tip |
|----------|------|------|-------|-----|
| **Sb-124 MM** | 3 | −1.20 | **+1.20** | İŞARET HATASI (aynı büyüklük) |
| **Cl-44 MM** | 2 | −0.2749 | **−0.5498** | ÇARPAN-2 (aaa2 = Stone/2) |
| **In-110 QM** | 7 | 1.00 | **0.32** | ~3× büyük |
| **Tb-160 QM** | 3 | 3.00 | 3.85 | 0.85 fark |
| **Sb-124 QM** | 3 | 1.87 | 2.80 | 0.93 fark |
| **As-76 QM** | — | 7.00 | (yok; combo'da 7±8 = güvenilmez) | UYDURMA/GÜVENİLMEZ |

### Orta (0.1–0.6; eski Stone sürümü veya hata olabilir)
Cs-118 (MM 0.42, QM 0.59), Au-182 (MM 0.36), Tb-156 (MM 0.29), Pm-148 (MM 0.26), Sb-122 (QM 0.42),
Re-184 (QM 0.30), Re-182 (QM 0.20), Bi-204 (QM 0.19), Eu-152 (QM 0.18), Cl-36 (QM 0.16).

### Stone'da YOK (aaa2'de dolu — kaynaksız/şüpheli)
6 MM + 6 QM çekirdek. As-76 QM=7.00: combo'da ord-30'da "7(8)" = **7±8 b belirsizlik** → recommended
DIŞLAMIŞ (güvenilmez); aaa2 bu çöp değeri almış.

## TEZSEL ÖNEM (kritik)
aaa2 hedef verisinde **sistematik hatalar var** (işaret, çarpan-2, büyük sapma, kaynaksız değerler).
Bu, özellikle **QM model performansının düşüklüğünü** kısmen açıklar — hedef gürültülü/hatalı.
**En değerli dataset-iyileştirmesi = hedef verisini Stone otoriter kaynağından DÜZELTMEK** (stratified
split'ten önce/yanında). Düzeltilmiş veriyle yeniden eğitim QM/MM'i iyileştirebilir.

## ÖNERİ (Kemal onayına)
1. Kritik hataları düzelt (Sb-124 işaret, Cl-44 çarpan, In-110, As-76 çıkar/güncelle) — Stone değeriyle.
2. Orta sapmaları Stone son sürümüyle güncelle (sürüm farkı mı hata mı ayır).
3. Stone'da-yok çekirdekleri işaretle (eğitimde tut/çıkar kararı).
4. Düzeltilmiş aaa2 → yeni dataset (CSV+XLSX) → başarılı modelleri yeniden eğit, üçlü R² kıyas.
5. **Bilinmeyen-çekirdek tahminlerinde Stone CSV'leri referans** (Kemal direktifi).

## Çıktılar
`stone_mm.csv`, `stone_qm.csv`, `stone_combo.csv`, `aaa2_vs_stone_audit_spinmatch.csv` (tam tablo).

---

## UZLAŞTIRMA v2 (2026-06-04) — Kemal IAEA ekranları + combo + web doğrulama

⚠️ **KRİTİK: otomatik audit'in YANLIŞ-POZİTİF oranı yüksek (~%40).** Her "hata" kaynakla teyit edilmeli.
Sebepler: (a) çok-state çekirdekte CSV yanlış state alıyor; (b) belirsiz spin ("2 or 3"); (c) aaa2 değeri
Stone CSV'sinden YENİ (2022+ ölçüm); (d) izomer/ground karışması.

### DOĞRULANMIŞ GERÇEK HATA (Stone'dan düzelt) — kaynak-teyitli
| Çekirdek | aaa2 | Doğru (IAEA) | tip | teyit |
|----------|------|--------------|-----|-------|
| Cs-118 MM | 4.29 | **3.870(5)** | hata | ekran |
| Cs-118 QM | 1.90 | **1.31(17)** | hata | ekran |
| Au-182 MM | 1.30 | **1.66(9)** | eski değer | ekran |
| Pm-148 MM | 1.84 | **2.1(2)** | eski değer | ekran |
| As-76 QM | 7.00 | **(çıkar)** | 7±8 çöp | ekran |
| Sb-124 MM | −1.20 | +1.20 | İŞARET hatası | ✅ kaynak-teyitli (rec spin3- = +1.20) |
| Cl-44 MM | −0.275 | −0.550 | ÇARPAN-2 hatası | ✅ kaynak-teyitli (rec = −0.5498, aaa2 tam yarı) |
| Sb-124 QM | 1.87 | 2.8(2) | eski değer (1.9→2.8) | ✅ kaynak-teyitli |

### BELİRSİZ / ÇELİŞİK ÖLÇÜM (aaa2'nin kaynağı var — net hata DEĞİL)
| In-110 QM | 1.00 | rec 0.32; aaa2 = compiled CFBLS +1.00 | çelişik ölçüm, dokunma/işaretle |

### YANLIŞ-POZİTİF (aaa2 DOĞRU — düzeltme) — kaynak-teyitli
| Çekirdek | aaa2 | Durum |
|----------|------|-------|
| Bi-202 QM | −1.00 | ✅ DOĞRU (IAEA spin5+ = −1.00; audit yanlış state aldı) |
| Y-102 (2 state) | 2.34/2.68, 1.17/1.36 | ✅ DOĞRU (IAEA "2 or 3" belirsiz) |
| Mn-64 QM | 0.21 | ✅ DOĞRU (combo'da 0.21) |
| **Sc-40 MM** | **5.57** | ✅ DOĞRU (2022 FRIB ölçümü, arXiv:2201.08332 — Stone CSV'sinden yeni) |

### IAEA'DA YOK (recommended+compiled) — kaynaksız/teorik (işaretle)
K-48, Ga-82, Tc-98(MM+QM), At-218, Na-30(QM), Al-30(QM): IAEA'da deneysel değer yok → aaa2 değeri
teorik/eski/şüpheli. (Sc-40 hariç — o gerçek yeni ölçüm.) Eğitimde tut/çıkar Kemal kararı.

### BELİRSİZ
Ho-162 QM (spin1 compiled'da hem 0.71 hem 4.6 — çelişik); Ag-102 (değer 4.6 OK, spin etiketi 6 vs IAEA 5).

### SONUÇ (düzeltilmiş)
aaa2'de **gerçek hata sayısı ilk audit'ten AZ** (~8 doğrulanmış, ~5 büyük teyit-bekleyen). Çoğu "Stone'da
yok" ya yeni ölçüm (Sc-40) ya da gerçekten ölçülmemiş egzotik çekirdek. **Düzeltme yalnızca kaynak-teyitli
hatalara uygulanmalı; otomatik audit'e körlemesine güvenme.** Bu zaten tezsel bir bulgu: veri çoğunlukla
sağlam, birkaç hata var (en kritik As-76).

*v2 | 2026-06-04 | Master. Ekran+combo+web teyitli. Düzeltme Kemal onayı (A2-etiği).*
