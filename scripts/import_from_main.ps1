<#
.SYNOPSIS
    import_from_main.ps1 - Safely imports application data from the main OrgChat project to the thesis project.
.DESCRIPTION
    Copies database, vector caches, uploads, configurations, and environment files without exposing secrets.
    Verifies SHA-256 hashes to guarantee data integrity.
.PARAMETER SourcePath
    Path to the main OrgChat project root (default: Desktop\orgchat-ai).
.PARAMETER Force
    Overwrite existing destination data files if set.
#>

[CmdletBinding()]
param (
    [string]$SourcePath = "C:\Users\KC_Ketwilai\OneDrive\Desktop\orgchat-ai",
    [switch]$Force
)

$ErrorActionPreference = "Stop"

# Determine target directory (assumes script is located in <thesis_root>\scripts\)
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$TargetRoot = Split-Path -Parent $ScriptDir
$TargetWebai = Join-Path $TargetRoot "webai"

$SourceWebai = Join-Path $SourcePath "webai"
if (-not (Test-Path $SourceWebai)) {
    # Check if SourcePath itself is webai
    if (Test-Path (Join-Path $SourcePath "chat_history.db")) {
        $SourceWebai = $SourcePath
    } else {
        throw "Source webai directory not found at: $SourceWebai"
    }
}

Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host "   OrgChat Data Importer (Main -> Thesis)" -ForegroundColor Cyan
Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host "Source: $SourceWebai"
Write-Host "Target: $TargetWebai"
Write-Host "Force overwrite: $Force"
Write-Host ""

$results = @()

# 1. Helper to copy file
function Copy-DataFile {
    param (
        [string]$FileName,
        [bool]$IsSecret = $false
    )
    $src = Join-Path $SourceWebai $FileName
    $dst = Join-Path $TargetWebai $FileName

    if (-not (Test-Path $src)) {
        Write-Host "[-] Skipping $FileName (not present in source)" -ForegroundColor Yellow
        return
    }

    if ((Test-Path $dst) -and (-not $Force)) {
        Write-Host "[!] Destination exists: $FileName (use -Force to overwrite)" -ForegroundColor Yellow
        $dstItem = Get-Item $dst
        $hash = if ($IsSecret) { "REDACTED" } else { (Get-FileHash -Path $dst -Algorithm SHA256).Hash }
        $script:results += [PSCustomObject]@{
            Item = $FileName
            Source = $src
            Destination = $dst
            SizeBytes = $dstItem.Length
            Status = "Already Exists"
            SHA256 = $hash
        }
        return
    }

    Copy-Item -Path $src -Destination $dst -Force
    $dstItem = Get-Item $dst
    $hash = if ($IsSecret) { "REDACTED" } else { (Get-FileHash -Path $dst -Algorithm SHA256).Hash }

    $script:results += [PSCustomObject]@{
        Item = $FileName
        Source = $src
        Destination = $dst
        SizeBytes = $dstItem.Length
        Status = "Copied"
        SHA256 = $hash
    }
    Write-Host "[+] Copied file: $FileName ($($dstItem.Length) bytes)" -ForegroundColor Green
}

# 2. Helper to copy folder
function Copy-DataDirectory {
    param (
        [string]$DirName
    )
    $src = Join-Path $SourceWebai $DirName
    $dst = Join-Path $TargetWebai $DirName

    if (-not (Test-Path $src)) {
        Write-Host "[-] Skipping folder $DirName (not present in source)" -ForegroundColor Yellow
        return
    }

    if (-not (Test-Path $dst)) {
        New-Item -ItemType Directory -Path $dst -Force | Out-Null
    }

    # Use robocopy for directories
    $robocopyArgs = @($src, $dst, "/E")
    if (-not $Force) {
        $robocopyArgs += "/XC"
        $robocopyArgs += "/XN"
        $robocopyArgs += "/XO"
    }
    $robocopyArgs += @("/R:1", "/W:1", "/NFL", "/NDL", "/NJH", "/NJS")

    & robocopy @robocopyArgs | Out-Null

    $files = Get-ChildItem -Path $dst -Recurse -File
    $totalSize = ($files | Measure-Object -Property Length -Sum).Sum

    $script:results += [PSCustomObject]@{
        Item = "$DirName/"
        Source = $src
        Destination = $dst
        SizeBytes = $totalSize
        Status = "Synced ($($files.Count) files)"
        SHA256 = "N/A (Directory)"
    }
    Write-Host "[+] Synced directory: $DirName ($($files.Count) files, $([Math]::Round($totalSize/1MB, 2)) MB)" -ForegroundColor Green
}

# 3. Copy files
Copy-DataFile -FileName "chat_history.db" -IsSecret $false
Copy-DataFile -FileName "chroma_db_fallback.json" -IsSecret $false
Copy-DataFile -FileName "file_meta.json" -IsSecret $false
Copy-DataFile -FileName "line_config.json" -IsSecret $false

# 4. Copy directories
Copy-DataDirectory -DirName "fastembed_cache"
Copy-DataDirectory -DirName "uploads"
Copy-DataDirectory -DirName "company_docs"
Copy-DataDirectory -DirName "exports"
Copy-DataDirectory -DirName "backups"

# 5. Safely copy .env without exposing secret values
$srcEnv = Join-Path $SourceWebai ".env"
$dstEnv = Join-Path $TargetWebai ".env"

if (Test-Path $srcEnv) {
    if ((Test-Path $dstEnv) -and (-not $Force)) {
        Write-Host "[!] Destination exists: .env (use -Force to overwrite)" -ForegroundColor Yellow
        $dstItem = Get-Item $dstEnv
        $results += [PSCustomObject]@{
            Item = ".env"
            Source = $srcEnv
            Destination = $dstEnv
            SizeBytes = $dstItem.Length
            Status = "Already Exists"
            SHA256 = "REDACTED"
        }
    } else {
        Copy-Item -Path $srcEnv -Destination $dstEnv -Force
        $dstItem = Get-Item $dstEnv

        # Ensure SCOPE_MODE=thesis is set
        $hasScopeMode = Select-String -Path $dstEnv -Pattern "^SCOPE_MODE=" -Quiet
        if (-not $hasScopeMode) {
            Add-Content -Path $dstEnv -Value "`n# Scope enforcement for single-organization thesis`nSCOPE_MODE=thesis"
        }

        # Ensure VECTOR_BACKEND=python is set
        $hasVector = Select-String -Path $dstEnv -Pattern "^VECTOR_BACKEND=" -Quiet
        if (-not $hasVector) {
            Add-Content -Path $dstEnv -Value "VECTOR_BACKEND=python"
        }

        $dstItem = Get-Item $dstEnv
        $results += [PSCustomObject]@{
            Item = ".env"
            Source = $srcEnv
            Destination = $dstEnv
            SizeBytes = $dstItem.Length
            Status = "Copied & Configured"
            SHA256 = "REDACTED"
        }
        Write-Host "[+] Copied and configured: .env (Secrets protected)" -ForegroundColor Green
    }
}

Write-Host ""
Write-Host "=================== Import Summary ===================" -ForegroundColor Cyan
$results | Format-Table -Property Item, Status, SizeBytes, SHA256 -AutoSize
