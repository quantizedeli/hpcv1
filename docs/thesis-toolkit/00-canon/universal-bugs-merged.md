# Evrensel Bug Pattern'leri — Çoklu Proje Sentezi

> **Üretim:** 2026-06-01 | **Kaynak:** `claude referans/pipeline-hatalari*.md`
> **Mevcut son BUG:** BUG-141 (`docs/thesis-toolkit/pipeline-hatalari.md`)
> **Yeni başlangıç:** BUG-142
> **Felsefe:** Bug bizim projemizde gözlemlenmiş olabilir veya olmayabilir; ancak
> pattern evrenseldir. Her BUG için "gözlemlendi mi" sorusu işaretlenir.

---

## BUG-142 — Sentry/Log'a Hassas Veri Sızdırma (P-001 paterni)

- **Pattern:** 3rd-party SDK (Sentry/Mixpanel/Crashlytics) `init` veya
  `captureException` çağrısında kişisel/hassas alan parametre olarak geçer;
  console.log breadcrumb'lara yutulur.
- **Bizim projede gözlendi mi?** Hayır — tez projesi tek kullanıcılı, dış log
  servisi yok. Yine de gelecekteki ML servis sunucusu (PFAZ 11 disabled)
  yeniden açılırsa risktir.
- **Önlem:** Sanitize fonksiyonu, `before_send` hook, grep CI gate.

## BUG-143 — Postgres Port Çakışması (P-002)

- **Pattern:** Lokal Postgres 5432 başka bir projede çalışıyorsa Supabase
  start fail eder.
- **Bizim projede:** Hayır (DB kullanmıyoruz, dosya tabanlıyız).
- **Önlem:** Port env var SSoT.

## BUG-144 — Async Fixture Event Loop Çakışması (P-003)

- **Pattern:** `pytest-asyncio` auto mode'da async fixture içinden sync
  Alembic veya benzeri sync call → `asyncio.run() cannot be called from a
  running event loop`.
- **Bizim projede:** Hayır (pytest async fixture kullanılmıyor).
- **Önlem:** Fixture sync olsun, subprocess ile sync tool çağır.

## BUG-145 — Domain Naming Çakışması (P-004)

- **Pattern:** Pytest `Test*` prefix class adını test class sanır, warning verir
  veya yanlış collect eder.
- **Bizim projede:** Olası — `tests/test_*` altında `TestSomething` class
  yok; mevcut isimlendirme güvenli. Yine de KURAL.
- **Önlem:** `Assessment*`, `Quiz*` gibi rename veya `__test__ = False`.

## BUG-146 — Windows cp1254 Encoding Hatası (P-005)

- **Pattern:** Türkçe karakter içeren dosya `chcp 437`/cp1254 ile okunamaz,
  `UnicodeDecodeError`.
- **Bizim projede:** Evet — geçmişte log dosyaları için yaşandı; mevcut kural
  ASCII-only log + `pathlib.Path` zaten önlüyor.
- **Önlem:** `encoding='utf-8'` zorunlu her open() çağrısında.

## BUG-147 — DOI/Referans Olmadan İçerik Değişikliği (P-006)

- **Pattern:** Kritik bir sayısal eşik veya parametre referans (makale/DOI)
  olmadan değiştirilir.
- **Bizim projede:** Evet — Sprint 1'de IQR threshold=3.0 hard-code, sonra
  metadata.json ile belgelendi.
- **Önlem:** `references/parametre_kaynaklari.md` SSoT (yeni öneri).

## BUG-148 — Soft Delete Yerine Gerçek Silme (P-007)

- **Pattern:** `is_deleted=True` flag bırakılması, gerçek delete yapılmaması.
- **Bizim projede:** Hayır (DB yok); ancak `outputs/` altında deprecated
  dataset varyantları kalmamalı.
- **Önlem:** KURAL 86 (yeni).

## BUG-149 — Exact Version Pin Eksikliği (P-008)

- **Pattern:** `package.json`/`requirements.txt` minor version permissive →
  yeni sürüm breaking change.
- **Bizim projede:** Evet — pandas 2.x ile pandas 1.x arasında `xlsxwriter`
  davranış farkı yaşanmıştı.
