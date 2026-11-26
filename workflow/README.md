# Workflow limpo do `data04.p`

Este workflow foi refeito do zero a partir do `data04.p` limpo extraido do instalador do patch ingles.

Objetivo desta base:

- deixar os `TXT` em UTF-8 para editar
- recompilar para o formato original do jogo
- evitar qualquer dependencia de fonte custom, Daisuki ou build experimental

## Estrutura

- `editavel/texto_utf8`
  - todos os `TXT` extraidos do `data04.p` em UTF-8 (fonte da build)
- `editavel_claude/texto_utf8`
  - copia de trabalho da traducao; deve ficar identica a `editavel/` antes da build
- `_originals_en`
  - scripts originais do patch ingles, para referencia e auditoria
- `recompilar/recompilar-data04.ps1`
  - ferramenta unica para rebuild
- `recompilar/auditar.py`
  - auditoria: sincronia das pastas, blocos, comandos, glifos e progresso
- `recompilar/_internal`
  - `melty_archive.py` (formato `.p`), `melty_text.py` (scripts), `melty_font.py` (`FONT.FNT` acentuada), `melty_ex3.py` (`.EX3` <-> PNG), `melty_workflow.py` (orquestracao) e `data04_template.p`
- `imagens_para_traduzir`
  - `.EX3` com texto convertidos para PNG (Lote 8)
- `saida/data04.p`
  - pacote recompilado pronto para teste (ignorado pelo git; publicar em Releases)
- `saida/validacao.txt`
  - comparacao de hash entre o template base e a saida atual
- `_translate_safe.py`, `_fix_overflows.py`, `fix_03_translation.py`, `_count_lines.ps1`
  - scripts auxiliares usados em lotes anteriores (nao fazem parte da build)

## Uso rapido

Se voce quiser so recompilar o que estiver em `workflow/editavel/texto_utf8`:

```powershell
.\workflow\recompilar\recompilar-data04.ps1
```

Depois da build, audite a saida (precisa terminar com `OK: 0 erros, 0 glifos ausentes`):

```powershell
python .\workflow\recompilar\auditar.py
```

Para testar, copie `workflow\saida\data04.p` para a pasta do jogo (`MeltyBlood+English Patch\data04.p`).

Se voce quiser refazer a base usando outro `data04.p`:

```powershell
.\workflow\recompilar\recompilar-data04.ps1 -RefreshFromArchive -ArchivePath .\data04.p
```

## Observacoes importantes

- Esta base suporta acentos nativos em PT-BR (`á à â ã é ê í ó ô õ ú ü ç Á À Â Ã É Ê Í Ó Ô Õ Ú Ü Ç º ª`).
- O build aplica patch automatico no `FONT.FNT` dentro do `data04.p` (via `melty_font.py`), sem alterar o `mb.exe` e sem depender de fonte externa ou Daisuki.
- Se voce digitar caracteres fora do conjunto suportado, o build tenta normalizar para a forma segura.
- O compilador (`melty_text.py`) quebra e estende linhas automaticamente (`auto_extend=True`) quando o texto PT-BR fica maior que o original.
- O arquivo `workflow/saida/data04.p` gerado ja inclui os scripts traduzidos e o `FONT.FNT` acentuado.

## Referencia tecnica

O formato do `.p` foi reconstruido a partir da estrutura documentada aqui:

https://github.com/lioncash/ExtractData/blob/master/Extract/MeltyBlood.cpp
