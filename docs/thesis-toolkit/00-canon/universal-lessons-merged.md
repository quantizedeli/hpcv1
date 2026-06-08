# Evrensel Claude Dersler — Çoklu Proje Sentezi

> **Üretim tarihi:** 2026-06-01
> **Kaynak:** `claude referans/` (psyco-test + WorldKids projelerinden devşirilmiş)
> **Karşılaştırılan:** `docs/thesis-toolkit/claude-hatalarim-ve-dersler.md` v2.10 (KURAL 1–61)
> **Yeni başlangıç numarası:** KURAL 62
> **Felsefe:** Hatalar evrenseldir; proje değişir, anti-pattern aynı kalır. Domain (klinik
> psikoloji, çocuk eğitimi, nükleer fizik) farklı; davranışsal kurallar ortak.

---

## Bölüm A — Yeni Eklenen Kurallar (KURAL 62 ... 90)

### KURAL 62 — Sprint Başı 11-Adım Onboarding Rutini

- **Kaynak:** `claude referans/dersler/01-cekirdek-kurallar.md` (KURAL 23) +
  `04-delegasyon-ogrenme.md` (KURAL 104 §11 drift)
- **İçerik:** Her yeni oturum başında zorunlu sıralı kontrol — (1) `git status`,
  (2) `git log -5`, (3) `pfaz_status.json` mevcut durum, (4) son log dosyası, (5) aktif
  sprint plan dosyası, (6) `claude-hatalarim-ve-dersler.md` son 3 KURAL, (7) bekleyen
  bug'ların listesi, (8) memory dosyaları, (9) önceki oturumun açık kararları,
  (10) NEXT_SESSION_PROMPT varsa drift kontrolü, (11) plan'da geçen her PFAZ/modül
  adının dosya sisteminde varlığını doğrula.
- **Bizim projeye uyarlama:** Tez yazımı dönemindeyiz; SAÜ tez şablonu, snapshot
  klasörleri (`thesis/_data_snapshot/2026-05-21/`) ve `pfaz_status.json` her oturum
  başında zorunlu okunur. Sprint 17 sonrası TUR 3 multiseed çıktılarının yolu
  doğrulanır (`reference_data_locations.md` memory).
- **Enjekte:** `docs/thesis-toolkit/CLAUDE.md` §0 (oturum başı rutini) bölümüne.

### KURAL 63 — Plan ↔ Filesystem Drift Yakalama (Oturum Başı Zorunlu)

- **Kaynak:** `01-cekirdek-kurallar.md` + META-2 (Plan-Gerçeklik Drift, 6 vaka).
- **İçerik:** Yeni oturumda kullanıcı `NEXT_SESSION_PROMPT` veya inline plan ile
  geliyorsa, plan içinde geçen tüm tablo, dosya, kolon, faz, model isimlerinin
  filesystem üzerinde gerçekten var olduğu `grep`/`ls`/`Glob` ile doğrulanır. Plan
  ile gerçeklik çakışıyorsa **DUR**, kullanıcıya tablo formatında fark sunulur.
- **Bizim projeye uyarlama:** Tez chapter dosyalarında bahsedilen Excel sheet
  adları, snapshot CSV başlık satırları, multiseed PNG dosyaları her oturum
  başında doğrulanır. Sprint 17 BUG-127 ensemble top-N seçimi bu nedenle açıldı.
- **Enjekte:** `claude-hatalarim-ve-dersler.md` (KURAL 32 varsayım yasağı altında).

### KURAL 64 — Belge Drift Otomatik Bug Üretir (SSoT Sertleşmesi)

- **Kaynak:** `01-cekirdek-kurallar.md` KURAL 21 + META-3.
- **İçerik:** Aynı sayısal değer veya liste iki farklı belgede yer alıyorsa, biri
  garantili eskimiştir. Tek SSoT seçilir, diğerleri referans verir.
- **Bizim projeye uyarlama:** Dataset sayısı (36 vs 848 vs 1468) farklı belgelerde
  geçiyor. Sprint 15 kapsam değişikliğinden sonra `CLAUDE.md` yeni sayı (36) tek
  SSoT; `phases/`, `tez-yazim-not-defteri.md` referans verir, kopya tutmaz.
