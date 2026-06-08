# Tekrar Eden Hata Pattern'leri (META + P)

> **Parça:** `dersler/05-pattern-hatalar.md` — Hub: [`claude-hatalarim-ve-dersler.md`](../claude-hatalarim-ve-dersler.md) > **Kapsam:** Sprint 0-3 boyunca **3+ kez tekrar eden** hata pattern'leri (META-1…13)
>
> - pipeline hata kayıtları (P-yeni-1/2, P-001…008). Bunlar formal KURAL'a dönüşmüş
>   olsa da (KURAL 81-107), buradaki sayısal kanıt gelecek sprintlerde
>   önceliklendirme içindir.
>
> Kural tanımları: çekirdek → [`01-cekirdek-kurallar.md`](01-cekirdek-kurallar.md) ·
> tooling → [`03-tooling-platform.md`](03-tooling-platform.md) ·
> delegasyon → [`04-delegasyon-ogrenme.md`](04-delegasyon-ogrenme.md).

---

## META — Sprint 0-3 Tekrar Eden Hata Pattern'leri

### META-1 — Stack Drift (12+ Yer) — ÇOK KRİTİK

**Pattern:** RN+Expo+MMKV+Reanimated+Detox stack denemesi proje patch öncesinde
her yere yayılmış. Sprint 0'da **12+ farklı yerde** drift fix gerekti:

1. `apps/mobile/` (Flutter klasör) → Day 1 silindi
2. `docs/CLAUDE.md` (RN+Expo) → Day 1 stub redirect
3. `Makefile` (Flutter komutları) → Day 1
4. `.env.example` (EXPO*PUBLIC*) → Day 1
5. `.gitignore` (RN artıkları) → Day 1
6. `.vscode/extensions.json` (RN ext) → Day 1
7. `.github/workflows/ci.yml` (Flutter CI) → Day 3 yeniden yaz
8. `.claude/agents/mobile-engineer.md` (RN+Expo) → Day 5 yeniden yaz
9. `.claude/agents/qa-engineer.md` (RN+RNTL+Maestro) → Day 5 yeniden yaz
10. `.claude/agents/i18n-localizer.md` (apps/mobile/src/screens/) → Day 5 fix
11. `docs/02-tech-stack.md` (EAS Build) → Day 5 Xcode Cloud
12. `CLAUDE.md` (Reanimated + Detox refs) → Day 5 §3 yeniden yaz

**META-DERS:** Bootstrap Day 1 drift taraması yapılsa bile **agent description
dosyaları + CI workflow** geç fark edilir. **Sprint 0 Day 1 checklist:**

```
- [ ] Stack referansları toplu tarama (KURAL 81 + 87)
- [ ] .claude/agents/*.md description satırları doğrudan oku
- [ ] CI workflow yaml açıkça oku
- [ ] docs/02-tech-stack.md tam revize
- [ ] CLAUDE.md §1 + §3 stack doğru mu kontrol
```

### META-2 — Plan ↔ Gerçeklik Drift (6 Kez — En Sık Tekrar Eden) 🔴

**Vakalar (kronolojik):**

1. **Sprint 0 Day 4:** `knowledge/` 5 dosyası planda "yaz", gerçekte mevcut (patch).
2. **Sprint 0 Day 5:** CLAUDE.md §3 multi-agent kadrosu 6 agent listeliyor; gerçek
   `.claude/agents/` 10 agent (6 ekstra + 2 eksik).
3. **Sprint 0 Day 5:** `packages/shared/src/index.ts` `CHILD_AGE_BANDS` 3 band;
   SQL schema 4 band.
4. **Sprint 0 Day 6:** BUG-NEW-0001 + BUG-NEW-0002 fix zaten Day 5'te yapılmış,
   tracker hâlâ "TESPIT" gösteriyor (status drift).
