# Claude Code Yazılımcı Defteri

> **Amaç:** Master Claude'un proje boyunca **kendi düşünce defteri**.
> Karar bekleyen sorular, gözlem notları, anti-pattern hatırlatmaları,
> "şimdi ne yapayım?" tarzı durum izleme.
>
> Bu dosya **kararların kendisini değil, kararlar arası düşünce sürecini** tutar:
>
> | Dosya | Ne tutar? |
> |---|---|
> | `CLAUDE.md` §5 | Aktif sprint snapshot |
> | `JOURNAL.md` | Verilmiş kararlar + gerekçeler (post-hoc) |
> | `docs/sprints/pending-plan.md` | Sonraki sprint planı (yapılacaklar) |
> | `docs/08-bug-tracker.md` | Bug detayları |
> | `pipeline-hatalari.md` | Bug pattern'leri |
> | `claude-hatalarim-ve-dersler.md` | KURAL listesi (öğrenilmiş davranış) |
> | **`claude-defter.md` (bu dosya)** | **Bekleyen kararlar + ham gözlem + kişisel hatırlatma** |
>
> **Güncelleme:** Her sprint sonu (KURAL 17 ile birlikte) + önemli karar
> noktalarında ara güncelleme. Çözülmüş sorular `## Arşiv`'e taşınır.

---

## Şu An Bekleyen Kararlar (Aktif)

### 🟢 2026-05-29 — Meta-Sprint psyco-foundation + psyco-train-1 4/4 KAPANDI + Otomatik-Loop AKTİF

