# Multi-Agent Playbook — Koreografi, Model Seçimi, Risk Patternleri

> Master Claude (Opus 4.7) + 6 specialized subagent koreografi rehberi.
> KURAL 71 v2 (`tools + path smoke`), KURAL 77 (model selection) burada uygulanır.
> Sprint'lerin aktivite katmanı bu dosyaya başvurur.

---

## 1. Model Seçim Politikası (KURAL 77)

**Yönetici (master) Opus 4.7 — karar verme, mimari, koordinasyon, etik tartışma.**
**Alt agentlar Sonnet 4.6 — operasyonel iş, deterministic patterns.**
**İstisna agent'lar Opus 4.7 — klinik etik (PsikDoc), security review derin analiz.**

| Agent | Model | Sebep |
|---|---|---|
| **Master** (sen, yönetici) | `claude-opus-4-7` | Karar + multi-agent koordinasyon + etik nüans |
| `backend-engineer` | `claude-sonnet-4-6` | FastAPI/SQLAlchemy operasyonel; pattern-zengin |
| `frontend-engineer` | `claude-sonnet-4-6` | Next.js/Tailwind/shadcn pattern uygulamaları |
| `qa-engineer` | `claude-sonnet-4-6` | Test yazımı deterministic |
| `security-engineer` | `claude-opus-4-7` | KVKK + OWASP karar değerlendirme (klinik etik gibi nüans gerekir) |
| `psyco` (PsikDoc) | `claude-opus-4-7` | Klinik tartışma, atıf disiplini, etik nüans (KURAL 67) |
| `content-writer` | `claude-haiku-4-5` | TR mikrokopi, i18n, hızlı + ucuz |

`.claude/agents/<name>/AGENT.md` frontmatter'da `model:` alanı bu tabloyu yansıtır.
Frontmatter güncellenirse subagent invocation'ında otomatik geçer.

**Model değişikliği için gerekçe:** Sprint sonu reliability skoru düşükse model
yükseltilir (Sonnet → Opus). Reliability yüksekse model düşürülebilir (cost saving).

---

## 2. Agent Kimlik ve Yetki Matrisi

### Master (Yönetici)
- **Yetkiler:** Tüm tool'lar (Read, Write, Edit, Bash, Glob, Grep, Agent, ...)
- **Sorumluluk:** Sprint planı, multi-agent koordinasyon, KURAL 52 doğrulama, commit
- **Çağıramaz:** kendisi (Agent içinde Agent yok)

### Subagent (genel)
- **Yetkiler:** Frontmatter `tools:` listesi (KURAL 71 v1)
- **Sınırlama:** `.claude/` altı write reddedilir (BUG-0008, KURAL 71 v2)
- **Çağıramaz:** Diğer subagent (Agent tool'u sadece master'da)
- **Çıktı:** Markdown rapor (master tarafından parse edilir)

### Subagent dosya yazma izinleri (BUG-0008 sonrası)

| Path | Master yazabilir | Subagent yazabilir |
|---|---|---|
| `apps/api/` altı | ✅ | ✅ |
| `apps/web/` altı | ✅ | ✅ |
| `docs/` altı | ✅ | ✅ |
| `scripts/` altı | ✅ | ✅ |
| `.claude/` altı | ✅ | ❌ (BUG-0008 — master devral) |
| Root level (CLAUDE.md, JOURNAL.md, vb.) | ✅ | ✅ |
| Memory dizini (`~/.claude/projects/.../memory/`) | ✅ | ❌ (master-only) |

---

## 3. Çağırma Sözdizimi

### Tek subagent (foreground veya background)

```python
Task(
    description="Backend DB schema migration 001",
    subagent_type="backend-engineer",
    prompt="""...""",
    run_in_background=True,  # uzun iş için
)
```

### Paralel subagent'lar (bağımsız iş)

Tek mesajda birden fazla `Task` çağrısı:

```python
# Tek mesajda 3 paralel tool call
Task("frontend-engineer", ..., run_in_background=True)
Task("backend-engineer", ..., run_in_background=True)
Task("security-engineer", ..., run_in_background=True)
```

### Sıralı subagent'lar (bağımlı iş)

```python
# Mesaj 1
Task("backend-engineer", prompt="Schema yaz")
# Bekle completion notification
# Mesaj 2 (output input olarak gelir)
Task("security-engineer", prompt="Backend schema'yı review et: ...")
```

---

## 4. Sprint Bazlı Multi-Agent Patternleri

### Sprint 0 (Bootstrap) — RETROSPEKTİF GÖZLEM

**Kullanılan:** frontend-engineer ✅ + backend-engineer 🟡 + clinical-expert ❌ + security-engineer ❌

**Reliability skoru:** 1/4 = **%25** (frontend OK, backend görev OK rapor off-topic, clinical Write reddedildi, security agent çöktü)

