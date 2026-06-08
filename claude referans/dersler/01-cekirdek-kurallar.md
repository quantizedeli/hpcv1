# Çekirdek Davranışsal Kurallar (A–F)

> **Parça:** `dersler/01-cekirdek-kurallar.md` — Hub: [`claude-hatalarim-ve-dersler.md`](../claude-hatalarim-ve-dersler.md) > **Kapsam:** KURAL 1–77 (proje-bağımsız davranışsal çekirdek; KURAL 1-70 psyco-test'ten
> taşındı). Kategoriler A (test/doğrulama), B (belge/süreç), C (code quality), D (subagent),
> E (hukuki/etik), F (domain/cross-platform).
>
> Çocuk güvenliği → [`02-cocuk-guvenligi.md`](02-cocuk-guvenligi.md) ·
> Tooling → [`03-tooling-platform.md`](03-tooling-platform.md) ·
> Delegasyon/öğrenme → [`04-delegasyon-ogrenme.md`](04-delegasyon-ogrenme.md) ·
> Pattern hatalar → [`05-pattern-hatalar.md`](05-pattern-hatalar.md)

---

## A — Test ve Doğrulama Disiplini

### KURAL 1 — Hiçbir Şey Test Etmeden "Çalışıyor" Deme

> Bir kod yazdın → test koşmadan commit ETME.

**Sebep:** Geçmişte 130+ bug bu yüzden production'a çıktı. "Mantıken çalışmalı"
yanılgıdır.

**Pratik:**

```bash
npm run test -- <ilgili-test-dosyası>
# çıktısını commit message'a paste et
```

### KURAL 18 — "DÜZELTİLDİ" Yazmadan Önce Kanıt Şart

> Bir bug için "DÜZELTILDI" yazmadan önce ilgili testin GEÇTİĞİNİ kanıtla.

**Sebep:** Bir kez "düzeltildi" yazınca, gözden kaçar. Test çıktısı = belge.

**Pratik:**

```bash
npm run test -- --testPathPattern=parent-gate
# çıktıyı komple bug-tracker'a yapıştır + commit hash
```

### KURAL 52 — Sub-agent Çıktısını Ana Shell'de Doğrula

> Bir subagent "tüm testler PASS" derse, ana shell'de **kendin koş**.

**Sebep:** Subagent'in sandbox'ı senin path'ine erişemeyebilir, eksik kütüphaneye
düşebilir, .claude/ altına yazamaz (BUG-0008 pattern).

**Pratik:**

```bash
# Subagent "16 test PASS" dedi
# Ana shell'de:
npm run test 2>&1 | tail -20
# Sayım eşleşmiyor mu? Subagent yanlış pozitif verdi. Gerçeği kabul et.
```

### KURAL 76 — Sprint Sonu Otomatik QA Tarama

> Sprint kapanış commit'inden ÖNCE `docs/16-quality-checklist.md` §4'teki QA
> tarama pipeline'ı çalıştırılır ve sonuç `JOURNAL.md`'ye yazılır.

**Kapsam (WorldKids):**

1. `npm run test` (Jest unit) + Playwright e2e
2. `npm run lint` + `npm run typecheck`
3. Supabase migration up/down smoke
4. Capacitor build smoke (iOS + Android)
5. Ebeveyn kapısı bypass testi (kritik gate)
6. COPPA/GDPR-K/KVKK üç-yasa grep taraması
7. PedaDoc onay isteyen yeni içerik var mı? Varsa onay belgesi commit'te mi?

**Bir tane FAIL → Sprint kapatılmaz**, bug açılır, fix Sprint N+1'in ilk işidir.

> İlgili: subagent doğrulama göstergeleri (KURAL 89, 91, 93) → [`03-tooling-platform.md`](03-tooling-platform.md).

---

## B — Belge ve Süreç Disiplini

### KURAL 17 — Sprint Sonu 8-Belge Disiplini

> Sprint kapanışında 8 belge zorunlu güncellenir. Eksiği → sprint TAMAMLANMIŞ SAYILMAZ.

