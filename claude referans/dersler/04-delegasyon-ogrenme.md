# Delegasyon, Öğrenme ve Belge-Sync Disiplini (KURAL 98–107)

> **Parça:** `dersler/04-delegasyon-ogrenme.md` — Hub: [`claude-hatalarim-ve-dersler.md`](../claude-hatalarim-ve-dersler.md) > **Kapsam:** Master ↔ subagent iş bölümü, PedaDoc öğrenme zinciri, her commit
> belge sync, oturum başı şema-drift yakalama, KURAL-D tam döngü. Bunlar projenin
> **yapısal/önemli** kurallarıdır — multi-agent koreografiyi yönetir.
>
> Çekirdek model politikası KURAL 77 → [`01-cekirdek-kurallar.md`](01-cekirdek-kurallar.md) ·
> Pattern özetleri (META-9/11/12/13) → [`05-pattern-hatalar.md`](05-pattern-hatalar.md).

---

## KURAL 98 — Her Commit/Branch Öncesi Belge Sync (ZORUNLU)

**Bağlam (2026-05-28 Sprint 1 Day 4):** Kullanıcı "her commit veya branch öncesi
[belgeleri] yapmalısın, sürekli söylemeyeyim kural olarak ekle" talimatı verdi.
KURAL 17 (sprint sonu 8-belge disiplini) zaten vardı ama **gün-içi commit'ler
için ayrı disiplin yoktu** — sprint sonuna kadar belgeler eskirdi.

**Kural:** **Her `git commit` ve her `git checkout -b <yeni-branch>` öncesi**
aşağıdaki 8 belge zihinsel olarak gözden geçirilir; etkilenenler güncellenir:

| #   | Belge                                                   | Ne zaman güncellenir                                                  |
| --- | ------------------------------------------------------- | --------------------------------------------------------------------- |
| 1   | `CLAUDE.md` §5 (BUGÜNÜN DURUMU)                         | active_sprint değişti, day ilerlemesi, current_task değişti           |
| 2   | `JOURNAL.md`                                            | Önemli karar verildi, sprint kapanışı, drift/anti-pattern fark edildi |
| 3   | `docs/sprints/pending-plan.md` veya `sprint-N-plan.md`  | Day [x] işaretleme, plan kayması, yeni risk                           |
| 4   | `docs/08-bug-tracker.md`                                | Yeni bug açıldı/kapandı, status değişti                               |
| 5   | `pipeline-hatalari.md`                                  | Yeni pattern (P-NNN) doğdu, sprint istatistik güncel                  |
| 6   | `claude-hatalarim-ve-dersler.md`                        | Yeni KURAL/META-DERS/K-Çocuk eklendi, vaka sayısı arttı               |
| 7   | `claude-defter.md`                                      | Bekleyen karar arşivlendi, yeni gözlem, B-NN değişti                  |
| 8   | Memory dosyaları (`~/.claude/projects/.../memory/*.md`) | project_sprint_N_status drift fark edildi                             |

**Branch öncesi ek kontrol:** Yeni branch için merge-base'den bu yana yapılmış
8-belge değişiklikleri "branch hedefiyle uyumlu mu?" sorgulanır. Sprint branch
ise CLAUDE.md §5 active_sprint güncelleme zorunlu.

**Uygulama disiplini:**

```bash
# Commit öncesi (komut serisi mental checklist):
git diff --stat                            # neyi commit ediyorum?
grep -l "Sprint N Day M" CLAUDE.md JOURNAL.md docs/sprints/pending-plan.md
# Etkilenen 8 belgeyi tek tek güncelle (Edit/Write tool)
git add <kod> <belge_değişiklikleri>       # ikisini birlikte
git commit -m "feat + docs: ..."           # KURAL 92 kategorize
```

**KURAL 17 ile ilişki:** KURAL 17 = sprint **sonu** zorunlu 8-belge tam kapanış.
KURAL 98 = sprint **içi** her commit'te etkilenen belgeleri güncelle (kümülatif —
sprint sonuna bırakma). KURAL 17 = audit; KURAL 98 = continuous integration.

