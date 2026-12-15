$ErrorActionPreference = 'Stop'
$runDir = Join-Path $PSScriptRoot '../../../../.scratch/canonical-jensen'
$null = New-Item -Path $runDir -ItemType Directory -Force
$authFile = Join-Path $runDir 'neo4j-auth.txt'
if (-not (Test-Path -LiteralPath $authFile)) {
    $buffer = [byte[]]::new(24)
    $rng = [Security.Cryptography.RandomNumberGenerator]::Create()
    try { $rng.GetBytes($buffer) } finally { $rng.Dispose() }
    $secret = [BitConverter]::ToString($buffer).Replace('-', '')
    $file = [IO.File]::Open($authFile, [IO.FileMode]::CreateNew)
    try {
        $bytes = [Text.Encoding]::UTF8.GetBytes("neo4j/$secret")
        $file.Write($bytes, 0, $bytes.Length)
    } finally { $file.Dispose() }
}
docker compose -f (Join-Path $PSScriptRoot 'compose.yaml') up -d
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
Write-Output "Browser: http://127.0.0.1:7493/browser/"
Write-Output "Bolt: bolt://127.0.0.1:7693"
Write-Output "Local login: $((Resolve-Path -LiteralPath $authFile).Path)"

