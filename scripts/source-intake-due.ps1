# Daily source-intake run (local scheduler; promote to a cloud cron later).
# Runs every source set that is due (`bks-intake set due`), then mirrors pending blobs to Storage.
# Idempotent: a set runs only when due, one process per set (Postgres advisory lock), every stage skips current work.
# Registered by scripts/register-source-intake-task.ps1 as the Windows task "BellLabs Source Intake (daily)".
$ErrorActionPreference = "Continue"
$repo = Split-Path -Parent $PSScriptRoot
$pkg = Join-Path $repo "packages\source-intake"
$logDir = Join-Path $repo "runs\source-intake\schedule"
New-Item -ItemType Directory -Force $logDir | Out-Null
$stamp = Get-Date -Format "yyyy-MM-dd_HHmmss"
$log = Join-Path $logDir "$stamp.log"
Set-Location $pkg
"[$(Get-Date -Format o)] source-intake set due: start" | Out-File -FilePath $log -Encoding utf8
& node dist/cli.js set due --trigger schedule *>> $log
"[$(Get-Date -Format o)] set due exit $LASTEXITCODE" | Out-File -FilePath $log -Append -Encoding utf8
& node dist/cli.js upload *>> $log
"[$(Get-Date -Format o)] done" | Out-File -FilePath $log -Append -Encoding utf8
# Keep 60 days of logs.
Get-ChildItem $logDir -Filter *.log | Where-Object { $_.LastWriteTime -lt (Get-Date).AddDays(-60) } | Remove-Item -Force -Confirm:$false
