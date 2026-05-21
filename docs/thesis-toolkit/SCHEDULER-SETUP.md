# SCHEDULER SETUP
## Windows Task Scheduler ile Claude Code gece çalışması

> **Amaç:** Kemal uyurken Claude Code agent'ları otomatik çalışsın.
> **Versiyon:** v1.0 (2026-05-21)
> **Önemli:** Bu, Sprint 18 onaylanırsa gerekli. Yol α (deadline kurtarma) için **opsiyonel**.

---

## 1. Senaryo

```
22:00 — Kemal uyumaya gider
22:30 — Claude Code MASTER PROMPT çalışıyor
01:00 — Agent A, B, C, D bitti (paralel)
03:00 — Agent H (skill) bitti
05:00 — Claude API kotası dolar → DURMA
06:00 — Kota yenilenir (UTC 05:00 = TR 08:00 sabah)
06:30 — Scheduled task tetiklenir → Claude Code yeniden başlar
08:00 — Kemal uyanır, Agent E orchestrator raporu hazır
```

---

## 2. Windows Task Scheduler kurulumu

### 2.1 Manuel kurulum (5 dakika)

1. `Win + R` → `taskschd.msc` → Enter
2. **Create Basic Task**:
   - Name: `Claude Code Resume`
   - Description: `Tez yazımı için Claude Code otomatik devam`
3. **Trigger**: Daily, 06:30 (saat: kota yenileme + 30 dk buffer)
4. **Action**: Start a program
5. **Program/script**: PowerShell.exe
6. **Arguments**:
   ```
   -ExecutionPolicy Bypass -File "C:\Users\Hakan Yakut\Desktop\ahmet\scripts\resume-claude-code.ps1"
   ```

### 2.2 PowerShell script (`resume-claude-code.ps1`)

```powershell
# resume-claude-code.ps1
# Claude Code'u tez yazımına devam ettir

$logFile = "C:\Users\Hakan Yakut\Desktop\ahmet\logs\claude-resume-$(Get-Date -Format 'yyyyMMdd-HHmm').log"
$repoPath = "C:\Users\Hakan Yakut\Desktop\ahmet\nucdatav2-truba"

Set-Location $repoPath

# 1. Git pull (gece olan değişiklikleri al)
Write-Output "$(Get-Date) — Git pull başlıyor..." | Tee-Object -FilePath $logFile -Append
git pull origin thesis-writing 2>&1 | Tee-Object -FilePath $logFile -Append

# 2. VS Code'u aç (Claude Code uzantısı otomatik yüklenecek)
Write-Output "$(Get-Date) — VS Code açılıyor..." | Tee-Object -FilePath $logFile -Append
code . --reuse-window

# 3. Claude Code'a otomatik prompt gönder
# (VS Code launch sonrası user manual müdahale gerekir veya
#  Claude Code CLI varsa headless mode kullanılır)

# Headless mode (eğer mevcut):
$autoPrompt = @"
Devam et: docs/thesis-toolkit/CLAUDE-CODE-ORCHESTRATION.md
Kaldığın yerden devam et. Agent CHAPTER-WRITER muhtemelen yarım kaldı.
ORCHESTRATOR_REPORT_2026-05-22.md var mı kontrol et — varsa Kemal'i bekle.
"@

# Eğer claude-code CLI mevcutsa:
# claude-code --resume "$autoPrompt" --log $logFile

# 4. Mail/notification gönder (opsiyonel)
# Send-MailMessage -To "ahmetkemal@..." -Subject "Claude Code devam etti" ...

Write-Output "$(Get-Date) — Tamamlandı." | Tee-Object -FilePath $logFile -Append
```

### 2.3 Log dizini kur

```powershell
New-Item -Path "C:\Users\Hakan Yakut\Desktop\ahmet\logs" -ItemType Directory -Force
New-Item -Path "C:\Users\Hakan Yakut\Desktop\ahmet\scripts" -ItemType Directory -Force
```

PowerShell script'i `scripts/resume-claude-code.ps1` olarak kaydet.

### 2.4 Test çalıştırma

Task Scheduler'da görevi seç → **Run** butonu → Manuel başlatma.
- Log dosyası `logs/` dizininde mi?
- VS Code açıldı mı?
- Git pull başarılı mı?

---

## 3. Kota yönetimi

### 3.1 Anthropic API kotası

- Claude Pro plan: günde **40-50 mesaj** (uzun mesaj sınırı)
- Claude Code (API) plan: token bazlı, ~$20/ay başlangıç
- Kotanız doluysa: 5 saat ertelenir (UTC saat dilimi)

### 3.2 Kota saatleri (TR saati)

| Plan | Sıfırlanma | Eski plan |
|---|---|---|
| Pro (Web) | 03:00 TRT | her 5 saat |
| Pro (API/Code) | sürekli (token bazlı) | - |

