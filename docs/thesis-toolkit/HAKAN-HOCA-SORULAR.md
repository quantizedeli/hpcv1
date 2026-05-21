# HAKAN YAKUT HOCAYA SORULAR

> **Tarih:** 22 Mayıs 2026 (tez teslim günü)
> **Konu:** "Yapay Zekâ Destekli Nükleer Veri Analizi" tezi — hoca onayı + olası deadline uzatma
> **Hazırlık:** Bu sorulara cevap almadan teslime gidilmesi tavsiye edilmez
> **Yedek:** Yanında **Bölüm 1 Giriş** (`thesis/01-giris.md`) ve **Bölüm 2 Literatür v2** (`thesis/02-literatur-incelemesi-v2.md`) bulunsun

---

## SORU 1 (Kritik — yöntem) — Schmidt feature odd-odd çekirdekte anlamlı mı?

**Bağlam:**
Tez verisi `aaa2.txt` 267 çekirdek içermektedir. **Tamamı odd-odd** (Z%2=1 ∧ N%2=1; A çift). Çekirdek manyetik momenti tahmini için klasik Schmidt formülü `μ_s = g_l·l + ½g_s` tek valens nükleon varsayar. Odd-odd çekirdekte hem proton hem nötron tek olduğundan, klasik tek-parçacık Schmidt değeri doğrudan uygulanamaz.

**Yuan, Tian, Li, Niu (2021)** [Chin. Phys. C 45, 124107 — DOI: 10.1088/1674-1137/ac28f9] **odd-A çekirdeklerde** Bayesian sinir ağı için Schmidt değerini (μ_s) ve nükleer spini (I) girdi olarak ekleyince RMS sapmasını **0,949 → 0,036 μₙ** seviyesine indirmiştir. Bu, Schmidt'in odd-A için **dramatik fizik-bilgi katkısı** olduğunu göstermektedir.

**Bizim mevcut feature setlerimiz Schmidt içermiyor.** En iyi MM modelimiz Val R² = 0,838 / Test R² = 0,783 / Test RMSE = 0,925 μₙ.

**SORU:**
> Hocam, odd-odd çekirdekte iki valens nükleonun spin-spin etkileşimi nedeniyle klasik Schmidt anlamsız. Ancak iki-parçacık coupling kuralları üzerinden bir **odd-odd Schmidt-eşdeğeri** (örn. proton + nötron Schmidt değerlerinin additivity ile birleşimi, ya da j₁ ⊗ j₂ coupling sonrası net moment) feature olarak ML'e verilmek üzere hesaplanabilir mi? Veya odd-odd rejiminde Schmidt yaklaşımı zaten geçersiz olduğu için bu çabaya değmez mi?

**Aksiyon:**
- **(a) "Schmidt eklemeli, dene"** → Sprint 18 başlat, deadline 1 hafta uzatma talebi (PFAZ1 modülü → PFAZ2 lokal yeniden eğitim → PFAZ4-13 entegre yeniden çalıştırma, tahmin: 8-15 saat işlem + entegrasyon)
- **(b) "Schmidt odd-odd'da anlamsız"** → Bizim **mevcut özgün katkı çerçevesi doğru**: "Odd-odd, Schmidt'in geçersiz olduğu, fiziksel olmayan ML benchmark." Mevcut snapshot ile teslim, sınırlama Bölüm 6.3'te beyan edilir.

---

## SORU 2 (Önemli — bölüm yapısı) — Tez yapısı SAÜ Doktora için uygun mu?

**Bağlam:**
Mevcut tez yapısı 7 bölüm + ekler:

```
1. Giriş (8-12 s)
2. Kuramsal Çerçeve + Literatür (15-25 s)
3. Yöntem (25-40 s)
4. Uygulama ve Deneysel Kurulum (8-15 s)
5. Bulgular (15-25 s)
6. Tartışma (8-15 s)
7. Sonuçlar ve Öneriler (5-8 s)
   EK A: Kod repository yapısı
   EK B: Hiperparametre detayları
   EK C: Ek figürler
   EK D: Sembol ve kısaltma sözlüğü
```

SAÜ örnek tezleri (484495 Hoşgör YL 2017, 651082 Sarıbaş YL 2020, 841762 Kemah Dr 2023) **4 bölüm yapısı** kullanmış (Giriş + Yöntem + Bulgular + Sonuçlar), Literatür/Tartışma ayrı bölüm olarak ayrılmamış.

**SORU:**
> Hocam, SAÜ Fen Bilimleri Enstitüsü doktora tezi için **7-bölüm yapısı** (Bulgular ve Tartışma ayrı) **kabul edilir** mi, yoksa **4-bölüm yapısı**na (Bulgular ve Tartışma birleşik) sıkıştırmalı mıyız?

---

## SORU 3 (Atıf formatı)