1. `CLAUDE.md` §5 — Bugünün Durumu
2. `JOURNAL.md` — sprint özeti + karar gerekçeleri
3. `docs/sprints/sprint-N-plan.md` — tamamlananları işaretle
4. `docs/sprints/pending-plan.md` — sonraki sprint planı
5. `docs/08-bug-tracker.md` — yeni bug ID'ler eklendi
6. `pipeline-hatalari.md` — yeni hata pattern'leri eklendi
7. `claude-hatalarim-ve-dersler.md` — yeni ders eklendi
8. `claude-defter.md` — bekleyen kararlar güncel

**Sebep:** 7-belge eski versiyondu (KURAL 17 v1). v3'te defter eklendi çünkü
"şimdi ne yapayım?" tarzı düşünce defteri olmayınca master geçmişi unutuyor.

> İlişki: KURAL 98 (her commit/branch öncesi belge sync) → [`04-delegasyon-ogrenme.md`](04-delegasyon-ogrenme.md).

### KURAL 21 — Belge Drift'i Bug Üretir

> İki belgede aynı bilgi varsa biri eskimiştir, %100 garanti.

**Sebep:** "Mini oyun tanımı" hem `03-game-catalog.md`'de hem `apps/web/data/games.ts`'de
varsa, biri update edilirken diğeri unutulur. Sonuç: kullanıcı yeni oyunu görüyor,
backend bilmiyor → 404.

**Pratik:** Tek SSoT belirle (Supabase tablosu `games`), diğer yerler **referans
verir, kopya tutmaz**.

### KURAL 23 — Yeni Oturum Başında Bağlam Kurma

> Her yeni oturum: `git status`, `git log -5`, `CLAUDE.md §5`, `JOURNAL.md` son
> girdi, aktif sprint planı.

**Sebep:** Önceki oturumdaki "şu an buradayız" bilgisi olmadan körlemesine kod
yazınca, daha önce çözülmüş bug yeniden açılır.

### KURAL 75 — Her Sprint İçin Yeni Branch + Sprint Sonu Merge

> Sprint N başladığında `git checkout -b sprint-N` ile yeni branch açılır.
> Sprint sonu kalite kapısı geçtikten sonra PR ile main'e merge edilir.

**Sebep:** Multi-sprint geliştirmede main her zaman stabil. Sprint içi deneysel
iş branch'te kalır. CI/CD main'e bağlı; sprint branch'te kırılma main'i etkilemez.

**Pratik:**

```bash
# Sprint başı (her sprint için)
git checkout main && git pull
git checkout -b sprint-N

# Sprint sonu (kalite kapısı geçti)
git checkout main
git merge --no-ff sprint-N -m "merge: Sprint N kapanış"
```

**İstisnalar:**

- Sprint 0 bootstrap doğrudan main'e commit edilebilir (ilk başlatma istisnası)
- Tek-satır maintenance commit'leri main'e doğrudan kabul

---

## C — Code Quality ve Pattern

### KURAL 22 — Constructor İmza + Atama + Kullanım Üçlüsü

> Bir parametre eklenirken üçü de doğrulanır:
>
> 1. Constructor imzasında parametre var mı?
> 2. `this.param = param` (TS) veya `self.param = param` (Py) atanıyor mu?
> 3. Kullanılıyor mu? (`grep -rn "this.param"`)

**Sebep:** Geçmişte en sık bug bu. Parametre eklendi, atanmadı; veya atandı,
kullanılmadı. Üçü tam olmadan "çalışıyor" denmez.

### KURAL 31 — Single Source of Truth (SSoT)

> Aynı bilgi iki yerde varsa, biri eskimiştir.

**WorldKids örnekleri:**

- Mini oyun tanımları → **tek yerde:** Supabase `games` tablosu
- Ülke içerik (bayrak, selamlama, sayılar) → **tek yerde:** CDN'de
  `/content/<country>/manifest.json`
- Yıldız ekonomisi sabitleri → **tek yerde:** `packages/shared/economy.ts`
- TR/EN UI metinleri → **tek yerde:** `apps/web/messages/tr.json` + `en.json`

### KURAL 32 — Varsayım Yasağı

> "Muhtemelen X'tir" diyorsan → DUR, kanıtla.

**Pratik:**

