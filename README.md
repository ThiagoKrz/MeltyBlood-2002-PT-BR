# Melty Blood (2002) — Tradução PT-BR

Tradução para português brasileiro do **Melty Blood** original (2002, TYPE-MOON / French-Bread), feita em cima do patch inglês **v2.1 da Mirror Moon**.

O patch substitui só o `data04.p` do jogo: scripts do Modo História traduzidos e `FONT.FNT` modificada com acentos nativos (`á à â ã é ê í ó ô õ ú ü ç º ª`). O `mb.exe` fica intacto e não precisa de fonte externa.

## Status

| Etapa | Situação |
| :--- | :--- |
| Scripts narrativos (59 arquivos, 5.136 blocos) | Todos os blocos têm versão PT-BR (5.132/5.136) |
| Revisão por lotes | Lotes 1–5 revisados (3.759/5.136, ~73%) · Lotes 6–7 pendentes |
| Fonte acentuada (`FONT.FNT`) | Pronta |
| Imagens / UI (`.EX3`, Lote 8) | Extraídas para PNG, tradução pendente |
| Última build | 0 erros, 0 glifos ausentes, comandos e blocos íntegros |

Detalhes por lote em [workflow/PLANO_LOTES.md](workflow/PLANO_LOTES.md).

## Como jogar

1. Tenha o Melty Blood (2002) instalado com o patch inglês v2.1 da Mirror Moon.
2. Faça backup do `data04.p` original na pasta do jogo.
3. Substitua pelo `data04.p` da tradução (baixe pela aba **Releases** ou gere com a build abaixo).

## Como gerar a build

Requisitos: Windows + Python 3.11 ou mais novo no `PATH` (só biblioteca padrão).

```powershell
.\workflow\recompilar\recompilar-data04.ps1
python .\workflow\recompilar\auditar.py
```

O primeiro comando gera `workflow/saida/data04.p` a partir de `workflow/editavel/texto_utf8/`. O segundo audita a saída: blocos, comandos, glifos da fonte e sincronia entre as pastas de edição.

## Estrutura

```
workflow/
├── editavel/texto_utf8/         # scripts PT-BR (UTF-8), fonte da build
├── editavel_claude/texto_utf8/  # cópia de trabalho da tradução (sincronizar com editavel/)
├── _originals_en/               # scripts originais do patch inglês, para referência
├── imagens_para_traduzir/       # .EX3 convertidos para PNG (Lote 8)
├── recompilar/
│   ├── recompilar-data04.ps1    # build
│   ├── auditar.py               # auditoria
│   └── _internal/               # extrator/compilador do .p, scripts, fonte e EX3 + template do data04.p
├── saida/                       # data04.p gerado (ignorado pelo git), validacao.txt, preview da fonte
├── GUIA_TRADUCAO.md             # regras de estilo e técnicas
├── GLOSSARIO_MELTY_BLOOD.json   # termos e nomes padronizados
├── PLANO_LOTES.md               # divisão e progresso dos lotes
└── PROMPT_TRADUCAO_MELTY_BLOOD.txt
```

Mais detalhes técnicos em [workflow/README.md](workflow/README.md).

## Aviso

Projeto de fã, sem fins lucrativos e sem vínculo com TYPE-MOON, French-Bread ou Mirror Moon. O jogo não é distribuído aqui (o repositório só guarda o `data04.p` do patch inglês como template da build); você precisa ter sua própria cópia.

## Créditos

- Tradução PT-BR: Thiago Krauzer
- Patch inglês base: Mirror Moon
- Formato `.p`: [lioncash/ExtractData](https://github.com/lioncash/ExtractData/blob/master/Extract/MeltyBlood.cpp)
