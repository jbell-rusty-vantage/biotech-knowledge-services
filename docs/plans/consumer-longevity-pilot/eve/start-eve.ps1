$ErrorActionPreference = 'Stop'
$bks = (Resolve-Path (Join-Path $PSScriptRoot '../../../..')).Path
$pilot = Join-Path $bks '.scratch/consumer-longevity-pilot'
$env:EVE_LOCAL_STORE = Join-Path $pilot 'eve-store'
$env:WORKFLOW_LOCAL_DATA_DIR = Join-Path $pilot 'eve-workflows'
$env:EVE_MISSION_TOKEN = [IO.File]::ReadAllText((Join-Path $pilot 'executor.token')).Trim()
$env:BKS_EXECUTOR_URL = 'http://127.0.0.1:14020'
$env:BKS_EXECUTOR_READER_TOKEN = $env:EVE_MISSION_TOKEN
$env:BKS_EXECUTOR_PLANNER_TOKEN = $env:EVE_MISSION_TOKEN
$indexToken = Join-Path $pilot 'embeddings/eve-search.token'
if (Test-Path -LiteralPath $indexToken) {
    $env:EVE_LOCAL_EVIDENCE_TOKEN = [IO.File]::ReadAllText($indexToken).Trim()
}
Push-Location (Join-Path $bks '../../platform/agent-knowledge-services/agents/eve-research')
try {
    & node_modules/.bin/eve.cmd dev --host 127.0.0.1 --port 14230 --no-ui --no-default-extensions --logs error
} finally {
    Pop-Location
}