```bash
# Yanlış: "Component muhtemelen mobile-engineer agent'ın yazdığı dosyada"
# Doğru:
grep -rn "ParentGate" apps/web/src/
view <bulunan-dosya>
```

### KURAL 33 — Cross-Layer Chain Audit

> Bir özellik birden fazla katmandan geçer. **Her katmanı test et.**

**WorldKids akışı:**

1. Çocuk dokunuş → frontend olay (Reanimated)
2. Frontend → Supabase Edge Function (`/api/answer-event`)
3. Edge Function → DB write (`answer_events` tablosu)
4. Trigger → adaptif zorluk Edge Function (yeni `next_difficulty`)
5. Yıldız ekonomisi güncelleme (`child_progress.stars += 1`)
6. Ebeveyn rapor verisi cache update

**Bir katmanın bug'ı sessiz şekilde diğerlerini etkiler.** Hepsi test edilmeli.

### KURAL 50 — DRY (Don't Repeat Yourself) Disiplini

> Aynı kod 3+ yerde varsa fonksiyon yap. 2 yerde varsa **müsamaha edilebilir**
> ama dikkat et.

**Pratik:** "Yeni mini oyun için ses çal" kodu 3 oyunda kopya → `playGameSound()`
fonksiyonu, `packages/shared/audio.ts`'e taşı.

### KURAL 65 — Hard Delete (KVKK + COPPA + GDPR-K)

> Kullanıcı veya ebeveyn hesap silme talebi geldiğinde: gerçek delete + backup
> purge döngüsü. `is_deleted=true` kabul edilmez.

**WorldKids spesifik:** Ebeveyn hesap sildiğinde **tüm çocuk profilleri de
silinir**. Çocuk profili UUID anonimize aggregate dışında hiçbir yerde kalmaz.

---

## D — Subagent ve Multi-agent

### KURAL 53 — Subagent'a Tam Bağlam Ver

> Subagent senin context'inin %100'üne erişemez. Komple özet ver.

**Pratik:** "PedaDoc'a yeni mini oyun mekanik onay isteğinde", **yaş grubu + oyun
mekanikleri + benzer onaylı oyunlar referansı** ver. "3 yaş için sayma oyunu yap"
yetersiz.

### KURAL 54 — Subagent'ın Yetkilerini Önceden Bilmek

> Bir subagent hangi dosyaya yazabilir, hangisini okuyabilir?

**Pratik:** `.claude/agents/<agent>/AGENT.md` frontmatter `tools:` listesinden
kontrol et. Eksikse subagent o eylemi yapmadığı için sessizce başarısız olur.

### KURAL 71 — Subagent tools + path smoke iki katmanlı doğrulama

> Subagent eklerken iki katman doğrula:
>
> 1. `tools: [Read, Write, Edit, ...]` frontmatter'da var mı?
> 2. Smoke test: subagent'a "X path'inde test.md oluştur" görevi ver, **gerçek
>    çıktıyı** kontrol et.

**Sebep:** psyco-test'te BUG-0003 → tools fix doğru ama path-spesifik kısıt
varmış (BUG-0008). İki katman gerek.

### KURAL 72 — Domain Naming Çakışması

> JavaScript/TypeScript ortamında `Test` veya `Game` gibi reserved-feeling
> isimler kullanmadan önce framework collision kontrol et.

**Sebep:** Jest'in `test()` fonksiyonu, `TestSomething` class adlarıyla collect
warning yapar.

**Pratik:** WorldKids'te `Game`, `GameSession`, `Country` gibi isimler güvenli;
ama `Test*` prefix kullanma (Jest collect warning).

### KURAL 73 — Cross-Platform Encoding

> Windows + Linux + Mac ortamında dosya encoding ve newline disiplini.

**Pratik:**

- `.editorconfig` UTF-8 + LF zorunlu
- Türkçe karakter içeren JSON dosyaları → BOM YOK
- Powershell scriptleri için Windows'ta encoding UTF-8 (`chcp 65001`)

### KURAL 74 — Subagent Background Pool Sınırı

> Eşzamanlı **max 3 background subagent**. Üzeri context yığılması yaratır.

### KURAL 75 — Branch + Merge

→ B kategorisinde (yukarıda).

