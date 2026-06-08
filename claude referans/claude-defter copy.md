# Claude Code Yazılımcı Defteri — WorldKids

> **Amaç:** Master Claude'un proje boyunca **kendi düşünce defteri**.
> Karar bekleyen sorular, gözlem notları, anti-pattern hatırlatmaları,
> "şimdi ne yapayım?" tarzı durum izleme.
>
> Bu dosya **kararların kendisini değil, kararlar arası düşünce sürecini** tutar:
>
> | Dosya                             | Ne tutar?                                               |
> | --------------------------------- | ------------------------------------------------------- |
> | `CLAUDE.md` §5                    | Aktif sprint snapshot                                   |
> | `JOURNAL.md`                      | Verilmiş kararlar + gerekçeler (post-hoc)               |
> | `docs/sprints/pending-plan.md`    | Sonraki sprint planı (yapılacaklar)                     |
> | `docs/08-bug-tracker.md`          | Bug detayları                                           |
> | `pipeline-hatalari.md`            | Bug pattern'leri                                        |
> | `claude-hatalarim-ve-dersler.md`  | KURAL listesi (öğrenilmiş davranış)                     |
> | **`claude-defter.md` (bu dosya)** | **Bekleyen kararlar + ham gözlem + kişisel hatırlatma** |
>
> **Güncelleme:** Her sprint sonu (KURAL 17 ile birlikte) + önemli karar
> noktalarında ara güncelleme. Çözülmüş sorular `## Arşiv`'e taşınır.

---

## Şu An Bekleyen Kararlar (Aktif)

### 🟢 2026-05-30 — Sprint 3 ✅ KAPANDI (TR + Sayılar, Sağlık 8/10)

**Sprint 3 KAPANDI** (Day 0-7, 11 commit). Çıktı: games tablosu (008 SSoT RLS) + economy.ts
(additive yıldız) + 9 sayma oyunu içeriği + 4 mekanik UI (/play) + content.ts SSoT loader +
PedaDoc KURAL-D (7 approved + 2 conditional) + seed.sql (7) + 88 unit + 12 e2e.

**Bekleyen aksiyon:** PR aç + main merge + sprint-4 branch.

**Sprint 3'te doğan KURAL/META/P:** KURAL 107 (subagent SSoT inline kopya sahte PASS) +
K-Yeni-14 (hook truncation) + K-Yeni-15 (PedaDoc hallucination yakalama, pozitif) +
META-13 (subagent yanlış atıf süregeliyor) + P-022/023/024.

**Sprint 4-5'e devir (karar/iş):**

- **B2 + B5 conditional oyunlar** → Sprint 5 ELO Edge Function (adaptif zorluk) kapatınca approved+seed
- S3-01 (debounce), S3-02 (docs/04 drift), S3-06 (drag prompt) → açık düşük
- Oyun görselleri SVG (Sprint 4 illüstrasyon), gerçek ses (Sprint 4 ElevenLabs)
- content-writer agent (Sprint 4 master KURAL-R)
- q_tr_num_009 "şampiyon" → süreç övgüsü (PedaDoc Sprint 4 backlog)

**Önemli gözlem (S3-05 veri kaybı):** auto-format hook JOURNAL'ı 2 kez boşalttı (truncation).
Hook düzeltildi ama **md yazımı sonrası `wc -l` refleksi** Sprint 4+ sürdürülmeli. Memory git'te
olmadığından yeniden yazıldı — memory dosyaları için ekstra dikkat.

---

### 🟢 2026-05-29 — Sprint 3 Day 0 ✅ KAPANDI (Prereq + Doğrulama)

