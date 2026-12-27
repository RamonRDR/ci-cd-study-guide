# O que guardar de uma execução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Separar artefato, cache e output e escolher por quanto tempo guardar cada arquivo

## Pré-requisitos

[Credenciais temporárias](../../m04/short-lived-credentials/README.pt-BR.md) e o repositório de prática com o Stockline 0.2.0 completo.

## Conceitos

A máquina de um job desaparece no fim, com todos os arquivos. Existem três jeitos de salvar algo, e cada um atende a uma necessidade diferente. Para escolher, pergunte o que você perde se aquilo sumir:

| | Output | Cache | Artefato |
|---|---|---|---|
| Leva | Um texto curto | Arquivos que podem ser baixados ou feitos de novo | Arquivos que esta execução produziu |
| Quem usa | As próximas etapas e jobs | Execuções futuras | Os próximos jobs e as pessoas |
| Se sumir | Você executa o job de novo | A próxima execução fica mais lenta | O arquivo está perdido |

Três entradas da `actions/upload-artifact` decidem o que acontece de verdade:

- **`path`:** o que enviar. Aponte para a pasta do resultado, não para o projeto inteiro.
- **`if-no-files-found`:** o padrão é `warn`, então uma execução que não guardou nada continua verde. Use `error` quando o arquivo é a razão do job.
- **`retention-days`:** quando o GitHub apaga o arquivo. Sem essa entrada, a configuração do repositório decide, normalmente 90 dias.

Em um repositório público, [90 dias também é o máximo](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository). Desde [outubro de 2026](https://github.blog/changelog/2026-08-27-actions-retention-will-cover-checks-workflow-runs-and-statuses/), as execuções e os checks delas são apagados pela mesma configuração. Então um artefato não é um arquivo permanente. O que os usuários vão precisar no ano que vem vai para uma release ou um registry, que aparecem mais adiante.

## Exemplos

O Stockline tem um comando que junta o programa inteiro em um arquivo só, `dist/stockline.pyz`, que o Python executa diretamente. Em `stockline-practice`, teste na sua máquina:

```bash
python tools/package.py
python dist/stockline.pyz --version
```

Depois crie `.github/workflows/package.yml` em uma branch nova, faça o push e abra um pull request:

```yaml
name: Package
on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  package:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Build the package
        run: python tools/package.py
      - name: Keep the package
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: stockline
          path: dist
          if-no-files-found: error
          retention-days: 7
```

## Resultados esperados

Os dois comandos mostram isto em uma máquina Linux. O número longo é um checksum, e a terceira aula deste módulo explica por que o seu deve ser igual:

```text
c4caab741ccfe5b319589ee22222fa821d540c83846e9d3880aab6cd028b0390  stockline.pyz
stockline 0.2.0
```

O job foi executado com o act e mostrou o mesmo checksum. O act 0.2.99 não completa o upload desta versão, então essa etapa foi trocada por uma cópia para uma pasta, e o comportamento dela vem da documentação da action. No GitHub, o artefato `stockline` aparece no fim da página da execução.

## Erros comuns

Usar um cache para entregar um arquivo: o GitHub pode removê-lo a qualquer momento, e então o próximo job não tem nada. Esperar que um programa continue executável: o artefato viaja como zip, que [perde as permissões do arquivo](https://github.com/actions/upload-artifact/blob/v7.0.2/README.md#permission-loss). Enviar dois artefatos com o mesmo nome na mesma execução: o segundo falha.

## Segurança

Em um repositório público, [qualquer pessoa com login no GitHub](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts) pode baixar um artefato. A action deixa os arquivos ocultos de fora por padrão, e isso protege você de enviar o `.env` ou a pasta `.git`, que guarda o histórico inteiro. Indique a pasta que você quer e nunca ligue `include-hidden-files` para a raiz do projeto.

## Atividade guiada

Parte um. Para cada item, escolha output, cache, artefato ou nenhum deles, e diga o que se perde se ele sumir:

1. O número de testes executados, que outro job mostra.
2. Os pacotes que o pip baixou.
3. O log da API em uma execução que falhou.
4. A versão que os clientes ainda vão baixar daqui a dois anos.
5. A senha de um banco de dados, de que o próximo job precisa.

Parte dois. Alguém quis "guardar tudo, por garantia". Na pasta do guia:

```bash
python practice/check.py m05/what-to-keep
```

```text
Checking practice/m05/what-to-keep/start/package.yml
problem: jobs.package.steps.3.with.path: expected dist, found .
problem: jobs.package.steps.3.with.include-hidden-files: expected (nothing), found true
problem: jobs.package.steps.3.with.if-no-files-found: expected error, found (nothing)
problem: jobs.package.steps.3.with.retention-days: expected 7, found 90
Result: 4 problem(s).
```

Diga qual problema vaza algo, qual só gasta espaço e qual pode esconder que não existe pacote. Conserte o arquivo e compare com a [resposta](../answers/README.pt-BR.md#o-que-guardar-de-uma-execução).

## Resumo

Um output leva um texto, um cache economiza tempo e um artefato guarda o que a execução produziu. Envie uma pasta só, falhe quando ela estiver vazia, guarde por poucos dias e considere que estranhos podem ler.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Compartilhar artefatos entre jobs](../sharing-artifacts/README.pt-BR.md)