**Durum:** Meta-Sprint psyco-foundation (Day 1-4) + psyco-train-1 self-improvement loop 4/4 **TAMAMLANDI**.
Branch: `meta-sprint-psyco-foundation` (main'den 12 commit ileri).

**Commit Zinciri (Son 4 — psyco-train-1 loop):**
- `b1b491f` feat(psyco-train-1): GAD-7 loop iterasyonu — klinik referans (2/4)
- `1758f8c` feat(psyco-train-1): PC-PTSD-5 + Van der Kolk loop iterasyonu (3/4)
- `d8c2080` feat(psyco-train-1): ASRS + Barkley loop iterasyonu (4/4 TAMAMLANDI)
- `0ca41a2` docs(psyco): roadmap dosya-adı tutarlılaştırma + psyco-train-6 grubu

**Paralel (Day 1-4):**
- `a66d64e` refactor(psyco): Meta-Sprint Day 1 — clinical-expert→psyco migrasyon + rebrand
- `d69e80d` feat(psyco-foundation-day-2): psyco-researcher + psyco-archivist AGENT.md
- `6034815 + 96b1d2b` feat + docs: notebooklm+graphify entegrasyon + ICD-11 Loop 1/4
- `fd528e4 + 8f21dd0` docs: psyco/ kök belgeler (README+roadmap+progress+LEARNING-LOG)

**Açık Bug:** Yok. Knowledge denetimi temiz. notebooklm ephemeral auth → WebFetch fallback (ASRS'te test).

**SIRADAKI İŞ (taze oturum):**
1. ✅ KURAL-K 4-belge güncelleme (CLAUDE.md §5, JOURNAL.md entry, claude-defter.md, dersler)
2. **Main'e merge** — `meta-sprint-psyco-foundation → main` (rolling merge, KURAL 75)
3. **Otomatik-loop arka planda** → progress.md oku; roadmap §2.x (Türkiye prevalans, yaygın presentations, UX) veya psyco-train-2 (Sprint 4: AQ-10+nöroçeşitlilik, LSAS+PDSS) hızlı başlat
4. **notebooklm login:** Kullanıcıya bırakıldı (ahmetkemalacar@gmail.com), interaktif, asla otomatik

**Sağlık Skoru:** 9.5/10. Sebep: döngü (researcher→archivist→master→commit) işlevsel, otomatik-devam protokolü, LEARNING-LOG persistent, knowledge sprint-hazır.

---

### 🟢 2026-05-29 — Sprint 2 ✅ KAPANDI + MERGE TAMAM (lokal) + Meta-Sprint Day 1 HAZIR

**Durum:** Sprint 2 Day 9 tamamlandı VE merge edildi (kullanıcı onayı + tam rolling).
`sprint-2-phq9 → sprint-2 (0d0489a) → main (ed4f5f3)` **--no-ff lokal merge TAMAM**;
çakışma yok, main ağacı = phq9 ağacı (bütünlük doğrulandı). **origin'e PUSH EDİLMEDİ**
(kullanıcı kararı — lokal). main artık temiz Sprint 2 baseline; Meta-Sprint main'den fork eder.

**Day 9 commit zinciri:**
- `becbe92` docs: KURAL 80-83 + BUG-0012/0012a + P-RISK-10/11/12 (KURAL-K dersler porsiyonu)
- `97bd2f7` fix(web): BUG-0012a node_modules temiz lock sync
- `a3ad60c` fix(api): BUG-0002 Test*→Assessment* rename (KURAL 72, __tablename__ korundu)
- `75d9818` fix(api): BUG-0001 migrated_db subprocess alembic (integration 42+5err→47/0)
- `40f33ab` feat(api): GET /api/v1/crisis/hotlines SSoT public endpoint (8 test)
- `8d1fa1b` fix(web): BUG-0007 @fontsource/inter + BUG-0011 storybook decorator (+BUG-0013 açıldı)
- `7f0e630` chore(repo): pre-commit hooks + README Local Development Setup

**Multi-agent (Day 9):** 6 dispatch (frontend×2, backend×3, qa×1), hepsi KURAL-G master shell doğrulandı. P-RISK-12 bir kez dürüst tetiklendi (BUG-0011 storybook "pre-existing" iddiası → master KURAL-G ile teyit etti, doğru çıktı). Reliability %95+. P-RISK-7 yarış önlendi (BUG-0001∩BUG-0002 aynı dosya → seri).

**Kalite kapısı (KURAL 76):** pytest 137 passed / 49 critical / 47 integration · build 8 route · validate_clinical 3/3 · storybook 22 story · yasaklı kelime 0 · KVKK (soft-delete yok + AES-256 + audit hash) temiz · canlı API e2e kriz protokolü DOĞRULANDI. Sağlık 9.6/10.

**E2e durumu (KURAL 81):** Backend kritik yol **canlı HTTP API e2e** ile tam doğrulandı (register→submit→Q9>0 red_flag=True + severity=immediate + flow_continues=false + crisis_resources=["112","ALO 182","ALO 183"]). Tarayıcı **görsel** e2e (CrisisScreen tıklama) **Playwright Bridge extension kurulu olmadığı için yapılamadı** → Sprint 3 e2e setup'a defer. (Norton AV olası dosya-kilidi/bağlantı faktörü; Day 9 işleri için kapatma gerekmedi.)

**SIRADAKI İŞ — Meta-Sprint psyco-foundation Day 1 (TAZE OTURUM — kullanıcı kararı):**
1. ✅ MERGE TAMAM (lokal): `sprint-2-phq9 → sprint-2 → main` (ed4f5f3). Push edilmedi.
2. **Yeni oturum onboarding** → CLAUDE §5 + bu defter girdisi + JOURNAL Day 9 + KURAL 80-83.
3. **Branch fork base:** `main` (Sprint 2 merge sonrası, temiz tarihçe — kullanıcı seçimi).
   `git checkout main && git checkout -b meta-sprint-psyco-foundation`.
4. **`superpowers:subagent-driven-development` invoke** + plan `docs/superpowers/plans/2026-05-27-psyco-master-agent-implementation.md` Day 1 (psyco/ klasör iskeleti, backend-engineer + Bash mkdir + .gitkeep).
5. **Hatırlatma:** docker postgres AÇIK kaldı (psyco-postgres :15432, psyco_dev seedli). Bridge ext + push hâlâ bekliyor (opsiyonel).

**Açık bug'lar (Day 9 sonu):** BUG-0003(partial)/0008(.claude/ path)/0012(EN feedback Sprint 3+)/**0013(YENİ — storybook build CriticalPresetLoadError next/constants, pre-existing, Sprint 3+)** + KVKK-PRE-0004(Sprint 8). Day 9 RESOLVED: BUG-0001/0002/0007/0011/0012a.

**Açık küçük borçlar:** critical 49 (50 hedefin 1 altı — crisis public-no-auth testi KURAL-B ile critical işaretlenebilir, Sprint 3); pre-commit `pre-commit install` lokal kurulum gerekli; tarayıcı görsel e2e (Bridge ext).

---

### 🟢 2026-05-29 — Sprint 2 Day 8 KAPANIŞ + Meta-Sprint psyco-foundation HAZIR (yeni sohbet handoff)

**Durum:** Sprint 2 Day 7-8 interim commit (`4105864`) yapıldı. Sonrasında psyco
master agent için brainstorming + spec v1.1 + implementation plan tamamlandı
(commit'ler: `9ebbaa7` spec v1.0, `9b41111` spec v1.1 SQCP + Quality Log,
`ee441d1` implementation plan 1388 satır). Day 9 ve Meta-Sprint sonraki sohbette
başlayacak.

**Sonraki sohbet ilk iş — Sprint 2 Day 9 (önkoşul, ~6 saat):**
1. BUG-0001 integration test asyncio fixture (sync subprocess pattern)
2. BUG-0002 Test* prefix rename (Assessment*, Quiz*)
3. BUG-0007 lokal Inter font (next/font/local)
4. BUG-0011 Storybook preview.ts global NextIntlClientProvider decorator
5. BUG-0012a node_modules onarımı (npm ci veya rm -rf + clean install)
6. GET /api/v1/crisis/hotlines endpoint (KURAL 50 SSoT)
7. pre-commit hooks (.pre-commit-config.yaml — ruff + prettier)
8. Dev DB `psyco` setup onboarding README
9. **KURAL-K 8-belge tam disiplin** (kalan 5: bug-tracker BUG-0012/0012a +
   defter handoff + pipeline-hatalari + dersler KURAL 80/81 + MEMORY)
10. Sprint 2 kalite kapısı: pytest 90+ PASS, 50+ critical, build 8+ route,
    Storybook 11+, validate_clinical 3/3
11. Playwright Bridge ext kur (gerekirse) + tam BE→FE e2e Q9=3 kriz + moderate render
12. `sprint-2-phq9 → sprint-2 → main` merge (rolling merge stratejisi)

**Day 9 sonrası — Meta-Sprint psyco-foundation (5 gün, subagent-driven):**
- Plan: [docs/superpowers/plans/2026-05-27-psyco-master-agent-implementation.md](docs/superpowers/plans/2026-05-27-psyco-master-agent-implementation.md)
- Spec: [docs/superpowers/specs/2026-05-27-psyco-master-agent-design.md](docs/superpowers/specs/2026-05-27-psyco-master-agent-design.md) (v1.1)
- Execution mode: **Subagent-Driven Development** (kullanıcı seçimi 2026-05-29)
- Yeni branch: `meta-sprint-psyco-foundation` (sprint-2 veya main merge sonrası fork)
- 5 gün özet:
  - Day 1: Klasör migrasyon (clinical-expert/knowledge → psyco/knowledge git mv) + AGENT.md rename (master devraldı BUG-0008) + 20 atıf batch (content-writer Haiku)
  - Day 2: 3 AGENT.md (psyco scope expand + psyco-researcher Sonnet 4.6 + WebFetch + psyco-archivist Haiku 4.5) — master devraldı BUG-0008
  - Day 3: psyco/ kök belgeler (README + roadmap 27 konu + 3 template) — content-writer Haiku
  - Day 4: İlk loop iterasyonu canlı test (ICD-11 — psyco-researcher + psyco-archivist)
  - Day 5: SQCP detay belge + Quality Log + Sprint 0→Day 8 retrospektif baseline + KURAL 80/81/82/83 + P-RISK 9/10/11 + Meta-Sprint kapanış

**KURAL 82 ana prensip (kullanıcı 2026-05-27 talimatı):**
Master Opus 4.7 ASLA kod/uzun-belge (>200 satır) yazmaz — orchestrator.
Sonnet 4.6 (ana iş) + Haiku 4.5 (hafif görev) delegasyon. İstisnalar:
BUG-0008 path (master devralır) + KURAL 79 session limit + 3+ retry başarısızlığı.

**Yeni psyco mimari hatırlatma:**
- 3 subagent: psyco (Opus) + psyco-researcher (Sonnet + WebFetch akademik kaynak) + psyco-archivist (Haiku)
- Hibrit klasör: AGENT.md `.claude/agents/`, knowledge + roadmap + progress + sessions `psyco/` repo kökü (BUG-0008 bypass, Day 7 feedback-templates pattern kanıtı)
- Self-improvement loop: opt-in + %85 proactive handoff (context %95 ASLA aşılmaz)
- SQCP (KURAL 52 v2): 4 aşama formal protokol + 14 kontrol matrisi (her dispatch)
- Quality Log (KURAL 83): `docs/subagent-quality-log.md` her dispatch entry + pattern tracking
- 12-belge KURAL-K v3: 8 + psyco/progress + roadmap + project-applications + subagent-quality-log

**Açık kararlar (sonraki sohbet için):**
- Day 9 boyunca subagent dispatch için SQCP henüz formal değil → KURAL 52 mevcut hali ile çalış, Meta-Sprint Day 5'te formal yazılacak
- Meta-Sprint branch fork base: `sprint-2` mi yoksa `main` (Day 9 merge sonrası)? — Day 9 sonu kullanıcı kararı
- ICD-11 ilk konu seçildi (Day 4); GAD-7 sonraki (roadmap.md sıra 2) — Sprint 3 başlamadan psyco-train-1 tamamlanırsa Sprint 3 hazır

---

### 🟢 2026-05-27 — Sprint 2 Day 6 HANDOFF: yeni sohbet + Day 7 triage + PsikDoc feedback şablonları

**Durum:** Sprint 2 Day 6 commit pending (PHQ-9 frontend + kriz ekranı + 2 i18n namespace +
2 Storybook story = 9 dosya). Multi-agent %100 reliability (content-writer Haiku 4.5 +
frontend-engineer Sonnet 4.6 paralel; master Storybook stories devraldı KURAL 79
anti-pattern: küçük iş subagent overhead'i değmez). KURAL 52 master shell tüm
doğrulamalar PASS (filesystem + JSON parity 108 key + grep KURAL-A/68/D temiz + npm build
7 route + pytest 82 PASS regresyon 0 + validate_clinical 3/3).

**Day 7-8 branch karar matrisi (yeni sohbette kullanıcı seçer):**
- A) **`sprint-2-phq9` üzerinde devam** (Master tercih — Day 5/6 ile aynı feature bütünlüğü;
  triage + sonuç sayfası + feedback şablonları doğal devamı; Day 8 sonu sprint-2 merge plan'ı var)
- B) `sprint-2-phq9-triage` (sprint-2-phq9'dan fork — triage katmanı izole; rollback kolay)
- C) `sprint-2-day-7` (sprint-2-phq9'dan fork — sadece Day 7 scope; hızlı merge)

**Master tercih:** A) `sprint-2-phq9` üzerinde devam — feature bütünlüğü; sub-branch
overhead'i yok; Day 8 sonu sprint-2'ye merge plan'ı zaten var.

**Day 7-8 sıradaki (triage + sonuç sayfası + PsikDoc feedback şablonları):**
1. **Triage chip akışı** — landing/dashboard'da kullanıcı durumu tanımlayıcı chip seçimi
   (depresif → PHQ-9; endişeli → GAD-7 Sprint 3'e işaret; vb.)
2. **PsikDoc subagent dispatch** (Opus 4.7) — `feedback-templates/phq9/{00-04,05-09,10-14,15-19,20-27}.md`
   - **Yer:** `feedback-templates/` repo kökünde (`.claude/` DEĞIL → BUG-0008 etkilemez); subagent denenebilir
   - **Fallback:** clinical-expert AGENT.md `.claude/` altında path kısıtı varsa master devral
3. **phq9-clinical.md** (knowledge/testler-klinik) — PsikDoc tarafından (path kısıtı varsa master)
4. **Sonuç sayfası feedback şablonu render** — Markdown → React kategori bazlı (Day 8)
5. **Manuel BE→FE smoke + Playwright e2e** — docker start + uvicorn + Q9=3 senaryo (Day 8)
6. **Day 8 sonu:** sprint-2-phq9 → sprint-2 merge

**Sub-agent stratejisi (Day 7-8):**
- PsikDoc (Opus 4.7) ana dispatch — feedback-templates 5 şablon (subagent denenebilir, `.claude/` DEĞİL)
- content-writer (Haiku 4.5) paralel — triage chip mikrokopi (P-RISK-7 farklı dosyalar)
- frontend-engineer (Sonnet 4.6) — triage chip UI + sonuç sayfası feedback render
- Eğer session/rate limit gelirse: KURAL 79 master devraldı

**Day 6 cumulative snapshot (handoff):**
- Branch: `sprint-2-phq9` (12 commit ileride sprint-2'den)
- Önceki commit: `656ae88 docs(sprint-2-day-5-handoff)`
- Day 6 commit: pending — `feat(sprint-2-day-6): PHQ-9 frontend test UI + CrisisScreen + 9 dosya + multi-agent %100`
- Test baseline: pytest 82 default + 37+12err critical (docker kapalı; açıkken 49) + clinical 3/3
- npm build: 7 route, 0 error (önce 5 → +2)
- Storybook stories: 11 (önce 6 → +5)
- Açık bug'lar: BUG-0001/0002 (Day 9), BUG-0007 (Day 9 lokal font), BUG-0008 (Sprint 3+),
  BUG-0011 YENİ (storybook decorator pre-existing — Day 9), KVKK-PRE-0004 (Sprint 8)
- Day 6 RESOLVED: yok (feature günü; bug fix Day 9 küme)
- 8-belge ve memory güncel (Day 6 commit ile)

---

### 🟢 2026-05-26 — Sprint 2 Day 5 HANDOFF: yeni sohbet + sprint-2-phq9 üzerinde devam (arşivlendi)

**Durum:** Sprint 2 Day 5 commit `d88ae19` ile kapatıldı (25 dosya, +2363/-50).
Kullanıcı yeni sohbette devam edileceğini söyledi. Day 5 sırasında PHQ-9 backend
uçtan uca (migration 002 + seed Sarı 2018 birebir + scoring severity +
assessments router + 26 yeni test) + BUG-0010 fix tamamlandı. Master devraldı
pattern Day 5'te de uygulandı (backend-engineer subagent session limit; KURAL 79
yeni).

**Day 6 branch karar matrisi (yeni sohbette kullanıcı seçer):**
- A) **`sprint-2-phq9` üzerinde devam** (Master tercih — Day 5 ile aynı feature
  bütünlüğü; PHQ-9 frontend + kriz ekranı doğal devamı; sub-fork gereksiz)
- B) `sprint-2-phq9-frontend` (sprint-2-phq9'dan fork — frontend katmanı izole;
  rollback kolay; sonunda merge)
- C) `sprint-2-day-6` (sprint-2-phq9'dan fork — sadece Day 6 scope; hızlı merge)

**Master tercih:** A) `sprint-2-phq9` üzerinde devam — Day 5 backend + Day 6
frontend aynı feature bütünlüğü, sub-branch overhead'i yok. Day 8 sonu
sprint-2'ye merge plan'ı zaten var.

