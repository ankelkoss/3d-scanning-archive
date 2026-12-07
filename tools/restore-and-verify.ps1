# Проверяет скачанные из Releases файлы по SHA-256 и склеивает разделённые на части.
# Понимает все форматы архива: *.manifest.json, *.parts.sha256 + *.metadata.txt, *.sha256.
# Ничего не удаляет и не перезаписывает уже существующие файлы.
#
#   powershell -ExecutionPolicy Bypass -File restore-and-verify.ps1 -Dir C:\путь\к\скачанному
param([Parameter(Mandatory = $true)][string]$Dir)

$ErrorActionPreference = 'Stop'
$Dir = (Resolve-Path -LiteralPath $Dir).Path
$jobs = @{}   # имя результата -> @{ Sha; Parts (список имён); PartSha (имя -> sha) }

function Get-Sha([string]$Path) {
    (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLower()
}
function Read-Text([string]$Path) {
    [IO.File]::ReadAllText($Path, [Text.Encoding]::UTF8)
}

foreach ($f in Get-ChildItem -LiteralPath $Dir -File) {
    $n = $f.Name
    if ($n.EndsWith('.manifest.json')) {
        $out = $n.Substring(0, $n.Length - '.manifest.json'.Length)
        $j = Read-Text $f.FullName | ConvertFrom-Json
        $partSha = @{}
        foreach ($p in $j.parts) { $partSha[$p.name] = "$($p.sha256)".ToLower() }
        $jobs[$out] = @{ Sha = "$($j.original_sha256)".ToLower(); Parts = @($j.parts | ForEach-Object { $_.name }); PartSha = $partSha }
    }
    elseif ($n.EndsWith('.parts.sha256')) {
        $out = $n.Substring(0, $n.Length - '.parts.sha256'.Length)
        $partSha = @{}
        $names = @()
        foreach ($line in (Read-Text $f.FullName) -split "`n") {
            if ($line -match '^\s*([0-9a-fA-F]{64})\s+\*?(.+?)\s*$') {
                $name = Split-Path $Matches[2] -Leaf
                $partSha[$name] = $Matches[1].ToLower()
                $names += $name
            }
        }
        $sha = ''
        foreach ($side in "$out.metadata.txt", "$out.RESTORE.md") {
            $sp = Join-Path $Dir $side
            if (-not $sha -and (Test-Path -LiteralPath $sp)) {
                if ((Read-Text $sp) -match '(?i)sha-?256[^0-9a-f]{0,6}([0-9a-f]{64})') { $sha = $Matches[1].ToLower() }
            }
        }
        if (-not $jobs.ContainsKey($out)) { $jobs[$out] = @{ Sha = $sha; Parts = @($names | Sort-Object); PartSha = $partSha } }
    }
}
foreach ($f in Get-ChildItem -LiteralPath $Dir -File) {
    $n = $f.Name
    if ($n.EndsWith('.sha256') -and -not $n.EndsWith('.parts.sha256')) {
        $out = $n.Substring(0, $n.Length - '.sha256'.Length)
        if (-not $jobs.ContainsKey($out) -and (Read-Text $f.FullName) -match '([0-9a-fA-F]{64})') {
            $jobs[$out] = @{ Sha = $Matches[1].ToLower(); Parts = @($out); PartSha = @{} }
        }
    }
    elseif ($n.EndsWith('.metadata.txt')) {
        $out = $n.Substring(0, $n.Length - '.metadata.txt'.Length)
        if (-not $jobs.ContainsKey($out) -and -not (Test-Path -LiteralPath (Join-Path $Dir "$out.parts.sha256")) `
                -and (Read-Text $f.FullName) -match '(?im)^sha256=([0-9a-f]{64})') {
            $jobs[$out] = @{ Sha = $Matches[1].ToLower(); Parts = @($out); PartSha = @{} }
        }
    }
}

if ($jobs.Count -eq 0) {
    Write-Host "В папке нет файлов с контрольными суммами: скачайте их вместе с данными."
    exit 2
}

$problems = 0
foreach ($out in ($jobs.Keys | Sort-Object)) {
    $job = $jobs[$out]
    $target = Join-Path $Dir $out
    if (-not $job.Sha) { Write-Host "НЕТ SHA    $out (нет эталонной суммы)"; $problems++; continue }

    if (-not (Test-Path -LiteralPath $target)) {
        $missing = @($job.Parts | Where-Object { -not (Test-Path -LiteralPath (Join-Path $Dir $_)) })
        if ($missing.Count -gt 0) { Write-Host "НЕ СКАЧАНО $out : не хватает $($missing -join ', ')"; $problems++; continue }

        $badPart = $null
        foreach ($p in $job.Parts) {
            if ($job.PartSha[$p] -and (Get-Sha (Join-Path $Dir $p)) -ne $job.PartSha[$p]) { $badPart = $p; break }
        }
        if ($badPart) { Write-Host "ПОВРЕЖДЕНА часть $badPart (скачайте её заново)"; $problems++; continue }

        $tmp = "$target.assembling"
        $dst = [IO.File]::Create($tmp)
        try {
            foreach ($p in $job.Parts) {
                $src = [IO.File]::OpenRead((Join-Path $Dir $p))
                try { $src.CopyTo($dst, 4MB) } finally { $src.Dispose() }
            }
        }
        finally { $dst.Dispose() }
        Move-Item -LiteralPath $tmp -Destination $target
        Write-Host "СКЛЕЕН     $out из $($job.Parts.Count) частей"
    }

    if ((Get-Sha $target) -eq $job.Sha) { Write-Host "OK         $out" }
    else { Write-Host "НЕ СОВПАЛА сумма: $out"; $problems++ }
}
Write-Host "Проверено файлов: $($jobs.Count), проблем: $problems"
if ($problems) { exit 1 }