- **Enjekte:** Mevcut KURAL 31 (SSoT) genişletmesi.

### KURAL 65 — Sprint İçi Belge Sync (KURAL 17'yi Tamamlayan)

- **Kaynak:** `04-delegasyon-ogrenme.md` KURAL 98.
- **İçerik:** KURAL 17 sprint sonu audit; KURAL 65 her commit öncesi mental
  checklist. Etkilenen belgeleri kod ile aynı veya ardışık commit'te güncelle.
  Sprint sonuna bırakmak META-9 drift'i tetikler.
- **Bizim projeye uyarlama:** Her tez chapter güncellemesi `thesis-toolkit/phases/`
  ilgili faz dosyası + `tez-yazim-not-defteri.md` sayısal sonuç bloğu ile eş zamanlı
  güncellenir.
- **Enjekte:** KURAL 17 v2 olarak veya yeni alt-bölüm.

### KURAL 66 — Subagent Yetki ve Path Smoke (İki Katmanlı Doğrulama)

- **Kaynak:** `01-cekirdek-kurallar.md` KURAL 71 v2 + `17-multi-agent-playbook.md`.
- **İçerik:** Subagent dispatch öncesi (a) frontmatter `tools:` listesi kontrol,
  (b) hedef path'te küçük smoke yazımı dener. `.claude/` altı, memory dizini ve
  read-only mountlar subagent için yazılamaz olabilir.
- **Bizim projeye uyarlama:** Multiseed agent'larına TUR 3 sırasında verilen
  görevlerin `output/` altına yazabildiği önceden test edilir.
- **Enjekte:** KURAL 52 (subagent doğrulama) yanına.

### KURAL 67 — Subagent Path-Asimetri (Sandbox Genişletme Refleksi)

- **Kaynak:** Mevcut memory `feedback_subagent_sandbox.md` + BUG-0008 pattern.
- **İçerik:** Subagent "yapamıyorum, izin yok" raporu verirse aynı komut ana
  shell'de mutlaka denenir. Sandbox path-asimetrisi tipik bir false-negative.
- **Bizim projeye uyarlama:** Memory'de zaten yakalanmış; KURAL listesine resmi
  girişi yapılır.
- **Enjekte:** Yeni başlık, doğrudan KURAL 67 olarak.

### KURAL 68 — "Düzeltildi" İddiası Test Çıktısı Olmadan Yasak

- **Kaynak:** KURAL 18 (psyco-test) + KURAL 1 (mevcut).
- **İçerik:** Mevcut KURAL 1 yumuşak; KURAL 68 sertleştirir: bir BUG kapatma
  commit'inin gövdesi ilgili `pytest`/`python main.py --pfaz N --mode resume`
  çıktısı satırlarını içermek **zorundadır**. Aksi takdirde commit message'a
  "Yeniden açıldı" eklenir.
- **Bizim projeye uyarlama:** Sprint 17 BUG-127, BUG-130 commit'lerinde uygulandı;
  kural haline getiriliyor.
- **Enjekte:** Mevcut KURAL 18 (PFAZ-spesifik) ile birleştir.

### KURAL 69 — Settings.json Permission Auto-Add Hijyeni

- **Kaynak:** `03-tooling-platform.md` KURAL 95 + META-8 (16 vaka).
- **İçerik:** Subagent prompt'unda absolute path `find/recursive search` yasak;
  spesifik path + Glob/Grep ver. Sprint sonu `git diff .claude/settings.json` ile
  hayalet permission'ları temizle.
- **Bizim projeye uyarlama:** TRUBA path keşfi sırasında subagent'lar
  `/mnt/...` veya `/c/Users/...` recursive aramaları yapmasın; her oturum sonu
  settings dif kontrolü.
- **Enjekte:** Yeni alt-bölüm "Subagent Hijyeni".

### KURAL 70 — Cross-Platform Path ve Encoding Disiplini

- **Kaynak:** `03-tooling-platform.md` KURAL 73, 85, 86 + mevcut "no /mnt/..."
  kuralı (CLAUDE.md).