**Day 6 sıradaki (PHQ-9 frontend + kriz ekranı):**
1. `apps/web/src/app/[locale]/test/phq9/page.tsx` — likert soru render + state
2. `apps/web/src/components/test/QuestionCard.tsx` — 4 seçenek
3. `apps/web/src/components/crisis/CrisisScreen.tsx` — KURAL-B tetiği
   (tel:112/182/183 + "Şu an seninleyiz" mesaj + Stanley-Brown safety plan)
4. `apps/web/src/lib/api.ts` — PHQ-9 endpoint client wrapper (mevcut apiFetch genişlet)
5. Red flag chain: response.red_flag=true + flow_continues=false → CrisisScreen
6. Manuel BE→FE smoke: uvicorn + Q9=3 senaryo + tel: butonu (Android Chrome)
7. Day 6 sonu commit + Day 7-8 plan (triage + sonuç sayfası + feedback şablonları)

**Sub-agent stratejisi (BUG-0009 RESOLVED, KURAL 79 dikkat):**
- frontend-engineer (Sonnet 4.6) ana dispatch — test sayfa + QuestionCard +
  CrisisScreen
- content-writer (Haiku 4.5) paralel — kriz ekranı mikrokopi (P-RISK-7: farklı
  dosyalara yazsınlar)
- Eğer Day 5 gibi session/rate limit'e takılan olursa: KURAL 79 master devraldı
  (Opus 4.7 — frontend için de model kalitesi yüksekte)
- Önce registry smoke (yeni session açıldıysa registry yenilenir mi)

**Day 5 cumulative snapshot (handoff):**
- Branch: `sprint-2-phq9` (10 + 1 commit, henüz push edilmedi)
- Son commit: `d88ae19 feat(sprint-2-day-5): PHQ-9 backend stack + 26 test + BUG-0010 fix`
- Test baseline: pytest 82 default + 49 critical + 42 integration (önce 98 → 124, +26)
- validate_clinical_tests: 3/3 PASS
- alembic: psyco_test revision 002 (head)
- Açık bug'lar: BUG-0001/0002 (Day 9), BUG-0007 (Day 9 lokal Inter font),
  BUG-0008 (Sprint 3+ araştırma), KVKK-PRE-0004 (Sprint 8)
