# Plano de Localização de Imagens — Melty Blood (2002) PT-BR (Lote 8)

Este documento reúne o levantamento completo das imagens traduzíveis do `data04.p` (`.EX3`), **sugestões de fontes** por categoria visual e a **tabela completa de termos EN → PT-BR** para aprovação antes da finalização visual.

> **Onde ver as imagens originais extraídas:** `workflow/imagens_para_traduzir/` (`8A_menus_sistema`, `8B_selecao_combate`, `8C_historia_textos`, `8D_finais_creditos`).
> **Onde entram as imagens finais do build:** `workflow/editavel/imagens/<NOME>.png` (o `recompilar-data04.ps1` converte automaticamente `.png` → `.EX3` `LLIF` mantendo o cabeçalho original).

---

## 1. Sugestões de Fontes por Categoria

| Categoria | Imagens | Estilo original (2002) | Fontes sugeridas (Windows / Gratuitas) |
| :--- | :--- | :--- | :--- |
| **Telas de Capítulo** | `BG77`–`BG98` | Sans-serif condensada alta, traço fino, branco no preto (ou preto no branco em `BG91`/`BG98`) | **Arial Narrow** (nativa Windows), **Barlow Condensed** ou **Oswald Light/Regular** *(+ itálico em `BG83` e negrito itálico em `BG90`)* |
| **Telas Serifadas / Novel** | `WARNING`, `NOVEL_OPT_M`, `PAUSE`, `NOR_MODE_MES`, `DEMO`, `SELECT` (`NOW LOADING`) | Serifada clássica estilo `MS Mincho` / `Times` | **Georgia** ou **Times New Roman** (nativas), **EB Garamond** ou **Cormorant Garamond** (mais próximas da estética Type-Moon) |
| **Menus com Sombra / Itálico** | `OPTION`, descrições do `TITLE`, `WIN_MES` | Negrito itálico com sombra forte (`drop shadow` preto) | **Times New Roman Bold Italic** / **Georgia Bold Italic** para `OPTION`/`WIN_MES`; **Arial Narrow Bold** para descrições curtas do `TITLE` |
| **Botões Clássicos / HUD de Luta** | `TITLE` (coluna esquerda), `COMBO_02`, `GAUGE`, `ST_SEL`, `SE_SEL` | Estética clássica de *fighting game* | **Recomendação:** manter em inglês (`STORY MODE`, `ARCADE MODE`, `VS MODE`, `CRITICAL HIT!`, `COUNTER`, `GUARD CRASH!`, `STAGE SELECT`) |

---

## 2. O que traduzir — Sublote 8A (Menus & Sistema)

### `WARNING.EX3` (640×480, sem máscara)
- `Warning` → **`Aviso`**
- 4 tópicos de aviso legal + créditos (`Watanabe Productions`, `TYPE-MOON`, `mirror moon`, `Tradução PT-BR — Fate Café`).

### `TITLE.EX3` + `TITLE_M.EX3` (512×512)
- **Manter em inglês (coluna esquerda + logo):** `MELTY BLOOD`, `STORY MODE`, `ARCADE MODE`, `VS MODE`, `TRAINING MODE`, `OPTIONS`, `EXIT GAME`, `VS HUMAN`, `VS COM`, `REPLAY`, `START`, `CONTINUE`. *(Opcional: traduzir também os botões se preferir 100% PT-BR.)*
- **Traduzir (descrições à direita + rótulo):**
  - `Information` → **`Informação`**
  - `A single player mode; the main scenario.` → **`Modo para um jogador; a história principal.`**
  - `Mode where you fight computer opponents one after another.` → **`Lute contra oponentes controlados pelo PC.`**
  - `Fight human or computer opponents; you can record "Replays" here.` → **`Lute contra humanos ou PC; grave "Replays".`**
  - `Mode where you can practice controlling the various characters.` → **`Pratique golpes e combos com os personagens.`**
  - `Change game settings.` → **`Altere as configurações do jogo.`**
  - `This will end the game and return you to the OS.` → **`Encerra o jogo e volta ao sistema.`**
  - `To close the game, please press the button again.` → **`Para sair do jogo, pressione novamente.`**
  - `Fight against a human opponent.` → **`Lute contra um oponente humano.`**
  - `Fight against a computer opponent.` → **`Lute contra um oponente controlado pelo PC.`**
  - `Playback "Replays" you have recorded.` → **`Assista aos "Replays" que você gravou.`**

