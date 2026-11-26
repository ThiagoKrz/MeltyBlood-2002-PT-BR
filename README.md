# Melty Blood (2002) — Tradução PT-BR

Projeto de tradução e localização para Português Brasileiro (**PT-BR**) de **Melty Blood (2002)**, alinhado ao padrão editorial e ao glossário operacional Type-Moon da equipe **Fate Café / Hanabi Works** (sincronizado com *Tsukihime Remake*, *Mahoyo*, *Fate/stay night Remastered* e *Fate/hollow ataraxia Remastered*).

## Status do Projeto

- **Scripts do Modo História (Lotes 1–7):** **59 / 59 arquivos — 100% concluído** (`5.136` blocos validados, `12.021` caracteres acentuados no `data04.p`, `0` erros e `0` glifos ausentes).
- **Fonte acentuada nativa (`FONT.FNT`):** suporte completo a **28 caracteres PT-BR** (`á à â ã é ê í ó ô õ ú ü ç Á À Â Ã É Ê Í Ó Ô Õ Ú Ü Ç º ª`) injetados *in-place* no `FONT.FNT` dentro do `data04.p` — **sem alterar o `mb.exe`**, sem fonte externa e sem Daisuki/hooks.
- **Imagens e UI (Lote 8):** **40 imagens `.EX3` traduzidas** (todas as 22 telas de título de capítulo `BG77`–`BG98` + `WARNING` com logo do Fate Café, `NOVEL_OPT_M`, `TITLE`/`_M`, `OPTION`/`_M`, `PAUSE`/`_M`, `NOR_MODE_MES`/`_M`, `DEMO`/`_M`, `SELECT`/`_M`, `WIN_MES`/`_M`, `SEL_WARAKIA_NAME`/`_M`), empacotadas automaticamente no build.

## Como compilar o `data04.p`

Pré-requisito: Python 3.10+ com Pillow (`pip install pillow`).

```powershell
# Recompilar workflow/saida/data04.p (scripts + FONT.FNT acentuado + imagens .EX3)
.\workflow\recompilar\recompilar-data04.ps1

# Auditar integridade dos 59 scripts, comandos, blocos e glifos do FONT.FNT
python .\workflow\recompilar\auditar.py
```

Depois, basta copiar `workflow\saida\data04.p` para a pasta de instalação do **Melty Blood**.

## Estrutura principal

- `workflow/editavel/texto_utf8/` — 59 scripts narrativos traduzidos em UTF-8 com acentos PT-BR (usados no build).
- `workflow/editavel/imagens/` — 40 imagens PT-BR em PNG convertidas automaticamente para `.EX3` (`LLIF`) no build.
- `workflow/recompilar/recompilar-data04.ps1` — script único de compilação do `data04.p`.
- `workflow/recompilar/auditar.py` — auditoria automatizada de integridade e cobertura de glifos.
- `workflow/recompilar/_internal/` — empacotador `.p` (`melty_archive.py`), patcher de fonte (`melty_font.py`), codec `.EX3` (`melty_ex3.py`), compilador de texto (`melty_text.py`) e gerador de imagens (`build_ptbr_images.py`).
- `workflow/GUIA_TRADUCAO.md` — regras de localização, níveis de registro e voz de cada personagem.
- `workflow/GLOSSARIO_MELTY_BLOOD.json` — glossário operacional Type-Moon / Melty Blood.
- `workflow/PLANO_LOTES.md` — divisão e status de todos os lotes do projeto.

## Créditos

- **Jogo original:** TYPE-MOON / Watanabe Productions (French-Bread)
- **Tradução PT-BR, engenharia da fonte, imagens e ferramentas:** Fate Café ([fatecafe.com](https://fatecafe.com))