**KURAL-J ile ilişki:** Subagent "belgeler güncel" derse ana shell'de `git diff`
ile doğrula (META-8 settings auto-add aynı pattern).

**Anti-pattern (eski davranış):** Kod commit'i + belge güncellemesini iki ayrı
oturuma bölmek → belge sprint ortasında 3-5 commit eski olur, drift büyür,
META-2 (plan↔gerçeklik) tetiklenir.

**Pozitif örnek (Day 4 commit `6d9e595`):** i18n + gen-types + dashboard tek
commit'te ama belge update'leri ayrı commit'te yapıldı → KURAL 98 ihlali.
Sonraki Day 5+ commit'lerde: kod + ilgili belge tek commit (veya max 2 commit
ardışık olacak şekilde).

---

## KURAL 99 — PedaDoc Background Öğrenme Sistemi (ZORUNLU her oturum başı)

**Bağlam (2026-05-28 Sprint 1 Day 5 sonu):** Kullanıcı talimatı: "pediatric-pedagogue
agent ı kendini geliştirmeye devam etsin arka planda. çocuklar için mobil
uygulamalar vs. bir çok konu var sırayla kendini geliştirmesi gereken konularda
araştırma yapıp belge oluştursun öğrensin. Her yeni sohbette arka planda
geliştirme planına kaldığı yerden devam edebilir."

**Kural:** Her oturum başı rutininde (CLAUDE.md §0 step 6) master:

1. `.claude/agents/pediatric-pedagogue/knowledge/00-LEARNING-ROADMAP.md` okur
2. İlk `[ ]` (pending) konuyu seçer
3. PedaDoc background dispatch (`run_in_background: true`) — roadmap altındaki
   prompt şablonu ile (KURAL 95 disiplin uyumlu)
4. Dönüş notify'ında master `knowledge/NN-slug.md` olarak yazar (PedaDoc'un
   `tools: [Read, Glob, Grep]` yazamadığı için **KURAL 78 master content writer
   pattern**)
5. Roadmap [x] işaretle + 00-INDEX.md cross-link + AGENT.md knowledge listesi update

**Pattern (KURAL 78 + KURAL 98 + KURAL 99):**

- PedaDoc önerir → master yazar (KURAL 78)
- Yeni knowledge dosyası eklendiğinde belge sync (KURAL 98 — roadmap + INDEX +
  AGENT.md)
- Her oturum başı 1 konu (KURAL 99) — sprint boyunca 5-10 konu birikimi

**Disiplin sınırı:**

- Background paralel max 3 (KURAL 71-77)
- Bir oturumda max 1 PedaDoc öğrenme dispatch (context yığılması önlem)
- Eğer aktif sprint yoğun ise (örn. Day 6 e2e setup) PedaDoc öğrenme **atlanır**
  (master karar verir — sprint kritik öncelik)
- Konu seçimi sprint relevance'a göre (Sprint 1-2 yakın: 01-03; Sprint 3 yakın:
  04-07; vs.) — roadmap önceliklendirilmiş

**Anti-pattern:** PedaDoc'a yazma yetkisi VERME (Edit/Write tool ekleme). PedaDoc
pedagojik vicdan — kendi knowledge'ını kendi yazmak yetki karışıklığı yaratır
(KURAL 78 ihlali). Master kontrol elde tutmalı.

### KURAL 99 GÜNCELLEMESI (2026-05-28 Sprint 1 Day 5 sonu — Kullanıcı talimatı 2)

**Eski v1:** "Her oturum başı **1 konu** dispatch" — kullanıcı yavaş buldu.

**Yeni v2 (otomatik zincir):** PedaDoc #01 bittiğinde master roadmap'ten #02'yi
**otomatik dispatch eder**. Zincir şu koşullardan biri ile durur:

- (a) Roadmap'te `[ ]` pending konu kalmadı
- (b) **Context %70 doldu** (master kendi token kullanımını izler — yaklaşık)
- (c) Kullanıcı açıkça durdur dedi
- (d) Aktif sprint kritik bir iş bekliyor (master karar verir — sprint > öğrenme)