5. **Sprint 1 Day 1:** Master prompt "users tablosu update" yazdı; gerçek tablo
   adı `parents` (KURAL 88 ile son saniyede yakalandı).
6. **Sprint 1 Day 3:** NEXT_SESSION_PROMPT.md "events tablosu Day 3'te yapılacak"
   diyor; aslında Day 2'de yapıldı (pending-plan zamanında update edilmedi).

**META-DERS:** Bu **en sık tekrar eden pattern**. Her Day başında plan vs filesystem
state karşılaştırma zorunlu. Sadece dosya varlığı değil, içerik de eşleşmeli
(KURAL 32 + 88). **Sprint 1+ önlem:** Sprint başı checklist'e zorunlu satır:

```bash
# Her Day başlangıcında 30 sn:
ls supabase/migrations/ && wc -l supabase/migrations/*.sql
grep -n "TESPIT\|OPEN" docs/08-bug-tracker.md | head
grep -rn "TODO\|FIXME" apps/web/src/ packages/shared/src/ | head
git diff main --stat
```

Çıktı pending-plan ile uyumsuzsa → önce drift'i kapat, sonra yeni iş.

### META-3 — Belge SSoT İhlali (2+ Kez)

**Vakalar:**

1. `pnpm@8.15.0` (docs/02-tech-stack.md + sprint-0-plan.md) vs `8.15.9` (package.json)
2. `CHILD_AGE_BANDS` (packages/shared) vs `age_group CHECK` (SQL) — 3 vs 4 bant

**META-DERS:** Numerik/listelik değerler kod tarafında tek yerde kalmalı;
dokümantasyon referans verir, kopya tutmaz. Sprint 1'de SSoT parity test
yazılması düşünülmeli (`tests/integration/schema-shared-parity.test.ts`).

### META-4 — Subagent Hallucination (%5-10 Oran)

**Pattern:** Subagent rapor "X eksik / Y yanlış" der; gerçekte X mevcut. Day 5
QA review'da 21 bulgudan 1'i yanlış pozitif.

**META-DERS:** KURAL-J + KURAL 89 + 91 + 93 birleşik uygulama. Her subagent
çağrısı sonrası ana shell doğrulama.

### META-5 — Windows-Spesifik Tooling Hataları (3+ Kez)

**Vakalar:**

1. `fnm` PATH inheritance eksik (Day 1) — KURAL 83
2. Supabase CLI `scoop` PATH eklenmemiş (Day 2)
3. MSYS path conversion docker exec fail (Day 2) — KURAL 85
4. WSL2 VHDX sparse disk %97 dolu (Day 2) — KURAL 86

**META-DERS:** Bash tool prefix pattern standardize edilmeli. Sprint 1'de
`.claude/hooks/` veya `scripts/bash-prelude.sh` ile prefix otomasyonu
düşünülebilir.

### META-6 — Prettier Auto-Format Drift (5+ Kez Sprint 0 Day 5)

**Pattern:** `PostToolUse` hook `auto-format.mjs` her Edit sonrası prettier
çalıştırıyor; markdown tablolar/listler beklenmedik formatta dönüyor.
Day 5 vakaları: cap map TL;DR bullet parsing, glossary v2 tablo padding,
pending-plan list nesting, 08-bug-tracker tablo alignment.

**META-DERS:** Prettier ayarları `.prettierrc` ile sıkı tutulmalı; markdown
için `proseWrap: 'preserve'` + `printWidth: 100` test edilmeli (Day 6-7).
BUG-NEW-0005 ile birleşik fix.

### META-7 — Master Prompt'ta Pseudocode/Şema Varsayımı (Sprint 1 Day 1-2) 🟠

**Vakalar:**

1. **Sprint 1 Day 1:** Master prompt'ta `users tablosu update` yazıldı; gerçek
   tablo `parents` (auth_user_id FK ile). KURAL 88 (filesystem doğrulama) ile
   son saniyede yakalandı.
