---
name: fazer-video
description: "Fluxo completo de vídeo de história animado em 2D e narrado: gera ideias ou pesquisa e escreve o roteiro pelo prompt mestre de história da pessoa, gera a narração no ElevenLabs e renderiza o MP4 no estilo FelipeLucasComIA (cutout). Também quando pedir ideias ou roteiro de vídeo de história. Use SEMPRE que a pessoa disser 'vamos fazer um vídeo', 'faz um vídeo', 'novo vídeo', 'cria um vídeo animado', 'quero um vídeo sobre...', ou mandar um roteiro pedindo vídeo."
---

# Fazer vídeo (roteiro → ElevenLabs → animação 2D → MP4)

Orquestra a skill `felipelucascomia-animacao-2d` (leia o SKILL.md dela para o style bible e as regras: personagens originais, textos na tela em português com acento, QC antes do render).

Caminhos:
- `ANIM` = `~/.claude/skills/felipelucascomia-animacao-2d`
- `FV` = `~/.claude/skills/fazer-video` (esta skill: `scripts/tts.py`, `scripts/montar.py`, `modelo_video.py`)
- Pasta do vídeo: `~/Videos/Animacoes/<AAAA-MM-DD>-<slug-do-tema>/` (crie). Tudo do vídeo fica nela.
- Python: use `C:\Python315\python.exe` (o `python` do PATH pode cair no atalho da Microsoft Store). Antes do ffmpeg, recarregue o PATH: `$env:Path = [Environment]::GetEnvironmentVariable('Path','User') + ';' + [Environment]::GetEnvironmentVariable('Path','Machine')`. Rode os scripts passando caminhos absolutos.

## 1. Briefing (uma única pergunta com AskUserQuestion)
O canal é de **história** (Brasil e mundo). Todo roteiro escrito por você segue **`FV/prompt-roteiros.md`** (o prompt mestre da pessoa). Leia-o inteiro antes de gerar ideias ou escrever. Ele manda sobre tom, pesquisa, estrutura e regras de escrita.

Pergunte de uma vez:
- **Ponto de partida:** "Me dá ideias" (Tarefa 1 do prompt) / "Já tenho um tema" (pula para a Tarefa 3, como o prompt manda) / "Já tenho o roteiro pronto (vou colar)"
- **Subnicho** (só se for gerar ideias; ofereça o último usado se houver memória `subnicho-canal`, senão "História — mista" e 2–3 da lista do prompt)
- **Formato:** Short 60–90s em 9:16 vertical / Longo 8–12min em 16:9 / Os dois.
- **Modelo visual** (só para short): "Documentário" (modelo 1: título fixo em cima, legenda por frase embaixo, ~1 cena a cada 4s) / "Curiosidade rápida" (modelo 2, estilo canais tipo Ricks Clips: tela cheia, corte a cada 1–2s, legenda de UMA palavra no meio da tela). O longo usa sempre o modelo 1 em 16:9.
- **Voz:** "Mesma voz do último vídeo" (se houver memória `voz-elevenlabs`) / "Quero escolher"

## 1b. Ideias, pesquisa e roteiro (seguindo o prompt mestre)
- **Ideias (Tarefa 1):** entregue o número pedido (padrão 10) com os 7 itens de cada uma + as 3 recomendadas. Use WebSearch para checar fontes e links. **Pare e espere a escolha.** Salve o subnicho em memória `subnicho-canal`.
- **Pesquisa (Tarefa 2):** pesquise com WebSearch nas fontes indicadas pelo prompt. Nada de citação, diálogo, número ou detalhe inventado. Mesmo quando a pessoa já dá o tema, nunca afirme algo que você não consiga sustentar.
- **Roteiro (Tarefa 3):** entregue os 5 itens de "O que entregar" (título, roteiro, palavras/duração, incertezas, fontes). **Peça aprovação antes de gerar a narração** (gasta créditos no ElevenLabs). Pedidos de ajuste seguem a "Regra de revisão".

Arquivos na pasta do vídeo (uma pasta por vídeo; em "os dois", uma pasta `-short` e outra `-longo`):
- `roteiro_completo.md`: tudo o que você entregou (título, títulos de seção, notas, fontes, thumbnail).
- `roteiro.txt`: **só a narração falada**, que é o que vai para o ElevenLabs. Short = um parágrafo só (como o prompt pede). Longo = um parágrafo por linha, **sem** títulos de seção, notas ou fontes. Números por extenso.

## 2. Narração (ElevenLabs)
- Escolher voz: `python FV/scripts/tts.py --vozes` lista as vozes da conta. Mostre as 4–6 mais adequadas em PT-BR e deixe a pessoa escolher. Guarde a escolhida numa memória `voz-elevenlabs` (voice_id + nome) para os próximos vídeos.
- Gerar: `python FV/scripts/tts.py <pasta>/roteiro.txt --voz <voice_id> [--velocidade 0.9]` → `narracao.mp3` + `timing.json` (lista única de frases com t0/t1) + `palavras.json` (tempo de cada palavra, usado pelo modelo 2).
- Se sair `ERRO_CHAVE`: a chave não está configurada. Diga à pessoa para rodar no PowerShell (com a chave dela; nunca peça a chave no chat nem a digite você):
  `[Environment]::SetEnvironmentVariable('ELEVENLABS_API_KEY','COLE_A_CHAVE_AQUI','User')`
  O script lê do registro, então funciona sem reiniciar.
