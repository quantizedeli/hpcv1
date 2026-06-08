# Pipeline Hataları ve Sprint İçi Bug Takibi

> **Amaç:** Sprint içinde tespit edilen hataları, root cause analizini ve
> düzeltme durumunu tutmak.
>
> **Hata ID şablonu:** `BUG-NNN` (otomatik artan)
>
> **Status:** TESPIT / ÇALIŞILIYOR / DÜZELTILDI / KAPALI / TEKRARLANDI
>
> **KURAL 18:** "DÜZELTILDI" yazmadan önce test çıktısı zorunlu (commit hash ile).

---

## Kategoriler

- 🔴 **KRİTİK** — Production'a deploy edilmez, build kırılır
- 🟠 **YÜKSEK** — Sprint sonu öncesi düzeltilir
- 🟡 **ORTA** — 2 sprint içinde düzeltilir
- 🟢 **DÜŞÜK** — Backlog'a eklenir

## Şablon

```markdown
### BUG-NNN — Kısa Başlık

**Status:** TESPIT | ÇALIŞILIYOR | DÜZELTILDI (commit: abc123) | KAPALI
**Kategori:** 🔴 KRİTİK | 🟠 YÜKSEK | 🟡 ORTA | 🟢 DÜŞÜK
**Tespit edildi:** 2026-MM-DD, Sprint N
**Etkilenen modül:** apps/api/src/scoring/phq9.py

**Belirti:**
Ne oluyor? Nasıl ortaya çıktı?

**Yeniden üretim:**
```bash
pytest tests/scoring/test_phq9_reference.py::test_xyz
```

**Root cause:**
Sebep nedir?

**Etki:**
Hangi kullanıcı akışı bozuluyor? Kaç kullanıcı?

**Düzeltme:**
- [ ] Test yazıldı (failing)
- [ ] Fix uygulandı
- [ ] Test passing (commit hash:)
- [ ] Regression test eklendi
- [ ] Production'a deploy

**Ders (varsa):**
claude-hatalarim-ve-dersler.md'ye yeni kural eklendi mi?
```

---

## Aktif Buglar

### BUG-0001 — Integration test asyncio event loop çakışması

**Status:** TESPIT (Sprint 0) → DEFERRED to Sprint 1
**Kategori:** 🟡 ORTA
**Tespit edildi:** 2026-05-26, Sprint 0
**Etkilenen modül:** `apps/api/tests/db/test_migration_001.py:240-286` (`migrated_db` fixture)

**Belirti:**
5 integration test (`test_migration_upgrade_creates_all_tables`, `test_pgcrypto_*`,
`test_users_table_*`, `test_mood_entries_unique_*`) `RuntimeError: asyncio.run()
cannot be called from a running event loop` ile hata veriyor.

**Yeniden üretim:**
```powershell
cd apps/api
.\.venv\Scripts\python.exe -m pytest tests/db/test_migration_001.py -v
# 5 ERROR: asyncio.run() cannot be called from a running event loop
```

**Root cause:**
`pytest-asyncio` "auto" mode'da async fixture (`async def migrated_db`) event
loop'ta koşuyor. Fixture içinden `alembic.command.upgrade(cfg, "head")` sync
çağrısı → `env.py` `asyncio.run(run_async_migrations())` ile yeni event loop
yaratmaya çalışıyor → çakışma.

**Workaround (Sprint 0):**
- `apps/api/pyproject.toml`: `addopts = "-m 'not integration'"` eklendi
- Default suite integration testleri skip eder → 35 PASS, 5 deselected
- Integration testleri manuel: `pytest -m integration -v` (postgres docker hazır olmalı)

**Düzeltme (Sprint 1):**
- [ ] Fixture'ı sync function yap (`def migrated_db`, async değil)
- [ ] `subprocess.run([sys.executable, "-m", "alembic", "upgrade", "head"])` ile koştur
- [ ] Test çıktısı: `pytest -m integration -v` → 5 PASS