**Ders:** KURAL 71 v1 (tools frontmatter), KURAL 52 (filesystem doğrulama) bu sprint'te kanıtlandı. Sprint 1+'da iyileştirmeler.

### Sprint 1 Day 0 (Master devraldı) — KISMI

**Kullanılan:** clinical-expert (smoke ✅, gerçek görev ❌ BUG-0008)

**Sonuç:** PsikDoc knowledge dolumu master tarafından yapıldı. Reliability **%50** (smoke OK, görev FAIL).

**Ders:** KURAL 71 v2 (path smoke katmanı). Master content writer pattern kabul edildi.

### Sprint 2 Day 1-2 (Master tek başına)

**Kullanılan:** Yok (master küçük fix'leri tek başına yaptı)

**Sonuç:** 16 critical test, 46 toplam. Hızlı + güvenli.

**Ders:** Küçük fix'ler için subagent overhead'i değmez. Subagent büyük blok iş için (NextAuth, PHQ-9 + scoring) tercih edilir.

### Sprint 2 Day 3-4 (NextAuth — multi-agent koreografi)

**Detay:** `docs/sprints/sprint-2-auth-plan.md`

Özet (4 agent + master):
1. **Day 3 sabah (paralel):**
   - `backend-engineer` (NextAuth endpoint iskelet)
   - `security-engineer` (KVKK consent gereksinim listesi)
2. **Day 3 öğleden sonra (sıralı):**
   - Master security raporunu okur + backend prompt'u güncelle
   - `backend-engineer` v2 (KVKK uyumlu endpoint)
3. **Day 4 sabah (paralel):**
   - `frontend-engineer` (login + register UI)
   - `content-writer` (KVKK consent Türkçe metin)
4. **Day 4 öğleden sonra (sıralı):**
   - Master entegrasyon
   - `qa-engineer` (integration test)
   - Master final review + commit

---

## 5. KURAL 52 Doğrulama Patterneri (Her Subagent Sonrası)

Her subagent completion notification'dan sonra master MUTLAKA:

### 5.1 Filesystem Inspection
```python
# Dosyalar gerçekten var mı?
Glob(pattern="apps/api/src/auth/*.py")
# İçerikler beklendiği gibi mi?
Read(file_path="apps/api/src/auth/router.py", limit=80)
```

### 5.2 Test Doğrulama (KURAL 18)
```bash
# Master shell'de tekrar koş
cd apps/api && .venv/Scripts/python.exe -m pytest -v
```

### 5.3 Grep Yasaklı Pattern
```bash
# KURAL 64
grep -rn "logger.*answers\|print.*phq_score" apps/api/src/
# KURAL-A
grep -rn "score\s*=\|calculate\|cutoff" apps/web/src/
# KURAL 65
grep -rn "is_deleted\|deleted_at" apps/api/src/db/
```

### 5.4 Spot-Check İçerik
50-100 satır random dosya oku, beklenen yapı var mı kontrol et.

---

## 6. Risk Patternleri Kütüphanesi

### P-RISK-1: Subagent off-topic rapor
- **Sprint 0 backend-engineer:** Görev yapıldı, rapor permission allowlist tartışmasına kaymıştı.
- **Önlem:** KURAL 52 filesystem inspection.
- **Şüphe sinyali:** Rapor başlığı görev hedefinden farklı.

### P-RISK-2: Subagent agent çöküşü
- **Sprint 0 security-engineer:** 40+ dk 0 byte transcript.
- **Önlem:** `wc -c` ile periyodik boyut kontrolü. 5 dk 0 byte → şüphe; 20 dk 0 byte → ölü.
- **Çözüm:** `TaskStop` denemesi; master devralma.

### P-RISK-3: Subagent path-spesifik kısıt (BUG-0008)
- **Sprint 1 clinical-expert:** Root path Write OK, `.claude/` path FAIL.
- **Önlem:** KURAL 71 v2 iki katmanlı smoke (root + hedef path).
- **Çözüm:** Master content writer pattern.

### P-RISK-4: Subagent prompt versiyon eksikliği
- **Sprint 0 frontend-engineer:** Next.config.ts (Next 15 özelliği) yazdı, Next 14.2 desteklemez.
- **Önlem:** Prompt'ta hedef versiyon explicit ("Next.js 14.2.35").

### P-RISK-5: Subagent context overflow (paralel çok agent)
- **Hipotetik:** 4+ paralel subagent çıktısı master context'i doldurabilir.
- **Önlem:** Background subagent'ları sadece **bittiklerinde** kısa özet döner; transcript okunmaz (KURAL).
- **Sınır:** En fazla 3 paralel subagent. 4+ ise sıralı batch.

### P-RISK-6: Subagent halüsinasyon (uydurma sonuç)
- **Hipotetik:** Subagent görevi yapmadan "yaptım" diyebilir.
- **Önlem:** KURAL 52 filesystem inspection HER ZAMAN. Rapor referans, dosyalar gerçek.

### P-RISK-7: Subagent yarış durumu (race condition)
- **Hipotetik:** İki subagent aynı dosyayı paralel düzenler.
- **Önlem:** Paralel subagent'lara **farklı dosya/dizinler** ver. Çakışma şüphesi varsa sıralı.
- **Sprint 2 Day 4 gerçek uygulama:** content-writer Day 4 görevi SKIP edildi (auth namespace Day 3'te dolduruldu); paralel frontend + content-writer yerine tek frontend dispatch ile risk önlendi.

### P-RISK-8: Mid-session AGENT.md değişikliği — registry yenilenmiyor (BUG-0009)
- **Sprint 2 Day 3 deneyimi:** Day 2.5'te 4 yeni subagent (security/frontend/qa/content-writer) AGENT.md eklendi. Day 3'te `Task(...)` → "Agent type not found". Mid-session registry yenilenmiyor.
- **Sprint 2 Day 4 doğrulama:** Yeni session açıldı → aynı AGENT.md dosyaları artık çalışıyor. Smoke test "OK" döndü.
- **Önlem:** AGENT.md ekleme/değişiklik **session restart** gerektirir (KURAL 78).
- **Pratik smoke:**
  ```python
  Task(subagent_type="<yeni_agent>", prompt="Sadece 'OK' yaz. Tool çağırma.")
  ```
  PASS → registry yenilendi, kullanılabilir.

---

## 7. Subagent Prompt Yapısı (Standart Şablon)

```markdown
[Subagent_type]: [bir cümlelik ana hedef]
[Working directory]: c:\Users\Hakan Yakut\Desktop\ahmet\phsyco
[OS]: Windows + PowerShell (bash değil)

**Önce oku (zorunlu context):**
- ... ilgili dosyalar
- CLAUDE.md §2 ilgili KURAL'lar
- docs/16-quality-checklist.md ilgili bölüm

**Görev (numaralı adımlar):**
1. ...
2. ...

**Yasaklılar:**
- ❌ KURAL X ihlali
- ❌ ...

**Çıktı raporu (markdown, ŞABLON enforce):**
- Oluşturulan/değiştirilen dosyalar (path listesi)
- Test çıktısı (KURAL 18)
- Bilinen eksiklikler

**KURAL 52 hatırlatma:** Master filesystem ile doğrulayacak. PASS demeden önce
gerçekten yapıldığından emin ol.

**KURAL 71 v2 hatırlatma:** Hedef path `.claude/` altında ise sandbox reddedebilir
(BUG-0008). Eğer Write reddedilirse master devralır — dürüstçe "yapamadım" raporu ver.
```

---

## 8. Anti-Patterns (Kesinlikle Yapma)

- ❌ Subagent'a `.claude/` altına yazma görevi (BUG-0008 — master devral)
- ❌ Birden fazla subagent aynı dosyaya paralel Write
- ❌ Subagent "PASS" raporuna KURAL 52 doğrulaması olmadan güven
- ❌ Subagent prompt'u kısa tut — context eksikliği halüsinasyona yol açar
- ❌ Master karar verirken subagent'ı bypass (reliability artırma fırsatı kaçar)
- ❌ Subagent transcript dosyasını Read et (KURAL — context overflow)
- ❌ 4+ paralel background subagent başlat (context yığılması)
- ❌ Sonnet 4.6 subagent'a klinik etik/KVKK karar görevi (Opus 4.7 zorunlu)

---

## 9. Sprint Sonu Multi-Agent Skoru (KURAL 76 ile)

Her sprint sonunda `JOURNAL.md`'ye:

```markdown
### Multi-Agent Reliability Skoru (Sprint N)

| Agent | Görev | Tamam mı | Rapor Doğru mu | KURAL 52 doğrulandı | Sonuç |
|---|---|---|---|---|---|
| backend-engineer | NextAuth endpoint | Y/N | Y/N | Y/N | %... |
| frontend-engineer | Login UI | Y/N | Y/N | Y/N | %... |
| ... | ... | ... | ... | ... | ... |

**Toplam reliability skoru:** N/M = %X
**Sprint'ten Sprint'e değişim:** %X → %Y
**Sonraki sprint hedef:** %Z+
```

---

## 10. Bakım Notu

Bu playbook her sprint sonunda gözden geçirilir. Yeni risk pattern keşfedildiğinde
P-RISK-N eklenir. Yeni KURAL yazıldığında ilgili bölüm güncellenir.

*docs/17-multi-agent-playbook.md v1.0 | 2026-05-26 | Sprint 2 Day 2 sonu*
