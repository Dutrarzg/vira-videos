# Copia a skill, o motor de animação e os vídeos para este repositório e grava uma versão no Git.
# Uso (no PowerShell, dentro desta pasta):  .\sincronizar.ps1 "mensagem opcional"
# Para também enviar ao GitHub:            .\sincronizar.ps1 "mensagem" -Enviar
param([string]$Mensagem = "Atualiza projeto", [switch]$Enviar)
$ErrorActionPreference = "Stop"
$repo = $PSScriptRoot
$skills = Join-Path $env:USERPROFILE ".claude\skills"
$videos = Join-Path $env:USERPROFILE "Videos\Animacoes"

# /MIR espelha a origem (apaga aqui o que foi apagado lá). /XF e /XD tiram arquivos temporários.
$ex = @("/XF", "_tts_*.json", "_video_mudo.mp4", "*.pyc", "/XD", "__pycache__")
foreach ($s in "fazer-video", "felipelucascomia-animacao-2d") {
    robocopy (Join-Path $skills $s) (Join-Path $repo "skills\$s") /MIR /NFL /NDL /NJH /NJS /NP @ex | Out-Null
}
robocopy $videos (Join-Path $repo "videos") /MIR /NFL /NDL /NJH /NJS /NP @ex | Out-Null

Set-Location $repo
git add -A
git diff --cached --quiet
if ($LASTEXITCODE -ne 0) { git commit -m $Mensagem } else { "Nada mudou desde a última versão." }
if ($Enviar) { git push }