- **Önlem:** `==` pin zorunlu, `>=` yasak.

## BUG-150 — Stack Drift (META-1 paterni)

- **Pattern:** Eski stack denemesi (örn. Flutter → RN, RN → web) proje
  geneline yayılmış; bootstrap'ta toplu temizlik gerekir.
- **Bizim projede:** Evet — Sprint 15 kapsam değişimi (848→36 dataset)
  benzer drift yarattı; agents/, phases/, CLAUDE.md güncellendi.
- **Önlem:** Bootstrap Day 1 toplu drift taraması (KURAL 81 ref).

## BUG-151 — Plan vs Filesystem Drift (META-2)

- **Pattern:** Plan/NEXT_SESSION_PROMPT dosyada var olmayan tablo/dosya/faz
  önerir.
- **Bizim projede:** Evet — Sprint 17 BUG-127 ensemble top-N seçimi planlanan
  format farklıydı.
- **Önlem:** KURAL 63 (yeni).

## BUG-152 — Subagent Off-Topic Rapor

- **Pattern:** Subagent görev yapar ama rapor başka konuya kayar.
- **Bizim projede:** Olası — AGENT-A/B raporlarında off-topic blok riski.
- **Önlem:** KURAL 52 + filesystem inspection.

## BUG-153 — Subagent Çöküşü (40 dk 0 byte transcript)

- **Pattern:** Background subagent stuck, transcript boyutu büyümüyor.
- **Bizim projede:** Olası — TUR 3 multiseed paralel agent'larda izlenmeli.
- **Önlem:** Periyodik `wc -c` kontrol, 20 dk 0 byte → ölü kabul, TaskStop.

## BUG-154 — Subagent Path-Spesifik Kısıt (BUG-0008)

- **Pattern:** Subagent root path Write OK, `.claude/` veya hassas path FAIL.
- **Bizim projede:** Memory'de zaten yakalanmış (sandbox asymmetry).
- **Önlem:** KURAL 66, 67 (yeni).

## BUG-155 — Subagent Prompt Versiyon Eksikliği

- **Pattern:** Subagent eski/yanlış framework versiyonu varsayar.
- **Bizim projede:** Evet — scikit-learn 0.x vs 1.x API farkı bir kez yakalandı.
- **Önlem:** Prompt'ta versiyon explicit yaz.

## BUG-156 — Subagent Context Overflow (4+ Paralel)

- **Pattern:** 4+ paralel background subagent master context'i doldurur.
- **Bizim projede:** TUR 3'te 6 paralel agent oldu; context yönetimi sıkıydı.
- **Önlem:** KURAL 82 (max 3).

## BUG-157 — Subagent Hallucination (Uydurma Sonuç)

- **Pattern:** Görev yapılmadan "PASS" rapor.
- **Bizim projede:** Olası — KURAL 52 ile yakalanıyor.
- **Önlem:** Filesystem inspection HER ZAMAN.

## BUG-158 — Subagent Yarış Durumu (Race Condition)

- **Pattern:** İki subagent aynı dosyaya paralel yazar.
- **Bizim projede:** AGENT-A ve AGENT-B `tez-yazim-not-defteri.md`'yi
  paralel yazsa olur.
- **Önlem:** KURAL 83 (yeni), farklı dosyalar ver veya sıralı.

## BUG-159 — Mid-Session AGENT.md Değişikliği Registry Yenilenmez

- **Pattern:** Yeni `AGENT.md` eklendiğinde mevcut oturumda
  `subagent_type` bulunamaz.
- **Bizim projede:** TUR 3 sonrası AGENT-REF eklendi; yeni oturumda
  test edildi.
- **Önlem:** Yeni oturum başlat.

## BUG-160 — Stderr `2>&1` Yanlış Yönlendirmesi (P-yeni-1)

- **Pattern:** `cmd > file.csv 2>&1` ile stderr CSV başına gelir, parse hatası.
- **Bizim projede:** Olası — TRUBA SBATCH scriptlerinde dikkat.
- **Önlem:** KURAL 79 (yeni).

## BUG-161 — Bash cd Persist Yanılgısı (P-yeni-2)

- **Pattern:** Peş peşe Bash çağrılarında cwd persist; relative path beklenmedik
  hata.
