# Guia de Tradução, Adaptação e Personagens — Melty Blood (2002) PT-BR

Este guia é a referência oficial de tradução, adaptação, glossário, tom de personagens e build do projeto **Melty Blood (2002) PT-BR**, alinhado aos padrões mais recentes da equipe Fate Café / Hanabi Works (**Fate Café React**, **Tsukihime Remake**, **Mahoyo**, **FSN Remastered** e **FHA Remastered**).

---

## 1. Hierarquia de fontes (ordem de prioridade)

1. **Glossário Operacional de Melty Blood** — [GLOSSARIO_MELTY_BLOOD.json](GLOSSARIO_MELTY_BLOOD.json), sincronizado com o glossário central `fate-cafe-react/standards/type-moon/GLOSSARIO_TYPEMOON_OPERACIONAL.json` (versão 22/11/2026) e com `TsukihimeRE-fatecafe/docs/GUIA_TRADUCAO.md`.
2. **Este guia (`workflow/GUIA_TRADUCAO.md`)** — regras de localização, níveis de registro e voz de cada personagem.
3. **Scripts originais em `workflow/_originals_en/`** — referência de estrutura, comandos, blocos e contexto narrativo (sempre corrigindo desvios literais do patch inglês de 2008 quando conflitarem com o padrão Type-Moon PT-BR).

> **Regra de conflito:** se houver conflito entre uma tradução antiga/inglês e o glossário operacional, o glossário vence. Nunca faça troca cega de termo se isso quebrar gênero, artigo, regência ou naturalidade — reescreva a frase inteira quando necessário.

---

## 2. Regras de Localização ("Abrasileiramento com Freio")

Padrão consolidado do **FSN Remastered**, **Tsukihime Remake** e **Mahoyo**: um **português brasileiro vivo, natural e literário**, sem tradutês — mas **sem forçar gíria** onde o personagem ou a cena não comportam.

### Regras obrigatórias

- **Acentuação completa em PT-BR:** o build aplica patch automático no `FONT.FNT` dentro do `data04.p` com suporte nativo a `á à â ã é ê í ó ô õ ú ü ç Á À Â Ã É Ê Í Ó Ô Õ Ú Ü Ç º ª`. Escreva sempre com acentuação correta em UTF-8 (`não`, `você`, `só`, `ação`, `coração`).
- **Regionalismo neutro nacional:** PT-BR fluido (nível de boas dublagens brasileiras). **Evite "tu"** (para não gerar choque de conjugação) e **evite gírias fortemente regionais** (*mermão*, *oxe*, *uai*, *boto fé*).
- **Abrasileiramento com freio:**
  - **Permitido** (*pra*, *pro*, *tá*, *tô*, *cê*, humor solto): apenas para personagens informais/infantis em momentos casuais (Shiki em diálogo leve, Arcueid cotidiana, Miyako, cenas cômicas com Kohaku/Mech-Hisui).
  - **Proibido** forçar gíria em: monólogos introspectivos (*Nasu-language* do Shiki), cenas de terror/pesadelo do TATARI, explicações técnicas de Alquimia/Atlas/Igreja/Vampiros e personagens formais ou solenes (Sion, Akiha, Hisui, Ciel Executora, Nrvnqsr, Noite de Wallachia).
- **Palavrões e xingamentos:** permitidos (*merda*, *droga*, *desgraçado*, *porra* etc.) **somente** quando refletirem à risca a carga de raiva, desespero ou brutalidade da cena original. Nunca suavize cenas cruas, mas nunca injete palavrão gratuito.
- **Diálogos:** sempre entre **aspas duplas** (`" "`). Nunca usar travessão (`—`) para abrir fala nem deixar aspas japonesas (`「」`, `『』`).
- **Onomatopeias e reações abrasileiradas:**
  - suspiro → `Ah...` / `Ai, ai...` (nunca `Sigh`);
  - surpresa (`Eh?!`) → `Hã?!` / `O quê?!`;
  - irritação (`Tch`) → `Tsc`;
  - resmungo (`Hmph`) → `Hunf`;
  - pigarro (`Ahem`) → `Cof, cof`;
  - hesitação (`Uh` / `Um` / `Er`) → `Ér...`, `Hã...`;
  - gritinho (`Kya` / `Eek`) → `Aah!` / `Iiih!`;
  - **zero SFX em inglês** (*Grab*, *Fwump*, *Gulp*).