2. **Sprint 1 Day 2:** Master prompt pseudocode'unda `audit_log.event_type`
   kolonu kullanıldı; gerçek schema `audit_log.action + table_name + actor_uid +
row_id + payload`. backend-engineer subagent KURAL 32 (varsayım yasağı) ile
   001_initial_schema.sql'i okuyup doğru kolonlara çevirdi (subagent master'ı
   kurtardı bu sefer).

**META-DERS:** Master subagent prompt'u yazarken pseudocode'daki her
tablo/kolon/path adı **kanıt commit'i ile birlikte** verilmeli (KURAL 94).
Aksi takdirde subagent kanıt yokluğunda master'ın yanlış varsayımını
kopyalar, sessiz bug doğar.

**Sprint 2+ önlem:** Master prompt template'ine zorunlu "Şema Kanıt"
bölümü eklenmeli:

```markdown
## Şema Referansı (master master ana shell'de doğruladı)

- Tablo X: kolonlar A, B, C (kanıt: 001_initial_schema.sql:LL-MM)
- RLS policy P: `USING (...)` (kanıt: 003_auth_consent.sql:LL)
```

### META-8 — Settings.json Auto-Add Permission Birikimi (Sprint 0+1) 🟡

**Vakalar (ilk dalga):**

1. **Sprint 0 Day 5:** QA review subagent'ı 3 hayalet permission ekledi
   (Read+Bash dir varyasyonları).
2. **Sprint 0 Day 6:** 3 hayalet permission temizlendi.
3. **Sprint 1 Day 2:** `Bash(docker exec *)` eklendi (kabul edilebilir, kalıcı).
4. **Sprint 1 Day 3:** mobile-engineer pnpm binary aramak için 11 hayalet
   permission auto-onaylandı (`find /c/Users/HAKANY~1`, `ls AppData/Local/pnpm-cache`,
   recursive Read'ler).

**META-DERS:** Subagent absolute path `find/dir/recursive search` yaparsa
her komut için 1 permission auto-onaylanır. Sprint sonunda toplu temizlik
zorunlu olur. **Önlem (KURAL 95):** Subagent prompt'unda spesifik path +
Glob; tooling sorunu için master kendi ana shell'inde dene (alternative path,
örn. `pnpm` zaten kuruluysa `which pnpm` gerek yok).

**Sprint kapanış kontrolü:** `git diff .claude/settings.json | grep "^+.*Bash\|^+.*Read"`
ile auto-add'leri listele; gereksizleri commit etmeden sil.

#### META-8 Güncelleme — 16 Vaka (Sprint 1 Day 4)

(Önceki META-8: 4 vaka. Day 4 ile birlikte 16 vaka — auto-add birikimi devam ediyor.)

**Yeni vaka (Sprint 1 Day 4):**