**Ders:** [KURAL 33 — cross-layer chain audit] — async pattern her katmanda uyumlu
implement edilmemiş. Test, fixture, env.py üçlüsünde aynı event loop modeli olmalı.

---

### BUG-0002 — Pytest collection warning: `Test*` prefix'li Pydantic/SQLAlchemy sınıfları

**Status:** TESPIT (Sprint 0) → DEFERRED to Sprint 1
**Kategori:** 🟢 DÜŞÜK (sadece warning, test sayısı etkilenmiyor)
**Tespit edildi:** 2026-05-26, Sprint 0
**Etkilenen modüller:**
- `apps/api/src/schemas/test_results.py:19` (`TestResultSubmit`)
- `apps/api/src/schemas/test_results.py:53` (`TestResultCreate`)
- `apps/api/src/schemas/test_results.py:71` (`TestResultRead`)
- `apps/api/src/db/models.py:101` (`TestSession`)
- `apps/api/src/db/models.py:160` (`TestResult`)

**Belirti:**
```
PytestCollectionWarning: cannot collect test class 'TestResultSubmit' because
it has a __init__ constructor
```

**Root cause:**
Pytest sınıf adı `Test` ile başlayan her şeyi test class olarak almaya çalışır;
ancak `__init__` constructor olduğu için skip eder + warning üretir.

**Düzeltme (Sprint 1):**
- [ ] `TestResult` → `AssessmentResult`
- [ ] `TestSession` → `QuizSession`
- [ ] `TestResultSubmit/Create/Read` → `AssessmentResultSubmit/Create/Read`
- [ ] Tüm referansları (import + relationship) güncelle
- [ ] `pytest -v` → 0 PytestCollectionWarning

**Ders:** İsim seçimi. Domain language'te "test" hem pytest hem psikometrik test
anlamına geldiği için ortografik karışıklık. **Domain**'de "assessment" /
"questionnaire" kullan, "test" pytest'e bırak.

---

### BUG-0003 — `clinical-expert` subagent Write/Edit izin engeli

**Status:** TESPIT (Sprint 0) → DEFERRED to Sprint 1
**Kategori:** 🟠 YÜKSEK (PsikDoc knowledge base ilerlemesini bloklar)
**Tespit edildi:** 2026-05-26, Sprint 0
**Etkilenen iş akışı:** Sprint 0 GÖREV 5 (PsikDoc knowledge: CORE-CURRICULUM + BDT)

**Belirti:**
Subagent içerik draft'ı RAM'de hazır oluşturuyor ancak `Write` ve `Edit` tool
çağrıları reddediliyor. Master Claude Write yapabiliyor — sadece subagent
sandbox katmanında engel.

**Root cause (hipotez, KURAL 32 ile doğrulanacak):**
- `.claude/agents/clinical-expert/AGENT.md` frontmatter'ında `tools` listesi
  açıkça tanımlı değil → default profile uygulanıyor → sandbox'ta Write/Edit
  denylist'te olabilir
- Veya Claude Code global permission profile subagent için kısıtlı

**Workaround (Sprint 0):**
- GÖREV 5 Sprint 1'e ertelendi
- `00-INDEX.md` + `AGENT.md` zaten Sprint 0 baseline kapsamında — iskelet sayılır

**Düzeltme (Sprint 1):**
- [ ] `.claude/agents/clinical-expert/AGENT.md` frontmatter `tools` listesini
      açıkça tanımla (Read, Write, Edit, Glob, Grep)
- [ ] Doğrulama: subagent prompt → `apps/api/test.md` test dosyası yazsın → silsin
- [ ] DSM-5-TR özet + CORE-CURRICULUM + BDT ekol dosyalarını doldur
- Alternatif: Master master content writer rolüne geç, subagent'tan içerik draft al,
  ana shell'de yaz

**Ders:** [KURAL 52-54] **doğrulandı** — subagent içerik üretti ama yazamadı,
benim onun çıktısına güvenip "yapıldı" demem büyük yanlış olurdu.