- RESOLVED Sprint 2 Day 5: BUG-0010 (decrypt_text Sprint 0 latent)
- Yeni: KURAL 79 (subagent session/rate limit master devralma tetikleyicisi)
- 8-belge ve memory güncel (commit d88ae19 ile)

---

### 🟢 2026-05-26 — Sprint 2 Day 5 ✅ KAPANDI; Day 6 frontend PHQ-9 + kriz ekranı (arşivlendi)

**Durum:** Sprint 2 Day 5 commit `d88ae19`. PHQ-9 backend uçtan uca (migration 002 +
seed Sarı 2018 birebir + scoring severity + assessments router + 26 yeni test +
BUG-0010 fix). KURAL 52 master shell %100 doğrulama. Branch: `sprint-2-phq9`
(sprint-2'den fork, kullanıcı A seçeneği).

**Yeni Pattern — Subagent Session Limit Master Devralma:**
- Backend-engineer subagent Day 5 başlangıcında session limit'e takıldı (9:40pm
  Europe/Istanbul reset). 0 tool use, 5503ms.
- Master Opus 4.7 devraldı; alt agent Sonnet 4.6 idi → model kalite YÜKSEKTE.
- 17 dosya + 26 test + 3 pytest suite + alembic + validate_clinical 3/3 PASS.
- Aynı çözüm BUG-0008 master devraldı pattern (PsikDoc knowledge) ile koreografik
  uyumlu. Pattern artık iki bağımsız tetikleyiciye sahip: BUG-0008 path kısıtı +
  subagent session limit.
- **KURAL adayı 79 (Sprint 2 sonu eklenebilir):** "Subagent session/rate limit
  master devralma için tetikleyicidir; takvim aksamaz."

**Day 6 plan (sıradaki — frontend PHQ-9 + kriz ekranı):**
1. `apps/web/src/app/[locale]/test/phq9/page.tsx` — likert soru render + state
2. `apps/web/src/components/test/QuestionCard.tsx` — 4 seçenek
3. `apps/web/src/components/crisis/CrisisScreen.tsx` — KURAL-B kriz tetiği:
   - tel:112 / tel:182 / tel:183 butonları (tek tıkla arama)
   - "Şu an seninleyiz" mesajı (KURAL-B birebir)
   - Stanley-Brown safety plan opt-in linki
4. API entegrasyonu: GET /questions + POST /submit (mevcut endpoint)
5. Red flag chain: response.red_flag=true + flow_continues=false → CrisisScreen
6. Manuel BE→FE smoke: Q9=3 senaryo, kriz ekranı tetiği, tel: butonu Android Chrome
7. Subagent: frontend-engineer ana, content-writer paralel kriz mikrokopi
   (P-RISK-7 farklı dosyalar)

**Day 5 cumulative çıktılar:**
- 124 test PASS (82 default + 42 integration; önce 98 → +26)
- 49 critical (önce 41 → +8 Q9 severity + Q9 only + seed + submit)
- 17 yeni/değişen dosya (Day 5 commit)
- BUG-0010 RESOLVED (decrypt_text Sprint 0 latent)
- Branch: sprint-2-phq9 (Day 8 sonu sprint-2'ye merge)

**Açık kararlar (Day 6 öncesi):**
- Subagent dispatch öncesi: registry smoke (frontend-engineer + content-writer) yap
- BE→FE chain manuel smoke Day 6 sonu zorunlu (uvicorn start + Q9=3 senaryo)
- BUG-0007 lokal Inter font lokomotif Day 9'a kaldı (kriz ekranı sistem font OK)

---

### 🟢 2026-05-26 — Sprint 2 Day 4 HANDOFF: yeni sohbet + yeni branch (arşivlendi)

**Durum:** Sprint 2 Day 4 commit 172f2c3 ile kapatıldı. Kullanıcı yeni sohbette
devam edileceğini ve **yeni branch açılacağını** söyledi. Sprint 2 hala aktif
(Day 5-9 kaldı: PHQ-9 seed/scoring/kriz, triage, sonuç sayfası, fix sprint kalite kapısı).

**Yeni branch karar matrisi (yeni sohbette kullanıcı seçer):**
- A) `sprint-2-phq9` (sprint-2'den fork; Day 5-8 PHQ-9 + triage scope; sonunda
  sprint-2'ye merge → main'e merge) — interim feature branch tercihi
- B) `sprint-2-day-5` (sprint-2'den fork; sadece Day 5 PHQ-9 seed + scoring;
  hızlı merge) — daha küçük blok
- C) `sprint-3` (Sprint 2'yi erken kapat, Day 5-9 Sprint 3'e taşı) — scope karar

**Master tercih:** A) `sprint-2-phq9` — PHQ-9 + triage doğal bir feature
bütünlüğü; tek interim PR olarak main'e sokulabilir. KURAL 75 lafzı "her
sprint için yeni branch" — interim feature branch sprint içi alt akışta
kabul edilebilir (Sprint 2 PR akışı kararı 3 — rolling merge — defter
arşivde mevcut).

**Açık kalan kararlar (yeni sohbete devral):**
- Branch adı kararı (A/B/C yukarıda)
- Day 5 multi-agent stratejisi: backend-engineer tek başına yeter (seed +
  scoring + endpoint), yoksa clinical-expert (PHQ-9 ↔ DSM-5-TR doğrulama)
  paralel mi? Master tercih: backend-engineer önce → clinical-expert review.
- Sprint 2 PR akışı: Day 9 sonu tek büyük PR mı, Day 5/6/7-8 interim PR'lar mı?

**Sprint 2 Day 4 cumulative (handoff snapshot):**
- 98 test PASS (79 default + 19 integration)
- 41 critical (Sprint 2 kalite kapısı hedefi 12+ çoktan aşıldı, +29)
- 5 route build (auth UI + landing)
- BUG-0009 RESOLVED, BUG-0007 PARTIAL FIX (sistem font)
- KURAL 78 yeni eklendi (session restart pattern)
- 8-belge güncel, claude-defter handoff girdisi (bu)

---

### 🟢 2026-05-26 — Sprint 2 Day 4 ✅ TAMAMLANDI; Day 5 PHQ-9 sıradaki (arşivlendi)

**Durum:** Sprint 2 Day 4 başarıyla tamamlandı. 2 subagent (frontend-engineer +
qa-engineer) **%100 reliability** ile çalıştı, KURAL 52 master shell doğrulamasını
geçti. BUG-0009 RESOLVED (yeni session pattern doğrulandı).

**Day 4 sonu çıktılar:**
- 98 test PASS (79 default + 19 integration), 41 critical (önce 35 → +6)
- 5 route build (önce 4), 0 error
- BUG-0007 partial fix (sistem font fallback)
- 12+ yeni dosya (auth UI + integration testler + ConsentCheckbox + middleware genişletme)

