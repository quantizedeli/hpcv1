# Quality Checklist — Risk ve Bug Minimize

> **Amaç:** Sprint başı, commit öncesi, sprint sonu ve multi-agent kullanımı için
> standart kontrol listeleri. Hata payını sıfıra yaklaştırmak.
> **KURAL 17 v3 (8-belge disiplini) +** **KURAL 76 (sprint-end QA otomatik)** uyumlu.
> **Kullanım:** Her sprint başı ve sonu zorunlu okuma. Commit öncesi maddeler tek
> tek işaretlenir.

---

## 1. Sprint Başlangıç Checklist

**Her sprint'in ilk gününde:**

- [ ] **Yeni branch açıldı:** `git checkout -b sprint-N` (KURAL 75)
- [ ] `docs/sprints/sprint-N-plan.md` yazıldı (hedef, görevler, kalite kapısı, yasaklılar, riskler)
- [ ] `docs/sprints/pending-plan.md` Sprint N+1 detayı hazır
- [ ] `claude-defter.md` Sprint N bekleyen kararlar bölümü güncel
- [ ] `CLAUDE.md` §5 `active_sprint`, `branch`, `current_task` güncel
- [ ] `CLAUDE.md` §6 Sprint yapısı tablosu status sütunu güncel
- [ ] Önceki sprint'in açık bug'ları gözden geçirildi (`docs/08-bug-tracker.md`)
- [ ] Önceki sprint'in defter bekleyen kararları arşive taşındı
- [ ] Multi-agent stratejisi gözden geçirildi (`docs/17-multi-agent-playbook.md`)

---

## 2. Commit Öncesi Checklist

**Her `git commit` çağrısından önce:**

### 2.1 Hassas Dosya Kontrolü
- [ ] `git status` — stage edilen dosyalar bilinçli
- [ ] `.env`, `.env.local`, `.env.production` stage edilmedi
- [ ] `credentials.json`, `secrets.yaml`, `*.pem`, `*.key` stage edilmedi
- [ ] `.claude/settings.local.json` `.gitignore`'da (INFRA-0001 fix)
- [ ] `apps/api/.venv/`, `apps/web/node_modules/`, `.next/` `.gitignore`'da
- [ ] Database dump dosyaları (`*.dump`, `*.sql.bak`) stage edilmedi

### 2.2 KURAL 18 — "Düzeltildi" = Test Kanıtı
- [ ] Bug fix commit'i ise → `pytest -v` çıktısı commit message'da
- [ ] Feature commit'i ise → ilgili `pytest -m critical` veya build çıktısı
- [ ] Performance commit'i ise → benchmark çıktısı
- [ ] **"Düzeltildi" iddiası kanıtsız KESİNLİKLE yok**

### 2.3 KURAL 52 — Subagent Çıktısı Doğrulandı
- [ ] Eğer subagent kullanıldıysa: filesystem inspection (Glob + Read) yapıldı
- [ ] Subagent raporu OFF-TOPIC olabilir, ama dosyalar gerçek (KURAL 52)
- [ ] Subagent "FAIL" raporu da kabul edilebilir (dürüst rapor), KURAL 18 hala geçerli

### 2.4 KURAL 65 — Hard Delete
- [ ] Schema değişikliği varsa: `is_deleted`, `deleted_at`, `archived_at` SÜTUNU YOK
- [ ] Yeni endpoint silme yapıyorsa: gerçek DELETE (soft değil)
- [ ] Test: `grep -rn "is_deleted\|deleted_at\|soft_delete" apps/api/` boş olmalı

### 2.5 KURAL 64 — Log Sanitization
- [ ] Yeni endpoint log yazıyorsa: `sanitize_dict()` veya `before_send_sentry` geçirildi
- [ ] Yeni alan eklendi: `SENSITIVE_FIELDS` güncellendi mi (`apps/api/src/privacy/log_filter.py`)
- [ ] Test: `grep -rn "logger.*answers\|print.*phq_score" apps/api/src/` boş olmalı

### 2.6 KURAL-A — Frontend Scoring Yasak
- [ ] Frontend kodu yeni eklendiyse: `grep -rn "score\|calculate\|cutoff\|threshold" apps/web/src/`
- [ ] Sonuç scoring logic içeriyorsa: REJECT commit, backend'e taşı

### 2.7 Conventional Commits + Co-Authored-By
- [ ] Commit message format: `<type>(<scope>): <subject>`
  - `type`: feat, fix, chore, docs, refactor, test, perf
  - `scope`: sprint-N-day-M veya modül adı
  - `subject`: imperative mood, küçük harf, 70 char altı
- [ ] Detaylı body (eğer non-trivial): KURAL 18 test çıktısı dahil
- [ ] `Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>` footer

### 2.8 Branch Disiplini
- [ ] Şu an doğru branch'tesin (`git branch --show-current` = `sprint-N`)
- [ ] `main`'e DOĞRUDAN commit yapılmıyor (sadece Sprint 0 bootstrap istisnası)
- [ ] PR akışı: Sprint sonu `sprint-N` → `main` merge (KURAL 75)

