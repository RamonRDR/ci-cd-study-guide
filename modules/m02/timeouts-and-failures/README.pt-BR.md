# Timeouts e falhas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Limitar o tempo de um job e decidir quais falhas param o pipeline

## Pré-requisitos

[Matriz de execuções](../matrix-builds/README.pt-BR.md).

## Conceitos

Um comando que espera uma resposta que nunca chega não falha. Ele só fica ali, segura o pull request e gasta tempo de máquina. Um limite transforma "travado" em "falhou", que alguém consegue ver e corrigir.

`timeout-minutes` existe para o job e para cada etapa, em minutos inteiros. Sem ele, um job pode durar [360 minutos](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idtimeout-minutes). Escolha o número olhando execuções reais: pegue a mais lenta entre as normais e deixe uma folga, por exemplo o dobro desse tempo. Um limite em uma etapa mostra qual comando travou.

A outra decisão é quais falhas param o pipeline. O padrão é bom: uma etapa que falha para o job, e um job que falha faz a execução falhar. `continue-on-error` muda isso. Em uma etapa, o job continua como se ela tivesse passado. Em um job, a execução pode passar mesmo que esse job falhe.

Por isso uma etapa tem dois resultados:

- `steps.ID.outcome` é o que aconteceu.
- `steps.ID.conclusion` é o que vale, depois de aplicar `continue-on-error`.

## Exemplos

A equipe quer um changelog, mas nem todos o escrevem ainda. Em um pull request, a falta dele só gera um aviso. Na `main`, ela para o pipeline:

```yaml
name: Failures
on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Look for the changelog
        id: changelog
        continue-on-error: ${{ github.event_name == 'pull_request' }}
        run: test -f CHANGELOG.md
      - name: Warn
        if: steps.changelog.outcome == 'failure'
        env:
          OUTCOME: ${{ steps.changelog.outcome }}
          CONCLUSION: ${{ steps.changelog.conclusion }}
        run: echo "::warning::No CHANGELOG.md (outcome $OUTCOME, conclusion $CONCLUSION)"
      - name: Run the tests
        timeout-minutes: 2
        run: python3 -m unittest discover -s tests
```

## Resultados esperados

Com o act e sem o arquivo, o pull request mostrou isto e terminou verde:

```text
::warning::No CHANGELOG.md (outcome failure, conclusion success)
Ran 9 tests in 1.083s
OK
```

Em um push, a mesma falta do arquivo parou o job na segunda etapa, e os testes não rodaram. Em um teste separado, uma etapa com `timeout-minutes: 1` e um comando de 90 segundos foi interrompida depois de um minuto, e o job falhou.

## Erros comuns

Ler `conclusion` para descobrir uma falha que foi permitida: ele diz `success`; leia `outcome`. Aumentar o limite toda vez que ele é atingido: antes descubra o que ficou lento. Escolher um limite igual ao tempo normal: um dia lento faz uma mudança boa falhar.

## Segurança

`continue-on-error: true`, escrito como valor fixo, esconde a falha para sempre, e o verificador deste guia recusa isso. Se uma verificação pode falhar por enquanto, escreva a condição, mostre um aviso como no exemplo e marque uma data para torná-la obrigatória. Nunca permita falhas em testes ou em verificações de segurança.

## Atividade guiada

Parte um. Estas são as etapas de um job que roda em um push. Escreva quais dos textos one, two, three e four são impressos e se o job termina verde ou vermelho:

```yaml
steps:
  - name: Optional
    id: optional
    continue-on-error: ${{ github.event_name == 'push' }}
    run: exit 3
  - name: One
    if: failure()
    run: echo "one"
  - name: Two
    if: steps.optional.outcome == 'failure'
    run: echo "two"
  - name: Three
    if: steps.optional.conclusion == 'failure'
    run: echo "three"
  - name: Required
    run: exit 4
  - name: Four
    run: echo "four"
```

Parte dois. As últimas 20 execuções de um job levaram entre 3 e 4 minutos, exceto uma que levou 6 porque a rede estava lenta. Ele não tem limite. Qual `timeout-minutes` você escolhe: 4, 12 ou 120? O que cada um dos outros dois causa?

Parte três. Diga quais falhas devem parar o pipeline e quais podem ser só um aviso por enquanto: os testes unitários, uma nova verificação de ortografia da documentação, a montagem do pacote.

Compare com a [resposta](../answers/README.pt-BR.md#timeouts-e-falhas).

## Resumo

Dê a cada job um limite baseado no tempo real dele. Deixe as falhas pararem o pipeline e permita uma só com uma condição escrita e um aviso visível. `outcome` diz o que aconteceu, e `conclusion` diz o que vale.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Matriz de execuções](../matrix-builds/README.pt-BR.md) · [Próxima: Concorrência](../concurrency/README.pt-BR.md)