5. **Sprint 1 Day 4:** `Bash(mkdir -p "apps/web/src/app/dashboard")` master tarafından
   tek-kullanımlık komut, settings.json'a auto-add. **Yakalandı + git checkout ile
   sıfırlandı** (commit'e dahil edilmedi). 15 → 16 değişmedi (vaka sayılmadı çünkü
   commit'e girmedi); ama **pattern devam ediyor**.

**Önlem güçlendirme (KURAL 95):** Master kendi shell'inde tek-kullanımlık komutları
(`mkdir -p`, `cp /tmp/x ./y`, `cd .../apps && pnpm install`) çalıştırırken **deny
ekleme**: bu komutlar settings.json'a sızmasın diye `additionalDirectories` veya
explicit deny pattern eklenmesi Sprint 2'de değerlendirilir.

**Sprint 1 Day 7 toplu cleanup:** `git diff .claude/settings.json` ile auto-add'leri
incele; gereksizleri sil.

### META-9 — Belge Drift "Her Commit'te" Pattern'i (Sprint 0+1) 🟡

**Vakalar:**

1. **Sprint 0 Day 5 → Day 6 closure:** Sprint 0 boyunca her gün kod commit'i
   atıldı, belge updates Day 6 closure'a topluca yapıldı. 8-belge KURAL 17 ile
   kapatıldı ama sprint içinde JOURNAL.md güncel değildi.
2. **Sprint 1 Day 1-4:** Day 1 + Day 2 + Day 3 + Day 4 her gün feat commit;
   docs sadece NEXT_SESSION_PROMPT ile güncellendi. JOURNAL.md Sprint 0 kapanış
   girdisinde takılı kaldı. **Day 4 sonunda kullanıcı talebi: kural yap.**

**META-DERS:** Her commit'te etkilenen 8 belge **aynı PR/commit'te** veya **commit'i
takip eden ilk commit'te** güncellenmeli. Sprint sonuna bırakmak META-2
(plan↔gerçeklik drift) tetikler.

**KURAL 98 önlem:** Commit öncesi mental checklist; etkilenen belgeleri kod ile
birlikte stage et. (KURAL 98 → [`04-delegasyon-ogrenme.md`](04-delegasyon-ogrenme.md))

### META-11 — Plan vs Gerçek Şema Drift (Sprint 2 Day 1) 🟡

**Vakalar:**

1. **Sprint 1 Day 2** — backend-engineer prompt'una "parents.locale" varsayım (yoktu); master ana shell'de yakaladı (META-7 doğdu).
2. **Sprint 1 Day 3** — Auth UI prompt'unda `children.nickname` varsayım; gerçek şemada `display_name`. Master Edit ile düzeltti.
3. **Sprint 2 Day 1** — `NEXT_SESSION_PROMPT` `007_parent_gate.sql` CREATE TABLE `parent_gate_attempts` (`method`, `attempt_at`, `locked_until`) önerisi; gerçekte 002 Sprint 0 Day 2'de aynı tablo (`attempt_type`, `attempted_at`, immutable log) kurulmuş. Master KURAL 23 §11 drift kontrolünde yakaladı, kullanıcıya tablo ile sundu, onay alındı, 007 yeniden tasarlandı (`ALTER TABLE parents ADD pin_hash + preferred_gate_method`).

**Önlem (KURAL 104 ile bağlı):**

- Oturum başı **NEXT_SESSION_PROMPT'taki her tablo/kolon/fonksiyon adı** ana shell'de `grep` ile doğrulanır
- Plan ↔ gerçek farkı varsa **DURMAK** (devam etmek değil)
- Drift bulgusu hem `claude-hatalarim-ve-dersler.md` (bu META) hem ilgili sprint plan dosyasına **aynı commit'te** yansır (KURAL 98)

> KURAL 104 (oturum başı şema drift tarama) → [`04-delegasyon-ogrenme.md`](04-delegasyon-ogrenme.md).

### META-12 — K-Yeni-13 Yanlış Pozitif Tekrarı: "Migration Bekliyor" (Sprint 2 Day 2-3) 🟡

**Vaka:** mobile-engineer parent-gate UI'da `parents` sorgusunda "pin_hash +
preferred_gate_method kolonları henüz yok, 007 migration Sprint 2 Day 1 bekliyor" yorumu
yazıp `(supabase as any)` cast kullandı. **Gerçek:** 007 migration zaten Day 1'de
(`b5b8e3f`) commit'liydi; subagent'ın gördüğü `types.ts` STALE'di (gen types çalıştırılmamıştı).

**Master müdahalesi (KURAL 52):**

- `supabase db reset` → 7/7 PASS (007 dahil) → subagent iddiası ÇÜRÜTÜLDÜ
- `supabase gen types typescript --local` → `pin_hash`/`preferred_gate_method` types.ts'e geldi
- `as any` cast KALDIRILDI, typecheck PASS

**Ders:** Subagent "X yok/bekliyor" derse, **ana shell'de filesystem + db reset ile doğrula**
(K-Yeni-13). Stale generated artifact (types.ts) subagent'ı yanıltır. Migration sonrası
`gen types` çalıştırmak UI dispatch'inden ÖNCE yapılmalıydı (önlem: yeni kolon migration'ı
sonrası daima `gen types` → sonra frontend dispatch).

