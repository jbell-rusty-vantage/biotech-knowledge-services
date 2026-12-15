# Run from any directory. Open individual cards on demand with bks-schema get.
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '../../../..')).Path
$pin = Get-Content -LiteralPath (Join-Path $root 'schema/pinned/PIN.json') -Raw | ConvertFrom-Json
$output = Join-Path $root '.scratch/canonical-jensen/agent-context.json'
$cards = @(
    'node:Product', 'node:ProductVariant', 'node:Study', 'node:StudyArm',
    'node:InterventionComponent', 'node:StudyPopulation', 'node:OutcomeDefinition',
    'node:StudyResult', 'enum:AnalysisKind', 'enum:OutcomePriority', 'enum:ComparisonKind',
    'node:Publication', 'node:Assertion', 'node:Source',
    'node:SourceSnapshot', 'node:SourceLocator', 'rel:HAS_ARM', 'rel:HAS_COMPONENT',
    'rel:ADMINISTERS', 'rel:RESULT_FOR_ARM', 'rel:RESULT_FOR', 'rel:STATED_IN',
    'rel:HAS_EVIDENCE', 'rel:HAS_LOCATOR', 'rel:HAS_SNAPSHOT', 'rel:HAS_VARIANT', 'rel:REPORTS_ON',
    'rule:identity-rules', 'rule:evidence-path', 'rule:temporal-rules', 'rule:ingestion-rules'
)
$tasks = 'ingest-product-label,ingest-study-publication,trace-answer-to-source'
$question = 'From the studied Basis formulation, find the comparator and the original evidence for Jensen panels 3A, 3B and 4D.'
Push-Location $root
try {
    $null = New-Item -ItemType Directory -Force -Path (Split-Path $output)
    node packages/schema-workspace/dist/cli.js context --tasks $tasks --cards ($cards -join ',') --intent $question --expect-release $pin.schemaReleaseDigest --out $output | Out-Null
    if ($LASTEXITCODE -ne 0) { throw 'Schema context generation failed.' }
    $context = Get-Content -LiteralPath $output -Raw | ConvertFrom-Json
    if ($context.unresolved.Count -or $context.omissions.Count) { throw 'Inspect unresolved or omitted cards in the context.' }
    if ($context.release.schemaReleaseDigest -ne $pin.schemaReleaseDigest) { throw 'Pin and workspace release differ.' }
    [pscustomobject]@{
        release = $context.release.releaseId
        fingerprint = $context.release.workspaceFingerprint
        contextId = $context.contextId
        selectedCards = $context.selected.Count
        modules = $context.scope.modules -join ', '
        manifest = $output
    }
} finally { Pop-Location }