### `NOVEL_OPT_M.EX3` (512×512, menu de pausa/Game Over do Modo História)
- `Skip to the next fight` → **`Pular para a próxima luta`**
- `Stop playing` → **`Parar de jogar`**
- `Return to the Title Screen` → **`Voltar à Tela Título`**
- `You cannot skip unread parts` → **`Não é possível pular trechos não lidos`**
- `Stop the game and return to the Title Screen` → **`Parar o jogo e voltar à Tela Título.`**
- `You can resume the game from the start of this scene` → **`Você pode retomar do início desta cena.`**
- `(After resuming, your save data will be rewritten)` → **`(Ao retomar, seu arquivo de save será sobrescrito)`**
- `Is this okay?` → **`Tudo bem?`**
- `Return to the Title Screen. Is this okay?` → **`Voltar à Tela Título. Tudo bem?`**
- `Try again? (Tries left:   )` → **`Tentar novamente? (Restam:   )`**
- `(Execute button will continue, cancel button takes you to Title Screen)` → **`(Confirmar continua; cancelar volta à Tela Título)`**
- `* After continuing, your save data resets` → **`* Ao continuar, seu save será reiniciado`**
- `GAME OVER` → manter **`GAME OVER`**
- `Yes` / `No` → **`Sim`** / **`Não`**

### `PAUSE.EX3` + `PAUSE_M.EX3` (512×512, pausa de combate) — *Pendente aprovação*
- `PAUSE MENU` → **`MENU DE PAUSA`** *(ou manter `PAUSE MENU`)*
- `(1P PAUSE)` / `(2P PAUSE)` → **`(PAUSA 1P)`** / **`(PAUSA 2P)`**
- `CONTINUE` → **`CONTINUAR`**
- `VIEW SCREEN` → **`VER TELA`**
- `RETURN TITLE` → **`TELA TÍTULO`**
- `Return to the Title Screen. Is this OK? (This will end the current game.)` → **`Voltar à Tela Título. Tudo bem? (Isso encerrará a partida atual.)`**
- `Yes` / `No` → **`Sim`** / **`Não`**
- `NEW CHALLENGER` → manter **`NEW CHALLENGER`**

### `OPTION.EX3` + `OPTION_M.EX3` (512×512, menu de opções) — *Pendente aprovação*
- `Options` → **`Opções`** | `Game Environment Settings` → **`Configurações do Jogo`**
- `-Action Part-` → **`-Parte de Ação-`** | `Execute` / `Cancel` / `Yes` / `No` → **`Confirmar`** / **`Cancelar`** / **`Sim`** / **`Não`**
- `Difficulty` → **`Dificuldade`** | `Set the Degree of Difficulty for the game` → **`Define o nível de dificuldade do jogo`**
- `Round Number` → **`Número de Rounds`** | `Set the amount of rounds necessary to win the match` → **`Define quantos rounds são necessários para vencer`**
- `BG Rendering` → **`Render. de Fundo`** | `※Please change this option if the game runs slowly` → **`※Altere esta opção se o jogo rodar lento`**
- `-Novel Part-` → **`-Modo História-`** | `Set the number of continues` → **`Define o número de tentativas (continues)`**
- `Number of Retries` → **`Tentativas`** | `Set the speed of the message display for conversations` → **`Define a velocidade de exibição dos textos`**
- `Message Speed` → **`Veloc. do Texto`** | `Adjust the volume for the BGM or SE` → **`Ajusta o volume da música (BGM) ou efeitos (SE)`**
- `-Adjust Volume-` → **`-Ajustar Volume-`** | `Restore the initial settings for the game. Is this okay?` → **`Restaurar as configurações padrão. Tudo bem?`**
- `BGM` / `SE` → manter **`BGM`** / **`SE`** | `Finished with settings, return to the Title Screen` → **`Concluir ajustes e voltar à Tela Título`**
- `Instant` / `Fast` / `Normal` → **`Instantâneo`** / **`Rápido`** / **`Normal`**
- `Default Settings` → **`Padrão`** | `Normal` / `Simple (Used for Low-Spec Machines)` → **`Normal`** / **`Simples (PCs mais fracos)`**
- `Return to Title` → **`Voltar ao Título`**
- `Total Play Time` → **`Tempo Total`**

### `NOR_MODE_MES.EX3` + `_M` e `DEMO.EX3` + `_M`
- `— PUSH BUTTON TO RETURN TITLE —` → **`— PRESSIONE UM BOTÃO PARA VOLTAR AO TÍTULO —`**
- `DEMONSTRATION` / `PUSH ANY KEY` → **`DEMONSTRAÇÃO`** / **`PRESSIONE QUALQUER TECLA`**

---

## 3. O que traduzir — Sublote 8B (Seleção & Combate)

- **`SELECT.EX3` + `_M`**: traduzir `NOW LOADING Please wait... (Push Button to skip sound)` → **`CARREGANDO Aguarde... (Pressione um botão para pular)`**; opcionalmente `1 Player Side` / `2 Player Side` → **`Lado 1P`** / **`Lado 2P`**.
- **`WIN_MES.EX3` + `_M`**:
  - Traduzir menu pós-luta: `RETURN CHARACTER SELECT` → **`SELEÇÃO DE PERSONAGEM`**, `ONCE AGAIN` → **`JOGAR NOVAMENTE`**, `SAVE REPLAY` → **`SALVAR REPLAY`**, `Try Next Scene...` → **`Próxima Cena...`**.
  - Alinhar nomes ao glossário: `Akiha Tohno` → **`Tohno Akiha`**, `Shiki Tohno` → **`Tohno Shiki`**, `Miyako Arima` → **`Arima Miyako`**, `Shiki Nanaya` → **`Nanaya Shiki`**, `Walachia` → **`Wallachia`**.