- Se sair `ERRO_API 401`: chave inválida. `402`/quota: sem créditos. Avise e pare.

## 3. Cenas (`<pasta>/video.py`)
- Leia `timing.json` e planeje 1 cena a cada 1–2 frases (3–8s cada). Para cada cena: set, mood, personagens/pose/expressão, overlays com tempos dentro da cena (`lt` em segundos desde o início da cena), alinhados ao que é dito.
- Copie `FV/modelo_video.py` para `<pasta>/video.py` e escreva `shots()`. Use como referência de sintaxe `ANIM/examples/money_explainer.py` (part1/part2) e as funções de `ANIM/scripts/engine.py`.
- Elenco disponível (`CAST`): you, mom, dad, boss, rich, hero, friend1, friend2, boone, ruth, pip, sheriff, kid, worker. Poses: idle, hips, cross, point, shrug, think, wave, up, sad, hold, present. Expressões: neutral, happy, worried, angry, sly, think, sad, shock. Sets: apt, night, office, street, stage, dinner, plain, roof. Moods: dusk, night, day, gold.
- Para um personagem novo, adicione ao `CAST` dentro do video.py (`CAST['nome'] = dict(...)`), nunca edite o engine.
- Todo texto na tela em PT-BR com acentos. Fale do jeito da narração. Nada de personagens de jogos/filmes.
- **Regras de história na tela** (o vídeo segue o mesmo rigor do roteiro):
  - Balão de fala (`speech`) só com citação documentada que está no roteiro. Nunca invente falas para personagens históricos. Para mostrar o que alguém fez, use pose, gesto, `tag`, `caption` ou `card`.
  - Tags de ano e lugar (`tag(..., "1904", "Rio de Janeiro")`) e números na tela batendo com o roteiro (na tela, números podem ser em algarismos).
  - Pessoas reais aparecem como personagens genéricos de época (roupa, chapéu e cores do período), nomeados com `tag`. Não tente retratar o rosto de alguém.
  - Sem `stamp` debochado, piada ou expressão caricata em temas de violência, escravidão, expulsões ou desastres. Use `plain` escuro, `caption` e mood `night`, com seriedade.
  - Para fato contestado, deixe claro na tela também ("segundo jornais da época", "versão contestada").
