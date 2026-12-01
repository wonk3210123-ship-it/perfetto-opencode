# Instala la skill de Perfetto en OpenCode y verifica el binario.
# Uso:  powershell -ExecutionPolicy Bypass -File install.ps1
$ErrorActionPreference = "Stop"

$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$target = Join-Path $env:USERPROFILE ".config\opencode"
$binDir = Join-Path $target "bin"
$wrapper = Join-Path $binDir "trace_processor"

Write-Host "==> Instalando skill de Perfetto en: $target" -ForegroundColor Cyan
python (Join-Path $here "install.py") --target $target

if (-not (Test-Path $wrapper)) {
    throw "No se encontró el wrapper en $wrapper"
}

Write-Host "==> Verificando trace_processor (descarga el binario la 1a vez)..." -ForegroundColor Cyan
python $wrapper --version

Write-Host ""
Write-Host "Listo. La skill 'perfetto' estara disponible en OpenCode." -ForegroundColor Green
Write-Host "En esta terminal, agrega el wrapper al PATH:" -ForegroundColor Yellow
Write-Host "  `$env:PATH = `"$binDir;`$env:PATH`""
Write-Host ""
Write-Host "Para dejarlo permanente (usuario), ejecuta:" -ForegroundColor Yellow
Write-Host "  [Environment]::SetEnvironmentVariable('Path', `"$binDir;`" + [Environment]::GetEnvironmentVariable('Path','User'), 'User')"