---

## Kapatılmış Buglar

### BUG-0009 — Agent registry session-bound (mid-session AGENT.md değişikliği yenilenmiyor)

**Status:** DÜZELTILDI 2026-05-26, Sprint 2 Day 4 (yeni session açıldığında doğrulandı)
**Kategori:** 🟠 YÜKSEK → 🟢 RESOLVED
**Tespit edildi:** 2026-05-26, Sprint 2 Day 3
**Etkilenen iş akışı:** Sprint 2 Day 3 multi-agent koreografi (security + content-writer + frontend + qa)

**Belirti:**
Day 2.5'te 4 yeni subagent (security/frontend/qa/content-writer) AGENT.md eklendi.
Day 3'te `Task(subagent_type="security-engineer", ...)` → "Agent type 'security-engineer'
not found". Sadece backend-engineer + clinical-expert kayıtlı görünüyor.

**Root cause:**
Claude Code agent registry session başlangıcında yüklenir. Mid-session AGENT.md
ekleme/değişiklik aktif olması için session restart gerek.

**Düzeltme:**
- Sprint 2 Day 4 yeni session açıldı
- Smoke: `Task(subagent_type="frontend-engineer", prompt="Sadece 'OK' yaz")` → **OK** ✅
- Day 4 boyunca frontend-engineer + qa-engineer subagent normal akışla kullanıldı (%100 reliability)

**Düzeltme adımları:** YOK (session restart yeterli).

**Ders ([KURAL 78]):** Mid-session AGENT.md değişikliği yapma; session restart zorunlu. P-RISK-8 olarak playbook'a eklendi.

---

---

## Pattern İstatistiği

| Pattern | KURAL ref | Sprint 0 sayım | Son tarih |
|---|---|---|---|
| Frontend'de scoring | KURAL-A | 0 (önlem aldı) | — |
| Plain-text log | KURAL 64 | 0 (log_filter test PASS) | — |
| Soft delete | KURAL 65 | 0 (schema temiz) | — |
| Subagent yanlış pozitif / izin engeli | KURAL 52-54 | **2** (BUG-0003 + backend agent off-topic rapor) | 2026-05-26 |
| DOI'siz cutoff değişikliği | KURAL 62 | 0 | — |
| Cross-layer async chain | KURAL 33 | **1** (BUG-0001) | 2026-05-26 |
| Domain naming collision | yeni pattern | **1** (BUG-0002, `Test*` çakışması) | 2026-05-26 |
| Cross-platform encoding (Windows cp1254) | yeni pattern | **1** (validate_clinical UTF-8 fix) | 2026-05-26 |
| Port çakışması (paralel docker projeleri) | yeni pattern | **1** (15432:5432) | 2026-05-26 |
| Pip kurumsal SSL inspection | yeni pattern | **1** (trusted-host config) | 2026-05-26 |
| Agent registry session-bound | KURAL 78 (yeni) | **1** (BUG-0009 RESOLVED Sprint 2 Day 4) | 2026-05-26 |
| Subagent paralel yarış (race) | P-RISK-7 | **0** (önlem alındı — Day 4 content-writer SKIP) | 2026-05-26 |

---

## Sprint 0 Bug Pattern Analizi

**Toplam Sprint 0 bug'ı:** 3 (BUG-0001/2/3) + 4 environment/tooling sorunu
(encoding, port, SSL, Python version) = 7 kayıt

**Tekrar eden pattern yok** (her bug ayrı bir kategoride). Bu pozitif — Sprint 0
"keşif" sprintidir, çeşitli yüzeyler test edildi.

**Yeni keşfedilen pattern'ler** (`claude-hatalarim-ve-dersler.md`'ye eklenecek):
1. **KURAL 71 (yeni):** Subagent'lara yazma görevi vermeden önce frontmatter'da
   `tools` açıkça tanımla (BUG-0003)
