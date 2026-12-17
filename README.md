# Canal de história — vídeos animados em 2D

Fluxo completo para shorts e vídeos longos de história: roteiro (pelo prompt mestre), narração no ElevenLabs e animação 2D em Python, tudo renderizado localmente.

## O que tem aqui

| Pasta | O que é |
|---|---|
| `skills/fazer-video/` | A skill do Claude Code que conduz o fluxo: `SKILL.md` (instruções), `prompt-roteiros.md` (prompt mestre de roteiros) e `scripts/` |
| `skills/fazer-video/scripts/` | `tts.py` (narração ElevenLabs), `montar.py` (QC e render), `vertical.py` (modelo documentário), `rapido.py` (modelo curiosidade rápida), `palito.py` (boneco palito), `props.py` (objetos), `cenarios.py` (cenários) |
| `skills/felipelucascomia-animacao-2d/` | Motor de animação cutout (licença MIT, ver `LICENSE.txt`) |
| `videos/` | Um vídeo por pasta: roteiro, narração, `video.py` com as cenas, folha de QC e o MP4 final |

## Dois modelos de short
- **Documentário:** título fixo em cima, legenda por frase embaixo, uma cena a cada ~4s. Exemplo: `videos/2026-12-15-jules-rimet-short`.
- **Curiosidade rápida:** tela cheia, um corte a cada 1–2s, legenda de uma palavra. Exemplos: `videos/2026-12-15-jules-rimet-rapido` e `videos/2026-12-15-db-cooper-rapido` (com boneco palito).

## Reinstalar num computador novo
1. Instale Python 3, o ffmpeg (`winget install Gyan.FFmpeg`) e as bibliotecas: `python -m pip install --user pycairo numpy pillow`.
2. Copie as duas pastas de `skills/` para `%USERPROFILE%\.claude\skills\`.
3. Configure a chave do ElevenLabs só no seu computador (nunca neste repositório):
   `[Environment]::SetEnvironmentVariable('ELEVENLABS_API_KEY','COLE_A_CHAVE_AQUI','User')`
4. No Claude Code, diga "vamos fazer um vídeo".

## Atualizar este repositório
Depois de fazer vídeos novos ou mudar a skill, rode nesta pasta:
```powershell
.\sincronizar.ps1 "Novo vídeo sobre ..." -Enviar
```