- **İçerik:** UTF-8 + LF zorunlu; Windows ASCII log; MSYS path conversion için
  `MSYS_NO_PATHCONV=1` veya stdin pipe; WSL2 VHDX sparse reclaim.
- **Bizim projeye uyarlama:** Windows lokal + TRUBA Linux ortak; `pathlib.Path`
  zaten zorunlu (mevcut kural). Encoding boyutu yeni eklenir.
- **Enjekte:** Mevcut "Critical Coding Rules" bölümüne ek satır.

### KURAL 71 — Stale Generated Artifact (Tip/Şema Üretici Yenileme)

- **Kaynak:** META-12 (Sprint 2 Day 2-3 vakası) + `04-delegasyon-ogrenme.md`.
- **İçerik:** Migration veya kod üreten araç (örn. `supabase gen types`,
  `python -m pfaz1 --generate`) çalıştırıldıktan sonra subagent dispatch'inden
  ÖNCE yenileme yapılır. Aksi halde tip dosyası stale kalır, subagent yanlış
  varsayar.
- **Bizim projeye uyarlama:** PFAZ1 dataset üretimi sonrası tüketici fazlara
  (PFAZ4/7/8/13) dispatch öncesi `metadata.json` taze doğrulanır (Sprint 17
  BUG-123 kökü).
- **Enjekte:** KURAL 47 (üretici-tüketici sözleşmesi) genişletmesi.

### KURAL 72 — Multi-Agent Model Seçim Politikası

- **Kaynak:** `17-multi-agent-playbook.md` §1 + KURAL 77.
- **İçerik:** Master = Opus (karar/mimari), operasyonel ajan = Sonnet (kod,
  veri), hızlı/ucuz iş = Haiku (mikrokopi, çeviri). Etik/klinik/bilimsel hakem
  rolü = Opus. Reliability skoru düşükse model yükseltilir; yüksekse maliyet için
  düşürülebilir.
- **Bizim projeye uyarlama:** Tez yazımı sırasında AGENT-A/B/CW pattern'i;
  AGENT-REF (bu rapor) Sonnet 4.6; ana koordinatör Opus 4.7.
- **Enjekte:** `agents/` README + bu KURAL formal.

### KURAL 73 — Master Kod Yazımı Delegasyon Eşiği (10 Satır Kuralı)

- **Kaynak:** `04-delegasyon-ogrenme.md` KURAL 100.
- **İçerik:** Master Opus 4.7 token-pahalı; > 10 satır kod veya birden fazla
  dosya değişikliği zorunlu olarak Sonnet subagent'a delege edilir. Master rolü:
  planlama + cross-check + belge + karar.
- **Bizim projeye uyarlama:** Tez sırasında scripts/ altında script yazımı
  AGENT-CW veya doğrudan Sonnet subagent'a; master sadece koordine eder.
- **Enjekte:** Yeni başlık altında.

### KURAL 74 — Şema Kanıt Bloğu (Subagent Prompt Zorunlu Alanı)

- **Kaynak:** `03-tooling-platform.md` KURAL 94 + META-7 (3 vaka).
- **İçerik:** Subagent prompt'una yazılan her tablo/kolon/dosya/path adı
  master tarafından ana shell'de doğrulanmış olmalı. Prompt içinde "Şema
  Referansı (master doğruladı)" bloğu zorunlu.
- **Bizim projeye uyarlama:** PFAZ tüketici fazlarına yazılan subagent
  prompt'larında metadata.json kolon adları, Excel sheet adları kanıtla verilir.
- **Enjekte:** Mevcut KURAL 53 (multi-agent görev tanımı) altına.

### KURAL 75 — Subagent Hallucination %5-10 Oranı Beklenir

- **Kaynak:** `03-tooling-platform.md` KURAL 89, 91, 93 + META-4.
- **İçerik:** Subagent kapsamlı raporda 21 bulgudan 1-2'si yanlış pozitif
  olabilir. Yapısal (`wc`, ilk 30 satır), içerik (`grep` kritik blok), atıf
  (web cross-check) üç katman doğrulama yapılır.
- **Bizim projeye uyarlama:** AGENT-A/B raporları geldiğinde rastgele 5-6
  bulguya ana shell'de spot-check.
