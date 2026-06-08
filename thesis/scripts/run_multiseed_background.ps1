# Sprint 18-mini Multiseed AutoML — Background Launcher
# Calistirma: PowerShell penceresinde bu scripti yurut.
# PC AC'de iken uyumaz; bu script Python isini detached baslatir,
# loglar logs/multiseed_<timestamp>.log'a yazar.

$ErrorActionPreference = "Stop"
$ProjectRoot = "C:\Users\Hakan Yakut\Desktop\ahmet\nucdatav2-truba"
$OutputDir   = "C:\Users\Hakan Yakut\Desktop\ahmet\hpcv1_outputs_multiseed"
$DatasetDir  = "$ProjectRoot\hpcv1_outputs\generated_datasets"
$ModelsDir   = "$ProjectRoot\hpcv1_outputs\trained_models"

$ts = Get-Date -Format "yyyyMMdd_HHmmss"
$logFile = "$ProjectRoot\logs\multiseed_$ts.log"
$pidFile = "$ProjectRoot\logs\multiseed_$ts.pid"

New-Item -ItemType Directory -Force -Path "$ProjectRoot\logs" | Out-Null
New-Item -ItemType Directory -Force -Path $OutputDir | Out-Null

Set-Location $ProjectRoot

# Bosluklu yollari koruyabilmek icin tek-string ArgumentList kullaniyoruz.
# Her yolu cift tirnak icine alip Start-Process'e ilettiyoruz.
$argString = 'main.py --pfaz 13 --multiseed ' +
             '--multiseed-output "' + $OutputDir + '" ' +
             '--multiseed-dataset-dir "' + $DatasetDir + '" ' +
             '--multiseed-models-dir "' + $ModelsDir + '"'

Write-Output "Launching: python $argString"
Write-Output "Log:  $logFile"
Write-Output "PID:  $pidFile"

# Detached Python process; stdout+stderr loga yazilir
$proc = Start-Process -FilePath "python" `
    -ArgumentList $argString `
    -WorkingDirectory $ProjectRoot `
    -RedirectStandardOutput $logFile `
    -RedirectStandardError "$logFile.err" `
    -WindowStyle Hidden `
    -PassThru

$proc.Id | Out-File $pidFile

Write-Output ""
Write-Output "============================================"
Write-Output "  MULTISEED ARKAPLANDA BASLATILDI"
Write-Output "============================================"
Write-Output "  PID: $($proc.Id)"
Write-Output "  Log: $logFile"
Write-Output ""
Write-Output "  IZLEMEK ICIN:"
Write-Output "    Get-Content '$logFile' -Wait -Tail 30"
Write-Output ""
Write-Output "  DURUMU KONTROL:"
Write-Output "    Get-Process -Id $($proc.Id) -ErrorAction SilentlyContinue"
Write-Output ""
Write-Output "  IPTAL (gerekirse):"
Write-Output "    Stop-Process -Id $($proc.Id)"
Write-Output "============================================"