---

## 3. Sprint Sonu Checklist (KURAL 17 v3 — 8-Belge Disiplini)

**Sprint kapanış commit'inden önce:**

- [ ] `CLAUDE.md` §5 — Sprint N+1 başlangıç bilgisi
- [ ] `JOURNAL.md` — Sprint N kapanış girdisi (kararlar + gerekçeler + sağlık skoru)
- [ ] `docs/sprints/sprint-N-plan.md` — tamamlananlar `[x]` işaretli, kalanlar `Sprint N+1`'e
- [ ] `docs/sprints/pending-plan.md` — Sprint N+1 detayı (görevler + kalite kapısı + riskler)
- [ ] `docs/08-bug-tracker.md` — yeni bug ID'ler eklendi, RESOLVED'lar test çıktısıyla işaretli
- [ ] `pipeline-hatalari.md` — yeni pattern varsa eklendi
- [ ] `claude-hatalarim-ve-dersler.md` — yeni KURAL adayı varsa yazıldı
- [ ] `claude-defter.md` — bekleyen kararlar arşive taşındı, Sprint N+1 bekleyen kararlar açıldı

**8'inden bir tane eksik → Sprint TAMAMLANMIŞ SAYILMAZ (KURAL 17).**

---

## 4. Sprint Sonu QA Tarama Pipeline (KURAL 76)

**Otomatik veya manuel; sprint kapanış commit'inden önce zorunlu:**

### 4.1 Backend QA
- [ ] `cd apps/api && .venv/Scripts/python.exe -m pytest -v` — toplam test sayısı önceki sprint'ten **fazla**
- [ ] `pytest -m critical -v` — **100% PASS** (red flag + log filter + audit + diğer kritik)
- [ ] `pytest -m integration -v` — postgres docker hazır + PASS (BUG-0001 sonrası)
- [ ] `ruff check src tests` — exit code 0
- [ ] `mypy src` — strict mode (baseline kabul, ama yeni hata YOK)
- [ ] `alembic upgrade head` — temiz DB'ye sıfırdan upgrade çalışır
- [ ] `alembic downgrade base` — temiz tear-down çalışır
- [ ] `uvicorn src.main:app --port 8000` + `curl /health` → 200

