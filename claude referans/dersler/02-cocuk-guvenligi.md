# K-Çocuk — WorldKids'e Özel Çocuk Güvenliği Kuralları (1–10)

> **Parça:** `dersler/02-cocuk-guvenligi.md` — Hub: [`claude-hatalarim-ve-dersler.md`](../claude-hatalarim-ve-dersler.md) > **Kapsam:** 2-6 yaş çocuk deneyimi + COPPA/GDPR-K/KVKK + pedagojik etik.
> Bu kurallar **asla pazarlık edilmez** (CLAUDE.md §2 MUTLAK KURALLAR karşılığı).
>
> İlgili hukuki çerçeve KURAL 62/64/66/67 → [`01-cekirdek-kurallar.md`](01-cekirdek-kurallar.md) E kategorisi.

---

### K-Çocuk-1 — Ebeveyn Kapısı Bypass CI Gate

> Ebeveyn moduna geçiş (PIN veya matematik) **her build'de CI gate**.
> 4 yaşındaki çocuğun çözemediği soru kümesi kullanılır (örn. `13 × 4`,
> `√225 = ?`).

**Test:**

```typescript
// apps/web/src/__tests__/parent-gate.critical.test.ts
describe('Parent Gate — CI Critical', () => {
  it('rejects child-level math (5+3)', () => {
    expect(isParentLevelMath('5+3')).toBe(false);
  });
  it('accepts adult-level math (13×4)', () => {
    expect(isParentLevelMath('13*4')).toBe(true);
  });
  it('locks 30 sec after 5 failed PIN attempts', async () => {
    // ...
  });
});
```

**Failing → CI build kırılır.**

### K-Çocuk-2 — Ses Yaş-Uygunluğu Pedagog Onaylı

> Her yeni ses dosyası (mini oyun sesi, maskot konuşması, geri bildirim) **PedaDoc
> onayından geçer**.

**Sebep:** 2 yaşındaki çocuk için "tehlike sireni" frekansı travmatik. Pedagog
onayı = etik koruma.

**Pratik:** Her ses dosyası eklenirken `.claude/agents/pediatric-pedagogue/`
çağrısı yapılır, onay metni commit message'a yazılır.

### K-Çocuk-3 — Streak Gamification YASAK

> "5 gün üst üste oynadın!" tipi zorunluluk yaratan streak yok.

**Yerine:** "Bu hafta 3 yeni ülke keşfettin!" gibi birikimsel kutlama.

**Sebep:** Pedagog tavsiyesi (Anya Kamenetz, "The Art of Screen Time") + APA
çocuk ekran süresi rehberi: 4 yaşına dopamin döngüsü monte etmek etik değildir.

### K-Çocuk-4 — Push Notification Sadece Ebeveyne, Sadece Gündüz

> Push notification çocuk cihazına ASLA. Sadece ebeveyn cihazına ve sadece
> 09:00-20:00 arası.

**Pratik:** RevenueCat + ebeveyn cihaz token'ı ayrı tutulur. Çocuk cihazına push
SDK init edilmez.

### K-Çocuk-5 — Üç-Yasa Üçlüsü (KURAL-P kısaltması)

> COPPA + GDPR-K + KVKK **üçü birden** her özellik review'unda kontrol edilir.

**Checklist:**

- [ ] COPPA Section 312.5 — sub-13 PII toplama? (HAYIR olmalı)
- [ ] GDPR-K Article 8 — 16 yaş altı ebeveyn onayı? (EVET olmalı)
- [ ] KVKK Madde 6 — özel nitelikli veri (sağlık/biyometrik)? (HAYIR olmalı, ses geçici)

Üçü geçmeyen özellik production'a çıkamaz.

### K-Çocuk-6 — Pozitif Geri Bildirim Disiplini

> Yanlış cevap **asla** olumsuz tonla geri bildirilmez.

**Yasaklı metinler:** "Yanlış!", "Olmadı.", "Tekrar dene." (nötr ama olumsuz),
"Bir daha düşün."

**Onaylı metinler:** "Az kaldı, deneyelim!", "Sen yapabilirsin, hadi!", "Bu sefer
yaklaştın!", maskot karakteriyle teşvik ("Tilki gözünü kırpıyor, deneyelim mi?").

### K-Çocuk-7 — Sıfır Reklam Politikası

> Çocuk ekranında **hiçbir reklam yok**. Ebeveyn ekranında bile 3rd-party reklam
> yok.

**Pratik:** AdMob, AdSense gibi SDK'lar `package.json`'a EKLEMEME. CI'da grep:

```bash
grep -rn "admob\|adsense\|chartboost" apps/web/ packages/ supabase/
# çıktı boş olmalı
```

### K-Çocuk-8 — Yumuşak Mola Protokolü

> Ekran süresi limiti dolunca çocuğu **zorla kesme**. 60 sn animasyonlu vedalaşma.

**Pratik:**

1. Limit dolmadan 60 sn önce uyarı: maskot "Az kaldı..."
2. Limit dolduğunda: "Hadi mola zamanı!" animasyonu (10 sn)
3. Başarı özeti: "Bugün Türkiye'de 5 yeni kelime öğrendin!" (10 sn)
4. Maskot vedalaşıyor: "Yarın görüşürüz!" (10 sn)
5. PIN ekranı ile yeniden başlatma (sadece ebeveyn).

### K-Çocuk-9 — Karşılaştırmacı Dil YASAK

> "En iyi", "zeki", "akıllı çocuk", "diğer çocuklardan daha iyi" tipi
> karşılaştırmacı dil **Montessori karşıt**.

**Yerine:** "Sen kendi yolunu çiziyorsun!", "Bugün dünden daha çok keşfettin!".

### K-Çocuk-10 — Sub-13 PII Sıfır Tolerans

> 13 yaş altı kullanıcıdan ad/soyad/foto/ses kaydı/konum/IP-based tracking
> **HİÇBİR DURUMDA** toplanmaz.

**Pratik:** Onboarding'de "Çocuğunun adını gir" sorulmaz. "Çocuğun için bir
takma ad seç" (örn. avatar ismi: "Kıvılcım", "Pıtırcık") sorulur. Gerçek
isim ASLA.

---

## Sprint 3'te eklenen pozitif çocuk-içerik dersleri

### K-Yeni-15 — PedaDoc onay kapısının hallucination yakalama değeri (Sprint 3 — pozitif)

PedaDoc (Opus 4.7) KURAL-D incelemesinde, içerikteki yanlış teori atfını (Wynn 1992 → soyutlama yerine
infant arithmetic; doğrusu Mix 1999) yakaladı (B6). Pedagojik onay kapısı yalnızca etik değil **akademik
doğruluk** denetçisidir. KURAL-D dispatch'leri pedagogicalBasis atıflarını da kontrol etmeli.

> KURAL-D tam döngü kanıtı (KURAL 106) → [`04-delegasyon-ogrenme.md`](04-delegasyon-ogrenme.md).
