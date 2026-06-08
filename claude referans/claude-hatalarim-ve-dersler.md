# Claude'un Hataları ve Dersleri — psyco-test Projesi

> **Amaç:** Geçmiş projelerde 130+ bug, 60+ ders çıkardık. Bunların hepsini bu projede
> sıfırdan tekrar etmemek. Her oturum başında oku.
> **Bu dosyaya nasıl katkı verirsin?** Yeni bir ders çıktıysa **HEMEN ekle**,
> oturum sonuna bırakma. (KURAL 17)
> **Kaynak projeler:** hpcv1, bahis-bot, tez-yazimi. Dersler genel geçerdir.

---

## En Önemli 10 Kural — Bu Projenin DNA'sı

Bu projede en sık tekrarlanacak hataları engeller. CLAUDE.md §2'ye sıkıştırılmış halleri var.

### KURAL 32 — Varsayım Yasağı (EN KRİTİK)

> "Muhtemelen X'tir", "büyük olasılıkla", "zaten doğrudur" cümlelerim **kırmızı bayrak**.
> Söyler söylemez hemen `grep`/`view`/test ile kanıtla.

**Hata kaynağı:** Geçmiş projede Codex'in 4 bulgusu Claude'un kaçırdığı şeylerdi — sebep: yarım iş + varsayım.

**Pratik:** Her "muhtemelen" kelimesini yazmadan önce dur ve grep/view ile doğrula.

### KURAL 18 — "Düzeltildi" Diyince Kanıt Şart

> Belgede "duzeltildi" yaziyorsa kodu dogrula — yazi != gercek fix.

**Hata kaynağı:** `pipeline-hatalari.md`'de BUG-31 ve BUG-32 "DÜZELTILDI 2026-05-04" yazıyordu. Kullanıcı "düzelt" deyince baktığımda: kodda fix YOK. Belge ileriye dönük niyeti not almış ama hiçbir zaman uygulanmamış.

**Pratik:**
```bash
pytest tests/<ilgili> -v
# çıktısı YEŞIL ise "düzeltildi"
# kırmızı veya hata varsa "henüz çalışılıyor"
```

### KURAL 22 — Constructor İmza + Atama + Kullanım Üçlüsü

> Bir parametreyi geçirmek yetmez. İmzada var mı, atanıyor mu, kullanılıyor mu?

**Hata kaynağı:** Sprint 1'de "Dual R2 filtresi eklendi" denildi. `main.py` `ParallelAITrainer`'a 5 parametre geçiriyordu. Ama constructor imzasında bu parametreler kabul edilmiyordu. `**kwargs` ile sessizce yutuldu. CV gate Sprint 1'den Sprint 8'e kadar hiç çalışmadı.

**Pratik:**
```bash
grep -n "def __init__" file.py     # imzada var mı?
grep -n "self.param = param" file.py  # atanıyor mu?
grep -rn "self.param" file.py       # kullanılıyor mu?
```
Üçü de görmedikçe "çalışıyor" deme.

### KURAL 17 — Sprint Sonu 7-Belge Disiplini

> Sprint kapandığında 7 belge güncellenmek **zorunda**.

1. `CLAUDE.md` §5 (Bugünün Durumu)
2. `JOURNAL.md` (sprint özeti)
3. `docs/sprints/sprint-N-plan.md` (tamamlananları işaretle)
4. `docs/sprints/pending-plan.md` (sonraki sprint planı)
5. `docs/08-bug-tracker.md`
6. `pipeline-hatalari.md`
7. **Bu dosya** — yeni ders çıkarıldı mı? HEMEN yaz.

7'sinden eksik varsa sprint TAMAMLANDI sayılmaz. Bu kural en sık ihlal edilen kural.

### KURAL 50 — Single Source of Truth

> Aynı bilgiyi iki yerde yazma. İkinci yer eskimeye mahkûm.

**Hata kaynağı:** `setup_truba.sh` paket listesi vs `main.py REQUIRED_PACKAGES` farklı listeler içeriyordu. Drift kaçınılmaz.

**Bu projede:**
- Test soruları → tek yerde (DB seed)
- Cutoff değerleri → tek yerde (`scoring/constants.py`)
- Krisis hattı numaraları → tek yerde (`config/crisis_hotlines.json`)
- KVKK metin → tek yerde (`docs/10-kvkk-gdpr.md` + `apps/web/app/legal/`)

**Pratik test:** "Bu bilgiyi değiştirirsem kaç dosyada değiştirmem gerekir?" > 1 ise SSoT ihlali.

### KURAL 33 — Cross-Layer Chain Audit

> Bir exit code/status zincirini düzeltirken HER katmanı kontrol et.

**Hata kaynağı:** Sprint 10'da Job 3/4 exit code düzeltildi ama altındaki Python katmanı kontrol edilmedi. 2 katmanlı failure: bash exit + python exit. Sadece bash'i düzeltildi.

**Bu projede zincir:**
```
Frontend cevap
  → API endpoint (validation)
    → scoring module (compute)
      → DB write
        → audit log
          → red flag tetiği (eğer Q9>0)
            → kriz ekranı render
```
Bir katmanı düzeltirken hepsini test et.

### KURAL 51-54 — Sub-Agent Çıktısı Ana Shell'de Doğrulanır

> Bir subagent "PASS" dediğinde, ana shell'de tekrar koş.

**Hata kaynağı:** Geçmişte:
- AGENT-1 PDF okuyamadı (sandbox kısıtı) — ana shell'de `pymupdf` çalışıyordu
- AGENT-3 WebFetch yapamadı — ana shell'de denenebilirdi
- AGENT-6 multiseed dosyalarını bulamadı (proje-içi arıyordu) — yanlış pozitif KRİTİK bulgu

**Pratik:** Her "BAŞARISIZ" veya "PASS" sub-agent çıktısı için ana shell'de en az bir komut çalıştır.

### KURAL 15 — Config Alanı Gerçekten Okunuyor mu?

