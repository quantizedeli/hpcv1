# Claude Hatalarım ve Çıkarılan Dersler (WorldKids) — INDEX

> **Bu dosya:** Master Claude'un geçmiş projelerde + WorldKids'te yaptığı hataların
> ders olarak sıkıştırılmış halinin **dizinidir (hub)**. **Her oturum başında okunur**
> (CLAUDE.md §0 — oturum başı rutini). İçerik tek dosya yerine konu bazlı 5 parçaya
> bölündü (2026-05-30 Sprint 3 sonu); böylece tek seferde 1400 satır okumak yerine
> sadece ilgili parça açılır.
>
> **Kapsam:** 70 KURAL (1-70 psyco-test'ten taşındı, proje-bağımsız) + KURAL 81-107
> (WorldKids Sprint 0-3) + K-Çocuk 1-10 + K-Yeni 14-15 + META 1-13 (pattern).
>
> **Format:** Her kural → BAŞLIK + SEBEP + PRATİK (kod/komut örneği).

---

## Parçalar (konu bazlı dosyalar — `dersler/`)

| Parça  | Dosya                                                                  | İçerik                                                                                                                                                                                                                                     | Ne zaman aç                                                                   |
| ------ | ---------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------- |
| **01** | [`dersler/01-cekirdek-kurallar.md`](dersler/01-cekirdek-kurallar.md)   | **Çekirdek davranışsal kurallar** A–F: test/doğrulama (1, 18, 52, 76), belge/süreç (17, 21, 23, 75), code quality (22, 31, 32, 33, 50, 65), subagent (53, 54, 71-77), hukuki/etik (62, 64, 66, 67), domain (68)                            | Genel davranış/disiplin sorusu; "nasıl doğrularım, nasıl branch açarım, SSoT" |
| **02** | [`dersler/02-cocuk-guvenligi.md`](dersler/02-cocuk-guvenligi.md)       | **K-Çocuk 1-10** (ebeveyn kapısı, ses onayı, streak yasağı, push, üç-yasa, pozitif geri bildirim, reklam-sıfır, mola, karşılaştırmacı dil, sub-13 PII) + K-Yeni-15                                                                         | Çocuğa görünen içerik / COPPA-GDPR-K-KVKK / pedagojik etik                    |
| **03** | [`dersler/03-tooling-platform.md`](dersler/03-tooling-platform.md)     | **KURAL 81-97** Windows tooling + Capacitor/Next.js + Supabase CLI + subagent smoke + permission kirlenmesi + i18n borç                                                                                                                    | Bash/CLI/Docker/Supabase hatası; subagent dispatch öncesi/sonrası             |
| **04** | [`dersler/04-delegasyon-ogrenme.md`](dersler/04-delegasyon-ogrenme.md) | **KURAL 98-107** (önemli/yapısal): her commit belge sync (98), PedaDoc öğrenme (99, 99v3), master kod delegasyon (100), oturum başı şema drift (104), plan boşluğu avı (105), KURAL-D tam döngü (106), SSoT inline kopya (107) + K-Yeni-14 | Subagent'a iş verme, PedaDoc, belge sync, multi-agent koreografi              |
| **05** | [`dersler/05-pattern-hatalar.md`](dersler/05-pattern-hatalar.md)       | **Tekrar eden pattern hatalar** META 1-13 (stack drift, plan↔gerçeklik, SSoT, hallucination, Windows tooling, prettier, şema varsayımı, permission birikimi, vb.) + P-yeni-1/2 + P-001…008                                                | "Bu hata daha önce oldu mu?" / önceliklendirme / kök-neden analizi            |

---

## Hızlı Kural Dizini (hangi KURAL hangi parçada)

- **Test/doğrulama:** 1, 18, 52, 76 → P01 · 89, 91, 93 → P03
- **Belge/süreç:** 17, 21, 23, 75 → P01 · 98 → P04
- **Code quality/SSoT:** 22, 31, 32, 33, 50, 65 → P01
- **Subagent/multi-agent:** 53, 54, 71, 72, 73, 74, 77 → P01 · 94, 95, 96 → P03 · 99, 99v3, 100, 105, 106, 107 → P04
- **Hukuki/etik:** 62, 64, 66, 67 → P01 · K-Çocuk 1-10 → P02
- **Domain/cross-platform:** 68, 72, 73 → P01 · 82, 83, 85, 86 → P03
- **Tooling/platform:** 81-97 → P03
- **Pedagojik yönetişim:** KURAL-D + 106 (tam döngü) + **108 (PedaDoc karar defteri docs/20)** → P04
- **Delegasyon/öğrenme/şema drift:** 98, 99, 100, 104, 105, 106, 107, 108 → P04
- **Pattern (META/P):** META 1-13, P-yeni, P-001…008 → P05

> Mutlak kuralların projeye özel sıkıştırması: **CLAUDE.md §2** (KURAL-A…R).
> Bug ID standardı + P-NNN pattern detayı: **`pipeline-hatalari.md`**.

---

## Sürüm Geçmişi

- **v1.0** (2026-05-26): KURAL 1-70 + K-Çocuk 1-10 baseline.
- **v1.1** (2026-05-27): Sprint 0 Day 5 sonu KURAL 81-93 + META 1-6.
- **v1.2** (2026-05-28): Sprint 1 Day 3 sonu KURAL 94-97 + META-7,8 + META-2 6 vaka.
- **v1.3-1.7** (2026-05-28 → 05-29): KURAL 98-106 + META 9/11/12 (Sprint 1-2 dersleri).
- **v1.8** (2026-05-30): Sprint 3 KAPANIŞ — KURAL 107 + K-Yeni-14/15 + META-13.
- **v2.1** (2026-05-30): Sprint 4 Day 2 — **KURAL 108** (PedaDoc karar defteri `docs/20` arşiv zorunlu) → P04.
- **v2.0** (2026-05-30): **Yeniden yapılandırma** — tek 1411 satır dosya → INDEX
  hub + `dersler/` altında 5 konu bazlı parça (çekirdek / çocuk / tooling /
  delegasyon / pattern). İçerik birebir korundu, kayıp yok.

---

_claude-hatalarim-ve-dersler.md v2.0 (INDEX) | 2026-05-30 Sprint 3 KAPANIŞ_
_70 KURAL + KURAL 81-107 + K-Çocuk 1-10 + K-Yeni 14-15 + META 1-13 → 5 parça halinde `dersler/`_
