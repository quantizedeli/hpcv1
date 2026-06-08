# ============================================================
# register-scheduler-tasks.ps1
# Agent J | Sprint 18 | 2026-05-21
# Windows Task Scheduler gorevlerini tek seferde kurar.
# Yonetici PowerShell'inde calistirin: pwsh -File register-scheduler-tasks.ps1
# Kaldirma:
#   Unregister-ScheduledTask -TaskName "ThesisAgentRunner-Nightly" -Confirm:$false
#   Unregister-ScheduledTask -TaskName "ThesisAgentRunner-QuotaResume" -Confirm:$false
# ============================================================

$ErrorActionPreference = "Stop"

$repo     = "C:\Users\Hakan Yakut\Desktop\ahmet\nucdatav2-truba"
$batFile  = Join-Path $repo "thesis\scripts\claude-code-thesis-runner.bat"
$ps1File  = Join-Path $repo "thesis\scripts\resume-claude-code.ps1"

if (-not (Test-Path $batFile)) {
    Write-Error "Bat dosyasi yok: $batFile"
    exit 1
}

# ----------------------------------------------------------
# Task 1: Gecelik agent kuyrugu (02:00) — claude-code-thesis-runner.bat
# ----------------------------------------------------------
$action1   = New-ScheduledTaskAction -Execute $batFile
$trigger1  = New-ScheduledTaskTrigger -Daily -At 2am
$settings1 = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -ExecutionTimeLimit (New-TimeSpan -Hours 5) `
    -StartWhenAvailable `
    -RestartCount 2 `
    -RestartInterval (New-TimeSpan -Minutes 30)

Register-ScheduledTask `
    -TaskName "ThesisAgentRunner-Nightly" `
    -Action $action1 `
    -Trigger $trigger1 `
    -Settings $settings1 `
    -RunLevel Highest `
    -Description "Gece 02:00'de Claude Code agent kuyrugunu tetikler (Sprint 18 multiseed + chapter writer)." `
    -Force

Write-Output "[OK] ThesisAgentRunner-Nightly kuruldu (Daily 02:00)"

# ----------------------------------------------------------
# Task 2: Kota yenileme sonrasi devam (06:30) — resume-claude-code.ps1
# Anthropic Pro kotasi 5 saatlik pencerelerle yenilenir.
# 06:30 = 02:00 oturumu kotada bittikten ~4.5 saat sonra otomatik devam.
# ----------------------------------------------------------
$action2   = New-ScheduledTaskAction `
    -Execute "powershell.exe" `
    -Argument "-NoProfile -ExecutionPolicy Bypass -File `"$ps1File`""
$trigger2  = New-ScheduledTaskTrigger -Daily -At 6:30am
$settings2 = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -ExecutionTimeLimit (New-TimeSpan -Hours 4) `
    -StartWhenAvailable

Register-ScheduledTask `
    -TaskName "ThesisAgentRunner-QuotaResume" `
    -Action $action2 `
    -Trigger $trigger2 `
    -Settings $settings2 `
    -RunLevel Highest `
    -Description "Anthropic API kotasi yenilendiginde Claude Code'u tez calismasina devam ettirir." `
    -Force

Write-Output "[OK] ThesisAgentRunner-QuotaResume kuruldu (Daily 06:30)"

# ----------------------------------------------------------
# Task 3: Sprint 18-mini multiseed devam izleyicisi (saat basi)
# hpcv1_outputs_multiseed/ dizini olusursa veya guncellenirse log yaz
# ----------------------------------------------------------
$watcherPs = Join-Path $repo "thesis\scripts\multiseed-watch.ps1"

if (-not (Test-Path $watcherPs)) {
    @"
# Sprint 18-mini multiseed durum izleyicisi (otomatik uretildi)
`$root    = 'C:\Users\Hakan Yakut\Desktop\ahmet\nucdatav2-truba'
`$out     = Join-Path `$root 'hpcv1_outputs_multiseed'
`$log     = Join-Path `$root 'logs\agent-runner\multiseed-watch.log'
`$stamp   = Get-Date -Format 'yyyy-MM-dd HH:mm:ss'

if (Test-Path `$out) {
    `$files = (Get-ChildItem `$out -Recurse -File -ErrorAction SilentlyContinue).Count
    Add-Content -Path `$log -Value "[`$stamp] multiseed dosya sayisi: `$files"
} else {
    Add-Content -Path `$log -Value "[`$stamp] hpcv1_outputs_multiseed/ henuz yok"
}
"@ | Set-Content -Path $watcherPs -Encoding UTF8
}

$action3   = New-ScheduledTaskAction `
    -Execute "powershell.exe" `
    -Argument "-NoProfile -ExecutionPolicy Bypass -File `"$watcherPs`""
$trigger3  = New-ScheduledTaskTrigger -Once -At (Get-Date).Date.AddHours(1) `
              -RepetitionInterval (New-TimeSpan -Hours 1) `
              -RepetitionDuration (New-TimeSpan -Days 30)
$settings3 = New-ScheduledTaskSettingsSet -StartWhenAvailable

Register-ScheduledTask `
    -TaskName "ThesisAgentRunner-MultiseedWatch" `
    -Action $action3 `
    -Trigger $trigger3 `
    -Settings $settings3 `
    -RunLevel Limited `
    -Description "Sprint 18-mini multiseed klasorunu saat basi izler." `
    -Force

Write-Output "[OK] ThesisAgentRunner-MultiseedWatch kuruldu (saat basi)"

Write-Output ""
Write-Output "Kurulu gorevler:"
Get-ScheduledTask | Where-Object { $_.TaskName -like "ThesisAgentRunner-*" } |
    Select-Object TaskName, State, @{N='NextRun';E={(Get-ScheduledTaskInfo $_).NextRunTime}} |
    Format-Table -AutoSize