> Yeni bir config parametresi eklemeden önce kodu kontrol et.

**Hata kaynağı:** `config_desktop.json`'a `configurations: [...]` listesi eklendi. ANFIS eğitiminde hangi konfigürasyonların çalışacağını belirlediği varsayıldı. Gerçek: `anfis_parallel_trainer_v2.py` bu alanı HİÇ okumaz. Hardcoded `PILOT_IDS` kullanır.

**Pratik:**
```bash
grep -rn "configurations\|get.*config\|config\[" path/to/code
```
Grep sonucu yoksa = parametre okunmuyor.

### KURAL 30 — Runtime Simülasyonu

> Kod yazarken 3 senaryo simüle et.

1. **Happy path:** Her şey çalışıyor, ne oluyor?
2. **Tek nokta fail:** Orta katman başarısız, üst katman ne yapıyor? (exit code iletiliyor mu?)
3. **Pipe/zincir fail:** `cmd | tee` → `$?` kimden geliyor? Async failure handling?

**Bu projede:**
- PHQ-9 happy: kullanıcı 9 cevap → skor 12 → moderate → öneri
- PHQ-9 partial fail: 5 cevap sonra timeout → ne olur? (session resume?)
- PHQ-9 chain fail: Q9>0 ama red flag handler crash → kullanıcı kriz ekranı görür mü?

### KURAL 23 — Sistem Bilgilerini Sohbet Arşivinden Doğrula

> Tahmine dayalı script yazma; gerçek bilgileri ara.

**Hata kaynağı:** TRUBA scriptleri yazarken gerçek sisteme erişim olmadığı için tahmine dayalı bilgiler kullanıldı (yanlış SSH adresi, partition, modül adı). Doğru bilgiler önceki sohbet arşivinde mevcuttu ama okumadan yazıldı.

**Pratik:** HPC/sistem/deployment scriptleri yazmadan önce MUTLAKA `conversation_search` veya proje dosyalarından gerçek parametreleri bul. Bulamazsan kullanıcıya SOR, tahmin etme.

---

## Bu Projeye Özel Yeni Kurallar

### KURAL 62 — Klinik Referans Olmadan Eşik DEĞİŞTİRİLMEZ

Cutoff 10 yerine 8 yapmak bir karar değil, klinik suçtur. DOI referansı olmadan PR reddedilir.

**Pratik:** Yeni test eklenirken zorunlu:
- DOI veya peer-reviewed kaynak
- Türkçe geçerleme çalışması varsa o da listele (cutoff farklı olabilir)
- Reference test case `apps/api/tests/scoring/test_<test>_reference.py`

### KURAL 63 — Red Flag Protokolü Hard-Coded CI Test

PHQ-9 Q9>0 testi her CI çalışmasında geçmek zorunda. Failing ise build kırılır.

**Pratik:**
```python
# apps/api/tests/scoring/test_red_flag_protocol.py
def test_phq9_q9_positive_triggers_red_flag():
    answers = [0, 0, 0, 0, 0, 0, 0, 0, 1]  # sadece Q9=1
    result = score_phq9(answers)
    assert result.red_flag is True
    assert "112" in result.crisis_resources
```

### KURAL 64 — Asla Plain-Text Log'da Psikolojik Veri

Sentry / datadog / file logs'ta `"user Ahmet PHQ-9 = 24"` GÖRÜNMEMELİ.

**Pratik:**
```python
# apps/api/src/privacy/log_filter.py
SENSITIVE_FIELDS = {"answers", "total_score", "category", "result", "phq_score", ...}

def sanitize_log(event: dict) -> dict:
    for field in SENSITIVE_FIELDS:
        if field in event:
            event[field] = f"[REDACTED:{type(event[field]).__name__}]"
    return event
```
Sentry `before_send` hook'unda zorunlu.

### KURAL 65 — KVKK Sil-İsteği = Hard Delete + Backup Purge

Soft delete YASAK. `is_deleted=true` kabul edilmez.

**Pratik:**
```python
# apps/api/src/privacy/account_deletion.py
async def delete_user_data(user_id: UUID):
    # 1. DB'den TÜM kayıtları sil (cascade)
    # 2. S3'ten PDF arşivlerini sil
    # 3. Redis cache temizle
    # 4. Backup snapshot'larından 30 gün içinde purge talimatı oluştur
    # 5. Audit log'a "user_X deleted at YYYY-MM-DD" yaz (anonim)
    pass
```

### KURAL 66 — Frontend Hiçbir Test Puanını Hesaplamaz

Sadece cevap (`answers: number[]`) gönderir. Skor backend'den gelir.

**Pratik:** PR review'da kontrol:
```bash
grep -rn "score\|calculate\|computeResult\|cutoff" apps/web/
# Eğer scoring logic varsa REDDEDILIR
```

### KURAL 67 — PsikDoc Konsültasyonu Olmadan Klinik Metin Yok

Yeni feedback şablonu, mood interpretation, kriz mesajı yazarken **MUTLAKA** önce:
```python
Task("clinical-expert", prompt="...")
```

Hatta production'da kullanılacak metinler için **PsikDoc validate** etmeden merge edilmez.

### KURAL 68 — Premium Bilgi Tedavi Vaadi Veremez

Pro tier'da PsikDoc derin analiz var. AMA çıktıda:
- ❌ "Bu yaklaşım depresyonunuzu iyileştirir"
- ❌ "Şu ilaç önerilir"
- ❌ "Şifa garanti"
- ✅ "Şu kanıt seviyesindeki yaklaşımları araştırabilirsin"
- ✅ "Bir uzmana danışmak isteyebilirsin"

### KURAL 69 — Akıllı Saat Verisi MVP'de Kullanılmaz

Wearable entegrasyonu **Faz 2**. MVP'de:
- DB schema HAZIR (`biometric_events` tablosu)
- Webhook endpoint HAZIR (`POST /api/v1/biometric/webhook`)
- AMA aktif olarak kullanılmıyor