**Day 0 prereq 5/5 tamam + doğrulandı** (tsc PASS + lint clean + jest 13/13):
BUG-NEW-S1-01/02/03 (types.ts `GameDefinition`/`UdlColorRepresentation`/`genderNeutralAssets`

- content-schema.ts validator gate'leri) + DEVIR-S2-01 (Jest + NumericKeypad 13/13) +
  game-designer.md (KURAL-R exception #3, spec-only). Sıradaki: Day 1 `games` tablosu + `economy.ts`.

**Gözlem (master notu — context kaybı riski):** Bu oturuma girerken çalışma ağacında
önceki oturumdan **commit edilmemiş** B1-B4 prereq işi vardı + B5 (game-designer.md) **boş
dosya** olarak bırakılmıştı. NEXT_SESSION_PROMPT ise Task A'yı "BLOKE" gösteriyordu hâlbuki
PR #3 zaten merge edilmişti (94bf031). **Ders:** oturum sonu prereq işini commit'siz +
boş placeholder dosya bırakmak → sonraki oturumda bayat prompt + yarım iş riski. KURAL-Q
(her commit/branch öncesi sync) bununla birlikte: iş bitince HEMEN commit, prompt'u gerçek
git state'e göre yaz. Doğrulama: yeni oturum başı `git log` + `git status` drift check şart.

---

### 🟢 2026-05-29 — Sprint 2 KAPANIŞ → Sprint 3 (TR + Sayılar) Hazırlık

**Sprint 2 ✅ KAPANDI** (Ebeveyn Kapısı, Sağlık 8/10). Kod + test + PedaDoc onay tamam.
Commit zinciri: `b5b8e3f` → `3d9048d` → `97aa621` → `634ce2e` → Day7 closure.

**Bekleyen tek aksiyon:** PR aç + main merge + sprint-3 branch — **kullanıcı onayı bekliyor**
(outward-facing, master kendiliğinden main'e merge etmiyor).

**Sprint 2 tally:** 2 EF (parent-gate-check GET issuance + parent-gate-setup YENİ) + 8 UI
dosya + 10 e2e + parent-gate-ci CI gate (KURAL-A) + 8 multi-agent dispatch + i18n 330/330 +
static page 12→14. PedaDoc KURAL-D: ŞARTLA ONAYLI → 2 blocker kapatıldı → onay.

**Sprint 2'de doğan KURAL/META:** KURAL 105 (plan boşluğu avı), KURAL 106 (KURAL-D tam döngü),
META-12 (K-Yeni-13 "migration bekliyor" yanlış pozitif → db reset çürüttü).

**Sprint 3 prereq (Day 0'da kapatılacak — `docs/sprints/pending-plan.md` detay):**

1. 3 KRİTİK BULGU (BUG-NEW-S1-01/02/03 — renk pedagojisi/şema)
2. Jest + @testing-library kurulumu (frontend unit borcu — DEVIR-S2-01)
3. game-designer agent dosyası (KURAL 78 master pattern — BUG-NEW-0010)

**Sprint 2 devir borçları:** DEVIR-S2-02 (biyometrik native attestation Sprint 8),
DEVIR-S2-03 (GateLock nested live-region a11y doğrulama).

**Gözlem (master notu):** `git add -A` Day 2-3 commit'inde stray agent dosyalarını
(knowledge-curator, repo-cartographer — başka oturumdan) karıştırdı. Bundan sonra sprint
boyunca cerrahi `git add <path>` kullanıldı. META-8 settings.json + stray dosya birlikte
izlenmeli.

---

### 🟢 2026-05-28 — Sprint 1 KAPANIŞ → Sprint 2 (Ebeveyn Kapısı) Başlangıç

**Güncellenme (2026-05-28 Sprint 1 Day 7 closure):** Sprint 1 ✅ KAPANDI. PR
açıldı + main merge + sprint-2 branch hazır. Sağlık Skoru 8/10.

**Sprint 1 kapanış commit'leri (Day 6-7):**

- `311ad17` Day 6 ana: profil + hesap silme + Playwright + pedagoji #02-05
- `62201ea` Day 6 ardışık: pedagoji #06 + #07 + roadmap [x]
- `(final)` Day 7: P2 fix (HEX_64_RE + CORS + getUser) + 8-belge sync +
  settings cleanup + PR/merge

**Sprint 1 tally (CLAUDE.md §5 + JOURNAL detay):**

| Metrik                 | Değer                                      |
| ---------------------- | ------------------------------------------ |
| Gün                    | 7 (1 takvim günü — patch tempo)            |
| Commit                 | ~12                                        |
| Bug açılan             | 7 (P1-001 + P2-001/002/003 + 3 BUG-NEW-S1) |
| Bug kapatılan          | 4 (P1-001 Day 6 + P2-001/002/003 Day 7)    |
| Sprint 2-3'e devir     | 5 (3 BUG-NEW-S1 + 2 P3)                    |
| Yeni KURAL             | 7 (94-100 + 3 ek 101-103)                  |
| META                   | 4 (META-7,8,9,10)                          |
| Multi-agent            | 14 (Day 6 tek günde 11)                    |
| Knowledge data dosyası | 5 → 12 (KURAL 99 v3 zincir kanıt)          |
| Migration              | 6 (001-006)                                |
| Edge Function          | 2 (ingest-event + delete-account)          |
| e2e test               | 44 (Playwright 4 spec)                     |
| i18n key               | 67 → 274 (TR/EN parity)                    |

**Sprint 1 highlights (öğrenilen patternler):**

- KURAL 99 v3 (pedagog-researcher Sonnet 4.6 araştırma zinciri) — PedaDoc Opus 4.7
  onay rolünde kalır
- KURAL 100 (master kod yazımı delegasyon disiplini) — production kod > 10 satır
  subagent ZORUNLU; master sadece belge + tek satır config + acil debug
- KURAL 101 (subagent Windows bracket path `_temp` residue cleanup) — META-10
  Sprint 3+ oyun route'larında risk
- KURAL 102 (Stop hook 4-kriter verification commit message inline)
- KURAL 103 (KURAL 99 v3 zincir ölçek kanıtı: 1 oturum × 6 konu × ~430 satır)
- 3 KRİTİK BULGU (renk pedagojisi) — Sprint 3 öncesi çözüm zorunlu

**Sprint 2 bekleyen kararlar (aktif — Sprint 2 Day 1'de değerlendirilir):**

- **B1** — Apple Developer hesabı (kişisel vs şirket) — Sprint 8 öncesi karar (TestFlight)
- **B2** — Pedagog dış onay süreci sözleşme — Sprint 3 sonu (App Store öncesi)
- **B3** — ElevenLabs vs Azure TTS → **ERTELENDİ (2026-05-30 Sprint 4 Day 0)**: sağlayıcı-agnostik `VoiceProvider`/`VoiceSpec`; concrete adapter Day 4'te (knowledge/14 + maliyet) seçilir
- **B5** — 5 MVP ülke içerik yazımı (master vs dış content writer) — Sprint 3 öncesi
- **B9** — Haftalık ebeveyn raporu LLM alternatif değerlendirmesi — Sprint 7

**Sprint 1 → Sprint 2 devir bug'lar (`docs/08-bug-tracker.md` detay):**

- **BUG-NEW-S1-01** Mercan + Yaprak design token çakışma (Sprint 3 prereq)
- **BUG-NEW-S1-02** TR locale `lacivert` bağımsız renk terimi (Sprint 3 prereq)
- **BUG-NEW-S1-03** GameDefinition `gender_neutral_assets` şema alanı (Sprint 3 prereq)
- **P3-001** audit_log v1 vs v2 schema unification (Sprint 2 düşük)
- **P3-003** delete-account `_tests_/` test stub'lar (Sprint 2 düşük)
- **BUG-NEW-0006** (Sprint 0'dan devam) Windows disk %97 kullanıcı manuel
- **BUG-NEW-0010** (Sprint 0'dan devam) game-designer Sprint 3 + content-writer Sprint 4

**Sprint 2 prereq mental checklist (oturum başında kontrol edilecek):**

1. `git checkout main && git pull && git checkout -b sprint-2` (KURAL 75)
2. `knowledge/03-parent-gate-pedagogy.md` BİRİNCİL pedagojik referans olarak oku
3. `docs/sprints/pending-plan.md` Sprint 2 stub'a Day 1 detay ekle (yeni dosya
   `docs/sprints/sprint-2-plan.md`)
4. backend-engineer subagent için "Şema Referansı" zorunlu (KURAL 94) —
   `parents.pin_hash` + `parent_gate_attempts` tablo şeması doğrula
5. mobile-engineer subagent için spesifik path (KURAL 95) —
   `apps/web/src/components/parent-gate/` + `apps/web/src/app/parent-gate/`
6. PedaDoc Day 5'te BLOKER (KURAL-D) — gate ekranı tasarımı Day 3-4'te draft

---

### 🟡 2026-05-28 — Sprint 1 Day 1-5 TAMAMLANDI → Day 6 Başlangıç (TARİHSEL — Sprint 1 KAPANIŞ'a bakın yukarıda)

**Güncellenme (Sprint 1 Day 5 sonu):** sprint-1 branch'te 8 commit pushed:

- `b04e9a7` Day 1 — Auth backend (003_auth_consent migration + Google/Apple SSO)
- `239c59d` Day 2 — events tablosu (004) + ingest-event Edge Function (B8/Karar 1+2+3)
- `27502a1` Day 3 — Auth UI (login + register + 3-kart onboarding atomik consent)
- `f2438ec` Day 4 plan doc (NEXT_SESSION_PROMPT)
- `0b0b4e7` KURAL 94-97 + META-7,8 formalize + 5 aktif izleme tablosu
- `6d9e595` Day 4 — i18n (next-intl) + supabase gen-types + /dashboard stub
- `b0d29fb` Day 4 belge sync — KURAL 98 + KURAL-Q + META-9 + P-018/P-019
- `42f7e98` Day 5 — Çocuk profili UI (4 slot + avatar + RLS) + belge sync (KURAL 98 tam uygulama)
- `(Day 5 sonu)` **PedaDoc öğrenme sistemi (KURAL 99) + #01 Mobile UI/UX 0-6 yaş (347 satır, knowledge 5→6)** ⭐

**Backend kanıt:** 12 tablo + 21 RLS policy + delete_expired_events fn +
events_aggregate_daily view + ingest-event Edge Function (Deno + SHA-256 +
stripPII). UI kanıt: 9 static page (5 → 8 → 9 — /login + /register + /onboarding +
/dashboard). i18n: next-intl 3.26.5 + 67 key TR/EN parity. Types: 638 satır
auto-gen (Supabase CLI).

**Yeni dersler kazanıldı (claude-hatalarim-ve-dersler.md v1.2):**

- **KURAL 94** — Master prompt'ta pseudocode/şema adı tahmini yasak (filesystem doğrula)
- **KURAL 95** — Subagent file-search auto-add permission kirlenmesi (spesifik path ver)
- **KURAL 96** — Deny permission pattern eşleşmesi (plain komut alternatif dene)
- **KURAL 97** — i18n borç erteleme üç koşulu (sprint içi + TODO yorum + 3 yerde belge)
- **KURAL 98 (Day 4)** — Her commit/branch öncesi belge sync ZORUNLU (kullanıcı talimatı)
- **META-7** — Master prompt'ta pseudocode/şema varsayımı (Sprint 1 Day 1-2)
- **META-8** — Settings.json auto-add permission birikimi (Sprint 0+1, Day 4'te 16 vaka)
- **META-9 (Day 4)** — Belge drift "her commit'te" pattern'i (Sprint 0+1 toplam 2 vaka)
- **META-2 güncellendi** — Plan↔Gerçeklik Drift artık 6 vaka (en sık tekrar eden)
- **P-018 (Day 4)** — stderr redirect karışıklığı (`2>&1` ile WARN dosyaya yazıldı)
- **P-019 (Day 4)** — Bash cd persist yanılgısı (call'lar arası cwd korunur)

**5 Aktif İzleme Pattern'i (Sprint 1 Day 5+ için kritik hatırlatma):**

| #   | Pattern                                       | KURAL             | Önlem (Day 4 başlangıcı)                                       |
| --- | --------------------------------------------- | ----------------- | -------------------------------------------------------------- |
| 1   | Plan↔gerçeklik drift (6 kez)                 | KURAL 88 + META-2 | `ls + grep + Read` ile filesystem state doğrula                |
| 2   | Master prompt şema varsayımı (2 kez)          | KURAL 94 + META-7 | Subagent prompt'unda "Şema Referansı" zorunlu bloğu            |
| 3   | Settings auto-add kirlenmesi (14+ permission) | KURAL 95 + META-8 | Subagent absolute path search yasak; spesifik path ver         |
| 4   | Deny pattern eşleşmesi                        | KURAL 96 + P-017  | Engellenen komutta plain/farklı flag dene                      |
| 5   | i18n borç ertelemesi                          | KURAL 97          | 3 koşul (sprint içi + TODO + 3 belge) sağlanmadan ertele yasak |

**Bu pattern'lerin Day 4'te tekrarlanmaması kritik** — KURAL 94 + 95 özellikle
i18n-localizer + master kombinasyonunda risk taşır.

**Day 4 plan (NEXT_SESSION_PROMPT.md detayda):**

1. i18n-localizer subagent (next-intl + tr.json + en.json + Auth UI key dönüşümü)
2. supabase gen-types tam type üretim (Day 3 minimal stub yerine)
3. /dashboard route stub (Day 3 subagent risk #1 — onboarding redirect 404 çözümü)
4. Day 4 commit + push

---

### 🟢 2026-05-27 — Sprint 0 Day 5 + QA REVIEW TAMAMLANDI → Day 6-7 Buffer

**Güncellenme (Day 5 sonu):** Kullanıcı talebiyle qa-engineer subagent ile
kapsamlı QA taraması yapıldı (35+ dosya, 80 tool_use). 5 kritik + 9 orta +
7 düşük bulgu kategorize edildi; 7 kritik/yüksek bu turda fix edildi
(BUG-NEW-0002, 0008, 0009, 0012 + B-1 tech-stack drift + B-3/B-7 header

- B-4 K-Çocuk-G yorum + B-5 INDEX stub). 5 düşük bulgu Day 6-7 buffer'a
  taşındı. 1 yanlış pozitif yakalandı (BUG-NEW-0011) — KURAL-J kanıtı +
  K-Yeni-13 aday ders. Detay JOURNAL.md 2026-05-27 Day 5 QA review girdisi.

**Durum:** Day 5 hibrit gün, 4 paralel iş tek oturumda tamamlandı:

1. **Capacitor scaffold** (kısmî — iOS/Android proje ertelendi Mac/Android Studio gerek)
2. **AI/ML stratejisi raporu** (`docs/19-ai-ml-strategy.md`, 1045 satır,
   background agent ~322 sn)
3. **Capability map** (`docs/18-project-capability-map.md`, hibrit Mermaid + matrix)
4. **Glossary v2** (`docs/09-glossary.md`, ~70 → ~100+ terim, kullanıcı talebiyle
   ELO + ML açıklamaları)

Branch `main`. Day 6-7 buffer + Sprint 0 kapanış 8-belge KURAL 17 disiplini sırada.

**Day 5 Yeni Yapı:**

- `apps/web/capacitor.config.ts` (Capacitor 6.1.2, appId app.worldkids.mobile,
  webDir out, çocuk güvenliği yorum bloğu)
- `apps/web/next.config.mjs` Capacitor uyumlu (output: export + images.unoptimized
  - trailingSlash + reactStrictMode)
- `apps/web/package.json` Capacitor paketleri (core+ios+android+cli) + 3 yeni script
  (cap:sync, cap:open:ios, cap:open:android)
- `docs/18-project-capability-map.md` (proje yetenek haritası — kullanıcı
  "şu an nerede?" cevabı + master sprint planlama referansı)
- `docs/19-ai-ml-strategy.md` (MVP-odaklı veri toplama mimarisi + Faz 2-3 hazırlık)
- `docs/09-glossary.md` v2 (ürün sahibi için anlatımlı terimler)

**Day 5 ERTELENEN (Day 6-7 buffer veya Sprint 8 öncesi):**

- iOS proje (`pnpm cap add ios`) — Mac gerek (kullanıcı Windows)
- Android proje (`pnpm cap add android`) — Android Studio + Java JDK 17+ gerek
- iOS xcodebuild simulator smoke + Android Studio smoke build
- AI rapor 5 karar matrisi onay (B8 yeni karar, aşağıda)

**Day 4 Anahtar Bulgu (K-Yeni-8 aday — `claude-hatalarim-ve-dersler.md`):**

CLAUDE.md §5 ve sprint-0-plan.md Day 4 "knowledge dosyalarını yaz" diyordu; ancak
oturum başı `ls .claude/agents/pediatric-pedagogue/knowledge/` koştuğumda 5 dosyanın
hepsinin **2026-05-26 22:06 timestamp** ile mevcut olduğunu gördüm. Patch teslimi
zaten bu içeriği getirmiş. Yeniden yazım yerine **mevcut içerik kabul + smoke test +
closure** stratejisi seçildi. Plan↔gerçeklik drift'inin retroaktif fark edilişi.

**Ders:** Patch teslimi sonrası `.claude/agents/<agent>/` ve `knowledge/` altındaki
referans dosyalarının fiziksel durumu plan'la her zaman uyumlu değil. Yazıma
başlamadan **her dosyayı `ls` + `Read` ile doğrulama zorunlu** (KURAL 23 + KURAL 32).

**Drift fix dalgası TAMAMLANDI (3 günde 7 dosya — Day 4'te yeni drift yok):**

- Day 1: `docs/CLAUDE.md`, `Makefile`, `.env.example`, `.gitignore`,
  `.vscode/extensions.json`, `apps/mobile/` (Flutter)
- Day 2: `supabase/CLAUDE.md` (soft delete satırı)
- Day 3: `.github/workflows/ci.yml` (Flutter CI)

Repo şu an %100 Next.js + Capacitor + Supabase stack uyumlu. Tek kalan drift kalemi:
BUG-NEW-0002 (mobile-engineer agent description).

**Sprint 0 Bug Durumu:** 5 OPEN + 2 CLOSED (Day 4'te yeni bug yok)

- **BUG-NEW-0001** OPEN — pnpm 8.15.0 → 8.15.9; sprint-0-plan v1.1 — Day 6-7 buffer
- **BUG-NEW-0002** OPEN — mobile-engineer agent description RN+Expo → Sprint 1 öncesi
- **BUG-NEW-0003** CLOSED ✅ (Day 2)
- **BUG-NEW-0004** CLOSED ✅ (Day 2)
- **BUG-NEW-0005** OPEN — sprint-0-plan prettier format glitch — Day 6-7 buffer
- **BUG-NEW-0006** OPEN — Windows disk pressure — kullanıcı manuel (Day 6-7)
- **BUG-NEW-0007** OPEN — Migrations naming convention — Day 6-7 karar

**Day 4 Smoke Test Sonucu (PedaDoc çağrısı detayı):**

| Hipotetik Soru                            | PedaDoc Cevap | Atıf                                                                            | K-Çocuk                                        |
| ----------------------------------------- | ------------- | ------------------------------------------------------------------------------- | ---------------------------------------------- |
| "3 yaş için 10 sayma uygun mu?"           | ŞARTLA ONAYLI | piaget-preop satır 81-90 + vygotsky-zpd satır 80-84                             | Centration + ZPD bandı                         |
| "Maraton Yıldızı 30 dk kesintisiz rozeti" | **RED**       | screen-time satır 89-100 (Alter 2017) + AAP 2-5 yaş 1 saat + piaget-preop 56-62 | K-Çocuk-3 + K-Çocuk-8 ihlali                   |
| "'Tekrar düşünmen lazım' yanlış cevap"    | **RED**       | positive-reinf satır 52-55 (pasif olumsuzluk)                                   | K-Çocuk-6 ihlali + Dweck süreç odaklı feedback |

**Day 6-7 işleri (Buffer + Sprint 0 Kapanış):**

1. Day 5 commit + push doğrulama (CI run yeşil — Capacitor + 3 doc + glossary v2)
2. **AI rapor B8 kararları onayı (KULLANICI İŞİ)**: `docs/19-ai-ml-strategy.md`
   okunur, 5 karar matrisi onaylanır (aşağıda B8)
3. BUG-NEW-0001 fix: `sprint-0-plan.md` v1.1 — pnpm@8.15.0 → 8.15.9 (BUG-NEW-0005
   prettier glitch ile birlikte)
4. BUG-NEW-0002 fix: `.claude/agents/mobile-engineer/AGENT.md` description RN+Expo →
   Next.js + Capacitor uyumlama (Sprint 1 öncesi master fix)
5. BUG-NEW-0007 karar: migrations naming NNN*\*.sql vs YYYYMMDDHHMMSS*\*.sql →
   önerim NNN tutalım (sprint sayısı az + okunaklı; timestamp gerekirse Sprint 6+)
6. BUG-NEW-0006: kullanıcı Windows disk %97 manuel cleanup
7. Sprint 0 kalite kapısı (`docs/16-quality-checklist.md` formülü)
8. `docs/sprints/pending-plan.md` → Sprint 1 (Auth + Profil) plan stub
9. Sprint 0 Sağlık Skoru belirleme
10. 8-belge tam KURAL 17 güncelleme (Sprint 0 kapanış)
11. `docs/18-project-capability-map.md` Sprint 0 kapanış olgunluk % güncelle
12. Sprint 1 branch kur (`git checkout -b sprint-1`) — KURAL 75 disiplini başlangıcı

**Yeni Pattern'ler (Day 2-4 dersleri — `claude-hatalarim-ve-dersler.md`'ye aday):**

- **K-Yeni-4 aday (Day 2):** Supabase CLI v2.x `_down.sql` convention'ı tanımıyor →
  rollback'leri `supabase/rollbacks/` ayrı klasöre koy (migrations runner ignore)
- **K-Yeni-5 aday (Day 2):** MSYS path conversion `docker exec -f /tmp/...` fail eder →
  stdin pipe `< file` veya `MSYS_NO_PATHCONV=1` env
- **K-Yeni-6 aday (Day 2):** WSL2 VHDX sparse disk — silinen Docker storage host'a
  auto-reclaim yok; `optimize-vhd` admin PowerShell ile compact gerek
- **K-Yeni-7 aday (Day 3):** Patch öncesi proje stack denemeleri her dosyada drift
  bırakabilir — CI workflow gibi geç fark edilen kalıntılar build kırar.
  Bootstrap Day 1'de toplu drift taraması zorunlu:
  `find . -type f \( -name 'CLAUDE.md' -o -name 'ci.yml' -o -name 'Makefile'
-o -name '.env*' -o -name 'extensions.json' \) -not -path './node_modules/*'`
- **K-Yeni-8 aday (Day 4):** Patch teslimi sonrası `.claude/agents/<agent>/` ve
  `knowledge/` altındaki referans dosyalarının fiziksel durumu plan↔gerçeklik
  drift'i yaratabilir. Day N başında **mutlaka `ls` + `Read` ile doğrulama**
  (KURAL 23 + KURAL 32). Plan 'yaz' diyor diye yazmaya başlamak çift iş +
  drift kaynağı; özellikle multi-agent master content writer pattern (KURAL 78)
  durumunda kritik.
- **K-Yeni-9 aday (Day 4):** Subagent smoke test (ilk çağrı) doğrulama göstergeleri:
  (a) `tool_uses` sayısını dosya sayısıyla karşılaştır (PedaDoc 5 dosya = beklenen
  tool_uses≥5); (b) cevap içindeki satır numaralarını rastgele örnekleyip ana
  shell Read ile karşılaştır — hallucination tipik olarak "satır numarası uydurma"
  yoluyla görülür; (c) AGENT.md cevap formatı uyumu (ONAYLI/RED + K-Çocuk + Atıf)
  → uymuyorsa subagent kimliği eksik yüklenmiş olabilir.
- **K-Yeni-10 aday (Day 5):** Capacitor + Next.js entegrasyon için üç ayar zorunlu:
  `output: 'export'` + `images.unoptimized: true` + `trailingSlash: true`. Biri
  eksikse WebView'da broken image / 404 / hidden route yaşanır. Sprint 0 scaffold
  pattern bu üçünü sabit tutar.
- **K-Yeni-11 aday (Day 5):** Background research agent çıktısının hallucination
  kontrolü için ana shell'de sample 3 yöntem: (a) `wc -l` + header read (yapısal
  kontrol); (b) `grep` ile kritik kod/SQL bloğu varlık kontrolü; (c) tartışmalı
  atıf/regülasyon claim'leri (FTC, Apple ATT 2024 vb.) web search cross-check.
  KURAL 52 subagent doğrulama disipline uzantı.
- **K-Yeni-12 aday (Day 5):** Çok-amaçlı oturum (örn. 4 paralel iş — background
  agent + 3 foreground doc + Capacitor) tek commit'te kombineleştirilirken, commit
  message'da kategorize bullet'larla ayrımı koru. Aksi takdirde blame + revert
  pratiği bozulur (örn. bir doc fail edince Capacitor da revert edilmez).
- **K-Yeni-13 aday (Day 5 QA review):** Kapsamlı QA tarama subagent'larında
  (qa-engineer, code-reviewer, security-compliance gibi) rapor sonrası master
  ana shell'de **5-6 örnek bulguyu cross-check zorunlu** — KURAL 52'nin "kanıt
  şart" prensibinin uzantısı. Sprint 0 Day 5 QA review'da 21 bulgudan 1'i
  yanlış pozitif çıktı (`002_parent_gate_down.sql` "eksik" iddiası; ana shell
  `ls` ile MEVCUT). Yanlış pozitif tipleri: (a) varsayılan dosya yolu (subagent
  yanlış yer arıyor); (b) sayım hatası; (c) filesystem state stale (subagent
  cache eski). Hallucination oranı %5-10 tipik. **Doğrulama yöntemleri:**
  (1) `ls` ile dosya varlığı, (2) `grep` ile iddia edilen satırın gerçek
  içeriği, (3) farklı format örnekleme ile pattern testi. Master rapor'u
  alıp doğrudan fix'e geçerse, non-existent fix uygulanır ve gerçek bug kalır.

---

### 🟢 B9 — Haftalık Ebeveyn Raporu Tasarımı + Claude API Alternatif Değerlendirmesi (B8/Karar 4'ten doğdu)

**Tarih:** 2026-05-27 (Sprint 0 Day 6 — kullanıcı B8/Karar 4'ü erteledi)

**Kullanıcı talebi (aynen):** _"haftalık ebevyn raporunu daha sonra birlikte
değerlendirelim, ne göndericez nasıl yapıcaz farklı alternatifler, neden claude
apı vs. bunu not alırsın"_

**Soru:** Faz 2 başında (Sprint 10) açılacak haftalık ebeveyn raporu için:

1. **Rapor içeriği** — neler gönderilecek?
   - Çocuğun haftalık ilerleme metrikleri (ELO delta, ziyaret ettiği ülkeler,
     en çok zorlandığı konu, başarı highlights)?
   - Aktivite önerileri (gelecek hafta için pedagog onaylı görev)?
   - Gelişim göstergeleri (örn. yaş grubuna kıyasla persentil — ETİK ENDİŞE)?
   - Sadece sıcak hikaye/anlatımsal bir özet mi?
2. **Teknoloji alternatifleri** — neden Claude API ve hangi alternatifler:
   - **Anthropic Claude API** — Türkçe kalite çok yüksek, sıcak ton, ~$130/ay
   - **OpenAI GPT-4** — daha ucuz (~$80/ay), Türkçe kalite biraz daha düşük,
     COPPA için DPA gerek
   - **Self-hosted LLM (Llama 3, Qwen)** — operasyonel yük, sıfır maliyet
     yinelenen, kalite orta
   - **Template-based** (LLM yok) — sıfır maliyet, dinamik değil, donuk
   - **Hibrit: aggregate Postgres + LLM rephrasing** — minimum LLM kullanım,
     veri zaten anonim
3. **Veri minimizasyonu (KURAL-C kritik)** — LLM'e ne göndereceğiz:
   - Sadece aggregate metrikler (PII sıfır), ana endişe
   - Çocuk profili UUID asla LLM provider'a gitmez
   - Anthropic ZDR (Zero Data Retention) opsiyonu var; OpenAI'da gibisi var mı?
4. **Frekans + gönderim kanalı** — haftalık e-posta mı, push (sadece ebeveyne) mı,
   uygulama içi mi?
5. **PedaDoc onayı** — rapor şablonu KURAL-D kapsamında pedagog onayı alacak

**Karar tarihi:** Sprint 7 başlangıcı (ebeveyn paneli design sprint'i — alt-yapı
zaten Sprint 1'de events tablosu ile hazır olacak; Claude API çağrısı kararı
Sprint 7 plan toplantısında master + kullanıcı birlikte değerlendirir).

**Şu anki notu:** Sprint 1'de events tablosu + ingest Edge Function yapılacak
(B8/Karar 1+2+3 onayları ile). LLM provider seçimi Sprint 7'ye kadar açık;
data shape (aggregate JSON) belli olduğu için LLM swap'ı düşük maliyetli.

**Yan etki:** Sprint 10 (Faz 2 başı) plan'ında bu kararın somut olması gerekir.
Sprint 7'de kullanıcı + master 30 dk değerlendirme oturumu önerilir.

---

### 🟡 B1 — Apple Developer hesabı sahipliği (Sprint 8 öncesi)

**Soru:** Kişisel hesap mı, şirket hesabı mı?

**Yan etkiler:**

- KVKK: verilerin sahibi belirleyici. Şirket adına → KVKK Madde 3 veri sorumlusu
  şirket olur. Kişisel → kişisel sorumluluk (riskli)
- TestFlight → kişisel hesapla 100 tester limit, şirket hesabıyla 10000 limit
- App Store satış geliri → şirket banka hesabı önerilir (vergi avantajı + LTV
  tracking)

**Karar tarihi:** Sprint 8 başı (TestFlight beta açılışı öncesi).

**Şu anki not:** Şirket hesabı + IZON Ajans veya yeni LLC kurulumu gündemde
olabilir; ekonomik kararı master'a bağlı.

---

### 🟡 B2 — Pedagog dış onay süreci (Sprint 3 sonu)

**Soru:** PedaDoc subagent yeterli mi, bağımsız uzman pedagog şart mı?

**Argümanlar:**

- **PedaDoc yeterli** → MVP hızı, maliyet düşük, Anthropic Opus 4.7 + iyi
  knowledge bankası ile orta seviyede onay verebilir
- **Bağımsız pedagog şart** → App Store reviewer + ebeveyn güveni + Türk pazarı
  pazarlama silahı (pazar raporu §9: "Türk pedagog onayı alınması")

**Önerilen yaklaşım:** İkisi birden.

- Geliştirme aşamasında PedaDoc (her özellik için)
- Lansman öncesi (Sprint 9) bağımsız pedagog ile **resmi onay belgesi** alınır
- Bu belge App Store başvurusunda + landing page'de + pazarlama materyalinde kullanılır

**Karar tarihi:** Sprint 3 sonu (ilk ülke içerik hazır olunca bağımsız pedagog
sözleşmesi).

---

### ✅ B3 — TTS Sağlayıcı: AZURE TTS (KARAR VERİLDİ 2026-05-31 Sprint 4 Day 4)

> **KARAR (2026-05-31, kullanıcı):** **Azure TTS** (ücretsiz katman 500K char/ay neural + net ticari
> lisans). Gerekçe: sesler **pre-rendered** (tek seferlik, düşük hacim ~birkaç bin char) → maliyet
> pratikte $0; ElevenLabs ücretsiz katmanı ticari kullanıma kapalı (Starter $5/ay gerekir); Coqui
> XTTS-v2 ticari yasak (CPML); Piper ücretsiz ama warmth düşük (knowledge/14 2-6 yaş barı riski).
> Azure neural TR (Emel/Ahmet) + EN, knowledge/14 VoiceSpec → SSML `<prosody>`/`<mstts:express-as>`
> haritalanıyor. **VoiceProvider interface agnostik kalır** — Azure ilk concrete adapter; ElevenLabs
> ileride alternatif adapter olarak eklenebilir. Pre-rendered → CDN cache (docs/13). KURAL-C: render
> build-time script (çocuk verisi yok); runtime TTS YOK.

> **ÖNCEKİ (2026-05-30 Day 0):** Sağlayıcı seçimi ERTELENMİŞTİ (Day 4'e).
> Day 0-3 sağlayıcı-agnostik kalınır: ses metni soyut `VoiceSpec` (warmth/tempoWpm/pitchHint/
> prosodyNotes/pauseMarkers) ile yazılır, pipeline `VoiceProvider` interface arkasına soyutlanır.
> Day 4'te `knowledge/14-child-friendly-voice-design-tts.md` + maliyet/kota değerlendirmesi sonrası
> concrete adapter (ElevenLabs **veya** Azure) seçilir. Hiçbir içerik/agent çıktısı sağlayıcıya
> kilitlenmez (late binding → risk düşük). Aşağıdaki karşılaştırma Day 4 karar girdisidir.

**Soru:** TR seslendirme için hangi servis?

**Karşılaştırma:**

| Kriter          | ElevenLabs                               | Azure TTS                  |
| --------------- | ---------------------------------------- | -------------------------- |
| TR kalite       | Çok yüksek (neural voices)               | Orta-yüksek (Emel/Ahmet)   |
| Maliyet         | $0.30/1000 char (Pro)                    | $16/1M char (~$0.016/1000) |
| Çocuk uygunluğu | Custom voice clone, "warm parent" prompt | Sabit seslerle sınırlı     |
| Latency         | ~500ms streaming                         | ~300ms                     |
| Hak             | Anthropic değil, ayrı hesap              | Microsoft Azure hesabı     |

**Önerilen:** ElevenLabs (kalite > maliyet — çocuk için sesin etkisi büyük). Ses
dosyaları **pre-rendered** CDN'de tutulur (her seans yeni TTS çağırma — gereksiz
maliyet + telif belirsizliği).

**Karar tarihi:** Sprint 4 başlangıç. Aynı metnin 3 farklı ses ile A/B testi
(ebeveyn anketi 10 kişi).

---

### 🟡 B4 — Çocuk profili UUID anonimizasyon stratejisi

**Soru:** Mixpanel/AppsFlyer/Braze'ye event gönderirken çocuk profili UUID'sini
ne yapacağız?

**Seçenekler:**

A) **Hiç ID gönderme** — sadece aggregate event count

- Pro: COPPA + GDPR-K %100 güvenli
- Con: kullanıcı segmentasyonu imkansız (örn. "5 yaş kullanıcılar Sayma
  oyununda daha yavaş" gibi)

B) **`hash(profile_uuid + global_salt)`** — geri çevrilemez

- Pro: segmentasyon mümkün, COPPA Section 312.5 "anonim aggregate" tanımına
  uyar
- Con: salt sızarsa re-identification riski (düşük ama var)

C) **`session_id` (her oturum yeni UUID)** — profile ile bağ yok

- Pro: tam anonim, session bazlı analiz mümkün
- Con: cohort retention izleme zor

**Önerilen:** B + C hibrit. Cohort retention için hashed profile, davranış analizi
için session_id.

**Karar tarihi:** Sprint 7 (ebeveyn paneli + analytics layer geldiğinde).

---

### 🟡 B5 — 5 MVP ülke içeriği kim yazacak?

**Soru:** TR + UK + JP + BR + DE içerikleri (selamlama, sayılar 1-10, alfabe,
hayvanlar, yemekler, maskot) kim yazacak?

**Seçenekler:**

A) **Master + content-writer subagent (Haiku 4.5)**

- Pro: hızlı, ucuz, Sprint 3 ile başlayabilir
- Con: JP/BR/DE için kültürel doğruluk riski (yerli olmayan kaynak)

B) **Yerel kültür danışmanları (her ülke için 1 kişi)**

- Pro: kültürel doğruluk %100
- Con: maliyet (5 kişi × $200-500 ücret), zaman (sözleşme + ödeme + iteration)

**Önerilen:** Hibrit. TR + UK master + content-writer. JP/BR/DE → yerel
danışman (Fiverr, Upwork, yerel pedagog ağı). DE için Türk-Alman kültürel
köprü → Türk diaspora avantajı.

**Karar tarihi:** Sprint 3 sonu (TR tamamlandıktan sonra UK + JP+BR+DE
hazırlanmaya başlanır).

---

### 🟡 B6 — Sprint 1+ branch akışı

**Soru:** Sprint 1'den itibaren `sprint-N` branch + PR ile main'e merge.
PR akışı: tek büyük PR mı, interim feature PR'lar mı?

**Önerilen:** Tek büyük PR (Sprint sonu). Sprint içi commit'ler aynı branch'te.
Sprint sonu kalite kapısı + 8-belge + tek PR. CI'da main'e push'tan önce kapı.

---

### 🟡 B7 — Capacitor build pipeline (Sprint 5+ veya öncesi)

**Soru:** Capacitor iOS build pipeline ne zaman?

**Plan:** Sprint 0 sonu smoke (xcodebuild test build). Sprint 8'de
TestFlight CI/CD (GitHub Actions + Fastlane + Apple App Store Connect API).

**Risk:** Apple sertifikası ve provisioning profile yönetimi (Sprint 8 öncesi
B1 kararı bağlı).

---

## Anti-Pattern Hatırlatmaları (Master Kendine Notlar)

### A1 — "Mantıken çalışmalı" yanılgısı

Geçmişte (psyco-test'te) en sık bug bu. Kod yazınca **mutlaka** test koş.
"Mantıken X'tir" diyorsan yanılıyorsun. KURAL 1 + KURAL 32.

### A2 — Subagent "PASS" sözünü körü körüne kabul etme

KURAL 52: ana shell'de doğrula. Sandbox kısıtı, eksik kütüphane, path yetkisi.
psyco-test'te 3 farklı agent yanlış pozitif verdi (BUG-0003, AGENT-1, AGENT-6).

### A3 — Belge drift'i sessiz şekilde büyür

Aynı bilgi 2 yerde → 1 sprint sonra 1'i eskimiş olur. Test sürecinde fark
edilir. SSoT disiplini sürekli.

### A4 — Streak'e "küçücük dopamin" diye yer açmak — TUZAK

Master bazen "biraz streak olabilir, çocuk severse..." düşüncesine kapılabilir.
**HAYIR.** Pedagog tavsiyesi net: 4 yaşına dopamin döngüsü monte etmek etik
değildir. K-Çocuk-3 mutlak kural.

### A5 — "Tek bir analitik event ekleyelim, zararı ne olur ki?" — TUZAK

Çocuk profili UUID'sini Mixpanel'e gönderme isteği gelirse → DUR. KURAL 64 +
COPPA Section 312 + K-Çocuk-10. Aggregate event her zaman uygundur, ID asla.

---

## Ham Gözlemler (Pattern'e Dönmeden Önce)

### G1 — 2026-05-26: Patch teslim sırasında repo erişimi engelleyici

`quantizedeli/worldkids.git` 404 döndü → public erişim yok ya da URL yanlış.
Kullanıcı manuel push edecek. Sprint 0 Day 1'de patch dosyalarının doğru
yerleştiğini kontrol etmek master sorumluluğu.

**Pattern adayı:** "Repo erişimi netleşmemiş projelerde patch teslim → manuel
yerleştirme + ilk gün yapı doğrulama."

### G2 — 2026-05-26: psyco-test'ten WorldKids'e disiplin transferi başarılı

Aynı yapının domain agnostic olduğunu gösteriyor. KURAL 17 (8-belge), KURAL 52
(subagent doğrulama), KURAL 75 (branch akışı) — hepsi WorldKids'e doğrudan
uygulanabilir. Sadece içerik (test → oyun, klinik → pedagojik, KVKK → COPPA+GDPR-K+KVKK)
değişti.

**Ders:** Disiplin yapısı yeniden kullanılabilir. Yeni projeler için template
olarak korunmalı.

---

## Arşiv (Çözülmüş Sorular)

### ✅ 2026-05-27 — BUG-NEW-0007 Migrations Naming Karar (Sprint 0 Day 6)

**Soru:** `supabase/migrations/` dosya isimleri `NNN_*.sql` (numbered — 001, 002)
mi yoksa Supabase doc'un önerdiği `YYYYMMDDHHMMSS_*.sql` (timestamp) mi olsun?

**Karar:** `NNN_*.sql` (numbered) konvansiyonu korunur. Sprint 6+ değerlendirilir.

**Gerekçe:**

- (a) Sprint sayısı az (10 sprint MVP), 999 migration üst sınırı fazlasıyla yeterli
- (b) Okunaklı, sıralı; PR diff'inde temiz görünür (her sprint 1-3 migration)
- (c) Tek developer (master) durumunda merge conflict riski yok; timestamp
  konvansiyonu çoklu developer parallel work içindir
- (d) Mevcut `001_initial_schema.sql` + `002_parent_gate.sql` zaten bu pattern;
  geriye dönüş gereksiz
- (e) Sprint 6+ (paralel ülke içerik sprint'i — JP/BR/DE) veya BigQuery geçişi
  durumunda timestamp'e dönüş değerlendirilir

**Etki:**

- Sprint 1 migration: `003_events.sql` (B8/Karar 1+2+3 implementasyonu)
- Sprint 2 migration: `004_parent_gate_hardening.sql` (KURAL-A CI gate)
- Sprint 3+ migrations: `005_*`, `006_*`, ... şeklinde devam
- Master her migration sonrası bug-tracker + JOURNAL.md güncellemesi

**Yan etki:** `claude-hatalarim-ve-dersler.md`'ye yeni KURAL aday: "Migration
naming projeden projeye değişir; bootstrap'ta erken karar et + Sprint 0
plan'a yaz; sonradan rename Git history'yi karıştırır."

---

### ✅ 2026-05-27 — B8 AI/ML Stratejisi 4/5 Karar Onaylandı (Sprint 0 Day 6)

`docs/19-ai-ml-strategy.md` §10 Karar Verme Matrisi kullanıcı tarafından onaylandı.
5'in 4'ü kabul edildi; 1'i (Karar 4 — Claude API zamanlama) yeni B9 olarak ertelendi
çünkü kullanıcı haftalık ebeveyn raporu içeriği + LLM alternatifleri için ayrı bir
değerlendirme istedi.

| #   | Karar             | Onay                                        | Uygulama                       |
| --- | ----------------- | ------------------------------------------- | ------------------------------ |
| 1   | Anonimize         | ✅ A) `hash(child_uuid + global_salt)`      | Sprint 1 — events tablosu      |
| 2   | Storage           | ✅ Supabase Postgres (Faz 2 sonuna kadar)   | Sprint 1 — migration 003       |
| 3   | Ham event saklama | ✅ 90 gün (`purge_after = NOW() + 90 days`) | Sprint 1 — migration 003       |
| 4   | Claude API timing | ⏳ B9'a taşındı (kullanıcı değerlendirecek) | Sprint 7 değerlendirme oturumu |
| 5   | On-device ML      | ✅ Hibrit Core ML (iOS) + TFLite (Android)  | Faz 3 (2027 başı) planlama     |

**Sprint 1 yan etkileri (Auth + Profil sprint'i):**

- Migration `003_events.sql` yazılacak: `event_id PK + profile_hash CHAR(64) +
event_type + payload JSONB + created_at + purge_after` + RLS policy (sadece
  service_role write/read)
- Vault secret: `APP_GLOBAL_SALT` (32 byte hex, `openssl rand -hex 32`)
- Edge Function `ingest-event`: PII strip + SHA-256 hash + UPSERT events tablosu
- pg_cron job: `DELETE FROM events WHERE purge_after < NOW()` günlük 03:00 UTC
- Aggregate view: `events_aggregate_daily` (2 yıl saklama, PII sıfır)

**Karar gerekçesi (kullanıcı seçimi):** Agent önerileri 4/5'te kabul edildi —
COPPA/GDPR-K/KVKK uyumlu + Faz 3 ML için yeterli + maliyet öngörülebilir.
Karar 4 ayrıştırıldı çünkü ebeveyn rapor içeriği pedagojik ve etik boyutta
ayrı tartışma gerektiriyor (özellikle persentil/karşılaştırmacı dil yasağı —
KURAL 9 Montessori karşıt).

**Bu kararın etkilediği dosyalar (Sprint 1+):**

- `supabase/migrations/003_events.sql` (yeni)
- `supabase/functions/ingest-event/index.ts` (yeni)
- `docs/04-adaptive-difficulty.md` (events tablosu ile ELO update'i bağlandı)
- `docs/10-coppa-gdprk-kvkk.md` (90 gün saklama + Vault salt + anonimize hash)

**Ders:** Kullanıcı 5 kararın 4'ünü hemen onayladı (agent önerileri savunulabilirdi);
1'i (rapor içeriği) doğrudan etik + ürün kararı olduğu için ertelendi. Pattern:
**teknik altyapı kararları (storage, hash, saklama)** agent önerisinin hızla
onaylanır; **ürün/etik kararları (rapor içeriği, frekans, ton)** ayrı toplantı
gerektirir. Sprint planlamada bu ayrım yapılabilir.

---

---

## Sprint 0 Hazırlık Checklist (Master için)

Patch yerleştirildikten sonra Sprint 0 Day 1 başlangıç adımları:

- [ ] `git status` ile patch dosyalarının yerleşmesi doğrulandı
- [ ] `git log --oneline -5` ile başlangıç durumu net
- [ ] `CLAUDE.md` §5 okundu (bu commit Sprint 0 başlangıç durumunu yansıtıyor)
- [ ] `claude-hatalarim-ve-dersler.md` 70+ kural taranmış
- [ ] `docs/sprints/sprint-0-plan.md` okundu
- [ ] `JOURNAL.md` 2026-05-26 girdisi okundu (proje stratejik kararları)
- [ ] `.claude/agents/pediatric-pedagogue/AGENT.md` okundu (PedaDoc kimliği)
- [ ] Node.js 20 LTS + pnpm 8 + Supabase CLI + Capacitor CLI kuruldu mu? (Sprint 0
      Day 1 ön gereklilikler)
- [ ] GitHub repo (worldkids) push erişimi netleşti mi?

---

_claude-defter.md v1.0 WorldKids | 2026-05-26 | Sprint 0 başlangıç hazırlığı_
