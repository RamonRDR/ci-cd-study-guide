# Jobs e runners

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar o que um job compartilha com outro e escolher o runner de cada um

## Pré-requisitos

[Eventos e filtros](../events-and-filters/README.pt-BR.md).

## Conceitos

Cada job recebe a própria máquina, nova e limpa, e a máquina é descartada no fim. Isso é bom para a confiança: nada deixado por uma execução antiga muda o resultado. Também tem um preço, porque dois jobs não compartilham nada por padrão.

| Você cria em uma etapa | Próxima etapa do mesmo job | Outro job |
|---|---|---|
| Um arquivo | Vê | Não vê |
| Um programa instalado | Vê | Não vê |
| Uma variável do shell | Não vê | Não vê |

`runs-on` escolhe a máquina por um rótulo. Alguns rótulos são fixos, como `ubuntu-24.04` ou `windows-2025`. Outros mudam: `ubuntu-latest` é um nome para a imagem estável mais nova, e um dia passa a apontar para outro sistema. Ele mudou do Ubuntu 24.04 para o 26.04 [entre 19 de outubro e 19 de novembro de 2026](https://github.com/actions/runner-images/issues/14748).

Nenhuma das escolhas é de graça. Um rótulo fixo evita uma surpresa, mas a imagem é aposentada um dia e você precisa trocá-la. Um rótulo que muda não pede cuidado até o dia em que quebra algo. Este guia usa `ubuntu-latest` e fixa as ferramentas que importam, como o Python.

## Exemplos

Estes dois jobs fazem a mesma pergunta a duas imagens. Este fragmento fica dentro de `jobs:`:

```yaml
  fixed:
    runs-on: ubuntu-24.04
    timeout-minutes: 5
    steps:
      - run: python3 --version
  moving:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - run: python3 --version
```

## Resultados esperados

Nenhum dos jobs instala o Python, então a resposta é o que a imagem tiver. As listas de programas instalados, [da 24.04](https://github.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2404-Readme.md) e [da 26.04](https://github.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2604-Readme.md), diziam isto em dezembro de 2026. Os jobs não foram iniciados:

| Ferramenta | `ubuntu-24.04` | `ubuntu-latest` (26.04) |
|---|---|---|
| Python do sistema | 3.12.3 | 3.14.4 |
| Docker | 28.0.4 | 29.4.2 |

Um workflow sem `setup-python` passou do Python 3.12 para o 3.14 naquelas semanas, sem nenhum commit de ninguém. Com `python-version: "3.12"`, os dois jobs usariam o 3.12.

## Erros comuns

Instalar em um job e usar em outro: a segunda máquina nunca teve aquilo. Escolher Windows "por garantia": use quando seus usuários rodam em Windows, não em todo job. Escrever um rótulo com um pequeno erro: não existe máquina que combine com o job. O actionlint acha isso, mas a versão 1.7.12 também reclama de `ubuntu-26.04`, que é mais novo que ela.

## Segurança

Uma etapa pode usar `sudo` sem senha no Ubuntu e é administradora no Windows. Então um comando de alguém desconhecido controla a máquina inteira e tudo o que o job recebeu. A máquina limpa protege o próximo job, não este.

## Atividade guiada

Parte um. Preveja o que cada etapa mostra e qual fica vermelha:

```yaml
name: Two machines
on: push

permissions:
  contents: read

jobs:
  write:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Write a file and a variable
        run: |
          NOTE="from the first step"
          echo "10 units" > report.txt
      - name: Look again in the same job
        run: |
          cat report.txt
          echo "NOTE is: $NOTE"
  read:
    needs: write
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Look from another job
        run: cat report.txt
```

Salve como `.github/workflows/two-machines.yml` no seu repositório de prática, faça o push e compare. Depois mude o arquivo para tudo ficar verde, sem uma action nova. Apague no fim.

Parte dois. Escolha um rótulo para cada caso e dê um motivo:

1. Os testes do Stockline, com o Python fixado por `setup-python`.
2. Um job que usa uma biblioteca do sistema que só existe no Ubuntu 24.04.
3. Uma verificação de que um script para usuários de Windows funciona.

Compare com a [resposta](../answers/README.pt-BR.md#jobs-e-runners).

## Resumo

Etapas compartilham uma máquina; jobs, não. Um rótulo escolhe a imagem, e `latest` muda. Fixe a versão do que seu programa precisa e troque uma imagem fixa antes que ela seja aposentada.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Eventos e filtros](../events-and-filters/README.pt-BR.md) · [Próxima: Steps e shells](../steps-and-shells/README.pt-BR.md)