### META-13 — Subagent yanlış atıf paterni süregeliyor (Sprint 3)

Sprint 3'te 2 subagent yanlış pozitif/atıf verdi: (a) economy subagent jest-skew typecheck kırığını
"önceden mevcut, ilgisiz" dedi (web typecheck bu oturumda PASS'tı); (b) mobile-engineer "pickI18n(game.title)"
dedi ama `.tr` hardcode bırakmıştı. İkisi de ana shell KURAL-J (typecheck + grep) ile yakalandı.
**Ders:** subagent "düzelttim/ilgisiz" iddialarını ana shell'de bağımsız komutla doğrula (KURAL-J + K-Yeni-13).

---

## P — Pipeline Hata Kayıtları

### P-yeni-1 (Sprint 1 Day 4) — stderr Redirect Karışıklığı

**Vaka:** `supabase gen types typescript --local > apps/web/src/lib/supabase/types.ts 2>&1`
çalıştırıldı. `2>&1` ile stderr de dosyaya gitti. Supabase CLI WARN satırları
(`WARN: environment variable is unset`) + `Connecting to db 5432` mesajı dosyanın
**ilk 5 satırına** yazıldı. `tsc --noEmit` parse error verdi → build kırıldı.

**Çözüm:** stderr ayrı dosyaya: `> file 2> err.log` veya `> file 2>/dev/null`
veya `> /tmp/types.ts 2> /tmp/err.log && cp /tmp/types.ts <hedef>`.

**Önlem:** Çıktı **stdout-only** olması beklenen komutlarda `2>&1` kullanma;
stderr ayrı tut.

### P-yeni-2 (Sprint 1 Day 4) — Bash cd Persist Yanılgısı

**Vaka:** `cd "apps/web" && pnpm install` çalıştırıldı, sonraki Bash call'da
`pwd` → bir önceki `cd` etkisini koruyordu (`/c/Users/.../apps/web`). Sonraki
`cp /tmp/x apps/web/...` relatif path'te çalışmadı (cwd zaten apps/web'di).

**Çözüm:** Bash call'ları arası `cd` persist eder (PowerShell ile karışıklık).
**En güvenli:** absolute path kullan, cwd değiştirmeye güvenme.

**Önlem:** Multi-Bash call sırasında her komuta absolute path `c:/Users/.../apps/web/...`
veya açık `cd .../absolute/path` ile başla.

### P-001 → P-008 (pipeline-hatalari.md'de detay)

- **P-001** — Sentry'ye PII sızdırma → log_filter middleware şart
- **P-002** — Postgres port çakışması → host-port ayrı (15432:5432)
- **P-003** — Async fixture event loop → integration testleri ayır
- **P-004** — Domain naming (Test\* prefix) → renameing zorunlu
- **P-005** — Windows cp1254 encoding → UTF-8 zorunlu
- **P-006** — DOI/Referans olmadan içerik değişikliği → PR gate
- **P-007** — Hard delete yerine soft delete → migration disiplin
- **P-008** — npm latest sürprizi → exact version pin

WorldKids'e taşınanlar: P-001, P-002, P-005, P-008 (3rd-party SDK PII risk açısından
P-001 özellikle kritik).

> Sprint 2-3 yeni pattern'ler (P-021 hook stdout, P-022 truncation, P-023 SSoT inline kopya)
> → `pipeline-hatalari.md`. İlgili: K-Yeni-14 (hook truncation), KURAL 107 (SSoT inline) →
> [`04-delegasyon-ogrenme.md`](04-delegasyon-ogrenme.md).