### 4.2 Frontend QA
- [ ] `cd apps/web && npm run build` — 0 error, 0 critical vuln (`npm audit`)
- [ ] `npm run dev` background + `curl http://localhost:300X/` → 200
- [ ] `npx storybook dev -p 6006` background + 200 (story sayısı önceki sprint'ten fazla)
- [ ] `npm audit` — 0 critical (high/moderate kabul)
- [ ] TypeScript strict check (build içinde dahil)

### 4.3 Klinik Validasyon (KURAL 62/63)
- [ ] `python scripts/validate_clinical_tests.py` — 3/3 ✅ (DOI, hotlines, red flag)
- [ ] Grep yasaklı kelime: `grep -rn "şifa\|tedavi garanti\|iyileşme garanti\|tanı koy" apps/api/src/ .claude/agents/`
  → Sadece **negatif disclaimer** kullanımı OK
- [ ] Grep frontend scoring: `grep -rn "score\|calculate\|cutoff" apps/web/src/` → SADECE UI prop/state, hesaplama YOK

### 4.4 KVKK Validasyon
- [ ] `grep -rn "is_deleted\|deleted_at" apps/api/src/db/` → boş (KURAL 65)
- [ ] `grep -rn "answers_encrypted\|email_encrypted" apps/api/alembic/versions/` → mevcut (KVKK Madde 12)
- [ ] `audit_log` write helper'ı `user_hash` kullanıyor (raw user_id YOK)
- [ ] Sentry init `before_send_sentry` hook kullanıyor (KVKK-PRE-0001)

### 4.5 Multi-Agent Reliability Skoru
- [ ] Bu sprint'te kullanılan subagent'lar listesi
- [ ] Her biri için: görev tamam mı (Y/N), rapor doğru mu (Y/N), KURAL 52 doğrulandı mı
- [ ] Reliability skoru `sprint_N_health_score` ile birlikte JOURNAL.md'ye

### 4.6 Tarama Sonucu Raporlama
QA tarama tamamlanınca master `JOURNAL.md` sprint kapanış girdisine ekler:
```
## QA Tarama Sonucu (Sprint N)
- pytest -v: X PASS (önceki sprint'ten +N)
- pytest -m critical: X PASS
- pytest -m integration: X PASS (BUG-0001 sonrası geçerli)
- npm run build: ✅, 0 critical vuln
- validate_clinical_tests: 3/3 ✅
- Grep yasaklı kelime: 0 ihlal
- Multi-agent reliability: N/M = %X
- Sprint N sağlık skoru: X.X/10
```

---

## 5. Multi-Agent Kullanım Checklist (KURAL 71 v2)

**Her subagent çağrısından önce:**

- [ ] Görev path'i belirlendi — `.claude/` altı mı? (BUG-0008 risk)
- [ ] Eğer `.claude/` altıysa: master content-writer pattern düşünüldü
- [ ] Subagent prompt'unda hedef framework versiyonu explicit yazıldı (örn. "Next.js 14.2.35")
- [ ] Subagent prompt'unda istenen çıktı şablonu enforce edildi (KURAL 52 P-005 önlem)
- [ ] Prompt sonunda KURAL 52 hatırlatması var ("Master filesystem ile doğrulayacak")

**Her subagent çıktısından sonra (master devri):**

- [ ] Glob + Read ile gerçek dosyalar görüldü
- [ ] Subagent "PASS" dediği iş gerçekten yapıldı (KURAL 52)
- [ ] Subagent "FAIL" dediği iş gerçekten yapılmadı (rapor dürüst mü teyit)
- [ ] Test çıktısı (`pytest` / `npm run build`) master shell'de çalıştırıldı
- [ ] Grep yasaklı kelime taraması (eğer içerik üretildi)

---

## 6. Klinik İçerik Checklist (PsikDoc Etik, AGENT.md §1-8)

**Her PsikDoc içeriği veya klinik metin için (sprint'te):**

- [ ] **§1 Tanı koymadı** — "kullanıcı X'e sahip" formu yok; "Sonuç şu aralıkta, profesyonel önerilir" var
- [ ] **§2 İlaç önerisi yok** — marka adı YOK, jenerik adı YOK; "uzmana danışın" yönlendirme
- [ ] **§3 "Şifa / tedavi garanti / iyileşme garanti" yok** — kanıt seviyesi dili kullan
- [ ] **§4 Krisis pattern uyarısı** — akut intihar düşüncesi → 112 yönlendirme öncelik
- [ ] **§5 Türkiye krisis hatları hardcoded YOK** — `config/crisis_hotlines.json` SSoT
- [ ] **§6 Atıf disiplinli** — DOI, ISBN, NICE rehberi referansı verilir
- [ ] **§7 Türkçe + person-first** — "DEHB'i olan kişi" (DEHB'li değil), "depresyonu olan kişi"
- [ ] **§8 Etik doğrulama** — yukarıdaki 7 maddeden geçtiyse çıktı sunulur

---

## 7. Red Flag CI Gate Checklist (KURAL 63 — En Kritik)

**Her commit'te otomatik (CI workflow + lokal pytest -m critical):**

- [ ] `tests/scoring/test_red_flag_protocol.py::test_phq9_q9_positive_triggers_red_flag` PASS
- [ ] `tests/scoring/test_red_flag_protocol.py::test_phq9_q9_zero_no_red_flag` PASS
- [ ] `tests/scoring/test_red_flag_protocol.py::test_phq9_q9_all_values_trigger_flag` PASS
- [ ] `tests/scoring/test_red_flag_protocol.py::test_crisis_hotlines_present_in_red_flag_response` PASS
- [ ] (Sprint 3 sonrası) PC-PTSD-5 red flag testi PASS
- [ ] `tests/scoring/test_log_filter.py` — 4 PASS (audit anonymization)

**Bir tane FAIL → CI build kırılır → deploy YOK** (KURAL 63).

---

## 8. Anti-Pattern Çabuk Tarama (Hızlı Self-Check)

`grep` veya IDE search ile commit öncesi 30 saniye:

| Pattern | Komut | Beklenen Sonuç |
|---|---|---|
| Frontend scoring (KURAL-A) | `grep -rn "score\s*=\|calculate\|cutoff" apps/web/src/` | Sadece UI prop/display, hesaplama YOK |
| Soft delete (KURAL 65) | `grep -rn "is_deleted\|deleted_at\|soft_delete" apps/api/src/` | Boş |
| Plain log psikolojik (KURAL 64) | `grep -rn "logger.*answers\|print.*phq" apps/api/src/` | Boş |
| Hardcoded crisis (KURAL 50) | `grep -rn '"112"\|"182"\|"183"' apps/api/src/ apps/web/src/` | Sadece `config/crisis_hotlines.json`'dan okuyan kod |
| Subagent path-spesifik (BUG-0008) | Subagent görevi `.claude/` altına yazıyor mu? | Hayır (master devralır) |
| Klinik "şifa" (PsikDoc §3) | `grep -rn "şifa\|garanti\|iyileş\|tedavi et" .claude/agents/` | Sadece negatif disclaimer kullanımı |
| Sprint disiplini (KURAL 17) | 8-belge tam mı | 8/8 ✅ |

---

## Bakım Notu

Bu checklist sprint sonu sonuçlarına göre yenilenir. Yeni KURAL eklendiğinde
ilgili madde eklenir. Yeni pattern keşfedildiğinde Anti-Pattern bölümüne eklenir.

*docs/16-quality-checklist.md v1.0 | 2026-05-26 | Sprint 2 Day 2 sonu*
