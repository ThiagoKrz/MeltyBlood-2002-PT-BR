# Plano de Lotes — Tradução Melty Blood (2002) PT-BR

Referências obrigatórias para todos os lotes:
- [GUIA_TRADUCAO.md](GUIA_TRADUCAO.md)
- [GLOSSARIO_MELTY_BLOOD.json](GLOSSARIO_MELTY_BLOOD.json)

---

## Lotes de Scripts (59 arquivos narrativos — 5.136 blocos)

| Lote | Arquivos | Qtd. Arquivos | Blocos | Status |
| :--- | :--- | :---: | :---: | :--- |
| **Lote 1** | `00.TXT`, `01.TXT`, `02.TXT`, `03.TXT` | 4 | 977 | **Concluído (100%)** |
| **Lote 2** | `04.TXT`, `05A.TXT`, `05B.TXT` | 3 | 725 | **Concluído (100%)** |
| **Lote 3** | `06.TXT`, `06_G.TXT`, `07A.TXT`, `07B.TXT` | 4 | 621 | **Concluído (100%)** |
| **Lote 4** | `08A_1.TXT`–`08B_G.TXT`, `09A.TXT`–`09B_G.TXT` | 12 | 555 | **Concluído (100%)** |
| **Lote 5** | `10_1.TXT`–`10_3_G.TXT`, `11_1.TXT`–`11_4.TXT` | 13 | 881 | **Concluído (100%)** |
| **Lote 6** | `12_1.TXT`–`12_2.TXT`, `13A_1.TXT`–`13B_2.TXT` | 11 | 922 | Pendente |
| **Lote 7** | `14A_1.TXT`–`14B_2.TXT`, `15_1.TXT`–`15_4.TXT` | 12 | 455 | Pendente |
| **Subtotal Scripts** | **Todos os 59 scripts narrativos** | **59** | **5.136** | **3.759 / 5.136 (73,19%)** |

*(Os 3 arquivos `BG15_N.TXT`, `BG15INFO_N.TXT` e `BG15S_N.TXT` são arquivos técnicos de parâmetro/cenário e não entram na tradução narrativa.)*

---

## Lote Final — Imagens & UI (`.EX3` dentro do `data04.p`)

O `data04.p` contém **107 arquivos `.EX3`** (incluindo pares imagem + máscara `_M.EX3`), que são exatamente os gráficos já modificados pelo patch inglês. No **Lote 8**, faremos a conversão `.EX3` ↔ `.PNG`, triagem das imagens com texto e tradução visual:

| Sublote | Arquivos `.EX3` | Qtd. | Descrição |
| :--- | :--- | :---: | :--- |
| **8A — Menus & Sistema** | `WARNING`, `TITLE`/`_M`, `OPTION`/`_M`, `NOVEL_OPT_M`, `PAUSE`/`_M`, `NOR_MODE_MES`/`_M`, `DEMO`/`_M`, `WATA_LOGO` | 14 | Aviso inicial, tela título, opções, pausa e mensagens de modo |
| **8B — Seleção & Combate** | `SELECT`/`_M`, `ST_SEL`/`_M`, `SE_SEL`/`_M`, `ST_SELEVT_2`/`_M`, `SEL_KOHAKU_NAME`, `SEL_WARAKIA_NAME`/`_M`, `GAUGE`/`_M`, `COMBO_02`/`_M`, `WIN_MES`/`_M` | 17 | Telas de seleção, nomes, HUD e frases de vitória (`WIN_MES`) |
| **8C — Textos do Modo História** | `BG77.EX3`–`BG98.EX3` | 22 | Intertítulos e imagens de texto do Modo História (3–8 KB cada) |
| **8D — Créditos / Finais** | `TRUE_ED00`–`06` + `TRUE_ED00A`–`06A` | 14 | Telas e textos do Final Verdadeiro |
| **8E — Triagem de CGs/Fundos** | `BG33`–`BG76`, `BG126`–`BG135`, `BG15*`, `FACE07_02`/`_M`, `WARAKIA_FACE`/`_M`, `DBGFNT` | 40 | Conferir quais possuem texto embutido e traduzir apenas as necessárias |

### Fluxo por lote
1. Traduzir / revisar todos os arquivos do lote em `workflow/editavel_claude/texto_utf8/` seguindo o guia e o glossário.
2. Sincronizar para `workflow/editavel/texto_utf8/`.
3. Rodar `.\workflow\recompilar\recompilar-data04.ps1`, validar 0 erros / 0 glifos ausentes e copiar `workflow/saida/data04.p` para `MeltyBlood+English Patch\data04.p`.