2. **KURAL 72 (yeni):** Domain naming — pytest convention'larla çakışan
   prefix'ler (`Test*`) kullanılmaz (BUG-0002)
3. **KURAL 73 (yeni):** Cross-platform script'lerde `read_text(encoding="utf-8")`
   + `sys.stdout.reconfigure(encoding="utf-8")` zorunlu (Windows cp1254 hatası)

Bu kurallar `claude-hatalarim-ve-dersler.md`'ye Sprint 0 kapanışında eklenecek.

---

## Sprint 0 Pattern Kütüphanesi

### P-001 — Cross-platform encoding (Windows cp1254 vs Linux UTF-8)

**Gözlemlendi:** `validate_clinical_tests.py` Windows'ta cp1254 ile emoji ✅/❌
encode edemedi. CI Linux'ta UTF-8 default, lokal Windows'ta cp1254.

**Önlem:**
- Dosya okuma: `read_text(encoding="utf-8")` zorunlu
- Stdout emoji: `if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")`
- CI: PYTHONIOENCODING=utf-8 env değişkeni

**Kontrol komutu:**
```powershell
Select-String -Pattern "\.read_text\(\)\s*$" -Path "scripts\*.py","apps\api\src\**\*.py"
# Sonuç boş olmalı
```

### P-002 — Docker port çakışması (paralel local projeler)

**Gözlemlendi:** Port 5432 başka projenin postgres'i tarafından tutuluyordu
(`costalyze` postgres:15-alpine). Çözüm: psyco-test'i 15432'ye taşıdık.

**Önlem:**
- Her servis için non-standart host port belirle:
  - postgres → **15432**
  - redis → **6379** (riski düşük)
  - backend → **8000** (Sprint 1+)
  - frontend → **3000**
- `docker-compose.yml`'da yorum: hangi container, neden bu port
- `.env.example` ile SSoT (KURAL 50)

### P-003 — Async fixture içinden sync alembic.command çağrısı

**Gözlemlendi:** Async pytest fixture içinden alembic command → asyncio.run()
çakışması → `RuntimeError`. (Detay: BUG-0001)

**Önlem:**
- Migration test fixture'ları sync (`def migrated_db`, async değil)
- Veya `subprocess.run()` ile ayrı process'te alembic koştur
- `env.py` hem sync hem async migration desteklemeli

### P-004 — Subagent sandbox izin engeli

**Gözlemlendi:** `clinical-expert` subagent Write/Edit yapamadı. (Detay: BUG-0003)

**Önlem:**
- `.claude/agents/<agent>/AGENT.md` frontmatter'ında `tools` listesi açıkça tanımlı
- Veya: subagent içerik üretir + master yazar (split-role pattern)
- Subagent "yapamadım" raporunu kabul et, "yaptım" demediği için doğrulama gerek yok

### P-005 — Subagent off-topic rapor

**Gözlemlendi:** `backend-engineer` görev gerçekten yapmış (tüm dosyalar var),
ama nihai özet raporu allowlist/permission konusuna kayıvermişti. KURAL 52
sayesinde filesystem inspection ile gerçek durum kanıtlandı.

**Önlem:**
- Subagent prompt'unda "Çıktı raporu şu başlıkları içermek **ZORUNDA**" enforce
- Master her zaman filesystem'i kanıtla (Glob + Read), rapora güvenme

### P-006 — pyproject `requires-python` lokal Python'dan katı

**Gözlemlendi:** `requires-python = ">=3.12,<3.13"` ama lokal Python 3.11.9.
Kullanıcı kararıyla 3.11+'a gevşetildi.

**Önlem:**
- `pyproject.toml` Python version aralığı lokal dev ile uyumlu
- Sprint 1+'da Python 3.12 geçişi resmi karar olarak değerlendir

### P-007 — pip kurumsal SSL inspection

**Gözlemlendi:** Kurumsal firewall pypi.org sertifikasını yeniden imzalıyor.
`CERTIFICATE_VERIFY_FAILED`. Çözüm: `pip config set global.trusted-host`.

