# Workflow limpo do `data04.p`

Este workflow foi refeito do zero a partir do `data04.p` limpo extraido do instalador do patch ingles.

Objetivo desta base:

- deixar os `TXT` em UTF-8 para editar
- recompilar para o formato original do jogo
- evitar qualquer dependencia de fonte custom, Daisuki ou build experimental

## Estrutura

- `editavel/texto_utf8`
  - todos os `TXT` extraidos do `data04.p` em UTF-8
- `recompilar/recompilar-data04.ps1`
  - ferramenta unica para rebuild
- `saida/data04.p`
  - pacote recompilado pronto para teste
- `saida/validacao.txt`
  - comparacao de hash entre o template base e a saida atual

## Uso rapido

Se voce quiser so recompilar o que estiver em `workflow/editavel/texto_utf8`:

```powershell
.\workflow\recompilar\recompilar-data04.ps1
```

Se voce quiser refazer a base usando outro `data04.p`:

```powershell
.\workflow\recompilar\recompilar-data04.ps1 -RefreshFromArchive -ArchivePath .\data04.p
```

## Observacoes importantes

- Esta base esta no modo seguro sem acentos.
- Se voce digitar caracteres que o jogo nao aceita, o build tenta normalizar para a forma segura.
- Se algum bloco ficar grande demais, o build para e gera `workflow/saida/build_report_overflow.txt`.
- O arquivo `workflow/saida/data04.p` atual foi validado contra o template limpo: os hashes batem.

## Referencia tecnica

O formato do `.p` foi reconstruido a partir da estrutura documentada aqui:

https://github.com/lioncash/ExtractData/blob/master/Extract/MeltyBlood.cpp