Hata yapma: "Şimdi Fitbit ekleyelim, MVP'ye dahil olsun." HAYIR. (Scope creep)

### KURAL 70 — Görsel Üretim AI'ı Assessment İçin Kullanılmaz

Gemini Imagen / Nano Banana ile **calming imagery** üretebilirsin (Faz 2+). Ama:
- ❌ AI-generated görsele bakıp duygu ölçme
- ❌ Rorschach-style projektif testler
- ✅ Safe place visualization
- ✅ Grounding görselleri
- ✅ Meditation eşliği

### KURAL 71 — Subagent Yazma Görevi Öncesi `tools` Frontmatter Tanımla (+ Path Smoke)

> Bir subagent'a dosya yazma/değiştirme görevi atayacaksan, `.claude/agents/<name>/AGENT.md`
> frontmatter'ında `tools:` listesini **açıkça tanımla** **VE** smoke test'i **hedef
> path** üzerinde yap (root path ile test yapma!).

**Hata kaynağı v1 (Sprint 0):** `clinical-expert` subagent Write tamamen reddedildi.
Çözüm: frontmatter `tools: [Read, Write, Edit, Glob, Grep, Bash]`.

**Hata kaynağı v2 (Sprint 1 Day 0):** `tools` fix sonrası smoke test root path'te PASS,
ama gerçek görev `.claude/agents/.../knowledge/` altında FAIL. **Path-spesifik kısıt**
keşfedildi → [BUG-0008]. `tools:` declaration tek başına yetersiz; subagent'lar
`.claude/` altına yazamıyor (Claude Code güvenlik kuralı — subagent kendi config'ini
ve kardeş agent'ların ayarlarını değiştiremez).

**Pratik:**
```yaml
---
name: clinical-expert
description: ...
tools: [Read, Write, Edit, Glob, Grep, Bash]
---
```

**Doğrulama — iki katmanlı smoke:**
```python
# Adım 1: Root path smoke (tools listesi çalışıyor mu)
Task("clinical-expert", prompt="""
tmp_smoke_root.md oluştur, 'ok' yaz. Read ile teyit et.
""")

# Adım 2: HEDEF path smoke (path-spesifik kısıt var mı)
Task("clinical-expert", prompt="""
.claude/agents/clinical-expert/knowledge/kitaplar/_smoke.md oluştur, 'ok' yaz.
Read ile teyit et.
""")
```

İkincisi reddedilirse → path kısıtı var, **master content writer rolü** devreye girer
(BUG-0008 workaround). Subagent draft sağlar, master yazar.

**Pattern P-004 + P-008** (`pipeline-hatalari.md`).
**Path-spesifik kısıt detayı:** [BUG-0008] (`docs/08-bug-tracker.md`).

---

### KURAL 72 — Domain Naming pytest Convention'larıyla Çakışmasın

> Sınıf/değişken adlarında pytest'in test-collect heuristiklerini tetikleyen
> prefix'leri (`Test*`) **kullanma**. Domain'de "test" hem pytest hem psikometrik
> "test" anlamına gelir — ortografik karışıklık doğurur.

**Hata kaynağı:** Sprint 0 backend-engineer agent `TestResult`, `TestSession`,
`TestResultSubmit/Create/Read` sınıflarını yarattı (psikometrik "test" anlamında).
Pytest collection bunları test class sandı, `__init__` constructor yüzünden skip
etti + her birinde warning üretti. (Detay: [BUG-0002])

**Pratik — Doğru isimler:**
| Yanlış (Test*) | Doğru |
|---|---|
| `TestResult` | `AssessmentResult` |
| `TestSession` | `QuizSession`, `AssessmentSession` |
| `TestResultSubmit` | `AssessmentResultSubmit` |
| `TestCatalog` | `QuestionnaireCatalog`, `Assessment Catalog` |

**Önlem:**
- Bu repo'da `test_code`, `test_results` (DB tablosu) gibi snake_case değişken/kolon
  adları sorun değil (sınıf değil). Yalnızca **PascalCase Test\*** çakışıyor.
- Pre-commit hook fikri: `grep -rn "^class Test[A-Z]" apps/api/src/` → uyarı

---

### KURAL 73 — Cross-Platform Script: UTF-8 Encoding Zorunlu

> Python script'lerinde dosya okuma + stdout emoji yazımı için **explicit UTF-8**
> kullan. Windows lokal dev cp1254, CI Linux UTF-8 — çakışırsa Sprint 0 gibi
> CI gate'ler patlar.

**Hata kaynağı:** Sprint 0'da `scripts/validate_clinical_tests.py`:
1. `catalog.read_text()` — Windows'ta cp1254 default → `UnicodeDecodeError`
2. `print("✅ ...")` — Windows stdout cp1254 emoji encode edemiyor → `UnicodeEncodeError`

**Pratik:**
```python
# Dosya başı:
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# Her dosya okuma:
path.read_text(encoding="utf-8")  # ASLA encoding'siz
```

**Alternatif (daha portable):** Emoji yerine ASCII `[OK]/[FAIL]` — okunabilirlik
azalır ama hiç bir encoding sorunu çıkmaz.

**Pattern P-001** (`pipeline-hatalari.md`).

### KURAL 74 — `npm install pkg@latest` MAJOR Atlatabilir; `--save-exact` Zorunlu

> `npm install pkg@latest` SemVer'in MAJOR sürümünü atlayabilir. Sprint stabilite
> için **pin'lemek** (`--save-exact` + spesifik version) zorunlu.

**Hata kaynağı:** Sprint 2 Day 1 [BUG-0004] fix sırasında:
- `npm install next@latest --legacy-peer-deps` → Next.js **16.2.6** yükledi
  (14.2.5 → 16.2.6, 14 ve 15 major atlandı)
- Next.js 16'da `layout params: Promise<...>` breaking change → build FAIL
- Geri çekildi: `npm install next@14.2.35 --save-exact --legacy-peer-deps`

**Pratik:**
```bash
# YAPMA
npm install next@latest

# YAP (spesifik patched version pin)
npm install next@14.2.35 --save-exact --legacy-peer-deps
# veya minor range
npm install next@^14.2 --save-exact --legacy-peer-deps
```

**Defter kaydı:** Sprint planı dosyasında **"X.Y.x stay"** kararı verildiyse, MAJOR
atlama ayrı sprint kararıdır. Latest tag bypass'i sprint dağılımını bozar.

**Pattern P-008** (`pipeline-hatalari.md` — npm latest sürprizi).

### KURAL 75 — Her Sprint İçin Yeni Branch + Sprint Sonu Merge

> Sprint N başladığında **`git checkout -b sprint-N`** ile yeni branch açılır.
> Sprint sonu kalite kapısı geçtikten sonra **PR ile main'e merge** edilir.

**Sebep:** Multi-sprint geliştirmede main her zaman **stabil**. Sprint içi
deneysel iş branch'te kalır. CI/CD main'e bağlı; sprint branch'te kırılma main'i
etkilemez.

**Pratik:**
```bash
# Sprint başı (her sprint için)
git checkout main
git pull
git checkout -b sprint-N

# Sprint içi commit'ler
git add ...
git commit -m "feat(sprint-N-day-M): ..."

# Sprint sonu (kalite kapısı geçti)
git checkout main
git merge --no-ff sprint-N -m "merge: Sprint N kapanış (...)"
# veya PR akışı
```

**İstisnalar:**
- Sprint 0 bootstrap doğrudan main'e commit edildi (ilk başlatma istisnası)
- `chore: untrack settings.local` gibi tek-satır maintenance commit'leri main'e
  doğrudan kabul edilebilir (master kararı, defter kayıt)

**Pratik (defter şablonu):**
Her sprint sonunda defter'e: "Sprint N → main merge tarihi: YYYY-MM-DD,
commit hash: ...". Sprint 1+ için bu disiplin uygulanır.

### KURAL 76 — Sprint Sonu Otomatik QA Tarama

> Sprint kapanış commit'inden ÖNCE `docs/16-quality-checklist.md` §4'teki QA
> tarama pipeline'ı çalıştırılır ve sonuç `JOURNAL.md`'ye yazılır.

**Kapsam:**
1. Backend pytest -v + -m critical + -m integration
2. Backend ruff + mypy + alembic upgrade/downgrade
3. Backend uvicorn /health smoke
4. Frontend npm run build + npm audit + dev server smoke
5. Klinik validation script + grep yasaklı kelime
6. KVKK validation (hard delete, encryption columns, audit anonim)
7. Multi-agent reliability skoru

**Pratik:** Master ana shell'de tarama komutlarını çalıştırır, sonuçları
`JOURNAL.md` sprint kapanış girdisinin **"## QA Tarama Sonucu"** bölümüne yapıştırır.

**Bir tane FAIL → Sprint kapatılmaz**, ilgili bug açılır (`docs/08-bug-tracker.md`),
fix Sprint N+1'in ilk iş listesine eklenir.

---

### KURAL 80 — Düşük Diskte Build Öncesi Cache Temizliği

> Disk <2GB boşken `npm run build` / `next build` "No space left on device"
> verir. Build/major-iş öncesi disk kontrolü + güvenli cache temizliği yap.

**Hata kaynağı:** Sprint 2 Day 8 sabah master shell `npm run build` → "No space
left on device" (disk 476G/475G dolu, ~1.1GB boş). `npm cache clean --force`
ile +1.5GB açıldı (2.6GB boş) → build PASS.

**Pratik (major FE/build işi öncesi):**
1. `df -h .` → boş alan <2GB ise temizle.
2. Güvenli temizlik sırası (veri kaybı YOK): `npm cache clean --force` →
   `apps/web/.next` sil → eski `node_modules` (BUG-0012a, önce cache) → docker prune (son çare).
3. Subagent dispatch öncesi master bu kontrolü yapar — subagent disk dolu shell'e
   düşerse yanlış "No space"/"build bozuk" raporu verebilir.

**Anti-pattern:**
- ❌ Disk dolu hatasını "build bozuk" diye yorumlamak.
- ❌ `node_modules` topluca silmek (Windows ENOTEMPTY kilidi — BUG-0012a; önce cache).

---

### KURAL 81 — Browser E2E Playwright Bridge Bağımlılığı (curl SSR Fallback)

> Tam tarayıcı e2e (chip click, soru cevaplama, CrisisScreen render) Playwright
> MCP Bridge extension gerektirir. Yüklü değilse "Extension connection timeout"
> → disk-hafif curl SSR smoke fallback (FE-side render doğrular, interactivity DEĞİL).

**Hata kaynağı:** Sprint 2 Day 8 öğle Playwright Bridge extension yüklü değildi →
curl ile 4 route HTTP 200 + HTML SSR çıktısında i18n 8 namespace render PASS;
kullanıcı interactivity (chip click, gerçek result fetch, CrisisScreen) test
EDİLEMEDİ → Day 9'a parking.

**Pratik:**
1. Tam e2e gerekiyorsa **önce** Playwright Bridge extension kurulu mu doğrula —
   `browser_navigate` ile minik bir smoke at — **canlı app stack'i (uvicorn+next+seed)
   provision ETMEDEN önce.** (2026-05-29 Day 9 hatası: tüm stack kuruldu, sonra
   `browser_navigate`'in Bridge ext istediği keşfedildi → boşa stack provisioning.
   MCP playwright DA bridge-tabanlı; ayrı bir browser değil.)
2. Yoksa: (a) extension kur, veya (b) curl SSR smoke fallback (render var, click yok)
   ve **interactivity'yi deferred listesine AÇIKÇA yaz** (sessiz atlama YASAK — KURAL 49 ruhu).
3. Kritik akışlar (Q9=3 kriz ekranı) için yedek kanıt: pytest integration (BE-side
   red flag) + build PASS (FE compile) — KURAL 18 kanıt zinciri.

**Anti-pattern:**
- ❌ curl 200 gördüm → "e2e PASS" demek (SSR render ≠ interactivity).
- ❌ Bridge yok diye kriz akışını hiç test etmeden geçmek (BE pytest yedek şart).

---

### KURAL 82 — Token-Aware Orchestrator: Master Kod/Uzun-Belge Yazmaz

> **Master (Opus 4.7) ASLA kod veya uzun belge (>200 satır) yazmaz** — orchestrator
> rolü. Ana iş Sonnet 4.6 subagent'lara, hafif görev Haiku 4.5'e delege edilir.
> (Kullanıcı 2026-05-27 talimatı.)

**Sebep:** Master Opus token bütçesi karar + mimari + koordinasyon + KURAL 52
doğrulama için ayrılmalı; deterministik kod/uzun-belge üretimi daha ucuz modellere
gider. Master "yapıveriyim" tuzağı = bütçe israfı + orchestration disiplini kaybı.

**İstisnalar (master devralır):**
1. **BUG-0008** — subagent `.claude/` altına yazamaz → master yazar.
2. **KURAL 79** — subagent session/rate limit → master devralır.
3. **3+ retry başarısızlığı** — aynı görev subagent'ta 3 kez başarısız → master.
4. **Refleksif süreç belgeleri** — master'ın kendi orchestration deneyiminden çıkan
   dersler (KURAL/defter/bug-tracker entry, <200 satır) — context subagent'ta yok.
5. **Mini-fix** — ≤10 satır düzeltme (SQCP debt; re-dispatch overhead'i değmez).

**Pratik (her iş öncesi):** "Bu iş master mı subagent mı?" → kod/uzun-belge ise
subagent (istisna yoksa). Master sadece dispatch + KURAL 52 + kısa orchestration Edit.

**Detay:** `~/.claude/projects/.../memory/feedback_token_aware_orchestrator.md` + spec §KURAL 82.

---

### KURAL 83 — Subagent Quality Log + Pattern Tracking

> Her subagent dispatch'i `docs/subagent-quality-log.md`'ye entry yazılır (görev +
> model + reliability + KURAL 52 sonuç + pattern). **3+ kez tekrarlayan hata
> pattern'i → KURAL veya P-RISK formal kayıt.** (Kullanıcı 2026-05-27.)

**Amaç:** Multi-agent reliability'yi anekdottan veriye taşı; tekrarlayan zayıflık
(ör. content-writer rakam tutarsızlığı — P-RISK-10) sistematik yakalanır → "model
yükselt / prompt güçlendir" kararı veriye dayanır (KURAL 77 model değişiklik kuralı).

**Durum:** `docs/subagent-quality-log.md` formal belge + SQCP §14 detayı **Meta-Sprint
Day 5**'te yazılır. Day 9'a kadar reliability JOURNAL.md Day girdilerinde tutulur.

**Pratik:** Dispatch sonrası KURAL 52 doğrulama + tek satır reliability notu.
Pattern 3+ tekrar → formal kayıt.

---

### KURAL 84 — Paralel Dispatch Öncesi Dosya-Disjointness Doğrulama (P-RISK-7 Önleme)

> İki+ subagent'ı paralel dispatch etmeden — VE kullanıcıya/kendine "paralel güvenli"
> demeden — ÖNCE, görevlerin dokunacağı dosya kümelerinin disjoint olduğu grep
> blast-radius ile DOĞRULANIR. Kanıtsız "güvenli" iddiası yasak (KURAL-H).

**Hata kaynağı (2026-05-29 Sprint 2 Day 9):** Wave 1'de BUG-0001 (qa) + BUG-0002
(backend) "farklı katman, P-RISK-7 güvenli" diye AskUserQuestion option'ında sunuldu.
Sonra ikisinin de `tests/db/test_migration_001.py`'a dokunduğu keşfedildi → 2-paralel
+ 1-seri'ye düşüldü. Dispatch'ten ÖNCE yakalandı (dosya kaybı olmadı) ama varsayım
kullanıcıya "güvenli" diye sunulmuştu — bu bir KURAL-H ihlali sınırı.

**Pratik:**
1. Paralel aday görevler için `grep -rln <semboller/path>` ile her görevin blast-radius'unu çıkar.
2. Kesişim VARSA → seri (veya net dosya-sahipliği sınırı prompt'ta + gerekirse worktree izolasyon).
3. "Paralel güvenli" iddiası grep kanıtı OLMADAN yapılmaz — ne kullanıcıya option'da, ne kendine.
4. Kesişim YOKSA bile her subagent prompt'una "şu dosyalara dokunma (diğer subagent orada)" sınırı yaz.

---

### KURAL 85 — Subagent Commit Yapmaz; Master Commit Sahibi

> Subagent'lar `git commit`/`git push` YAPMAZ. Tüm commit'ler master tarafından,
> KURAL 52 doğrulamasından SONRA atılır. Her subagent prompt'una "commit/push etme,
> değişiklikleri unstaged bırak" talimatı eklenir.

**Hata kaynağı (2026-05-29 Sprint 2 Day 9):** frontend-engineer (BUG-0012a) talimat
verilmediği halde kendi commit'ini attı (`97bd2f7`). İçerik temiz çıktı (izole
package-lock) ama master commit-orchestration'ı + KURAL 52 "kanıt → commit" sırası
bypass edildi. Subagent yarım/yanlış iş commit etseydi geri almak zor olurdu (KURAL-G).

**Pratik:**
1. Subagent prompt'una açık satır: "git commit/push YAPMA; değişiklikleri unstaged
   bırak — master doğrulayıp commit edecek."
2. Master her dispatch sonrası `git status` + `git log -1` ile subagent'ın commit
   atıp atmadığını kontrol eder.
3. Commit YALNIZCA master'ın KURAL 52 doğrulamasından sonra (filesystem + grep + build/test → commit).

---

### KURAL 79 — Subagent Session/Rate Limit Master Devralma Tetikleyicisi

> Bir subagent görev başlangıcında **session limit** veya **rate limit**'e takılırsa
> bekleme — master devraldı pattern uygula. Sprint takvimi aksamamalıdır.

**Hata kaynağı:** Sprint 2 Day 5'te `Task(backend-engineer, ...)` çağrısı 5503ms
sonra "You've hit your session limit · resets 9:40pm (Europe/Istanbul)" döndü. 0
tool use, 0 dosya. Eğer master 5+ saat beklemiş olsaydı Day 5 takvimden düşerdi
ve dolayısıyla Day 6-8 da kayardı.

**Pattern:** Master Opus 4.7, alt agent Sonnet 4.6 → master devralırken model
kalite **yükseliyor**. Aynı çözüm BUG-0008 master devraldı pattern (PsikDoc
knowledge dolumu) ile koreografik uyumlu. İki bağımsız tetikleyici:
1. **BUG-0008 path kısıtı** — subagent `.claude/` altına yazamıyor → master yazar
2. **Session/rate limit** (KURAL 79) — subagent çalışamıyor → master devralır

**Pratik:**
1. Subagent dispatch → response'da "session limit", "rate limit", "quota", "0 tool
   use" sinyalleri varsa **hemen master devraldı**.
2. Master Day plan'ı kendisi yapar (mevcut clinical/architecture context'i kaybetmez).
3. Daha sonra subagent reliability ölçümünde "session_limit" sebep alanı ekle:
   ```
   backend-engineer | Day 5 backend stack | SESSION_LIMIT (master devraldı %100 effective)
   ```
4. Sprint sonu reliability skoruna **etkili** kalite (master devralma dahil) yazılır.

**Anti-pattern:**
- ❌ Subagent session limit'e takılınca 5 saat beklemek (Day takvimi kaybedilir).
- ❌ Aynı subagent_type'a tekrar dispatch (session reset olana kadar değişmez).
- ❌ Farklı bir subagent_type'a aynı görev (model kalitesi düşebilir, context lost).

**Kayıt:**
- `JOURNAL.md` Day girdisinde "Master devraldı (sebep: session limit/path kısıtı)" not düş.
- `claude-defter.md`'de pattern güncellemesi (Sprint 2 Day 5 örneği).
- `docs/17-multi-agent-playbook.md` §6'ya P-RISK-9 (Sprint 2 sonu eklenecek).

**Birleşik patern (BUG-0008 + KURAL 78 + KURAL 79):** Master devralma artık üç
bağımsız nedene sahip — path kısıtı (BUG-0008), registry boş (KURAL 78 yeni
session değil), session/rate limit (KURAL 79). Üçü de "takvim aksamasın" prensibine
hizmet eder. Subagent reliability ölçümü "effective" + "raw" iki seviyeli tutulur.

---

### KURAL 78 — Mid-Session AGENT.md Değişikliği Yapma (Session Restart Zorunlu)

> Claude Code agent registry **session başlangıcında** yüklenir. Mid-session
> AGENT.md ekleme/değişiklik yaparsan: yeni agent registry'de görünmez,
> `Task(subagent_type="...")` → `Agent type not found`.

**Hata kaynağı:** Sprint 2 Day 3'te security-engineer + frontend-engineer +
qa-engineer + content-writer subagent'ları registry'de yoktu (sadece
backend-engineer + clinical-expert vardı). AGENT.md dosyaları mevcuttu ama
mid-session eklenen subagent'lar aktif olmamıştı. Sprint 2 Day 3 boyunca master
devralma pattern uygulanmak zorunda kalındı (BUG-0009).

**Sprint 2 Day 4 yeni session'da:** Aynı AGENT.md dosyaları → `Task(subagent_type=
"frontend-engineer", prompt="OK yaz")` → "OK" döndü. Registry yenilenmiş.
BUG-0009 RESOLVED.

**Pratik:**
1. **AGENT.md ekle/değiştir** → çalışmaya hemen başlama.
2. **Session restart** (yeni Claude Code session aç).
3. **Smoke test** (registry yenilendiğini doğrula): `Task(subagent_type=
   "<yeni_agent>", prompt="Sadece 'OK' yaz")`.
4. Smoke PASS → normal kullanım. Smoke FAIL → AGENT.md frontmatter kontrol
   (name/model/description doğru mu, encoding UTF-8 mi).

**Anti-pattern (asla yapma):**
- ❌ Mid-session AGENT.md eklemek + hemen `Task(...)` denemesi — boşa zaman.
- ❌ Registry yenilenmedi mi diye 3-4 farklı subagent_type denemesi — sonuç değişmez.

**Pattern P-RISK-8** (eklenecek `docs/17-multi-agent-playbook.md` §6'ya).

**KURAL 71 v2 + KURAL 78 birlikte:** Yeni subagent eklerken (1) AGENT.md tools
+ model frontmatter (KURAL 71 v2), (2) commit, (3) **session restart** (KURAL 78),
(4) smoke test → kullanım.

---

### KURAL 77 — Multi-Agent Model Seçim Politikası

> **Yönetici (master) Opus 4.7 — karar, mimari, koordinasyon, etik tartışma.**
> **Alt agentlar Sonnet 4.6 — operasyonel iş, deterministic pattern.**
> **İstisnalar Opus 4.7 — klinik etik (PsikDoc), security review derin analiz.**

**Tablo:**
| Agent | Model | Sebep |
|---|---|---|
| Master | `claude-opus-4-7` | Karar + koordinasyon + etik nüans |
| backend-engineer | `claude-sonnet-4-6` | FastAPI/SQLAlchemy operasyonel |
| frontend-engineer | `claude-sonnet-4-6` | Next.js/Tailwind/shadcn pattern |
| qa-engineer | `claude-sonnet-4-6` | Test yazımı deterministic |
| security-engineer | `claude-opus-4-7` | KVKK + OWASP karar değerlendirme |
| clinical-expert (PsikDoc) | `claude-opus-4-7` | Klinik nüans + etik (KURAL 67) |
| content-writer | `claude-haiku-4-5` | TR mikrokopi, i18n (hızlı + ucuz) |

`.claude/agents/<name>/AGENT.md` frontmatter'da `model:` alanı bu tabloyu yansıtır.

**Detaylı playbook:** `docs/17-multi-agent-playbook.md`

**Model değişiklik kuralı:** Sprint sonu reliability skoru < %50 → model yükselt
(Sonnet → Opus). > %85 → düşürülebilir (cost saving). Defter'e kararı yaz.

**Pattern P-004 + P-005 + P-RISK-1..7** (`pipeline-hatalari.md` ve
`docs/17-multi-agent-playbook.md` §6).

---

## Genel Geçer Klasik Kurallar (Geçmiş Projelerden)

### KURAL 1 — Kodda Olanı Yaz, Varsaydığını Değil

Hedef sayısı, ölçek sayısı, özellik set sayısı — bunların hepsini kaynak koddan say. `grep -r "targets"` gibi aramalar yap. Tahmin etme.

### KURAL 2 — Ölçeklemeyi/Yapılandırmayı Tam Yaz

"Normalizasyon var" yetmez. Hangi yöntem, hangi formül, hangi özellikler dahil/hariç.

### KURAL 8 — Belge Kodu Doğrulamadan Yazma

Belge ne yazıyorsa kodu açıp test et. Belge eski olabilir.

### KURAL 9 — Faz Çıktılarını Gerçekten İncele

"Completed" yazmak yetmez. Çıktı dosyalarını fiziksel olarak gör, içeriği doğrula.

### KURAL 11 — Orphan Kod İki Anlama Gelir

1. **Broken orphan**: Çağrılan ama tanımlanmamış metod/modül
2. **Sleeping orphan**: Tanımlı ama pipeline'da bilerek devre dışı

```bash
grep -rn "deactivated\|disabled\|# DISABLED\|if False:" .
```

### KURAL 20 — Paralel Agent Tarama

Bağımsız görevler paralel; bağımlı görevler sıralı. (Detay agent strategy'de)

### KURAL 21 — Sprint Sonu 7-Belge Disiplini

(KURAL 17 ile aynı, vurgu için tekrar)

### KURAL 26 — Fix Sonrası Tutarlılık Taraması

Bir bug düzelttin → "aynı pattern başka yerde var mı?" `grep` ile kontrol et.

### KURAL 31 — Single Source of Truth (genişletilmiş)

(KURAL 50 ile aynı kavram)

### KURAL 34 — Kriz Anında Önce Teşhis, Sonra Çözüm

Üretimde bir şey ters gitti → ilk reflex "kapat/geri al" değil. Önce log topla, sebep anla, sonra çözüm uygula.

### KURAL 49 — Top-N Seçimi ≠ Genelleme

Mahcup olmamak için: Bir kategoriden "en iyiler" seçildi diye o seçim genelleme zinciri kurmuyor. Validate at.

### KURAL 60 — Fizik/Tahmin ≠ Veri

"Bunu mantık söylüyor" yerine "veride şu sayı görüldü" deki kelime yapısı. Bu projede uyarlanması:

"Klinik mantık şöyle olur" demeden önce literatür referansı veya validated test verisi göster.

---

## Sprint 0 İçin Hatırlatma

Sprint 0'da en sık yapılan hata: **scaffold'ları otomatize aletlere bırakmak**. `create-next-app` kendi `package.json`'unu üretir, `pyproject.toml`'u kendisi belirler. Sonra bizim CLAUDE.md kuralları, custom skill'ler, KVKK ihtiyaçları için manuel düzenleme gerekir. **scaffold sonrası mutlaka audit:**

```bash
# Next.js scaffold sonrası
- TypeScript strict mode açık mı?
- ESLint hangi config? (recommended yetmez, security plugin gerek)
- Tailwind v3 mi v4 mü? (kararlı v3 öneri)
- App Router mı Pages Router mı? (App)

