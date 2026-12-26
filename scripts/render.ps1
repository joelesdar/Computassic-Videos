param(
    [Parameter(Mandatory = $true)]
    [string]$SceneFile,

    [Parameter(Mandatory = $true)]
    [string]$SceneName,

    [switch]$Medium,
    [switch]$Production
)

$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
Push-Location $RepoRoot

try {
    if (-not (Test-Path $SceneFile)) {
        throw "Scene file not found: $SceneFile"
    }

    $ModuleName = [System.IO.Path]::GetFileNameWithoutExtension($SceneFile)

    if ($Production) {
        $QualityFlags = @("-qh", "--fps", "60", "-r", "1920,1080")
        $QualityDir = "1080p60"
        $OutDir = "output\production"
        $ProfileLabel = "production"
    } elseif ($Medium) {
        $QualityFlags = @("-qm", "--fps", "30", "-r", "1280,720")
        $QualityDir = "720p30"
        $OutDir = "output\preview"
        $ProfileLabel = "medium"
    } else {
        $QualityFlags = @("-ql", "--fps", "15", "-r", "854,480")
        $QualityDir = "480p15"
        $OutDir = "output\preview"
        $ProfileLabel = "preview"
    }

    $MediaDir = Join-Path $RepoRoot "output\_manim"
    New-Item -ItemType Directory -Force -Path $OutDir, $MediaDir | Out-Null

    Write-Host "Rendering $SceneName from $SceneFile ($ProfileLabel)..."
    & uv run manim render `
        --config_file (Join-Path $RepoRoot "manim.cfg") `
        --media_dir $MediaDir `
        @QualityFlags `
        $SceneFile `
        $SceneName

    if ($LASTEXITCODE -ne 0) {
        throw "Manim exited with code $LASTEXITCODE"
    }

    $SrcMp4 = Join-Path $MediaDir "videos\$ModuleName\$QualityDir\$SceneName.mp4"
    $DestMp4 = Join-Path $RepoRoot "$OutDir\$SceneName.mp4"

    if (Test-Path $SrcMp4) {
        Copy-Item -Force $SrcMp4 $DestMp4
        Write-Host "Saved: $DestMp4"
    } else {
        $Found = Get-ChildItem -Path (Join-Path $MediaDir "videos\$ModuleName") -Filter "$SceneName.mp4" -Recurse -ErrorAction SilentlyContinue |
            Sort-Object LastWriteTime -Descending |
            Select-Object -First 1
        if ($Found) {
            Copy-Item -Force $Found.FullName $DestMp4
            Write-Host "Saved: $DestMp4"
        } else {
            throw "Render finished, but could not locate $SceneName.mp4 inside output\_manim\"
        }
    }
}
finally {
    Pop-Location
}
