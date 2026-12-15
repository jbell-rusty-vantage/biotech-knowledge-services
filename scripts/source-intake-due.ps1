# Daily source-intake run (local scheduler; promote to a cloud cron later).
# Runs the multi-source CLI when installed. In a podcast-only checkout, runs the Human Upgrade importer.
# Registered by scripts/register-source-intake-task.ps1 as the Windows task "BellLabs Source Intake (daily)".
$ErrorActionPreference = "Continue"
$repo = Split-Path -Parent $PSScriptRoot
$pkg = Join-Path $repo "packages\source-intake"
$logDir = Join-Path $repo "runs\source-intake\schedule"
New-Item -ItemType Directory -Force $logDir | Out-Null
$stamp = Get-Date -Format "yyyy-MM-dd_HHmmss"
$log = Join-Path $logDir "$stamp.log"
$exitCode = 1
Push-Location $pkg
try {
    if (Test-Path -LiteralPath "dist/cli.js") {
        & node dist/cli.js set due --trigger schedule 2>&1 | Out-File -FilePath $log -Append -Encoding utf8
        $exitCode = $LASTEXITCODE
        & node dist/cli.js upload 2>&1 | Out-File -FilePath $log -Append -Encoding utf8
        if ($LASTEXITCODE -ne 0) { $exitCode = $LASTEXITCODE }
    } else {
        $uv = Get-Command uv -CommandType Application -ErrorAction Stop
        & $uv.Source run --locked --python 3.13 --script sync.py 2>&1 | Out-File -FilePath $log -Append -Encoding utf8
        $exitCode = $LASTEXITCODE
    }
} catch {
    $_ | Out-File -FilePath $log -Append -Encoding utf8
} finally {
    Pop-Location
}
"[$(Get-Date -Format o)] exit $exitCode" | Out-File -FilePath $log -Append -Encoding utf8
# Keep 60 days of logs.
Get-ChildItem $logDir -Filter *.log | Where-Object { $_.LastWriteTime -lt (Get-Date).AddDays(-60) } | Remove-Item -Force -Confirm:$false
exit $exitCode
