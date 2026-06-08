# ============================================================
# resume-claude-code.ps1
# Agent J | Sprint 18 | 2026-05-21
# Windows Task Scheduler tetikleyicisi — Claude Code devam
# ============================================================

param(
    [string]$Branch = "thesis-writing-local",
    [switch]$DryRun = $false
)

$ErrorActionPreference = "Continue"

$repoPath  = "C:\Users\Hakan Yakut\Desktop\ahmet\nucdatav2-truba"
$logDir    = Join-Path $repoPath "logs\agent-runner"
$timestamp = Get-Date -Format "yyyyMMdd-HHmm"
$logFile   = Join-Path $logDir "claude-resume-$timestamp.log"

if (-not (Test-Path $logDir)) {
    New-Item -Path $logDir -ItemType Directory -Force | Out-Null
}

function Log-Line($msg) {
    $line = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $msg"
    Write-Output $line
    Add-Content -Path $logFile -Value $line
}

Log-Line "============================================================"
Log-Line "Agent J Scheduler — Claude Code resume baslatiliyor"
Log-Line "Repo : $repoPath"
Log-Line "Branch: $Branch"
Log-Line "DryRun: $DryRun"
Log-Line "============================================================"

Set-Location $repoPath

# 1. Git pull
Log-Line "git pull origin $Branch ..."
if (-not $DryRun) {
    git pull origin $Branch 2>&1 | ForEach-Object { Add-Content -Path $logFile -Value $_ }
}

# 2. API kota tespiti — son log dosyasinda rate-limit var mi?
$lastSession = Get-ChildItem $logDir -Filter "*.log" |
    Sort-Object LastWriteTime -Descending |
    Select-Object -First 2 -Skip 1
if ($lastSession) {
    $tail = Get-Content $lastSession.FullName -Tail 50 -ErrorAction SilentlyContinue
    if ($tail -match "rate limit|quota exceeded|429") {
        Log-Line "UYARI: Onceki oturumda API kota uyarisi tespit edildi"
        Log-Line "Suanki saat: $(Get-Date -Format 'HH:mm') — kota yenilenmis olmali"
    }
}

# 3. Claude Code headless calistir
$promptText = @"
docs/thesis-toolkit/CLAUDE-CODE-ORCHESTRATION.md dosyasini ac.
docs/thesis-toolkit/agents/ dizinindeki agent-*.md dosyalarini sirasiyla isle.
AUTONOMOUS modda kaldigi yerden devam et.
ORCHESTRATOR_REPORT_$(Get-Date -Format 'yyyy-MM-dd').md zaten varsa yazmayi atla.
"@

if (-not $DryRun) {
    Log-Line "claude --print baslatiliyor (sonsuz wait yok, 4h timeout)"
    $proc = Start-Process -FilePath "claude" `
        -ArgumentList "--print", $promptText `
        -RedirectStandardOutput "$logFile.stdout" `
        -RedirectStandardError  "$logFile.stderr" `
        -NoNewWindow -PassThru

    if (-not $proc.WaitForExit(4 * 60 * 60 * 1000)) {
        Log-Line "TIMEOUT: 4 saat doldu, proces sonlandiriliyor"
        Stop-Process -Id $proc.Id -Force -ErrorAction SilentlyContinue
    }
    Log-Line "Claude exit code: $($proc.ExitCode)"
}
else {
    Log-Line "DryRun: claude komutu atlandi"
}

Log-Line "Tamamlandi. Bir sonraki tetikleme Task Scheduler tarafindan yapilacak."
Log-Line "============================================================"