- **Nomes japoneses completos:** sempre na ordem **Sobrenome Nome** (`Tohno Shiki`, `Tohno Akiha`, `Arima Miyako`, `Yumizuka Satsuki`, `Nanaya Shiki`, `Kishima Kouma`). **Nunca pluralizar sobrenomes** (`os Tohno`, nunca *os Tohnos*).
- **Honoríficos preservados:** manter `-kun`, `-san`, `-chan`, `-sensei`, `-sama`, `Senpai`, `Nii-san`, `Onii-chan` conforme o script (`Tohno-kun`, `Ciel-senpai`, `Nii-san`, `Onii-chan`, `Shiki-sama`, `Shiki-san`, `Akiha-sama`).
- **Maiúsculas, minúsculas e termos proibidos:**
  - `magia` (魔術), `energia mágica` (魔力) e `mago/maga` (魔術師) em **minúscula** no meio da frase; nunca usar *taumaturgia* / *taumaturgo*.
  - `Magia Verdadeira` (魔法), `Feiticeiro(a)` (魔法使い) e `Mistério` (神秘) sempre com **maiúscula**.
  - `Lua` e `Sol` com inicial maiúscula quando se referem aos astros.
  - Conceitos de lore com inicial maiúscula: `Ancestral Original`, `Apóstolo Morto`, `Igreja Sagrada`, `Agência Mortuária`, `Executor`, `Black Key`, `Sétima Escritura`, `Associação dos Magos`, `Instituto Atlas`, `Olhos Místicos`, `Circuito Mágico`, `Campo Limitado`, `Projeção de Fantasia`, `Projeção de Realidade`, `Noite de Wallachia`, `TATARI`.
  - **Andares literais:** `segundo andar`, `terceiro andar` (sem converter para a contagem brasileira).

---

## 3. Níveis de Registro e Tom de Cada Personagem

Nunca uniformize o elenco num único jeito de falar. Use esta escala de registro (**Nível 1 = muito informal/infantil** até **Nível 5 = solene/arcaico/teatral**):

| Personagem | Nível | Registro, personalidade e honoríficos | O que usar / evitar |
| :--- | :---: | :--- | :--- |
| **Tohno Shiki** *(Narração / POV)* | 3 | Prosa reflexiva, sensorial e precisa (*Nasu-language*). Alterna calor cotidiano e terror psicológico. | Ritmo literário, frases curtas e atmosféricas, pausas com reticências e `---`. **Sem gíria na narração séria.** |
| **Tohno Shiki** *(Diálogo)* | 2–3 | Jovem comum, educado, direto e observador. Chama `Ciel-senpai`, `Akiha`, `Arcueid`, `Hisui`, `Kohaku-san`, `Miyako`, `Sion`. | Coloquial leve (`pra`, `tá`, `caramba`) com Arcueid/Miyako/cenas leves; mais contido com Akiha, Ciel e Sion. |
| **Sion Eltnam Atlasia** *(Alquimista)* | 4 | Analítica, lógica, clínica e focada em cálculos/equações. Fala como pesquisadora do `Instituto Atlas`, mas deixa escapar determinação e cansaço humano. | Vocabulário técnico preciso (`equações`, `cálculos`, `Etherlite`, `TATARI`, `probabilidade`). **Sem gírias nem contrações relaxadas** (*tá*, *cê*). |
| **Sion Vampira** *(Impulso / TATARI)* | 4–5 | Fria, cruel, predatória e friamente racional, ou dominada pela sede vampírica. | Tom cortante, implacável e calculista. **Zero coloquialismo.** |
| **Arcueid Brunestud** *(Cotidiano)* | 2 | Espontânea, direta, ingênua, teimosa e expressiva (`Shiki`). | Ritmo ágil, leve, sincero e ocasionalmente infantil. Contrações leves liberadas. |
| **Arcueid Vermelha** *(Warcueid / Ancestral)* | 5 | Régia, implacável, cruel, caprichosa e quase desumana. Encarnação do terror da `Ancestral Original`. | Tom majestoso, cortante, ameaçador e distante. **Zero coloquialismo.** |
| **Ciel** *(Escola / Senpai)* | 3 | Gentil, atenciosa, polida e acolhedora (`Tohno-kun`). | Português limpo, educado e fluido. |
| **Ciel** *(Executora / Agência Mortuária)* | 4 | Fria, disciplinada, severa e profissional (`Tohno-kun`, `Sion Eltnam`). | Frases secas e firmes, jargão eclesiástico (`Igreja Sagrada`, `Agência Mortuária`, `Black Key`, `Sétima Escritura`). **Zero gíria.** |
| **Tohno Akiha** | 4 | Formal, altiva, severa, polidez cortante de chefe da `Família Tohno` (`Nii-san`). Fica desconcertada quando acuada, sem perder a compostura aristocrática. | Vocabulário culto e contido. **Nunca** usa gírias nem contrações relaxadas (*pra*, *tá*, *cê*). |
| **Hisui** | 4–5 | Extremamente formal, serena, lacônica e devotada (`Shiki-sama`, `Akiha-sama`). | Frases curtas, pausadas e impecáveis. Polidez absoluta, sem contrações vulgares. |
| **Kohaku** | 3–4 | Sempre sorridente, cortês, doce e levemente teatral/enigmática (`Shiki-san`, `Akiha-sama`). | Educada com doçura e humor sutil nas entrelinhas (`Fufu...`, `Ora, ora...`). |
| **Mech-Hisui** | 4 *(cômico)* | Robótica, literal, cheia de jargão mecânico/militar e humor absurdo. | Tom de máquina obediente/operacional (`Modo de combate ativado`, `Afirmativo`, `Erro`). |
| **Arima Miyako** | 1–2 | Criança energética, sincera, teimosa, fofa e dedicada ao `Baji Quan` (`Onii-chan`). | Fala infantil natural, empolgada, onomatopeias fofas e coloquialismo leve (*tá*, *pra*, *ehehe*). Sem infantilização artificial exagerada. |
| **Nrvnqsr Chaos** | 5 | Grave, filosófico, predatório, solene e antigo. Trata humanos e magos com superioridade calma e fatalista. | Cadência pesada, vocabulário elevado e levemente arcaico. **Zero gíria.** |
| **Noite de Wallachia** *(Zepia)* | 5 | Teatral, grandiloquente, insano, cínico, culto e poético. Trata o mundo como palco de tragédia e medo coletivo. | Monólogos elaborados, ironia ácida, metáforas teatrais/alquímicas e ritmo dramático intenso. **Zero gíria.** |
| **Michael Roa Valdamjong** *(menções)* | 4–5 | Refinado, cínico e filosoficamente cruel. | Vocabulário culto e irônico. |

