# Builds reproduzíveis

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Produzir o mesmo pacote a partir do mesmo código e compará-lo por checksum

## Pré-requisitos

[Compartilhar artefatos entre jobs](../sharing-artifacts/README.pt-BR.md), com tudo em commits no seu repositório de prática.

## Conceitos

Um build é reproduzível quando o mesmo código gera o mesmo arquivo, byte a byte, em outro dia e em outra máquina. Então um checksum responde a uma pergunta que seria difícil: este pacote veio mesmo deste commit? Qualquer pessoa pode construir de novo e comparar.

A maioria das ferramentas não dá isso de graça, porque escreve no arquivo coisas que não são o seu código. Estas são as mais comuns, e o que `tools/package.py` faz com cada uma:

| O que muda | Por quê | O que o script faz |
|---|---|---|
| A data | Um zip guarda a data de cada arquivo | Escreve sempre a mesma data |
| A ordem | O sistema lista uma pasta na ordem que quiser | Ordena os nomes |
| O fim das linhas | O Git no Windows pode entregar arquivos com dois caracteres no fim de cada linha | Escreve sempre um |
| A compressão | Outra versão da biblioteca pode comprimir de outro jeito | Não comprime |

## Exemplos

Em `stockline-practice`, construa duas vezes em duas pastas, com alguns segundos entre elas:

```bash
python tools/package.py one
python tools/package.py two
```

## Resultados esperados

As duas linhas são iguais e também devem ser iguais a esta, se a sua pasta `app` é a do Stockline 0.2.0:

```text
c4caab741ccfe5b319589ee22222fa821d540c83846e9d3880aab6cd028b0390  stockline.pyz
```

Obtivemos esse número com Python 3.13 em uma máquina Linux e com Python 3.12 em um job executado com o act. Se o seu for diferente, compare a pasta `app` com a do guia antes de desconfiar da ferramenta.

## Erros comuns

Comparar o tamanho: dois arquivos diferentes podem ter o mesmo número de bytes. Construir duas vezes no mesmo instante e chamar o resultado de reproduzível: a data não teve tempo de mudar. Esperar o mesmo de uma imagem: construímos a imagem do Stockline duas vezes a partir do mesmo código, sem o cache, e os dois identificadores saíram diferentes, porque uma imagem também registra datas.

## Segurança

Reproduzível não quer dizer seguro. Se o código tem uma linha ruim, todo build tem a mesma linha ruim, com um checksum perfeito. O ganho é que ninguém consegue pôr algo no pacote sem deixar também no código, onde uma revisão pode ver. Isso só vale se alguém de fato constrói de novo e compara.

## Atividade guiada

Quebre o script de três jeitos, um de cada vez. Para cada mudança em `tools/package.py`, preveja se as pastas `one` e `two` terão o mesmo checksum. Construa duas vezes, com três segundos ou mais entre os builds, e desfaça com `git restore tools app`:

1. A data. Coloque `import time` abaixo dos outros imports e mude a linha do `STAMP` para `STAMP = time.localtime()[:6]`.
2. A ordem. Mude `sorted(files)` para `files`.
3. O fim das linhas. Tire de `path.read_bytes()` a parte que começa com `.replace(` até o fim da linha. Construa `one`, depois execute o comando abaixo, que dá a um arquivo o fim de linha do Windows, e construa `two`.

```bash
python -c "from pathlib import Path; p = Path('app/stock.py'); p.write_text(p.read_text(encoding='utf-8'), encoding='utf-8', newline='\r\n')"
```

Depois responda: um job constrói duas vezes na mesma máquina e compara. Qual dos três erros ele acharia? No fim, apague as pastas `one` e `two` e compare com a [resposta](../answers/README.pt-BR.md#builds-reproduzíveis).

## Resumo

Tire do arquivo o que não é o código: data, ordem, fim das linhas e compressão. Então o checksum identifica o conteúdo, e qualquer pessoa pode repetir o build em outra máquina para conferir.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Compartilhar artefatos entre jobs](../sharing-artifacts/README.pt-BR.md) · [Próxima: Construir a imagem](../building-the-image/README.pt-BR.md)