- **Bizim projede:** Evet — birkaç kez yaşandı.
- **Önlem:** KURAL 80 (yeni), absolute path.

## BUG-162 — Pre-Commit Auto-Format Truncation

- **Pattern:** Büyük markdown dosyası prettier timeout → truncate-then-write,
  içerik kaybı.
- **Bizim projede:** Olası — `tez-yazim-not-defteri.md` 1500+ satır risk.
- **Önlem:** KURAL 81 (yeni), `wc -l` post-Write doğrulama.

## BUG-163 — Settings.json Hayalet Permission Birikimi (META-8)

- **Pattern:** Subagent recursive arama → settings auto-add → sprint sonu
  16+ hayalet permission.
- **Bizim projede:** Olası — TRUBA path keşfi sırasında.
- **Önlem:** KURAL 69 (yeni), sprint sonu `git diff .claude/settings.json`.

## BUG-164 — Subagent SSoT Kopyalama (KURAL 107)

- **Pattern:** "X tool yok, mantığı inline ettim" → validation kopyaya karşı
  çalışır, sahte PASS.
- **Bizim projede:** Olası — istatistiksel test fonksiyonları reimplementation.
- **Önlem:** KURAL 76 (yeni).

## BUG-165 — Stale Generated Artifact (META-12)

- **Pattern:** `gen types`/`metadata.json` eski; subagent yanlış varsayar.
- **Bizim projede:** Evet — Sprint 17 BUG-123 (metadata.json kullanımı).
- **Önlem:** KURAL 71 (yeni), dispatch öncesi yenile.

## BUG-166 — Pseudocode Şema Varsayımı (META-7)

- **Pattern:** Master prompt'a yazdığı `users.email` aslında `parents.contact_email`.
- **Bizim projede:** Olası — PFAZ4/7 tüketici prompt'larında.
- **Önlem:** KURAL 74 (Şema Kanıt Bloğu).

## BUG-167 — Belge Drift Sprint Ortası

- **Pattern:** Kod commit + belge update iki ayrı oturum → 3-5 commit drift.
- **Bizim projede:** Evet — Sprint 15-17 birçok kez.
- **Önlem:** KURAL 65 (yeni, sprint içi sync).

---

## Özet Tablosu

| BUG ID | Pattern | Bizim Projede | İlgili Yeni KURAL |
|---|---|---|---|
| 142 | Sentry PII | Hayır | KURAL 85 |
| 143 | Port çakışma | Hayır | — |
| 144 | Async fixture | Hayır | — |
| 145 | Test* prefix | Olası | — |
| 146 | cp1254 encoding | Evet | KURAL 70 |
| 147 | DOI'siz değişiklik | Evet | KURAL 47 |
| 148 | Soft delete | Hayır | KURAL 86 |
| 149 | Version pin | Evet | — |
| 150 | Stack drift | Evet | KURAL 62 |
| 151 | Plan-FS drift | Evet | KURAL 63 |
| 152 | Off-topic rapor | Olası | KURAL 52 |
| 153 | Subagent çöküşü | Olası | KURAL 82 |
| 154 | Path-spesifik | Memory'de | KURAL 66, 67 |
| 155 | Versiyon eksik | Evet | KURAL 74 |
| 156 | Context overflow | TUR 3'te | KURAL 82 |
| 157 | Hallucination | Olası | KURAL 75 |
| 158 | Race condition | Olası | KURAL 83 |
| 159 | Registry yenilenmez | TUR 3 sonrası | KURAL 84 |
| 160 | Stderr 2>&1 | Olası | KURAL 79 |
| 161 | Bash cd persist | Evet | KURAL 80 |
| 162 | Format truncation | Olası | KURAL 81 |
| 163 | Settings auto-add | Olası | KURAL 69 |
| 164 | SSoT kopya | Olası | KURAL 76 |
| 165 | Stale artifact | Evet (BUG-123) | KURAL 71 |
| 166 | Şema varsayım | Olası | KURAL 74 |
| 167 | Belge drift | Evet | KURAL 65 |

---

*docs/thesis-toolkit/universal-bugs-merged.md v1.0 | 2026-06-01 | AGENT-REF üretimi*
