# MULTI-MODEL-CONFIG
## 23 Agent → Model Atama Tablosu + Ortam Değişkenleri

> **Amaç:** Claude Code'da hangi agent'ın hangi modeli kullanacağını belirler.
> **Güncelleme:** 2026-05-21 | Sonnet 4.6 yeni sohbet
> **Karar kaynağı:** Anthropic araştırması — Opus lead + Sonnet workers = %90 daha iyi performans

---

## Model Atama Tablosu

| Agent | Model | Gerekçe | Grup |
|---|---|---|---|
| **Master Orchestrator** | `claude-opus-4-7` | Karar + koordinasyon | — |
| **Agent E** | `claude-opus-4-7` | Sentez + yorum gerektiren rapor | coordinator |
| **Agent COORDINATOR** | `claude-opus-4-7` | Sayısal doğrulama + kalite kapısı | coordinator |
| **Agent CW-6** | `claude-opus-4-7` | Tartışma — nüanslı yorum | 3-parallel |
| **Agent CW-7** | `claude-opus-4-7` | Sonuç — akademik sentez | 3-parallel |
| **Agent CW-0** | `claude-opus-4-7` | Özet TR+EN — en yüksek kalite | 4-serial |
| **Agent A** | `claude-sonnet-4-6` | Faz md güncelleme, rutin | support |
| **Agent B** | `claude-sonnet-4-6` | PDF analizi + stil rehberi | support |
| **Agent C** | `claude-sonnet-4-6` | Excel envanteri | support |
| **Agent D** | `claude-sonnet-4-6` | Görsel katalog | support |
| **Agent F** | `claude-sonnet-4-6` | Literatür + DOI doğrulama | support |
| **Agent G** | `claude-sonnet-4-6` | Eco metodoloji | support |
| **Agent H** | `claude-sonnet-4-6` | Skill güncelleme | support |
| **Agent I** | `claude-sonnet-4-6` | DOCX derleme | final |
| **Agent J** | `claude-sonnet-4-6` | Zamanlama | support |
| **Agent K** | `claude-sonnet-4-6` | SAÜ Kılavuz okuma | support |
| **Agent CW-1-revize** | `claude-sonnet-4-6` | Bölüm 1 küçük revize | 3-parallel |
| **Agent CW-2-revize** | `claude-sonnet-4-6` | Bölüm 2 atıf güncelleme | 2-parallel |
| **Agent CW-3** | `claude-sonnet-4-6` | Bölüm 3 Yöntem (teknik, formül) | 1-parallel |
| **Agent CW-4** | `claude-sonnet-4-6` | Bölüm 4 Uygulama (teknik) | 1-parallel |
| **Agent CW-5** | `claude-sonnet-4-6` | Bölüm 5 Bulgular (tablo ağırlıklı) | 2-parallel |
| **Agent CW-8** | `claude-sonnet-4-6` | Kaynakça (format işi) | 4-serial |
| **Agent CW-9** | `claude-sonnet-4-6` | Ekler (yapısal) | 1-parallel |

**Toplam:** 6 Opus + 17 Sonnet = 23 agent

---

## Ortam Değişkenleri

### VS Code Claude Code paneli açılmadan önce ayarla

```powershell
# Windows PowerShell
$env:CLAUDE_CODE_SUBAGENT_MODEL = "claude-sonnet-4-6"

# Varsayılan: tüm subagent'lar Sonnet kullanır
# Opus gereken agent'lar prompt içinde model: opus frontmatter ile belirtilmiştir
```

```bash
# Linux/Mac (TRUBA)
export CLAUDE_CODE_SUBAGENT_MODEL="claude-sonnet-4-6"
```

### Master session için Opus seç

VS Code'da Claude Code panelinde model seçici → **Claude Opus 4.7** seç
(subagent'lar env var ile Sonnet; sadece Master session Opus)

---

## Frontmatter Protokolü

Her agent dosyasında `model:` frontmatter var:

```yaml
---
model: opus    # Claude Opus 4.7
model: sonnet  # Claude Sonnet 4.6
---
```

Claude Code bu frontmatter'ı okuyarak alt-agent'ı hangi modelle başlatacağına karar verir.

---

## Maliyet Tahmini

| Senaryo | Token kullanımı (tahmini) | Maliyet |
|---|---|---|
| Sadece support agent'lar (A-K) | ~500K token | Düşük |
| + Chapter Writer'lar (CW-0..9) | ~2-3M token | Orta |
| Tam pipeline (23 agent) | ~4-5M token | Orta-yüksek |

**Not:** Claudie.ai Pro plan token kotası yetmezse önce Grup 1+2 çalıştır,
gece 02:00'de Task Scheduler ile Grup 3+4 başlat (Agent J çıktısına bak).

---

## Claude Code Multi-Agent Başlatma

```
# Ana session (Opus)
claude

# İçinde:
/model claude-opus-4-7

# Sonra master prompt yapıştır → Claude Code tüm subagent'ları başlatır
```

---

*MULTI-MODEL-CONFIG | v1.0 | 2026-05-21 | 23 agent sistemi*