**Sprint 2 Day 5 sıradaki (PHQ-9 seed + scoring):**
1. Migration 002 — `questions` tablosu
2. `seed_questions.py` — PHQ-9 9 soru TR (Sarı 2018 validation)
3. `scripts/seed.py` runner
4. `src/scoring/phq9.py` genişlet (kategori, red flag, severity)
5. POST /api/v1/tests/phq9/submit + /result endpoint
6. Day 5 agent: backend-engineer (Sonnet 4.6) Sprint 2 Day 5 sabah/öğle bütünüyle

**Sprint 2 Day 7-8 öngörü:** PsikDoc subagent (Opus 4.7) feedback şablonları için
dene (BUG-0009 RESOLVED, BUG-0008 hala etken olabilir — `.claude/` altına yazma
gerekiyorsa master devralır).

**Yeni öğrenilen pattern'ler (defter notu):**
- Subagent paralel dispatch'te aynı dosyaya yazma yarış risk → P-RISK-7
  (sprint-2-day-4'te content-writer Day 4 SKIP edilerek önlendi)
- Manuel curl smoke integration test ile redundant olur (ASGITransport gerçek
  DB'ye yazıyor); manuel smoke sadece dev DB setup'ı için anlamlı

---

### 🟢 2026-05-26 — Sprint 2 Day 4 BAŞLANGIÇ: BUG-0009 RESOLVED (arşivlendi)

**Durum:** Yeni session açıldı, agent registry smoke test PASS. frontend-engineer
"OK" döndü → BUG-0009 (registry session-bound) ÇÖZÜLDÜ. Tüm 6 agent (security,
frontend, qa, content-writer + backend-engineer + clinical-expert) kullanılabilir.
Master devralma pattern Day 4 boyunca **gereksiz** — normal multi-agent akışına dönüldü.

**Ders (KURAL adayı 78):** Mid-session AGENT.md değişikliği yapma; eklenen
agent'ların etkin olması için **yeni session açılması zorunlu** (Claude Code
internals). Defter'e arşivlendi.

**Day 4 akış (yapıldı):**
1. Frontend-engineer: login/register UI + ConsentCheckbox + middleware (paralel
   content-writer GEREKSİZ — Day 3 sabah auth namespace zaten dolu)
2. Master KURAL 52 (filesystem + npm run build) ✅
3. QA-engineer: integration testler (register/login/consent rejection) ✅
4. Master KURAL 52 (pytest) ✅
5. Manuel entegrasyon smoke (health 200, register 500 dev DB eksik — pre-existing)
6. 8-belge + commit (bu commit)

---

### 🟢 2026-05-26 — Sprint 2 Day 3 ✅ TAMAMLANDI; Day 4 master devralma planı

**Durum:** Sprint 2 Day 3 sabah + öğle tamamlandı. 2 commit (66ceb1d, f152eb2).

**Sabah (master devraldı, BUG-0009):**
- KVKK consent metni `tr.json` + `en.json` (TR Madde 5/6 + EN Article 5/6)
- Auth namespace placeholder (login, register, errors, success)

**Öğleden sonra (backend-engineer subagent + master fix):**
- FastAPI custom auth: schemas (ConsentPayload zorunlu 3 onay), service (bcrypt
  direkt API), router (4 endpoint: register/login/logout/me), middleware (JWT
  passive)
- KVKK consent: consent_given + consent_rejected audit events
- bcrypt 5.x + passlib uyumsuzluk → passlib kaldırıldı, bcrypt.hashpw/checkpw direkt
- Test: 33/33 auth PASS; 79 toplam (46 → 79); 35 critical (16 → 35)

**Subagent reliability (Sprint 2 Day 3):**
- backend-engineer (Sonnet 4.6): %85 (görev tam, KURAL-F dürüst, master fix gerekti)
- security/frontend/qa/content-writer: %0 (BUG-0009 registry'de yok → master devraldı)

**Day 4 plan (yeni session önerisi):**
1. Master devralma: frontend login/register UI + shadcn ek bileşenler
   (BUG-0009 hala etkinse; yeni session'da registry yenilenmesi test edilecek)
2. Integration testler (postgres docker, BUG-0001 fix önce ya da @pytest.mark.integration)
3. Day 4 commit

**Sonra (Sprint 2 kalan günler):**
- Day 5: PHQ-9 seed (migration 002) + scoring endpoint
- Day 6: PHQ-9 frontend + kriz ekranı (KURAL-B + KURAL 63)
- Day 7-8: Triage + sonuç sayfası + feedback şablonları (clinical-expert ✅)
- Day 9: BUG-0001/0002/0007 fix + pre-commit + **`scripts/qa-sprint-end.ps1`**
- Sprint 2 → main merge (KURAL 75)

---

### 🟡 2026-05-26 — Sprint 2 Day 3-4 Multi-Agent Koreografi Hazır

**Durum:** `docs/sprints/sprint-2-auth-plan.md` yazıldı (4 subagent + master için
10 bölümlük detaylı plan). 4 paralel subagent stratejisi (security + content-writer
Day 3 sabah; backend Day 3 öğle; frontend + content-writer Day 4 sabah; qa-engineer
Day 4 öğle). Riskler ve kalite kapısı belirlendi.

**Sıradaki:** Master tek mesajda Day 3 sabah 2 paralel subagent (security-engineer
+ content-writer) başlatır. Notification beklenir; çıktılar KURAL 52 doğrulanır;
sonra Day 3 öğle backend-engineer.

**Kullanıcı kararı:** "Patch gerek yok, sen direk commit et" → autonomous commit
yetkisi verildi. Master her Day sonunda commit yapar, kullanıcıya rapor verir.

---

### 🟠 2026-05-26 — Sprint 2 Day 1 İş Sıralaması

**Durum:** Sprint 2 branch açıldı, belgeler güncellendi. Day 1'de 3 kritik küçük
fix var (~20 dakika toplam):
- KVKK-PRE-0002 AUDIT_LOG_SALT (5 dk)
- BUG-0004 next yükselt + npm audit (10 dk)
- KVKK-PRE-0003 sentry_dsn_backend Settings (3 dk)

**Soru:** Tek commit mi 3 ayrı commit mi?

**Master tercih:** Tek commit (`chore(sprint-2-day-1): KVKK-PRE-0002/0003 + BUG-0004`)
— üçü bağımsız ama hepsi 1-2 satır değişiklik, atomik bir gün. Test çıktıları
(npm run build, pytest) commit message'da.

**Sırada:** Day 2 (Sentry wire + audit helper, KVKK-PRE-0001), Day 3-4 (NextAuth +
KVKK consent), Day 5 (PHQ-9 seed).

---

### 🟡 2026-05-26 — [BUG-0008] subagent `.claude/` path kısıtı — Sprint 2'de derin çözüm

**Durum:** Sprint 1 Day 0'da [BUG-0003] partial olarak kapatıldı; [BUG-0008] root
cause olarak açıldı. Master ana shell kanıtladı: subagent path-spesifik kısıtla
`.claude/` altına yazamıyor. **PsikDoc knowledge dolumu master devralarak yapıldı**
— 1120 satır, etik PASS.

**Sprint 2'de derinleştirilecek araştırma:**
1. Claude Code docs taraması — subagent path permission ne diyor?
2. `.claude/settings.json` (proje seviyesi) ile path whitelist test
3. Eğer çözüm yoksa: **kalıcı pattern olarak master-writer-subagent-drafter** kabul
   et, her PsikDoc içerik dolumu master tarafından yazılır (KURAL 71 v2 dönüşümü)

**Master tercih:** Sprint 2 Day 9'da (kalite kapısı öncesi) 1 saatlik araştırma;
çözüm yoksa pattern kabul. Sprint 2 boyunca knowledge dolumu master devam eder
(PHQ-9 feedback şablonları için Sprint 2 Day 7-8'de aynı pattern uygulanır).

---

### 🟢 2026-05-26 — Sprint 2 PR akışı

**Soru:** `sprint-2` branch'i main'e nasıl merge edilecek?

**Seçenekler:**
1. **Tek büyük PR (Sprint 2 sonu):** ~2 haftalık iş tek PR, kapsamlı review. Risk:
   PR çok büyük olur, kullanıcı veya CI bunu inceleyemez.
2. **Interim feature PR'lar:** Her büyük iş bloku (auth, PHQ-9 backend, PHQ-9 frontend,
   triage) ayrı PR. Risk: branch yönetimi karmaşıklığı.
3. **Rolling merge:** sprint-2 branch periyodik rebase ile main'le senkron, ama PR
   tek. Pratik orta yol.

**Master tercih:** Şimdilik (3) — `sprint-2` üzerinde commit'lere devam, Sprint 2
kalite kapısı geçtikten sonra tek PR. Eğer kullanıcı interim review isterse (2)'ye
geçilir.

---

### 🟢 2026-05-26 — Sprint 0 commit yapıldı

**Hash:** `03a7268` (main, origin'in 1 commit ilerisinde)
**Çıktı:** 57 dosya, +16625 / -131 satır
**`.claude/settings.local.json`** intentional olarak STAGE EDİLMEDİ (kişisel ayar)
→ Yeni bug: **[INFRA-0001]** Sprint 1'de untrack + .gitignore'a ekle

→ Detay JOURNAL.md "Defter Sistemi Tanıtıldı" ve arşiv bölümü

---

---

### 🟡 Sprint 1 önce / sonra kararlar (henüz acil değil)

- [ ] **Next.js sürüm kararı:** 14.2.x patched (14.2.18+) mı, 15.x'e mi yükselt?
  - 14.2.x patched: minimal risk, mevcut config çalışır, `.mjs` korunur
  - 15.x: TypeScript config geri (`next.config.ts` desteklenir), middleware/router breaking changes
  - **Master tercih:** 14.2.x patched (Sprint 1 hızlı kapanış için), 15.x → Sprint 5+ minor revision olarak
- [ ] **[BUG-0001] integration test fix:** sync fixture mı `subprocess.run([sys.executable, '-m', 'alembic'])` mı?
  - sync fixture: kod daha temiz, ama env.py async migration ile uyum gerektirir
  - subprocess: izole event loop, garantili, ama testleri yavaşlatır
  - **Master tercih:** subprocess (5 test, ek 2-3sn kabul edilebilir)
- [ ] **[BUG-0003] çözüm yaklaşımı:** subagent `tools` frontmatter mı, master content writer rolü mü?
  - frontmatter düzeltme: tek satır fix, subagent reliability artar (genel %25 → %75+ hedef)
  - master rolü: subagent'a hiç güvenmemek (PsikDoc kalitesi düşer)
  - **Master tercih:** frontmatter düzeltme + smoke test (Sprint 1 günü 1)
- [ ] **AUDIT_LOG_SALT generation** (KVKK-PRE-0002): production deployment'ta nasıl yönetilir?
  - Lokal: `.env`'de placeholder + `openssl rand -hex 16`
  - Production: gizli yönetim aracı (HashiCorp Vault, AWS Secrets Manager, K8s secrets)
  - **Karar:** Sprint 7+'da production deploy hazırlığı sırasında — şimdi `.env.example`'da placeholder yeterli

---

### 🟢 Açık ufak sorular (parking)

- [ ] Pre-commit hook'lar ne zaman? — Sprint 1 plan'da var, ama development ergonomi etkiler. Sprint 1 günü son mu?
- [ ] Storybook çıktısı CI'da publish edilir mi? — Sprint 8 production öncesi
- [ ] Türkçe i18n stratejisi: `messages/tr.json` mı, namespace bazlı mı (`messages/tr/common.json`, `messages/tr/landing.json`)?
  - Sprint 1'de keyleri çoğaltırken kararı netleştir

---

## Gözlem Notları

### Sprint 0 sağlık skoru: 8.5/10 — neden?

**Tam puan 10 olsaydı:**
- Tüm KVKK-PRE'ler kapalı, PsikDoc knowledge dolu, multi-agent stabil

**Eksik 1.5:**
- **-0.5** PsikDoc knowledge boş (CORE-CURRICULUM, BDT, DSM-5-TR ertelendi → Sprint 2 PHQ-9 yorumu için Sprint 1 must)
- **-0.5** 2 KVKK-PRE bug (Sentry hook wire eksik + AUDIT_LOG_SALT eksik) — schema temiz ama implementasyon yarım
- **-0.5** Frontend `npm run build` 3 denemede çalıştı (.ts→.mjs, pathnames, Google Fonts SSL) → subagent prompt kalitesi Sprint 1+'da iyileştir

### Multi-Agent Reliability — Sprint 0 ham veri

| Agent | Görev tamam mı | Rapor doğru mu | Sonuç |
|---|---|---|---|
| `frontend-engineer` | ✅ | ✅ | %100 — Master sadece 3 ufak fix yaptı (.mjs, pathnames, NODE_OPTIONS) |
| `backend-engineer` | ✅ | ❌ | %75 — Görev tam yapıldı (35 dosya), rapor off-topic. KURAL 52 yakaladı. |
| `clinical-expert` | ❌ | ✅ | %0 — Write/Edit sandbox'ta reddedildi. Rapor dürüst ("yapamadım"). |
| `security-engineer` | ❌ | ❌ | %0 — Agent çöktü, 0 byte transcript, 40+ dk. TaskStop bile bulamadı. |

**Reliable agent ratio: 1/4 = %25** (Sprint 0 başlangıç — beklenen).
**Sprint 1 hedef: %75+** (tools frontmatter düzeltmeleriyle).

### Pip vs npm config farkı (kurumsal SSL inspection)

| Tool | Sorun | Çözüm |
|---|---|---|
| pip | CERTIFICATE_VERIFY_FAILED | `pip config set global.trusted-host "pypi.org files.pythonhosted.org pypi.python.org"` (kalıcı, `pip.ini`) |
| npm | UNABLE_TO_VERIFY_LEAF_SIGNATURE | `npm config set strict-ssl false` (kalıcı, `.npmrc`) |
| Node fetch (next/font/google) | Aynı SSL hatası | `NODE_OPTIONS=--use-system-ca` (Windows root CA store) |

**Ders:** Sprint 1 öncesi `apps/api/README.md` ve `apps/web/README.md`'de dev onboarding
adımları olarak her üç ayar dokümante edilmeli. Yeni dev makinede setup süresi 30 dk
yerine 5 dk olsun.

### Port çakışmaları (paralel docker projeleri ortamında)

| Port | Çakışan | Çözüm |
|---|---|---|
| 5432 | `costalyze` postgres:15-alpine | psyco-postgres → 15432:5432 |
| 3000 | `restaurant-backend` (NestJS) | frontend dev → 3001 |
| 6379 | (boş) | redis 6379:6379 |
| 8000 | (boş) | backend uvicorn 8000 |

**Ders:** Multi-project lokal makinede **her port mapping unique** olmalı. Sprint 1
backend uvicorn'u start ederken 8000 başkası tarafından alınabilir → README'de
"port çakışırsa `BACKEND_PORT=8001` env" notu eklensin.

---

## Anti-Pattern Hatırlatmaları (Kişisel)

### "Glob no files found" → Bash ls ile teyit
**Sprint 0 olayı:** Glob `JOURNAL.md` ve `docs/08-bug-tracker.md` için "No files found" dedi.
Write tool koruma yaptı ("Read it first"), Bash `ls` çalıştırınca dosyalar mevcut çıktı.
Eğer Glob'a güvenseydim mevcut içeriği overwrite ederdim.

**Pratik:** Belgeleri overwrite etmeden önce Bash `ls` ile mutlaka teyit (KURAL 32 dayanıklılık).
Glob ripgrep tabanlı, bazı pattern'lerde unreliable olabilir.

### Subagent off-topic rapor → filesystem ile kanıtla
**Sprint 0 olayı:** `backend-engineer` görevi tam yaptı, ama nihai çıktı raporu
permission allowlist tartışmasına kaymıştı. Eğer rapora güvenseydim "agent yapamadı"
deyip işi tekrar yazdırırdım → mevcut çalışmayı silerdim.

**Pratik:** Subagent ne derse desin, Glob + Read = gerçek kaynak (KURAL 52).
**Hatırlatma:** Subagent raporu **referans**, dosyalar **gerçek**.

### "Muhtemelen çalışır" → çalıştır + curl
**Sprint 0 olayı:** Backend `/health` endpoint'inin var olduğunu kod incelemesinden
biliyordum. Ama Sprint 0 çıktılarında "curl localhost:8000/health → 200" zorunluluğu
vardı. Sonunda runtime smoke test yaptım: `STATUS: 200, BODY: {"status":"ok"}`.

**Pratik:** Kod inceleme ≠ runtime kanıtı (KURAL 18). Endpoint var → uvicorn başlat → curl.

### Subagent prompt'unda versiyon explicit yaz
**Sprint 0 olayı:** Frontend agent `next.config.ts` yazdı — geçerli bir Next.js 15 özelliği.
Ama biz Next.js 14.2.5 kullanıyoruz, `.ts` config burada desteklenmiyor.

**Pratik:** Subagent prompt'larında "Bu projede X versiyon Y" deyimini explicit yaz.
Örnek: "Next.js **14.2.5** kullanıyoruz — config dosyası `.js` veya `.mjs` olmalı,
TypeScript config henüz desteklenmiyor (15+ özelliği)."

### Background subagent transcript okuma yasak
**Sprint 0 olayı:** Security agent 40+ dk hiç çıktı vermedi. Transcript okumak
istedim ama Agent tool docs uyarı veriyor: "Do NOT Read or tail this file — JSONL
overflow your context window".

**Pratik:** Background subagent durum kontrolü için sadece `wc -c` (boyut). Boyut
0 → agent ölü. Boyut artan → canlı. Asla Read.

---

## "Şimdi Ne Yapayım?" — Mevcut Durum Snapshot

**Tarih:** 2026-05-26
**Sprint:** 0 KAPANDI
**Sonraki:** Sprint 1 — Veri Modeli + Auth (planlanan başlangıç 2026-06-02)

### Yapılacak adımlar (sıralı)

1. ✅ Sprint 0 commit (03a7268)
2. ✅ Sprint 1 Day 0 — INFRA-0001 + BUG-0003 partial + BUG-0008 documented (0baefb0)
3. ✅ Sprint 1 Day 0 — PsikDoc knowledge 1120 satır (cafa801)
4. ✅ Sprint 2 branch açıldı + belgeler güncellendi (BU MESAJ)
5. ⏳ **Şimdi:** Sprint 2 Day 0 commit (belge güncellemeleri)
6. **Sprint 2 Day 1 (sonraki):** 3 kritik küçük fix paralel:
   - KVKK-PRE-0002 AUDIT_LOG_SALT (5 dk)
   - BUG-0004 next yükseltme (10 dk)
   - KVKK-PRE-0003 sentry_dsn_backend Settings (3 dk)
7. **Sprint 2 Day 2:** Sentry wire + audit helper (KVKK-PRE-0001)
8. **Sprint 2 Day 3-4:** NextAuth + Google OAuth + KVKK consent
9. **Sprint 2 Day 5-6:** PHQ-9 seed + scoring + frontend + kriz ekranı
10. **Sprint 2 Day 7-8:** Triage engine + sonuç sayfası
11. **Sprint 2 Day 9:** BUG-0001/0002/0007 fix + pre-commit + kalite kapısı
12. **Sprint 2 Day 10-11:** Buffer (BUG-0008 araştırma + beklenmeyen iş)

**Not:** Sprint takvim 1 hafta önde (Sprint 0 + Sprint 1 Day 0 hepsi 2026-05-26'da).
Sprint 2 nominal süre 1.5 hafta ama birleşik scope için 2 hafta planlandı. Buffer
gerçek günlerde kullanılır veya Sprint 3'e erken geçilir.

### Aktif risk skanları (commit önce)

- 🔴 **next.js critical vuln (BUG-0004):** commit etmeden production deploy YOK. Lokal dev OK.
- 🟠 **AUDIT_LOG_SALT eksik (KVKK-PRE-0002):** audit_log write helper'ı henüz yok — Sprint 1'de yazılırken zorunlu hale gel
- 🟡 **Subagent stability:** 4 agent → 1 OK = %25. Sprint 1 öncesi tools frontmatter düzeltmeleri yapılmalı.

---

## Arşiv (Çözülmüş Kararlar)

### 2026-05-26 — Sprint 2 Day 2: KVKK-PRE-0001 + audit helper RESOLVED
- **İş:** KVKK production-ready audit log akışı.
- **Yapılan:**
  - `main.py` lifespan'inde `sentry_sdk.init(before_send=before_send_sentry)`
  - `src/audit/__init__.py` (audit.log() async helper)
  - 11 yeni unit test (8 critical) — Sentry redaction (5) + audit helper (6)
- **Test çıktıları (KURAL 18):**
  - `pytest -v` → 46 PASS (35 → 46) ✅
  - `pytest -m critical -v` → 16 PASS (8 → 16) ✅
  - Sprint 2 kalite kapısı kritik test hedefi (12+) **karşılandı** + ek 4
- **Ders:** Master Sprint 2 Day 2'yi tek başına yaptı (~30 dk). Sprint 2 Day 3-4
  NextAuth daha büyük iş — orada backend-engineer + frontend-engineer subagent
  reliability test edilecek.
- **Çözüm tarihi:** 2026-05-26, Sprint 2 Day 2

### 2026-05-26 — Sprint 2 Day 1: KVKK-PRE-0002 + KVKK-PRE-0003 + BUG-0004 RESOLVED
- **Soru:** Sprint 2 Day 1 küçük fix'ler tek commit mi 3 ayrı mı? Next yükseltme
  yaklaşımı (14.2.x patched mi 15/16'ya atlama mı)?
- **Karar:** Tek commit (atomik bir gün). Next 14.2.x patched stay.
- **Sürpriz:** `npm install next@latest` Next.js **16.2.6** yükledi (15 atlatıldı,
  direkt 16'ya). Build hata verdi (layout `Promise<params>` breaking change). Geri
  çekildi: `next@14.2.35 --save-exact` (en güncel 14.2.x patched).
- **Test çıktıları (KURAL 18):**
  - `npm run build` → 4 sayfa, 87.2 kB First Load JS ✅
  - `npm audit` → **0 critical** (önce 1 critical) ✅
  - `pytest -v` → 35 PASS (config.py regression yok) ✅
- **Ders:** `npm install pkg@latest` MAJOR atlatabilir. Pin'lemek (`--save-exact`)
  sprint stabilite için zorunlu. **KURAL 74 (Sprint 2 sonu eklenecek):** Major
  version atlamasını `latest` tag ile başlatma, semver pin (örn. `next@14.2`) zorla.
- **Çözüm tarihi:** 2026-05-26, Sprint 2 Day 1

### 2026-05-26 — Sprint 1 → Sprint 2 birleştirme + yeni branch
- **Soru:** Sprint 1 Day 0 büyük ölçüde tamamlandı (PsikDoc knowledge + 2 bug). Kalan
  Sprint 1 görevleri (auth, KVKK-PRE, BUG-0004) ayrı sprint mi yoksa Sprint 2'ye mi?
- **Karar:** Sprint 1 KISMI kapanış, kalanlar Sprint 2'ye birleştirildi. Yeni branch
  `sprint-2` açıldı (kullanıcı isteği). Sprint 2 süresi 1.5 hafta → 2 hafta.
- **Gerekçe:** Auth + PHQ-9 + Triage doğal kullanıcı akışı; bu akış aynı sprint'te
  test edilmeli. Sprint takvimi 1 hafta önde, esnetilebilir.
- **Sonuç:** sprint-1-plan.md retroaktif yazıldı, sprint-2-plan.md birleşik scope
  yazıldı, pending-plan.md Sprint 3'e güncellendi, bug-tracker tüm "Sprint 1" → "Sprint 2"
  rebrand'lendi.
- **Çözüm tarihi:** 2026-05-26, sprint-2 branch açılışı

### 2026-05-26 — [BUG-0003] clinical-expert subagent Write izni (Sprint 1 Day 0)
- **Soru:** Sprint 0'da Write reddedildi (sandbox kısıtı). Sprint 1 fix yaklaşımı?
- **Karar:** AGENT.md frontmatter'a `tools: [Read, Write, Edit, Glob, Grep, Bash]` ekle
- **Smoke test (KURAL 18):** 13 saniye, Write+Read PASS, filesystem doğrulandı
- **Sonuç:** commit `0baefb0`. KURAL 71 (yeni) uygulandı. Görev 5 unblocked.
- **Çözüm tarihi:** 2026-05-26, Sprint 1 Day 0

### 2026-05-26 — [INFRA-0001] settings.local untrack
- **Soru:** Sprint 0 bootstrap'ta tracked olan personal config nasıl temizlenir?
- **Karar:** `.gitignore` + `git rm --cached`, BUG-0003 ile aynı chore commit
- **Sonuç:** commit `0baefb0`. Repo artık per-developer noise yapmaz.
- **Çözüm tarihi:** 2026-05-26, Sprint 1 Day 0

### 2026-05-26 — Sprint 0 commit zamanlaması
- **Soru:** Sprint 0 KAPANDI, commit şimdi mi ek temizlik mi?
- **Karar:** Commit şimdi yap (kullanıcı onay: "commit et devam et")
- **Sonuç:** `03a7268 feat(sprint-0): complete bootstrap` — 57 dosya, +16625/-131
- **Yan etki:** `.claude/settings.local.json` untrack/gitignore yapılmadı → INFRA-0001 açıldı
- **Çözüm tarihi:** 2026-05-26, Sprint 0 sonu kapanışı

### 2026-05-26 — Python 3.12 → 3.11 gevşetildi
- **Soru:** pyproject.toml `requires-python = ">=3.12,<3.13"` ama lokal 3.11.9
- **Karar:** 3.11+'a gevşet
- **Sonuç:** Sprint 0 hızlı ilerledi, CI 3.12 ile çalışmaya devam (3.11+ izin verir)
- **Çözüm tarihi:** 2026-05-26, Sprint 0 G1

### 2026-05-26 — Postgres host port 15432
- **Soru:** 5432 başka projede (`costalyze`), nasıl ilerleyelim?
- **Karar:** docker-compose.yml `15432:5432` map
- **Sonuç:** Diğer proje bozulmadı, .env.example uyumlu
- **Çözüm tarihi:** 2026-05-26, Sprint 0 G1

### 2026-05-26 — Integration testler default suite'ten çıkarıldı
- **Soru:** BUG-0001 asyncio fixture event loop conflict — engelleme stratejisi?
- **Karar:** `addopts = "-m 'not integration'"` (pyproject) — workaround, Sprint 1 fix
- **Sonuç:** Default suite 35/35 PASS, integration `pytest -m integration` ile manuel
- **Çözüm tarihi:** 2026-05-26, Sprint 0 G3a doğrulaması

### 2026-05-26 — Görev 5 (PsikDoc knowledge) Sprint 1'e ertelendi
- **Soru:** clinical-expert subagent Write yapamıyor (BUG-0003) — Sprint 0 G5 nasıl tamamlansın?
- **Karar:** Ertele (00-INDEX.md + AGENT.md baseline yeterli sayılır)
- **Sonuç:** Sprint 0 kapandı, Sprint 1'de subagent tools frontmatter düzeltilecek
- **Çözüm tarihi:** 2026-05-26, Sprint 0 G6 kapanış

### 2026-05-26 — security-engineer çöküşü → master mini-review
- **Soru:** Security agent 40+ dk hiç çıktı vermedi, Sprint 0 G3b nasıl?
- **Karar:** TaskStop denendi (no task found — zaten ölmüş), master ana shell'de Grep + Read ile mini-KVKK review
- **Sonuç:** 4 KVKK-PRE bug bulundu, skor 8/10, schema temiz çıktı
- **Çözüm tarihi:** 2026-05-26, Sprint 0 G3b kapanış

---

## Defter Bakım Notu

**Güncelleme tetikleyicileri:**
1. Sprint sonu (KURAL 17 ile 7-belge disiplini içinde 8.)
2. Önemli karar noktası (commit, branch açma, prod deploy, schema değişikliği, vb.)
3. Anti-pattern tespitinde (gözlem → hatırlatma satırı eklenir)
4. Kullanıcının açık sorusu varsa (cevap beklerken not düş)

**Versiyon:** v1.0 | 2026-05-26 | Sprint 0 sonu (oluşturuldu)
