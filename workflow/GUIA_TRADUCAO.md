# Guia de traducao

## Onde editar

Edite apenas os arquivos em:

- `workflow/editavel/texto_utf8`

O mais importante para a historia inicial e:

- `workflow/editavel/texto_utf8/00.TXT`

## O que pode mexer

Pode mexer nas falas e na narracao.

## O que nao pode mexer

Nao altere:

- linhas de comando como `MP`, `MD`, `GB`, `GF`, `FS`, `WS`, `BP`, `WI`, `FI`, `EF`
- linhas de comentario que comecam com `//`
- a linha que contem so `\`
- a ordem dos blocos

## Como pensar no tamanho

Nao existe um limite unico para todo o arquivo.
Cada bloco precisa caber no espaco do script original.

O build usa o proprio template do jogo para validar isso.
Se um bloco ficar grande demais, ele para e gera:

- `workflow/saida/build_report_overflow.txt`

Exemplo:

```text
00.TXT | bloco 98 | larguras [61, 8] | Eu paro de andar e tento pensar no motivo.
```

Isso quer dizer:

- o bloco problemático esta no `00.TXT`
- o bloco de texto e o `98`
- a primeira linha aceita `61` caracteres
- a segunda linha aceita so `8`

Se aparecer largura muito curta, reescreva a frase para ficar menor.

## Regras praticas para nao quebrar a tela

- prefira frases curtas
- evite repetir a mesma ideia duas vezes
- compare o tamanho com a versao em ingles antes de alongar
- quando o original usa duas linhas, tente manter ritmo parecido
- nao empurre palavras pequenas para uma linha sozinha se der para encurtar a frase anterior

## Acentos

Esta base foi deixada no modo seguro.
O ideal e traduzir sem acentos:

- `nao`
- `voce`
- `so`
- `acao`

Se voce digitar acentos por engano, o build tenta reduzir para a forma segura antes de gerar o arquivo do jogo.

## Comandos

Recompilar:

```powershell
.\workflow\recompilar\recompilar-data04.ps1
```

Refazer a base a partir de outro `data04.p`:

```powershell
.\workflow\recompilar\recompilar-data04.ps1 -RefreshFromArchive -ArchivePath .\data04.p
```