**Önlem:**
- Dev onboarding doc'a bu durum + workaround dokümante
- CI'da production cert chain (workaround sadece local)

### P-008 — `npm install pkg@latest` MAJOR atlatabilir

**Sprint 2 Day 1'de gözlemlendi:** `npm install next@latest` Next.js 14.2.5 → 16.2.6
yükledi (14 ve 15 major atlandı). Layout `params: Promise<...>` breaking change →
build FAIL. Geri çekildi: `next@14.2.35 --save-exact`.

**Önlem:**
- `npm install pkg@latest` ASLA — sprint stabilite için pin (`--save-exact`)
- Major version atlatma sprint kararı olmalı (defter kayıt)
- `package.json`'da `^` ile başlayan range bile MAJOR'a kayabilir; semver pinning
  veya `~` (patch-only) tercih

**KURAL 74** (`claude-hatalarim-ve-dersler.md`) — npm latest yasak.

**Kontrol komutu:**
```bash
# Major atlatma riski kontrolü
npm outdated
# Output: Current vs Wanted vs Latest. "Latest" major farklıysa atlatma riski.
```

---

### P-009 — SQLAlchemy `text()` `:param::cast` double-colon parser ambiguity

**Sprint 2 Day 5'te gözlemlendi:** `decrypt_text()` Sprint 0'dan beri latent
bug — `SELECT pgp_sym_decrypt(:ciphertext::bytea, :key)`. SQLAlchemy `text()`
parser üst üste 3 kolon'u (`:ciphertext::bytea`) `:ciphertext:` named param +
`:bytea` named param olarak parse ediyor. asyncpg `PostgresSyntaxError: syntax
error at or near ":"`. Test (`test_submit_phq9_answers_encrypted_roundtrip`)
surface etti. Sprint 0 → Sprint 2 Day 4 arası kimse `decrypt_text` runtime
yolunu çağırmamış (audit helper sadece encrypt_text kullanıyor).

**Önlem:**
- SQLAlchemy `text()` ile Postgres cast yaparken `:param::type` YASAK.
- Yerine açık `CAST(:param AS type)` kullan.
- Pre-commit linter aday: `grep -rn ":[a-zA-Z_]*::" apps/api/src/` → matches → warn.

**Kontrol komutu:**
```bash
grep -rn ":[a-z_]\+::" apps/api/src/ 2>&1 | grep -v "//"
# Output BOŞ olmalı; varsa decrypt_text-tipi parser bug riski.
```

**Bug ID:** BUG-0010 (`docs/08-bug-tracker.md` RESOLVED Sprint 2 Day 5).

---

### P-RISK-9 — Subagent Session/Rate Limit Master Devralma Tetikleyicisi

**Sprint 2 Day 5'te gözlemlendi:** `Task(backend-engineer, ...)` 5503ms sonra
"You've hit your session limit · resets 9:40pm" döndü. 0 tool use. Master
devraldı pattern (BUG-0008 ile aynı çözüm); Master Opus 4.7 — alt agent Sonnet
4.6 → kalite **yükseliyor**. Sprint takvimi aksamadı.

**Önlem:**
- Subagent response'da "session limit", "rate limit", "quota", "0 tool use" →
  hemen master devraldı (5+ saat bekleme YASAK).
- Reliability ölçümünde "effective" (master devralma dahil) + "raw" (sadece
  subagent) iki seviyeli kayıt tut.

**Kontrol komutu:**
```bash
# Sprint sonu JOURNAL'da master devraldı pattern sayımı
grep -c "master devraldı\|SESSION_LIMIT" JOURNAL.md
```

**KURAL 79** (`claude-hatalarim-ve-dersler.md`) — session/rate limit master devralma tetikleyicisi.

---