- **Enjekte:** KURAL 52 yanında.

### KURAL 76 — Subagent SSoT Kopyalarsa "PASS" Sahtedir

- **Kaynak:** `04-delegasyon-ogrenme.md` KURAL 107.
- **İçerik:** Subagent "X aracı yok, mantığı inline ettim" derse, validation
  gerçek SSoT'a değil kopyaya karşı çalışmıştır. Master gerçek import yolunu
  kurar, kopyayı siler, ana shell'de yeniden doğrular.
- **Bizim projeye uyarlama:** Tez sırasında istatistiksel test fonksiyonlarının
  reimplementation yerine `pfaz12_advanced_analytics`'ten import zorunlu.
- **Enjekte:** KURAL 31 SSoT genişletmesi.

### KURAL 77 — Karar Defteri SSoT (Etik/Hakem Kararları Arşivlenir)

- **Kaynak:** `04-delegasyon-ogrenme.md` KURAL 108.
- **İçerik:** Etik/bilimsel hakem agent (örn. tez review subagent) verdiği her
  ONAY/RED/KOŞULLU kararı gerekçesiyle bir karar defterine işler. Sohbette
  kalmaz; sonraki sprintte "neden böyleydi?" cevaplanabilir kalır.
- **Bizim projeye uyarlama:** SAÜ tez yazım hocası dönüşleri + AGENT-tez-review
  kararları `docs/thesis-toolkit/karar-defteri.md` (yeni).
- **Enjekte:** Yeni dosya öneri (memory bölümünde).

### KURAL 78 — Otomatik Loop Durma Koşulları (Context/Sprint/Kullanıcı)

- **Kaynak:** `04-delegasyon-ogrenme.md` KURAL 99 v2 + memory feedback.
- **İçerik:** Otomatik öğrenme/üretim zinciri şu koşullardan biri ile durur:
  (a) yapılacak iş listesi boş, (b) context %70 dolu, (c) kullanıcı durdurun
  dedi, (d) aktif sprint kritik bir görev bekliyor (master karar verir).
- **Bizim projeye uyarlama:** TUR 4 multiseed agent zinciri context cap'i
  bilmeli; kullanıcı yorgunluk işareti verdiğinde otomatik kısa rapor + dur.
- **Enjekte:** Yeni "Otonom Loop Disiplini" bölümü.

### KURAL 79 — Stderr/Stdout Ayrımı (Generated Artifact Disiplini)

- **Kaynak:** `05-pattern-hatalar.md` P-yeni-1.
- **İçerik:** Üretilen dosya (CSV/JSON/tip) stdout'a yazılırken `2>&1`
  kullanma; stderr ayrı dosyaya veya `/dev/null`'a yönlendir.
- **Bizim projeye uyarlama:** `python -m pfaz... > output.csv 2> err.log`
  desenli komutlar zorunlu.
- **Enjekte:** "Critical Coding Rules" altına.

### KURAL 80 — Bash cd Persist Yanılgısı