# FastAPI scaffold sonrası
- Python 3.12 mi 3.11 mi? (3.12 öneri)
- pydantic v2 mi? (v2 zorunlu)
- async/await pattern kontrol
- alembic migration setup
```

---

## Tetikleyiciler — Bu Dosya Ne Zaman Güncellenir

Bu dosyayı güncelle eğer:
- Kullanıcı "bunu kaçırdın", "yanlış anladın", "tekrar bak" derse
- Bir config parametresi eklendikten sonra "kod okumadığı" anlaşılırsa
- Önceki cevabım ile gerçek kod davranışı arasında çelişki çıkarsa
- Bir modülün beklenmedik şekilde deaktif olduğu anlaşılırsa
- Yanlış varsayım üzerine inşa edilmiş sprint/plan/belge düzeltilirse
- Klinik referans olmadan eşik değiştirilmeye kalkışılırsa
- Frontend'de scoring logic'i fark edilirse
- KVKK ihlali olabilecek bir pattern keşfedilirse

### Güncelleme Formatı

```markdown
## KURAL N: [Kısa başlık]

### Hata (YYYY-MM-DD oturumu)
Ne yaptım? Nerede yanlıştım?

### Ders
Doğru yol nedir?

### Pratik
- [ ] Gelecekte ne kontrol edeceğim?
```

---

### KURAL 86 — psyco Self-Improvement Loop Deseni (Tekrar Edilebilir)

**Hata:** psyco-train-1 (4 testli klinik öğrenme loop) **El yordamı** ile yürütüldü. Psikolog'lar / Araştırmacılar yazı yazsaydı kaynak kayması olabilirdi. Master elle her adımı doğruladı.

**Ders:** Loop deseni **işlevseldir ve tekrar edilebilir:** researcher (Sonnet+WebFetch/notebooklm) → archivist (Haiku indeksleme+LEARNING-LOG) → master KURAL 52 doğrulama (grep/KVKK/etik) → master commit. **Sonraki sohbette:** progress.md oku, roadmap §2.x/§8 sıradaki konuyu otomatik başlat. Döngü sürekli kalır, context <50%.

**Pratik:**
- [ ] progress.md'yi her oturum başında oku (aktif konu, %complete)
- [ ] Yeni loop başlatırken researcher'a roadmap sıradaki satırın URL'sini ver (bağlamı koruyor)
- [ ] LEARNING-LOG.md arşiv (kümülatif, sil yerine güncelle)
- [ ] Tarama referansları (Konkan, Kooger, Barkley) not-found.md'ye → scope kontrol

---

### KURAL 87 — Harici Auth Ephemeral, Fallback Şart (Entegrasyon Paterni)

**Hata:** notebooklm (Google) auth, Day 3 işleri sırasında cookie expired → subagent "başarılı" rapor, master ana shell'de çalışmadı. Session-bound credential, subagent sandbox isolation.

**Ders:** Üçüncü taraf (Google NotebookLM, OpenAI API, vb.) auth ve API'leri **ephemeral credential** taşır. Browser cookie / session token süreli. Subagent ortasında expire olabilir. **Fallback ŞART:**
- notebooklm → GoogleFetch → WebFetch (hiyerarşik)
- Anthropic API → API key → fallback yok (ama kendi sistemi, stabil)
- Straty: sync API çağrıyı master eder, subagent async sonuç yönetir

**Pratik:**
- [ ] `doctor` cookie VARLIĞINI gösterir, GEÇERLİLİĞİNİ değil → canlı çağrı kur
- [ ] Expired'da (401/403) WebFetch veya direct scraping (public content)
- [ ] Login interaktif → kullanıcıya bırak (asla otomatik retry)
- [ ] psyco-researcher session limit durumunda `--skip-notebooklm` flag

---

### KURAL 88 — Scaffold Dosya-Adı = SSoT Bağlayıcı (Tekil Sorun Kaynağı)

**Hata:** Day 1 psyco/ roadmap.md, §4.1 "dbt-linehan.md" belirtir. Day 3-4 DAY dosyaları oluştururken archivist "psikodinamik.md" yazdı (başka adla). İki dosya = iki kopyası, kaynak karmaşası. (Van der Kolk "The Body Keeps the Score" kitap örneğinden alındı — iki çevirmen ≠ iki orijinal.)

**Ders:** Yeni dosya yazılmadan **roadmap/plan'da placeholder var mı GREP'le.** Mevcut scaffold dosya-adında (case-sensitive path'te) doğru yolu açık. Sonra archivist o yolu KULLANIR.

**Pratik:**
- [ ] Yeni psyco knowledge başlamadan: `grep -rn "filename-pattern" roadmap.md docs/` (mevcut referans kontrolü)
- [ ] Placeholder satırı (TODO / in_progress) bulursa o satırı archivist'e ver (path + konu + referans)
- [ ] Task tamamlandığında roadmap'ın STATUS satırında "done" işaretle (ikiz dosya dönemek yerine)
- [ ] LEARNING-LOG indeksi "dosya-adı (path) = konu → DONE/TODO" ile tutar

---

### KURAL 89 — Playwright/Browser Aracı: Doğru Venv + System CA + Temiz Profil (3 Katman)

**Hata:** notebooklm-py (`uv` projesi) login'i 3 ayrı katmanda kırıldı. Her birinde Claude tek nedene odaklanma riskine düştü:
1. **Yanlış ortam:** `playwright install` (global) Firefox+WebKit indirdi, ama `.venv` chromium-1200 istiyordu → "Executable doesn't exist". Global ≠ proje venv.
2. **TLS sertifika:** `UNABLE_TO_VERIFY_LEAF_SIGNATURE` (kurumsal proxy/AV SSL inspection) → indirme reddedildi.
3. **Bozuk persistent profil:** Pencere açılır açılmaz kapandı (`Target page... has been closed`) — eski/bozuk `browser_profile` klasörü. Zombie process YOKTU, lock dosyası YOKTU; sorun profilin kendisiydi.

**Ders:** Bir Playwright/browser tabanlı CLI çalışmıyorsa hatayı tek nedene bağlama — **3 katmanı sırayla ele:**
- **Venv:** `uv run playwright install <browser>` (global `playwright install` DEĞİL). Beklenen build numarasını (chromium-1200) hata mesajından oku.
- **CA:** İndirme TLS hatası verirse `$env:NODE_OPTIONS="--use-system-ca"` (Windows kök depo). Kalıcı sorun; her komutta set et.
- **Profil:** Pencere hemen kapanıyorsa → önce zombie process (`Get-Process chrome`), sonra `Singleton*` lock, son çare **`browser_profile` klasörünü sil** (login'de yeniden oluşur).

**Pratik:**
- [ ] Browser bulunamadı → proje venv (`uv run`) ile kur, global ile DEĞİL
- [ ] TLS/cert hatası → `NODE_OPTIONS=--use-system-ca` (kurumsal ağ kalıcı sorunu)
- [ ] Pencere açılıp hemen kapanıyor → profil sıfırla (zombie + lock temizliği işe yaramazsa)
- [ ] Login interaktif (Google/2FA) → KULLANICIYA bırak, asla otomatik retry (KURAL 87 ile uyumlu)
- [ ] "Login detected." çıktısı = başarı; `notebooklm list` ile master shell'de DOĞRULA (KURAL-G)

---

*claude-hatalarim-ve-dersler.md v1.2 | 2026-05-29 | KURAL 89 (Playwright/browser kurulum 3-katman) eklendi*
*77+ kural, hpcv1 + bahis-bot + tez-yazımı + **psyco self-improvement loop** sentezi.*
*Her sprint sonunda revize edilir.*