> **Numara reconcile notu (Sprint 2 Day 9):** psyco mimari spec (commit `9b41111`)
> aşağıdaki 3 riski "P-RISK-9/10/11" olarak etiketlemişti; ama operasyonel registry'de
> `P-RISK-9 = session limit` (yukarıda) zaten yerleşik (KURAL 79 + playbook §6 sırası
> P-RISK-8 mid-session → P-RISK-9 session-limit). SSoT çakışmasını önlemek için yeni
> üçlü burada **P-RISK-10/11/12** numaralandırıldı. Spec'in "9/10/11" etiketleri
> **Meta-Sprint Day 5**'te bu numaralara reconcile edilecek.

### P-RISK-10 — Subagent Rakam/Sayım Tutarsızlığı

**Gözlemlendi:** Sprint 2 Day 7-8 content-writer raporu "163 toplam key" dedi;
master shell ölçümü gerçekte 129. frontend-engineer kelime sayımı da imprecise.
Görev içeriği doğru ama subagent self-report rakamı güvenilmez.
**Önlem:** Subagent'ın rapor ettiği her rakam (key count, kelime sayım, route sayısı,
test sayısı) master shell ile **yeniden ölçülür** (SQCP kontrol matrisi #11). Prompt'a
"rakamını master ile kontrol et" embedded uyarısı.
**Kontrol komutu:**
```bash
# i18n key parity master ölçüm (subagent rakamına güvenme)
python -c "import json; tr=json.load(open('apps/web/messages/tr.json')); print(sum(len(v) for v in tr.values()))"
```
**KURAL 83** (Quality Log) — pattern 3+ tekrar → model/prompt kararı.

### P-RISK-11 — Eksik Atıf / DOI (Literatür Yazımında)

**Gözlemlendi (öngörülen — Meta-Sprint psyco-researcher riski):** Literatür/klinik
metin yazan subagent (psyco-researcher) atıf/DOI eklemeyi unutabilir veya yazar+yıl
formatını atlayabilir → KURAL-C (DOI olmadan eşik/klinik metin yok) ihlali.
**Önlem:** Master dispatch sonrası Grep ile atıf doğrulama zorunlu (DOI veya
yazar+yıl pattern); klinik cutoff/metin için referans yoksa re-dispatch.
**Kontrol komutu:**
```bash
# Yeni klinik metinde atıf var mı (yazar+yıl veya DOI)
grep -nE "\(20[0-9]{2}\)|doi\.org|DOI:" <yeni_dosya>.md | wc -l   # 0 ise re-dispatch
```
**KURAL bağlantısı:** KURAL-C + KURAL 67 (PsikDoc konsültasyon).

### P-RISK-12 — Subagent Optimist Self-Report ("PASS" Ama İçerik Yarım)

**Gözlemlendi:** KURAL-G/52'nin temel gerekçesi — subagent "tüm testler PASS" /
"tamamlandı" der ama sandbox eksik kütüphane, context eksikliği veya yarım iş
nedeniyle gerçek durum farklı olabilir.
**Önlem:** Master kritik dosyaları **Read spot-check** + build/test ana shell'de
yeniden koşar (KURAL-F kanıt + KURAL 18). "PASS" raporu kanıt değil, tetikçidir.
**Kontrol komutu:**
```bash
# Subagent "test PASS" dedi → master ana shell doğrula
pytest tests/<ilgili> -v   # çıktıyı gör, rapora güvenme
```
**KURAL bağlantısı:** KURAL-G + KURAL-F + KURAL 52 (her dispatch sonrası master shell).

---

## Yeni Pattern Ekleme Şablonu

```markdown
### P-NNN — [Kısa başlık]

**Gözlemlendi:** [Olay özeti]
**Önlem:** [Pratik kurallar]
**Kontrol komutu:** [grep / pytest / shell komutu]
```

---

*pipeline-hatalari.md v1.1 | Sprint 0 sonu güncellemesi*
*Bug pattern'leri burada; tekil bug'lar bu dosyada + `docs/08-bug-tracker.md`'ye Sprint sonu arşivlenir.*