---

## 4. Tom por tipo de cena

- **Cotidiano / Cidade de Misaki / Mansão Tohno:** fluidez natural em PT-BR respeitando a hierarquia e honoríficos entre os personagens.
- **Pesadelo / Fenômeno TATARI / Terror psicológico:** preservar pausas, repetições, frases fragmentadas e a atmosfera sufocante do original sem "explicar demais".
- **Alquimia / Igreja / Lore de Vampiros:** rigor absoluto com [GLOSSARIO_MELTY_BLOOD.json](GLOSSARIO_MELTY_BLOOD.json) (`Instituto Atlas`, `Etherlite`, `Ancestral Original`, `Apóstolo Morto`, `Projeção de Fantasia`, `Projeção de Realidade`, `Olhos Místicos de Percepção da Morte`).
- **Combate:** frases curtas, percussivas e de impacto.
- **Humor (Miyako / Kohaku / Mech-Hisui):** timing leve e brasileiro, sem inventar piada fora do contexto original.

---

## 5. Regras técnicas e build

### Onde editar
- Edite os scripts em `workflow/editavel/texto_utf8/` (ou trabalhe em `workflow/editavel_claude/texto_utf8/` e sincronize para `workflow/editavel/texto_utf8/`).

### O que NÃO alterar
- Linhas de comando (`MP`, `MD`, `GB`, `GF`, `FC`, `FS`, `WS`, `BP`, `WI`, `FI`, `EF`, `BI`, `BS`, `BT`, `ED`, `GC`, `GW`, `MS`, `NS`, `RT`, `SE`).
- Linhas de comentário (`//`).
- Linhas contendo somente `\`.
- A quantidade e a ordem dos blocos de texto (o compilador valida contra o template original).
- Arquivos técnicos não narrativos (`BG15_N.TXT`, `BG15INFO_N.TXT`, `BG15S_N.TXT`).

### Quebra de linha e largura
- O recompilador ([melty_text.py](recompilar/_internal/melty_text.py)) usa automaticamente a largura real da janela ativa (`62` caracteres na janela `0` de narração; `50` caracteres nas janelas `1`/`2` de diálogo) e cria linhas extras quando necessário (`auto_extend=True`).
- Mesmo assim, prefira frases claras e concisas para manter o ritmo visual das caixas de diálogo.

### Comandos
Recompilar `workflow/saida/data04.p` (com patch automático de acentos no `FONT.FNT`):

```powershell
.\workflow\recompilar\recompilar-data04.ps1
```

Refazer a base a partir de outro `data04.p`:

```powershell
.\workflow\recompilar\recompilar-data04.ps1 -RefreshFromArchive -ArchivePath .\data04.p
```