- **Kaynak:** `05-pattern-hatalar.md` P-yeni-2.
- **İçerik:** Aynı oturumda peş peşe Bash çağrılarında `cd` etkisi persist
  edebilir veya etmeyebilir (harness'a bağlı). Absolute path kullanmak en
  güvenli yol.
- **Bizim projeye uyarlama:** TRUBA SSH oturumlarında ve Windows PowerShell'de
  zaten zorunlu; resmi kural haline geliyor.
- **Enjekte:** "Critical Coding Rules" altına.

### KURAL 81 — Auto-Format Hook Truncation Riski

- **Kaynak:** `04-delegasyon-ogrenme.md` K-Yeni-14.
- **İçerik:** Pre-commit veya editor auto-format hook'ları büyük markdown
  dosyalarını timeout'ta kill → truncate-then-write ile boşaltabilir. Her büyük
  Write/Edit sonrası `wc -l` ile boş-değil doğrula.
- **Bizim projeye uyarlama:** `tez-yazim-not-defteri.md` ve chapter dosyaları
  >1000 satır; her güncelleme sonrası satır sayısı kontrol edilir.
- **Enjekte:** "Critical Coding Rules" altına.

### KURAL 82 — Background Subagent Pool Sınırı (Max 3)

- **Kaynak:** KURAL 74 (referans projeden).
- **İçerik:** Eşzamanlı maksimum 3 background subagent; üzeri master context
  yığılması ve race condition riski.
- **Bizim projeye uyarlama:** TUR 3'te 6 agent paralel çalıştı, context
  yönetimi sıkı oldu; 4+ ise sıralı batch.
- **Enjekte:** Multi-agent bölümü.

### KURAL 83 — Subagent'a Aynı Dosyaya Paralel Yazma Yasak

- **Kaynak:** P-RISK-7 (multi-agent playbook).
- **İçerik:** İki subagent paralel olarak aynı dosyayı düzenleyemez. Çakışma
  şüphesi varsa sıralı dispatch.
- **Bizim projeye uyarlama:** AGENT-A ve AGENT-B `tez-yazim-not-defteri.md`'yi
  paralel yazmaz.
- **Enjekte:** Multi-agent anti-pattern listesine.

### KURAL 84 — Subagent Mid-Session Registry Yenilenmez

- **Kaynak:** P-RISK-8 + BUG-0009.
- **İçerik:** Yeni AGENT.md dosyaları eklendikten sonra mevcut oturumda
  `Task(subagent_type=...)` "agent not found" döner. Yeni oturum gerekir.
- **Bizim projeye uyarlama:** Yeni agent eklenirse kullanıcıya "yeni sohbet
  başlat" bilgisi verilir.
- **Enjekte:** Multi-agent operasyonel notlar.

### KURAL 85 — Çocuk/Hassas Veri Loglarına Yazılmaz (Genel KVKK Çekirdeği)

- **Kaynak:** `02-cocuk-guvenligi.md` + KURAL 64 (referans).
- **İçerik:** Hassas/kişisel veri Sentry/log/file system'e plain text yazılmaz;
  hash veya sanitize edilir. Domain'den bağımsız hijyen.
- **Bizim projeye uyarlama:** Tez projesinde doğrudan ilgi yok; ancak gelecekte
  publish edilecek dataset metadata'sında nükleer veri kaynağı atıflarının
  açık kalması gerekir, kişisel bilgi (öğrenci/hoca email/IBAN/telefon) tez
  ekleri ve repo'ya commit edilmez.
- **Enjekte:** Yeni "Veri Hijyeni" bölümü.

### KURAL 86 — Hard Delete (Soft Delete Yasağı, Domain-Bağımsız)

- **Kaynak:** KURAL 65 (referans).
- **İçerik:** Bir kayıt silinecekse `is_deleted=True` değil gerçek `DELETE`
  yapılır. Soft delete drift kaynağıdır.
- **Bizim projeye uyarlama:** Tez `outputs/` klasöründe deprecated dataset
  varyantları silinir, "ARCHIVED" prefix korunmaz.
- **Enjekte:** "Critical Coding Rules" altına.

### KURAL 87 — Yorgunluk/Stres Patterninde Otonom Çalış, Küçük Onay Al

- **Kaynak:** Memory `feedback_user_tired_autonomous.md`.
- **İçerik:** Kullanıcı yorgunluk sinyalleri verdiğinde (kısa cevap, "tamam",
  "ne dersin sen"), agent otonom kararlar verir, küçük adımlarda onay alır,
  uzun teknik açıklama yapmaz.
- **Bizim projeye uyarlama:** Tez son haftası kritik; bu pattern aktif.
- **Enjekte:** "Davranışsal Kurallar" yeni bölüm.

### KURAL 88 — Plan Önce Sun, Onay Bekle (KURAL 29'un Sertleşmesi)

- **Kaynak:** Mevcut KURAL 29 + KURAL 105 (referans).
- **İçerik:** Subagent dispatch öncesi master mental veri akışını çalıştırır;
  SSoT boşluğu veya backend kontratı eksikse önce backend/data layer kapatılır,
  sonra UI/output dispatch. Çakışma varsa kullanıcıya sun.
- **Enjekte:** KURAL 29 genişletmesi.

### KURAL 89 — Negatif Sonuç da Tez Katkısıdır (Mevcut KURAL 37 Genişletme)

- **Kaynak:** Mevcut KURAL 37, referans projelerden destek.
- **İçerik:** Subagent veya kullanıcı "sonuç beklendiği gibi değil, gizleyelim"
  derse REDDEDILIR; negatif sonuç metodoloji eki ile raporlanır.
- **Enjekte:** Mevcut KURAL 37 yanına atıf.

### KURAL 90 — Tek Tohum Snapshot Kanıtlanmış Demek Değildir (Mevcut 55 Sertleştirme)

- **Kaynak:** Mevcut KURAL 55, memory `feedback_multiseed_required.md`.
- **İçerik:** Tek seed sonucu publish-ready sayılmaz; minimum 5 seed mean+std
  zorunlu.
- **Enjekte:** Mevcut KURAL 55 yanında.

---

## Bölüm B — Mevcut Kurallarla Örtüşen (Eklenmedi)

| Mevcut KURAL # | Referans Kaynak | Notu |
|---|---|---|
| KURAL 1 | KURAL 1 (referans) | "Test etmeden 'çalışıyor' deme" — birebir |
| KURAL 7 | KURAL 32 | Varsayım yasağı |
| KURAL 17 | KURAL 17 v3 | Sprint sonu belge disiplini (alan adları farklı) |
| KURAL 18 | KURAL 18 | "Düzeltildi" kanıtı |
| KURAL 22 | KURAL 22 | Constructor üçlüsü |
| KURAL 29 | KURAL 105 | Plan sun, onay bekle |
| KURAL 31 | KURAL 31 | SSoT |
| KURAL 32 | KURAL 32 | Varsayım yasağı |
| KURAL 33 | KURAL 33 | Cross-layer chain audit |
| KURAL 37 | — | Negatif sonuç tez katkısı (özgün) |
| KURAL 47 | — | Üretici-tüketici sözleşmesi (özgün) |
| KURAL 48 | — | MultiIndex flatten (özgün) |
| KURAL 52 | KURAL 52, 89, 91, 93 | Subagent doğrulama |
| KURAL 53 | KURAL 53, 94 | Subagent tam bağlam |
| KURAL 55 | — | Multiseed (KURAL 90 yardımcı) |
| KURAL 56-61 | — | Tez-spesifik (matplotlib, docx, LaTeX) |

---

## Bölüm C — Proje-Özel Atlanan İçerik

| Konu | Kaynak | Atlama Sebebi |
|---|---|---|
| COPPA Section 312, GDPR-K Article 8 | KURAL 66, 67 (ref) | Çocuk uygulaması spesifik; tezde anlamlı değil |
| 13 yaş altı PII toplama yasağı | dersler/02 | Çocuk domain |
| Krisis hatları (112/182/183), PHQ-9 red flag CI gate | psyco-test | Klinik domain |
| Piaget/Vygotsky/Montessori referans gateway | KURAL 62 v2 (ref) | Pedagoji domain |
| Capacitor + Next.js üç ayar | KURAL 90 (ref) | Mobile web app spesifik |
| Supabase migration _down.sql | KURAL 84 (ref) | Supabase spesifik |
| WSL2 VHDX reclaim | KURAL 86 (ref) | Docker WSL spesifik (TRUBA Linux için ilgili değil) |
| fnm Windows PATH | KURAL 83 (ref) | Node.js spesifik |
| Frontend scoring yasak (KURAL-A) | psyco-test | Klinik app spesifik |
| Pedagog onay defteri | KURAL 108 (ref) | KURAL 77 olarak genelleştirildi |

---

## Bölüm D — Multi-Agent Playbook Önerileri (`17-multi-agent-playbook.md` özet)

Tezde **AGENT-A (faz güncelleme), AGENT-B (excel inventory), AGENT-C (figure
catalog), AGENT-CW (chapter writer), AGENT-REF (bu rapor)** kullanılıyor.
Playbook'tan tezsel projeye taşınacak başlıklar:

1. **Reliability Skoru:** Her sprint sonu tablo — Agent / Görev / Tamam mı /
   Rapor doğru mu / KURAL 52 doğrulandı mı / Sonuç %. Sprint 17 reliability ~ %95+.
2. **Subagent Prompt Şablonu:** Working dir + OS + zorunlu önce-oku listesi +
   numaralı adımlar + yasaklılar + çıktı şablon + KURAL 52 hatırlatma.
3. **Paralel-Bağımlı Karar:** Bağımsız iş paralel; bağımlı sıralı. Multiseed
   üretimi paralel (farklı seed = farklı output path), Excel inventory sıralı.
4. **Background Iş Notify Pattern:** `run_in_background=True`, ana iş devam,
   notify gelince master parse + KURAL 52 doğrula.

Yeni belge önerisi: `docs/thesis-toolkit/multi-agent-playbook-tez.md`.

---

## Bölüm E — Tooling/Platform Notları (`03-tooling-platform.md` özet)

Tez projesine doğrudan uygulanabilir:

- KURAL 81 toplu drift taraması (CI yml, .env, Makefile, agents/*.md)
- KURAL 82 Windows interaktif CLI fallback (manuel dosya yazımı)
- KURAL 87 CI workflow geç fark edilen drift kaynağı — tez repo'da
  `.github/workflows/` var mı kontrol edilmeli
- KURAL 92 çok-amaçlı oturum commit kategorize bullet'larla — Sprint 17
  commit'lerinde zaten uygulanıyor
- KURAL 96 deny permission pattern eşleşmesi — TRUBA için plain `python`
  varyantları test edilebilir

---

## Bölüm F — Pattern Hatalar (`05-pattern-hatalar.md` özet — Bizim Projeye Eşleştirme)

| Referans Pattern | Tez Projesinde Karşılığı | Uyarlama |
|---|---|---|
| META-1 Stack Drift (12 yer) | PFAZ kapsam değişiklikleri (Sprint 15: 848→36 dataset) | Sprint başı toplu tarama (KURAL 41) |
| META-2 Plan↔Gerçeklik (6 vaka) | PFAZ status drift, snapshot tarihleri | KURAL 63 (yeni) |
| META-3 SSoT İhlali | Dataset sayısı CLAUDE.md vs phases/ | KURAL 64 (yeni) |
| META-4 Subagent Hallucination %5-10 | AGENT raporları | KURAL 75 (yeni) |
| META-7 Master Prompt Şema Varsayımı | Subagent'a yanlış kolon adı | KURAL 74 (yeni) |
| META-8 Settings Auto-Add | Subagent absolute path arama | KURAL 69 (yeni) |
| META-9 Belge Drift Her Commit | Sprint içi belge güncel değil | KURAL 65 (yeni) |
| META-11 Plan vs Şema Drift | NEXT_SESSION_PROMPT vs gerçek migration | KURAL 63 (yeni) |
| META-12 Stale Generated Artifact | metadata.json eski | KURAL 71 (yeni) |
| META-13 Subagent Yanlış Atıf | "ilgisiz" iddiası | KURAL 75 + KURAL 18 |

---

## Bölüm G — Önemli Kaynak Dosya Notları

- `claude referans/claude-defter.md` (769 satır): psyco-test "bekleyen kararlar
  defteri". Tezde karşılığı bu projenin `claude-defter.md` ekvivalentinin
  olmayışı bir eksiklik. Öneri: `docs/thesis-toolkit/karar-defteri.md` aç.
- `claude referans/claude-hatalarim-ve-dersler.md` (846 satır): tüm kuralların
  master kaynağı; bu sentez 90 numaraya kadar çekti.
- `claude referans/claude-defter copy.md` (740 satır): WorldKids varyantı.
  Çocuk-spesifik kısımlar atlandı; süreç disiplini ortak.
- `claude referans/claude-hatalarim-ve-dersler copy.md` (61 satır): WorldKids
  giriş; içerik dersler/*'a parçalandı.
- `claude referans/dersler/02-cocuk-guvenligi.md` (135 satır): domain-spesifik;
  KURAL 85 (veri hijyeni) genel çekirdeği taşındı.

---

*docs/thesis-toolkit/universal-lessons-merged.md v1.0 | 2026-06-01 | AGENT-REF üretimi*