**Pattern:** dispatch → notify → master yaz + roadmap [x] → context kontrol →
sonraki dispatch (eğer izin) → ... → durduğunda kullanıcıya rapor.

**Bir oturumda max 3-5 konu** tipik (context cap'e bağlı). Eğer roadmap 25 konu
ise ~5-10 oturum sonunda tüm temel konular tamamlanır.

---

## KURAL 99 v3 — PedaDoc Öğrenme Görevi Delegasyon (ZORUNLU)

**Bağlam (2026-05-28 Sprint 1 Day 5 sonu — Kullanıcı talimatı):** "pedadoc ta
araştıracağı konuları vs. subagentlara devretsin bu subagentlarda sonnet 4.6
olsun."

**Düşünce:** KURAL 100 (master kod delegasyon) mantığı PedaDoc'a uygulandı.
Opus 4.7 pahalı agent (PedaDoc) öğrenme araştırması yapmasın; Sonnet 4.6
subagent yapsın.

**Yeni v3 — Rol Ayrımı:**

| Agent                             | Model      | Görev                                                | KURAL 99 zincirindeki rol                                  |
| --------------------------------- | ---------- | ---------------------------------------------------- | ---------------------------------------------------------- |
| **PedaDoc** (pediatric-pedagogue) | Opus 4.7   | Pedagojik onay/red kararı (KURAL-D)                  | Öğrenme zincirinde **DEĞİL**; sadece onay sorularına bakar |
| **pedagog-researcher** (YENİ)     | Sonnet 4.6 | Knowledge araştırma + içerik önerisi                 | Öğrenme zincirinin **yazıcı/araştırmacı** katmanı          |
| **Master**                        | Opus 4.7   | Orchestrasyon + KURAL 78 ile knowledge dosyası yazma | Dispatcher + content writer                                |

**Dispatch zinciri (oturum başı):**

```
1. Master .claude/agents/pediatric-pedagogue/knowledge/00-LEARNING-ROADMAP.md oku
2. İlk [ ] pending konu seç (örn. #02)
3. pedagog-researcher (Sonnet 4.6) background dispatch (PedaDoc DEĞIL)
4. Notify gelince: master içerik yaz (KURAL 78) → roadmap [x]
5. Context %70 altında ise sonraki konu otomatik dispatch (v2 zincir)
6. PedaDoc sadece ayrı bir dispatch ile çağrılır (yeni oyun/ses/rozet onayı)
```

**PedaDoc rolü daraldı:**

- ÖNCE (v1+v2): pedagojik vicdan + öğrenme araştırması
- ŞIMDI (v3): sadece pedagojik vicdan (onay/red mercii)

**Temiz ayrım:**

- **PedaDoc = vicdan/yargıç** (Opus 4.7, kalite kritik)
- **pedagog-researcher = öğrenci/yazıcı** (Sonnet 4.6, kalite/maliyet sweet spot)

**Yetki sınırı:** pedagog-researcher pedagojik karar **veremez** (onay/red
yetkisi yok). Eğer master yanlışlıkla karar sorusu sorarsa subagent kibarca
yönlendirir: "Bu karar PedaDoc'un işi, ben sadece knowledge araştırması
yapabilirim."

**Anti-pattern:**

- ❌ pedagog-researcher'a onay yetkisi vermek (KURAL-D ihlali)
- ❌ PedaDoc'u öğrenme zinciri için dispatch etmek (Opus 4.7 maliyet israfı)
- ❌ Master kendi knowledge araştırması yapmak (Opus 4.7 master pahalı —
  pedagog-researcher Sonnet 4.6 daha verimli)

**KURAL 100 ile ilişki:** Aynı motivasyon (Opus 4.7 pahalı, Sonnet 4.6
sweet spot) — KURAL 100 master kod yazımına, KURAL 99 v3 PedaDoc öğrenmeye
uygulanır. Birlikte: tüm uzun-form içerik üretimi Sonnet 4.6 subagent'larda.

**Detay:** `.claude/agents/pedagog-researcher.md` (Sprint 1 Day 5 sonu YENİ).

---

## KURAL 100 — Master Kod Yazımı Delegasyon Politikası (ZORUNLU)

**Bağlam (2026-05-28 Sprint 1 Day 5 sonu — Kullanıcı talimatı + ilk yanlış
yorum sonrası düzeltme):** "Sadece master da plan da opus 4.7 yi kullan diğer
sohbetimizde kod yazarken sonnet 4.6 yı kullan."

**İlk yanlış yorum:** Subagent modellerini değiştirmek (PedaDoc Opus → Sonnet,
i18n Haiku → Sonnet). Kullanıcı REDDETTI ("ben master için demiştim. diğerleri
için değil. pedadoc opus 4.7 olsun. i18n de haiku 4.5 bunlar değişmesin").

**Doğru yorum (KURAL 100 esas hüküm):**

> **Master (Opus 4.7) kendi Write/Edit ile kod dosyası yazmasın. Kod yazımı
> ZORUNLU subagent dispatch (Sonnet 4.6) ile yapılır.**

Master rolü: planlama + orchestration + KURAL 52 cross-check + belge yazma +
karar verme. Master rolü değil: production kod yazma.

**Model dağılımı (KURAL 100 model atamaya DOKUNMAZ — tümü korundu):**

| Rol                           | Model               | Görev                                                                                 | Durum                            |
| ----------------------------- | ------------------- | ------------------------------------------------------------------------------------- | -------------------------------- |
| **Master Claude** (sen)       | `claude-opus-4-7`   | Planlama, mimari, multi-agent orchestration, KURAL 52 cross-check, belge yazma, karar | KORUNDU                          |
| pediatric-pedagogue (PedaDoc) | `claude-opus-4-7`   | Pedagojik onay kapısı (KURAL-D); knowledge öğrenme                                    | **KORUNDU** (kullanıcı reddetti) |
| mobile-engineer               | `claude-sonnet-4-6` | UI/component scaffold                                                                 | KORUNDU                          |
| backend-engineer              | `claude-sonnet-4-6` | Supabase, RLS, Edge Function                                                          | KORUNDU                          |
| qa-engineer                   | `claude-sonnet-4-6` | Jest + RTL + Playwright + Maestro                                                     | KORUNDU                          |
| content-architect             | `claude-sonnet-4-6` | İçerik JSON şema                                                                      | KORUNDU                          |
| code-reviewer                 | `claude-sonnet-4-6` | Genel kod review                                                                      | KORUNDU                          |
| pedagog-validator             | `claude-sonnet-4-6` | Çocuk içeriği validation                                                              | KORUNDU                          |
| security-compliance           | `claude-sonnet-4-6` | COPPA/GDPR-K/KVKK audit                                                               | KORUNDU                          |
| ux-accessibility-reviewer     | `claude-sonnet-4-6` | WCAG 2.2 AA A11y                                                                      | KORUNDU                          |
| i18n-localizer                | `claude-haiku-4-5`  | TR/EN çeviri + key disiplini                                                          | **KORUNDU** (kullanıcı reddetti) |

**Kod yazımı = subagent ZORUNLU senaryoları:**

- Yeni page/component (örn. `dashboard/page.tsx`) → mobile-engineer
- Yeni Supabase migration / RLS policy → backend-engineer
- Yeni Edge Function (Deno) → backend-engineer
- Yeni i18n key seti (10+) → i18n-localizer (Haiku 4.5)
- Yeni utility/lib dosyası (örn. `avatars.ts`) → mobile-engineer veya
  backend-engineer (domain'e göre)
- Refactor (mevcut dosyalarda > 10 satır değişiklik) → ilgili engineer
- Test yazma (Playwright e2e, Jest unit) → qa-engineer

**Master kendisi YAPABILIR (istisnalar):**

1. **Belge dosyaları** (`.md`, `JOURNAL`, `CLAUDE.md`, `docs/`, knowledge):
   master KURAL 78 content writer pattern → master yazar (delegasyon overhead)
2. **Tek satır config fix** (örn. `next.config.mjs` 1 satır wrapper,
   `.gitignore` satırı, package.json dep ekleme): subagent overhead fazla
3. **Subagent prompt yazma** (Agent tool çağrısı için prompt metni):
   master koordinatör → direkt yazar
4. **Acil debugging fix** (production bozuk, dakika kritik): master direkt
   yapar + sonraki commit'te subagent ile refactor önerir

**Pratik eşik:**

- Kod satır sayısı **≤ 10 satır** + tek dosya: master yapabilir
- **> 10 satır** veya birden fazla dosya: subagent ZORUNLU

**Anti-pattern (eski davranış — TERK EDİLECEK):**

- ❌ Master kendi Write ile component yazıyor ("hızlı olur" gerekçesi yasak)
- ❌ Master kendi Edit ile 50+ satır kod ekliyor (delege et)
- ❌ Master "küçük şey" diye kod yazmaya devam ediyor (delege eşiği: 10 satır)

**Gerekçe (kullanıcı motivasyonu):**

- Opus 4.7 (master) token maliyeti yüksek; kod yazımı uzun çıktı = pahalı
- Sonnet 4.6 subagent kod yazımı kalite/maliyet sweet spot
- Master Opus 4.7 → planlama + cross-check + karar (token verimi yüksek)
- Tarihsel: Sprint 1 Day 4 /dashboard stub master kendi yazdı (~80 satır),
  Day 4 i18n key'leri master kendi ekledi, Day 5 knowledge dosyasını master
  kendi yazdı (347 satır) → bu pattern bundan sonra **delegasyon ile**
  (knowledge dosyaları KURAL 78 istisnası ile devam, kod dosyaları subagent'a)

**KURAL 78 ile ilişki:** KURAL 78 = master **belge** writer (PedaDoc önerir,
master yazar). KURAL 100 = master **kod** writer DEĞİL (subagent yazar). İki
kural farklı domain, çelişmez.

**KURAL 77 ile ilişki:** KURAL 77 (model seçim politikası, mevcut) ile uyumlu
ve onun davranış katmanını oluşturur. Modeller KURAL 77 ile atanır; master
delegasyon disiplini KURAL 100 ile yönetilir.

**KURAL 52 ile ilişki:** Subagent dispatch sonrası master KURAL 52 cross-check
yapar (ana shell doğrulama). KURAL 100 dispatch sıklığını artırırken KURAL 52
kalite kontrolünü korur.

---

## KURAL 104 — NEXT_SESSION_PROMPT Şema Drift Tarama (ZORUNLU oturum başı)

**Tetik:** Yeni oturumda kullanıcı `NEXT_SESSION_PROMPT.md` veya inline plan ile geliyor; plan içinde **migration / Edge Function / tablo / kolon önerisi** var.

**Kural:** Master, KURAL 23 oturum başı rutininin **11. adımı (drift kontrol)** sırasında plan'da geçen **her tablo / kolon adını** mevcut migration dosyalarında `grep` ile doğrular. Plan ↔ mevcut şema **çakışıyorsa** (DUPLICATE CREATE, kolon adı farkı, felsefe farkı) → **DUR**, `AskUserQuestion` ile karar al; planı **olduğu gibi uygulama**.

**Neden:** Sprint 2 Day 1 başlangıcında `NEXT_SESSION_PROMPT` `007_parent_gate.sql` öneriyordu ve `parent_gate_attempts` tablosunu yeniden CREATE ediyordu — ancak 002_parent_gate.sql (Sprint 0 Day 2) aynı tabloyu zaten kurmuştu (`attempt_type` vs `method` kolon adı, immutable log vs `locked_until` kolonu farkı). Eğer master plan'ı olduğu gibi backend-engineer'a dispatch etseydi `supabase db reset` `relation already exists` ile patlardı + Edge Function yanlış kolon adlarına yazardı. META-7 (master prompt şema varsayımı) tam burada zaten 3. vakaya geliyordu — kural seviyesine yükseltildi.

**Pratik kontrol listesi (rutin §11'in genişletilmiş hali):**

```bash
# Plan'da geçen her tablo adı için
grep -n "CREATE TABLE <plan_table>" supabase/migrations/*.sql
# Plan'da geçen her kolon ALTER için
grep -n "ADD COLUMN <plan_col>\|<plan_col>" supabase/migrations/*.sql
# Plan'da geçen her Edge Function için
ls supabase/functions/ | grep <plan_fn>
```

**Drift bulunursa otomatik belge revizyonu (KURAL 104 ZORUNLU çıktı):**

1. Kullanıcıya tablo formatında **plan vs gerçek farkı** sunulur (3-6 satır)
2. Onay alınınca master:
   - **Yeniden tasarım** subagent prompt'una "Şema Referansı (master ana shell'de DOĞRULADI)" bloğu olarak gerçek şemayı yapıştırır (KURAL 94)
   - `claude-hatalarim-ve-dersler.md` META veya KURAL ekleme/güncelleme yapar (bu KURAL 104'ün tetiklendiğini belgelemek için **aynı commit** içinde, KURAL 98/META-9)
   - `claude-defter.md` veya ilgili sprint plan belgesine drift gözlemi düşer

**Otomatik belge güncelleme delegasyon politikası (yeni — kullanıcı talimatı 2026-05-28 Sprint 2 Day 1):**

> "Bu tarz durumları otomatik belge güncelleme haline getir. Subagent kullanabilirsin bunun için."

Drift tespit edilen her oturumda master:

- **Belge revizyon işi master kendisi yapar** (KURAL 78 content writer — `.md` master allowed) ya da
- **Eğer 3+ belge etkileniyorsa** `general-purpose` subagent dispatch + master KURAL 78 ile mevcut belgelere uygular (subagent `.claude/` ve `*.md` dışına çıkmadığı için master Write/Edit sentezler)

**KURAL 17/98 ile ilişki:** KURAL 17 sprint sonu 8-belge audit; KURAL 98 her commit'te etkilenen belge; **KURAL 104 oturum başı plan↔şema drift yakalama** (en erken müdahale noktası).

---

## KURAL 105 — Master Plan Boşluğu Avı: Subagent Dispatch ÖNCESİ Kontrat Tamlığı (Sprint 2) 🟢

**Gözlem (Sprint 2 Day 2-3):** Plan "Matematik UI" + "PIN kurulum UI" diyordu ama 3
**tasarım boşluğu** yalnızca master dispatch öncesi düşününce ortaya çıktı:

1. **SSoT boşluğu (KURAL-L):** Matematik soru etiketleri (`13 × 4`) yalnızca Edge
   Function'da. Frontend soruyu göstermek için etikete muhtaç → ya kopyalar (SSoT ihlali)
   ya da EF'ye **GET issuance** eklenir (doğru). Master EF'ye cevapsız GET endpoint ekletti.
2. **Eksik backend yüzey:** Plan "PIN düz parent-gate-check'e gönderilir, EF hash'ler"
   diyordu ama mevcut EF sadece `argon2.verify` yapıyordu (yazma yok). PIN client-hash
   YASAK → YENİ `parent-gate-setup` EF gerekti.
3. **Güvenlik defense-in-depth:** Pedagoji + KURAL-A zayıf PIN reddini (1234/0000) istiyor
   ama EF sadece format (`/^\d{4}$/`) doğruluyordu → server-side `isWeakPin` ekletildi.

**Ders:** Subagent'a dispatch ETMEDEN ÖNCE, plan satırlarını **veri akışı** olarak zihinde
çalıştır (frontend ne gösterecek → veriyi nereden alacak → backend o veriyi sunuyor mu?).
Boşluk varsa **önce backend kontratını tamamla**, sonra UI dispatch et. Aksi halde subagent
ya SSoT ihlali yapar ya da eksik kontrata göre yanlış kod üretir.

---

## KURAL 106 — KURAL-D Tam Döngü Kanıtı: Pedagojik Kapı Gerçekten İşler (Sprint 2 Day 5) 🟢

**Vaka:** PedaDoc (Opus 4.7) ebeveyn kapısı UX'ini **ŞARTLA ONAYLI** verdi, knowledge/03
satır atıflı 2 BLOKER buldu: (1) GateLock'ta OSB güvenlik butonu eksik (§4.3), (2) subtitle
teknik ton ("kimliğini doğrula") yerine sıcak/otoritatif ton (§1.1+§5.1). mobile-engineer
revizyon dispatch'i ile ikisi kapatıldı → onay koşulları karşılandı.

**Ders:** KURAL-D bir formalite değil — gerçek pedagojik kusur (OSB öngörülebilirlik sinyali
eksikliği) **production öncesi** yakalandı. Pattern: UI build → PedaDoc review → blocker varsa
mobile-engineer revizyon → master koşul doğrulama → onay. ŞARTLA ONAYLI = koşullar somut +
kanıtlanabilir karşılandığında onay. PedaDoc dispatch'ine **gerçek dosya yolları + knowledge
referansı** ver (placeholder asset'i RED gerekçesi yapmamasını belirt).

---

## KURAL 107 — Subagent SSoT'u inline kopyalarsa "PASS" sahte (Sprint 3)

Bir subagent "X aracı yok diye mantığı inline ettim" derse (örn. content-architect validator'ı
`validate-content.mjs`'e kopyaladı), raporladığı doğrulama GERÇEK SSoT'a değil **kopyaya** karşıdır →
KURAL-L ihlali + sahte güvence. Master: gerçek import yolunu kur (tsx/path alias), kopyayı sil,
ana shell'de gerçek validator ile yeniden doğrula. P-023.

---

## KURAL 108 — Her PedaDoc Kararı Arşivlenir: Karar Defteri SSoT (Sprint 4)

**Kural (kullanıcı talimatı 2026-05-30 Sprint 4 Day 2):** PedaDoc (Opus 4.7) verdiği her
**KURAL-D kararı** — ONAY / RED / ŞARTLA ONAYLI / hüküm — **gerekçesiyle birlikte**
`docs/20-pedadoc-decision-log.md`'ye arşivlenir. Bu defter pedagojik kararların **tek
doğruluk kaynağıdır** (KURAL-L): hangi mekanik/içerik neden onaylandı/reddedildi,
hangi knowledge atfına dayandı, hangi koşul kapatıldı.

**Neden:** PedaDoc kararları sohbet/subagent çıktısında kalırsa kaybolur; sonraki
sprintte "bu neden böyle?" sorusuna cevap olmaz; aynı pedagojik soru tekrar sorulur
(token israfı + tutarsızlık riski). Arşiv = kurumsal pedagojik hafıza + dış pedagog
onay süreci (Sprint 9) için kanıt + KURAL-106 tam döngü izlenebilirliği.

**Ne zaman yazılır:** Her PedaDoc dispatch dönüşünde, master KURAL 52 + K-Yeni-15
(atıf doğrulama) sonrası, kararı deftere işler. Karar verisi: tarih, sprint/day,
bağlam (hangi mekanik/içerik), HÜKÜM, GEREKÇE (knowledge satır atfı), koşul/blocker
durumu, ilgili commit. ŞARTLA ONAYLI ise kapatılan/açık koşullar ayrı izlenir.

**KURAL-D + KURAL 106 ile ilişki:** KURAL-D onay kapısı; KURAL 106 tam döngü kanıtı;
**KURAL 108 o döngünün kalıcı yazılı kaydı**. Üçü birlikte pedagojik yönetişimi kurar.

---

## K-Yeni-14 — Auto-format hook büyük dosyayı truncate edebilir (Sprint 3)

`.claude/hooks/auto-format.mjs` `prettier --write` ile çalışıyorsa, büyük dosyada (JOURNAL 1632 satır)
timeout'ta kill → truncate-then-write → dosya boşalır. **Her md Write/Edit sonrası `wc -l` ile boş-değil
doğrula** (özellikle JOURNAL + memory). Hook stdout+nonempty-write'a çevrildi (P-022). Veri kaybı
git'ten restore edilebildi ama memory git'te değil → yeniden yazıldı.

> KURAL-D pozitif değer (K-Yeni-15) → [`02-cocuk-guvenligi.md`](02-cocuk-guvenligi.md).