**Bağlam:**
SAÜ örnek tezler **numaralı atıf [N]** kullanmış. Kaynakça formatı şöyle:
```
[95] Tabar, E., Yakut, H., Kuliev, A.A., Quliyev, H., Hoşgör, G.,
     Magnetic moments and g factors in odd-A Ho isotopes.
     Chinese physics C, 0-0, 2017.
```

Bu, klasik IEEE'den biraz farklı (IEEE'de yazar adı baş harfi sona alınır: "Tabar E., Yakut H., …"). SAÜ-modifiye IEEE veya "Yazar, A., …" şeklinde APA-IEEE hibrit.

**SORU:**
> Hocam, atıf formatı **IEEE numaralı [N]** olarak yazılsın mı? Kaynakça SAÜ-modifiye IEEE şu şekilde olsun:
> `[N] Soyad, A., Soyad, B., Makale başlığı, Dergi, cilt, sayfa, yıl, DOI`

Yoksa **klasik IEEE** (`[N] A. Soyad and B. Soyad, "Başlık," Dergi, cilt, ss. xx-yy, yıl.`) mı?

---

## SORU 4 (Yapay zekâ kullanım beyanı)

**Bağlam:**
Tez yazımında Claude (Anthropic AI) asistan olarak kullanılmıştır:
- Bölüm 1 ve 2 taslakları AI ile üretildi
- Literatür taraması AI yardımıyla yapıldı
- Kod ve pipeline çıktıları (PFAZ 1-13) bağımsız Python kodu (insan tarafından geliştirildi, AI yardımıyla bug-fix)

**SORU:**
> Hocam, SAÜ Tez Yazım Kılavuzu AI kullanım beyanını zorunlu kılıyor mu? Eğer evet, beyan metni nasıl olmalı? Önsözde mi, ayrı bir bölümde mi?

Bizim önerimiz, Önsöz'de şu kısa beyan:
> "Bu tezde literatür taraması, taslak metin oluşturma ve teknik düzenlemeler için Anthropic Claude AI asistanı kullanılmıştır. Tüm bilimsel iddialar, sayısal sonuçlar ve fiziksel yorumlamalar yazar tarafından doğrulanmıştır. Pipeline (PFAZ 0-13) kodu Python ile yazılmış ve TRUBA HPC altyapısında çalıştırılmıştır."

---

## SORU 5 (Yedek — eğer Soru 1'in cevabı (a) ise)

**SORU:**
> Hocam, Schmidt odd-odd eşdeğeri için ek hesaplama ve yeniden eğitim **1 hafta** sürer. Tez teslim tarihi bu kadar uzatılabilir mi? (Sprint 18 planı `docs/thesis-toolkit/sprints/sprint-18-schmidt-odd-odd.md` üretilmeye hazır)

---

## EK: Hocaya bilgi notu (Sözlü olarak söyle)

> "Hocam, sizin Hoşgör 2017 [Chin. Phys. C 41, 074101 — Yakut, Tabar, Kuliev, Quliyev ile birlikte] ve **2017 AIP Conf. Proc. 1815, 060011** [Hoşgör, Yakut, Tabar — Eu spin polarization] makalelerinize Bölüm 2'de SAÜ grubu altında atıfta bulunuyorum. Ayrıca Stone 2024 [Interactions 245, 50] ve Knöll 2025 [arXiv 2501.08959] gibi en güncel referansları ekledim."

> "Tezim **267 çekirdek odd-odd** üzerinde 942 model-veri kümesi eğitti. En iyi MM bireysel modeli XGBoost ile Val R²=0,838, en iyi QM ensemble (stacking_gbm_meta) ile R²=0,8886 elde edildi. ANOVA RF vs XGBoost farkı p=0,0015 düzeyinde anlamlı bulundu."

---

## Toplantı sonrası eylemler (yarın aynı gün)

Hocadan cevap aldıktan sonra **Claude Desktop'a** geri dön ve şunu söyle:

```
"Hakan hocadan cevaplar:
- Soru 1: [a / b]
- Soru 2: [7-bölüm / 4-bölüm]
- Soru 3: [IEEE numaralı / klasik / başka]
- Soru 4: [AI beyanı zorunlu mu, evet/hayır]
- Soru 5 (eğer Soru 1 = a ise): [deadline uzatma onaylandı/reddedildi]

Plan v2'yi bu cevaplara göre revize et."
```

Claude Desktop şu dosyaları üretecek/revize edecek:
- Plan v2 (`docs/thesis-toolkit/THESIS-PLAN-v2.md`)
- Paralel agent sistemi (`docs/thesis-toolkit/guide/PARALLEL-AGENTS-SYSTEM.md`)
- Agent prompt'ları (A, B, C, D, E, F, G, H, I, J)
- (Eğer Soru 1 = a ise) Sprint 18 detay planı

---

*Bu doküman tek toplantı için hazırlanmıştır. Toplantı sonrası içeriği `THESIS-RESEARCH-NOTES.md` §0 karar günlüğüne ekleyin.*

*Hazırlık: Claude Opus 4.7 | 2026-05-21 gece*