- **`SEL_WARAKIA_NAME.EX3` + `_M`** e **`GAUGE.EX3` + `_M`**: alinhar `Walachia` → **`Wallachia`**, `Nero Chaos` → **`Nrvnqsr Chaos`**, `Len` → **`Ren`**, e ordem Sobrenome Nome se desejado.
- **Não mexer:** `COMBO_02`, `ST_SEL`, `SE_SEL`, `ST_SELEVT_2`, `SEL_KOHAKU_NAME`, `WATA_LOGO`.

---

## 4. O que traduzir — Sublote 8C (22 Telas de Capítulo `BG77`–`BG98`)

Os subtítulos em inglês dentro da caixinha inferior existiam em inglês no jogo japonês original — a recomendação é **preservar os subtítulos originais** e traduzir o **título principal após a barra `/`**.

| Arquivo | Título original (EN) | Subtítulo (preservado) | Sugestão PT-BR |
| :--- | :--- | :--- | :--- |
| `BG77` | `1 / Meeting and Return` | `Enter` | **`1 / Encontro e Retorno`** |
| `BG78` | `2 / The Daughter of Atlas` | `Sion Eltnam Atlasia` | **`2 / A Filha de Atlas`** |
| `BG79` | `2 / The Alchemist of Atlas` | `Extra Alchemist` | **`2 / A Alquimista de Atlas`** |
| `BG80` | `3 / Fierce Heat, With Scattered Lies` | `Alice's anxiety` | **`3 / Calor Intenso, Mentiras Espalhadas`** |
| `BG81` | `3 / Cry Out, You Flies` | `Alice's insanity` | **`3 / Clamem, Suas Moscas`** |
| `BG82` | `3 / The Battling Ladies` | `Battle princess` | **`3 / As Damas em Batalha`** |
| `BG83` | `3 / What Is This?` *(itálico)* | `dead end love song !` | **`3 / O Que É Isso?`** |
| `BG84` | `4 / Distant Farewell` | `Stardust` | **`4 / Despedida Distante`** |
| `BG85` | `4 / Reminiscient Sin` | `Forget-me-not` | **`4 / Pecado Remanescente`** |
| `BG86` | `4 / If You Call That Name At Night` | `Around and Alone` | **`4 / Se Chamar Esse Nome à Noite`** |
| `BG87` | `4 / The One Named Chaos` | `Sin, you are guilty` | **`4 / Aquele Chamado Caos`** |
| `BG88` | `4 / The One Named Nanaya` | `Sin, I am guilty` | **`4 / Aquele Chamado Nanaya`** |
| `BG89` | `4 / In Shadow Town` | `Electrical Mad Parade` | **`4 / Na Cidade das Sombras`** |
| `BG90` | `4 / Fight On, Our ○○○○ HISUI` *(negrito itálico)* | `M×M×M×M` | **`4 / Avante, Nossa ○○○○ HISUI`** |
| `BG91` | `5 / Hologram Summer, Lord of Lies` *(fundo branco)* | `Night ON THE BLOOD LIAR` | **`5 / Verão Holográfico, Senhor das Mentiras`** |
| `BG92` | `5 / Lord of Lies` | `AGITATOR` | **`5 / Senhor das Mentiras`** |
| `BG93` | `5 / If the Sight Dawns` | `GOODBYE` | **`5 / Se o Amanhecer Despontar`** |
| `BG94` | `5 / Hologram Summer` | `Hologram Summer` | **`5 / Verão Holográfico`** |
| `BG95` | `5 / The Night of Tatari` | `Freaks Channel` | **`5 / A Noite de TATARI`** |
| `BG96` | `5 / Idle Talk Tsukihime` | `Other tale` | **`5 / Conversa Fiada Tsukihime`** |
| `BG97` | `5 / The Strongest Enemy` | `G,` | **`5 / O Inimigo Mais Forte`** |
| `BG98` | `5 / The Truly Strongest Enemy` *(fundo branco)* | `Oh my sister!` | **`5 / O Verdadeiro Inimigo Mais Forte`** |

---

## 5. Sublote 8D — Créditos (`TRUE_ED00`–`06`)

- São as telas de créditos finais (`TYPE-MOON`, `Watanabe Productions` e `mirror moon`).
- **Recomendação:** manter intactas (opcionalmente corrigir `The Night of Walachia` → `The Night of Wallachia` em `TRUE_ED03` e adicionar uma linha/bloco de créditos PT-BR em `TRUE_ED06` se desejado).
