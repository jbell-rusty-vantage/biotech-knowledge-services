param([switch]$Restart, [switch]$Stop)
$ErrorActionPreference = 'Stop'
$repo = (Resolve-Path (Join-Path $PSScriptRoot '../../../../..')).Path
$identityUri = 'http://127.0.0.1:7494/identity'
try { $identity = Invoke-RestMethod -Uri $identityUri -NoProxy -TimeoutSec 2 } catch { $identity = $null }
if ($identity) {
    if ($identity.profile -ne 'local-jensen.v1') { throw 'Another service owns port 7494' }
    if (-not ($Restart -or $Stop)) {
        Write-Output 'Reader running at http://127.0.0.1:7494/evidence'
        return
    }
    $listener = Get-NetTCPConnection -State Listen -LocalAddress 127.0.0.1 -LocalPort 7494
    $previous = Get-CimInstance Win32_Process -Filter "ProcessId=$($listener.OwningProcess)"
    if ($previous.Name -ne 'node.exe' -or $previous.CommandLine -notmatch 'apps[/\\]graphql-api[/\\]local-jensen[/\\]server\.mjs') {
        throw 'Port owner differs from the local reader.'
    }
    Stop-Process -Id $previous.ProcessId
    Wait-Process -Id $previous.ProcessId -Timeout 10 -ErrorAction SilentlyContinue
}
if ($Stop) {
    if (Get-NetTCPConnection -State Listen -LocalAddress 127.0.0.1 -LocalPort 7494 -ErrorAction SilentlyContinue) {
        throw 'A listener remains on port 7494. Its identity could not be verified.'
    }
    Write-Output 'Jensen reader is stopped.'
    return
}
$runDir = Join-Path $repo '.scratch/canonical-jensen'
if (-not (Test-Path -LiteralPath (Join-Path $runDir 'neo4j-auth.txt'))) { throw 'Start the canonical Neo4j fixture first.' }
$process = Start-Process -FilePath (Get-Command node).Source -WorkingDirectory $repo -WindowStyle Hidden -PassThru `
    -ArgumentList @('--max-old-space-size=192','apps/graphql-api/local-jensen/server.mjs') `
    -RedirectStandardOutput (Join-Path $runDir 'graphql.stdout.log') -RedirectStandardError (Join-Path $runDir 'graphql.stderr.log')
foreach ($i in 1..40) {
    if ($process.HasExited) { throw "Reader exited. See $runDir/graphql.stderr.log" }
    try { $identity = Invoke-RestMethod -Uri $identityUri -NoProxy -TimeoutSec 2 } catch { $identity = $null }
    if ($identity.profile -eq 'local-jensen.v1') {
        Write-Output "Reader PID $($process.Id): http://127.0.0.1:7494/evidence"
        return
    }
    Start-Sleep -Milliseconds 350
}
throw "Reader startup timed out; see $runDir/graphql.stderr.log."
