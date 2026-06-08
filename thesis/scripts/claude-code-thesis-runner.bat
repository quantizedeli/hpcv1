@echo off
REM ============================================================
REM claude-code-thesis-runner.bat
REM Agent J | Sprint 18 | 2026-05-21
REM Headless Claude Code thesis-agent runner
REM Calisma dizini: Desktop\ahmet\nucdatav2-truba\
REM ============================================================

set REPO_DIR=C:\Users\Hakan Yakut\Desktop\ahmet\nucdatav2-truba
set CLAUDE_CODE_SUBAGENT_MODEL=claude-sonnet-4-6
set LOG_DIR=%REPO_DIR%\logs\agent-runner
set DATESTAMP=%date:~-4,4%%date:~-7,2%%date:~-10,2%
set TIMESTAMP=%time:~0,2%%time:~3,2%
set LOG_FILE=%LOG_DIR%\thesis-runner-%DATESTAMP%-%TIMESTAMP%.log

if not exist "%LOG_DIR%" mkdir "%LOG_DIR%"

cd /d "%REPO_DIR%"

echo ============================================================ >> "%LOG_FILE%"
echo [%date% %time%] Agent J runner basliyor >> "%LOG_FILE%"
echo Repo: %REPO_DIR% >> "%LOG_FILE%"
echo Subagent model: %CLAUDE_CODE_SUBAGENT_MODEL% >> "%LOG_FILE%"
echo ============================================================ >> "%LOG_FILE%"

REM 1. Git pull (gece olan degisikleri al)
echo [%date% %time%] git pull origin thesis-writing-local >> "%LOG_FILE%"
git pull origin thesis-writing-local >> "%LOG_FILE%" 2>&1

REM 2. Claude Code headless mode (Print) — orchestration prompt'unu calistir
echo [%date% %time%] claude --print baslatiliyor >> "%LOG_FILE%"
claude --print "docs/thesis-toolkit/CLAUDE-CODE-ORCHESTRATION.md ve agents/ dizinindeki agent-*.md dosyalarini oku. AUTONOMOUS modda kaldigi yerden tez agent gorevlerini tamamla. Once ORCHESTRATOR_REPORT_*.md dosyasini kontrol et — varsa rapor yazma, son durumu yaz." >> "%LOG_FILE%" 2>&1

set EXITCODE=%ERRORLEVEL%
echo [%date% %time%] Claude oturum kapandi. ExitCode=%EXITCODE% >> "%LOG_FILE%"

REM 3. API kotasi/timeout durumunda Task Scheduler 4 saat sonra yeniden tetiklesin
if %EXITCODE% NEQ 0 (
    echo [%date% %time%] UYARI: claude --print basarisiz ^(muhtemelen API kota^). >> "%LOG_FILE%"
    echo [%date% %time%] Sonraki Task Scheduler tetiklenmesi otomatik devam edecek. >> "%LOG_FILE%"
)

echo [%date% %time%] Session tamamlandi >> "%LOG_FILE%"
echo ============================================================ >> "%LOG_FILE%"

exit /b %EXITCODE%