### 3.3 Otomatik kota tespit

PowerShell script'i Claude Code log'una bakar:

```powershell
$lastLog = Get-ChildItem "C:\Users\Hakan Yakut\AppData\Roaming\Code\logs\*\extension*" -Recurse -Filter "*.log" | Sort-Object LastWriteTime -Descending | Select-Object -First 1

if ($lastLog) {
    $content = Get-Content $lastLog.FullName -Tail 50
    if ($content -match "rate limit" -or $content -match "quota exceeded") {
        Write-Output "Kota dolu - sonraki sıfırlanmaya kadar bekle"
        $resetTime = (Get-Date).AddHours(5)
        # Schedule next attempt
    }
}
```

---

## 4. Alternatif: Cron job (WSL üzerinden)

WSL2 ile Linux cron job:

```bash
# crontab -e
30 6 * * *  /home/kemal/scripts/resume-claude-code.sh
```

`resume-claude-code.sh`:
```bash
#!/bin/bash
cd /mnt/c/Users/Hakan\ Yakut/Desktop/ahmet/nucdatav2-truba
git pull origin thesis-writing
# Claude Code CLI çağrısı buraya
```

---

## 5. Notification (telefon bildirimi)

İsteğe bağlı: Pushover veya Telegram bot ile:

```powershell
# Pushover bildirimi
$body = @{
    token = "POAPP_TOKEN"
    user  = "POUSER_TOKEN"
    title = "Claude Code Resume"
    message = "Tez yazımı devam ediyor. ORCHESTRATOR_REPORT'a bak."
}
Invoke-RestMethod -Uri "https://api.pushover.net/1/messages.json" -Method Post -Body $body
```

---

## 6. Yapay Zekâ kullanım kotası tahmini

Tezin tamamlanması için tahmini token sayısı:

| Agent | Input token | Output token | Toplam |
|---|---|---|---|
| Agent A (phases) | 30k | 15k | 45k |
| Agent B (SAÜ stil) | 100k (PDF'ler) | 20k | 120k |
| Agent C (Excel) | 50k | 15k | 65k |
| Agent D (Viz) | 30k | 20k | 50k |
| Agent E (Orchestrator) | 80k | 10k | 90k |
| Agent F (Literatür) | 200k (PDFs) | 30k | 230k |
| Agent G (Eco) | 20k | 15k | 35k |
| Agent H (Skill) | 40k | 20k | 60k |
| Agent I (LaTeX) | 30k | 5k | 35k |
| Agent J (Scheduler) | 10k | 5k | 15k |
| CHAPTER-WRITER | 300k | 100k | 400k |
| **TOPLAM** | **890k** | **255k** | **~1.15M token** |

**Claude Opus 4 fiyatlandırma:** ~$15/M input, ~$75/M output
**Tahmini maliyet:** $890k × $15 + $255k × $75 = $13.35 + $19.13 ≈ **$32-50**

Eğer ücretsiz plan kullanılıyorsa: **2-3 günlük dağıtık çalışma** gerekebilir.

---

## 7. Riski azaltma — başka bilgisayardan devam

Eğer ana bilgisayar çökerse, başka bir makinede devam:

```bash
# Yeni makinede
git clone https://github.com/quantizedeli/hpcv1.git
cd hpcv1
git checkout thesis-writing
git pull

# VS Code aç
code .

# Claude Code uzantısı yüklü değilse, yükle.
# Master prompt'u çalıştır:
# > docs/thesis-toolkit/CLAUDE-CODE-ORCHESTRATION.md
```

---

## 8. Son kontrol

Bu setup için Kemal yapmalı:

- [ ] PowerShell ExecutionPolicy ayarı: `Set-ExecutionPolicy RemoteSigned -Scope CurrentUser`
- [ ] `scripts/` dizini oluşturuldu
- [ ] `logs/` dizini oluşturuldu
- [ ] `resume-claude-code.ps1` yazıldı
- [ ] Task Scheduler'da görev oluşturuldu
- [ ] Manuel test başarılı
- [ ] Kota saatleri doğru (TR saat dilimi)

---

## 9. Yol α durumunda

Eğer Hakan hoca cevabı **(b) - Schmidt yok, 22 Mayıs teslim** olursa:

**Scheduler GEREKMEZ.** Çünkü:
- Hoca cevabı sabah gelir
- 11:00-18:00 saat aralığında Claude Code paralel çalışır
- Akşam 22:00'ye kadar bitirilebilir

Scheduler **sadece Sprint 18 onaylanırsa** (1 hafta uzatma) lazım.

---

*v1.0 | 2026-05-21 | Windows Task Scheduler + Claude Code entegrasyonu*