- **Para 9:16 (shorts):** NÃO use `FORMATO=9:16`. Use o layout de `FV/scripts/vertical.py`: no video.py, `from vertical import make_render`, `OUT = (1080, 1920)` e `render = make_render(titulo="TÍTULO CURTO", frases=TIM[0])`. A cena horizontal é ampliada 1.2x e recortada no centro, com título fixo em cima e legenda automática embaixo (blocos de até 8 palavras). **Área visível do mundo: x 510–1410, y 0–1080.** Personagens entre x 680 e 1250; tags com largura ~300 devem ficar entre x 680 e 1240. Evite `caption` (usa largura 1400); prefira `tag`, `bigword`, `arrow_label`. Referência completa: `~/Videos/Animacoes/2026-12-15-jules-rimet-short/video.py` (taça, vitrine, cofre, prédio, cadinho, `dividir()` para frases longas, `dur()` para tempos proporcionais).
- **MODELO 2 — curiosidade rápida** (`FV/scripts/rapido.py`; referência completa: `~/Videos/Animacoes/2026-12-15-jules-rimet-rapido/video.py`):
  - No video.py: `from money_explainer import *`, `from rapido import *`, `from props import *`, `registrar_elenco()`, `OUT = (1080, 1920)`, `render = make_render_rapido(os.path.dirname(os.path.abspath(__file__)))`.
  - Cortes com `Corte(t0, t1, bg, chars, ov, fx=960, zoom=(a, b), focus=(x, y), whoosh=False)`; tempos vêm de `partes(i, n)` (divide a frase i em n cortes). **Meta: um corte a cada 1,3–2s** (~35–45 cortes por minuto). Ponha `whoosh=True` só no primeiro corte de cada frase (som de transição).
  - Tela cheia: em cada corte o visível é **x fx±304, y 0–1080** do mundo (escala 1,78). Um ou dois personagens por corte, grandes (escala 1.1–1.35). Varie: plano aberto → close (zoom 1.15–1.5 com `focus` no rosto/objeto) → objeto isolado em fundo `plain` → texto grande (`bigword`/`stamp`).
  - A legenda (uma palavra por vez, branca com contorno preto) fica no meio da tela, em y≈664 do mundo: deixe essa faixa sem texto. Tags e bigwords no topo (y 110–260) ou embaixo (y 900–1000).
  - Precisa de `palavras.json` (o tts.py gera junto com a narração, com o tempo de cada palavra).
  - Roteiro: o prompt mestre continua valendo (fatos, fontes, sem inventar). No modelo 2 o tom é de quem conta um caso curioso: título "Por que..." / "O/A ... que ...", gancho na primeira frase, frases curtas, uma reviravolta, explicação no fim.
  - **Boneco palito** (`FV/scripts/palito.py`, personagem original do canal; referência: `~/Videos/Animacoes/demo-boneco-palito/video.py`): `from palito import B, ativar_palito`, chame `ativar_palito()` e use `B(estilo, x, s, pose, expr, g, e, talk, anda, flip, item)` no lugar de `C(...)` dentro de `chars`. Pés em y=1035, altura ~520*s (use s 1.1–1.5). `estilo` = dict com `chapeu` (bone, gorro, cartola, chef, policia, capacete, coroa, fedora), `cabelo` (curto, longo, coque), `cor_cabelo`, `bigode`, `roupa=(tipo, cor)` (camisa, terno, vestido, jaleco, uniforme), `gravata`; vazio = palito puro. Poses: idle, up, point, wave, shrug, hips, cross, think, hold, present, sad, run, facepalm. Expressões: neutral, happy, angry, worried, sad, shock, sly, think. `talk=[(t0,t1)]` mexe a boca, `anda=px/s` faz caminhar, `item=lambda c, lt: ...` desenha um objeto na mão. Pisca e respira sozinho. Pode misturar com o elenco cutout, mas prefira um estilo por vídeo.
  - Cenários extras em `FV/scripts/cenarios.py` (`from cenarios import registrar_cenarios; registrar_cenarios()`): `cabine` (dentro do avião), `ceu` (mood, `chao=True` põe mata embaixo), `aeroporto`, `rio` (beira de rio com areia), `floresta`. Referência de uso: `~/Videos/Animacoes/2026-12-15-db-cooper-rapido/video.py`.
  - Nesse video.py tem um `bigword` que diminui a fonte sozinho para caber nos 608 px visíveis. Copie esse trecho, porque palavras grandes cortavam nas bordas.
  - Objetos reaproveitáveis em `FV/scripts/props.py`: também `aviao` (com escada traseira e trava), `maleta` (aberta/fechada), `bilhete`, `paraquedas_mochila`, `paraquedas_aberto`, `nota`/`notas_voando`, `jornal`, `quadro_suspeitos`, `mapa_seta`. Boneco palito aceita `oculos=True` no estilo.
  - Objetos reaproveitáveis em `FV/scripts/props.py` (taça, vitrine, cofre, pé de cabra, prédio, cadinho, contador de ano, elenco extra de época). Acrescente objetos novos lá quando forem úteis para outros vídeos.
- Ritmo das vozes (medido): Lucas ~3,6 palavras/s na velocidade 1.0; Will ~2,1 palavras/s na 1.0 e ~2,75 na 1.2 (o máximo do ElevenLabs). Antes de gerar, estime a duração com o ritmo da voz escolhida e ajuste o tamanho do roteiro, para não pagar duas vezes.
- Velocidade da voz: o Lucas na velocidade 1.0 fala ~3,6 palavras/s. Para short de 60–90s, gere com `--velocidade 0.9` ou mire ~230–300 palavras.
- Tempos dos overlays: use frações de `dur(i)` (duração da frase no timing.json) em vez de segundos fixos, assim as cenas se ajustam quando a narração real substituir o timing estimado.
- Sem a chave do ElevenLabs ainda: dá para adiantar tudo com um timing estimado (~2,45 palavras/s, mesmas regras de divisão de frases do tts.py) e fazer o QC. Ao gerar a narração, o timing.json é sobrescrito e as cenas se reajustam sozinhas; rode o QC de novo antes do render final.

## 4. QC e render
1. `python FV/scripts/montar.py <pasta> qc` → `<pasta>/qc.jpg`. **Abra com Read e olhe.** Corrija sobreposições, textos cortados, overlays em cima do rosto. Repita até ficar limpo.
2. `python FV/scripts/montar.py <pasta> full` (rode em background se o vídeo passar de ~40s; leva ~2–3s de render por segundo de vídeo, então um longo de 10min leva ~25–30min) → `<pasta>/<nome-da-pasta>.mp4` com narração + efeitos sonoros + loudnorm -14 LUFS.
3. Entregue com SendUserFile (`display: render`) e legenda de uma linha: resolução, duração, voz usada. Diga onde a pasta está.

## Regras
- Uma pergunta de briefing, uma aprovação de roteiro, e depois vá até o fim sem pedir confirmação de cada passo.
- Nunca peça, mostre ou grave a chave do ElevenLabs.
- Se algo falhar, mostre o erro em uma linha e o que precisa da pessoa.
