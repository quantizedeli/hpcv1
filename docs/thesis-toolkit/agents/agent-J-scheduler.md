# AGENT J — Zamanlama (Windows Task Scheduler)

---
model: sonnet
agent_id: J
group: support
priority: 1
depends_on: []
---

> **Görev tipi:** Windows Task Scheduler kurulumu
> **Tahmini süre:** 15-20 dk
> **Amaç:** Kemal uyurken agent'lar çalışmaya devam eder

---

## Zorunlu Okumalar

1. `docs/thesis-toolkit/SCHEDULER-SETUP.md` — mevcut scheduler notları

---

## Görevler

### J1 — Mevcut SCHEDULER-SETUP.md'yi değerlendir

Eksikler var mı? Güncellenecek mi?

### J2 — Claude Code Headless Çalıştırma

Windows'ta Claude Code'u arka planda çalıştırmak için bat dosyası:

```batch
@echo off
REM claude-code-thesis-runner.bat
REM Çalışma dizini: Desktop\ahmet\nucdatav2-truba\

set REPO_DIR=C:\Users\Hakan Yakut\Desktop\ahmet\nucdatav2-truba
set CLAUDE_CODE_SUBAGENT_MODEL=claude-sonnet-4-6
set LOG_FILE=%REPO_DIR%\thesis-runner-%date:~-4,4%%date:~-7,2%%date:~-10,2%.log

cd /d %REPO_DIR%

echo [%date% %time%] Agent session başlıyor >> %LOG_FILE%
claude --print "THESIS-RESEARCH-NOTES.md oku ve agent görevlerini tamamla" >> %LOG_FILE% 2>&1
echo [%date% %time%] Session tamamlandı >> %LOG_FILE%
```

### J3 — Task Scheduler görevi oluşturma

```
Görev adı: ThesisAgentRunner
Tetikleyici: Her gece 02:00
Program: C:\Users\Hakan Yakut\Desktop\ahmet\claude-code-thesis-runner.bat
Başlangıç dizini: C:\Users\Hakan Yakut\Desktop\ahmet\nucdatav2-truba\
Çalışma koşulu: AC güç
```

PowerShell ile oluşturma:
```powershell
$action = New-ScheduledTaskAction -Execute "C:\Users\Hakan Yakut\Desktop\ahmet\claude-code-thesis-runner.bat"
$trigger = New-ScheduledTaskTrigger -Daily -At 2am
Register-ScheduledTask -Action $action -Trigger $trigger -TaskName "ThesisAgentRunner" -RunLevel Highest
```

### J4 — SCHEDULER-SETUP.md güncelle

Headless bat dosyası ve PowerShell komutlarını mevcut dosyaya ekle.

---

## Çıktı Dosyaları

```
docs/thesis-toolkit/SCHEDULER-SETUP.md  — güncellendi (bat + PowerShell)
thesis/scripts/claude-code-thesis-runner.bat  — yeni
```

---

*Agent J | Zamanlama | model: sonnet | 2026-05-21*