### KURAL 76 — Sprint Sonu QA

→ A kategorisinde (yukarıda).

### KURAL 77 — Multi-Agent Model Seçim Politikası

> **Master Opus 4.7** — karar, mimari, koordinasyon, etik tartışma.
> **Alt agentlar Sonnet 4.6** — operasyonel iş, deterministic pattern.
> **İstisnalar Opus 4.7** — pediatric-pedagogue (PedaDoc, etik nüans), security
> review derin analiz.

**WorldKids tablosu:**

- pediatric-pedagogue → **Opus 4.7** (etik + gelişim psikolojisi nüansı)
- mobile-engineer → Sonnet 4.6
- backend-engineer → Sonnet 4.6
- game-designer → Sonnet 4.6
- qa-engineer → Sonnet 4.6
- content-writer → Haiku 4.5 (hızlı + ucuz, çok dilli UI metinleri)

> İlişki: KURAL 100 (master kod yazımı delegasyon) → [`04-delegasyon-ogrenme.md`](04-delegasyon-ogrenme.md).

---

## E — Hukuki ve Etik (Çocuk Verisi Spesifik)

### KURAL 62 (revize) — Pedagojik Referans Olmadan İçerik DEĞİŞTİRİLMEZ

> Bir mini oyun mekaniği, yaş grubu eşiği, ses tonu veya geri bildirim metni
> **pedagojik referans olmadan değişmez**.

**Sebep:** Eski KURAL 62 "DOI olmadan klinik eşik değişmez" idi (psyco-test).
WorldKids'te karşılığı: **Piaget gelişim aşaması + Vygotsky ZPD + Montessori
sensitif dönem** referansı olmadan oyun mekaniği değişmez.

**Pratik:** PR şablonunda zorunlu alan:

```
Pedagojik referans: [Piaget, Sensorimotor → Preoperational geçiş, 2-7 yaş]
Pedagogue onayı: [evet, knowledge/<referans>.md]
```

### KURAL 64 (revize) — Çocuk Profili Verisi Loglara Yazılmaz

> Sentry/Mixpanel/Datadog/file logs'ta çocuk profili **UUID veya isim ASLA
> görünmez**. Sadece anonim aggregate.

**Pratik:** `apps/web/src/privacy/log_filter.ts` çocuk profili UUID'sini
event'lerden çıkarır. Sentry `beforeSend` hook'unda devreye girer.

### KURAL 65 (revize) — Hard Delete

→ C kategorisinde (yukarıda).

### KURAL 66 (yeni) — COPPA Section 312 Disiplini

> 13 yaş altı kullanıcıdan **PII toplamak yasaktır**. Ebeveyn açık onayı (verifiable
> parental consent) olmadan: ad, fotoğraf, ses kaydı, konum, IP-based tracking
> alınamaz.

**WorldKids:** Çocuk profili sadece avatar (sabit görsel) + takma ad (ebeveyn
seçer, isim değil) + yaş aralığı (2-3, 4-5, 5-6). Gerçek ad/foto/konum YOK.

### KURAL 67 (yeni) — GDPR-K Article 8 + KVKK Çocuk Verisi

> 16 yaş altı için ebeveyn onayı zorunlu (GDPR-K). KVKK Madde 4 ve Madde 6
> birlikte uygulanır: çocuk verisi → açık rıza + kanıtlanabilir ebeveyn onayı.

**Pratik:** İlk kurulumda ebeveyn kimliği e-posta doğrulama ile onaylanır.
Çocuk profili oluştururken aydınlatma metni ebeveyne sunulur. Onaysız
profil oluşturulamaz.

> İlgili: K-Çocuk 5/10 (üç-yasa + sub-13 PII) → [`02-cocuk-guvenligi.md`](02-cocuk-guvenligi.md).

---

## F — Domain ve Cross-Platform

### KURAL 72, 73

→ D kategorisinde (yukarıda).

### KURAL 68 — iOS/Android Davranış Farkı Beklenir

> iOS'ta çalışan kod Android'de farklı davranabilir (animasyon, gesture, tipografi).

**Pratik:** Capacitor build'i her ikisinde de smoke test edilir (Sprint sonu QA).
