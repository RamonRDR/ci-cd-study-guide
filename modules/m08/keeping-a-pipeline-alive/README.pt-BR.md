# Manter um pipeline em dia

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Preparar-se para mudanças de runner, action e plataforma antes que quebrem o pipeline

## Pré-requisitos

[Uso e custo](../usage-and-cost/README.pt-BR.md) e o `dependabot.yml` de [Atualizar dependências](../../m04/updating-dependencies/README.pt-BR.md).

## Conceitos

Um pipeline em que ninguém mexe ainda pode quebrar, porque ele se apoia em coisas que são de outros. Quase sempre há um aviso antes. O problema é que ninguém está lendo.

| O que muda | O que aconteceu ou vai acontecer |
|---|---|
| Um rótulo como `ubuntu-latest` | Passa para a imagem nova [ao longo de um ou dois meses](https://github.com/actions/runner-images), então duas execuções do mesmo dia podem ser diferentes |
| Uma imagem fixa, como `ubuntu-22.04` | Ela [acaba em 17 de abril de 2027](https://github.com/actions/runner-images/issues/14254). Antes disso, os jobs dela falham de propósito por algumas horas em dias anunciados |
| O programa que executa as actions | O Node 20 [saiu dos runners em 23 de setembro de 2026](https://github.blog/changelog/2026-09-23-node-20-is-no-longer-available-in-github-actions). As actions feitas para ele precisam de uma versão para o Node 24 |
| Sua linguagem | O Python 3.12 recebe correções de segurança [até outubro de 2028](https://devguide.python.org/versions/) |
| Um repositório público parado | Depois de 60 dias sem atividade, o GitHub [desliga os agendamentos dele](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows) |

Fixar não evita isso. Uma action fixada por SHA tem os mesmos bytes, mas o runner embaixo dela muda. Fixar escolhe quando você muda; não livra você de mudar.

## Exemplos

Primeiro, saiba do que você depende. Em `stockline-practice`, isto lista toda action, imagem e versão dos workflows. No Bash:

```bash
grep -rhoE "(uses|runs-on|python-version|image): .*" .github | sort | uniq -c
```

No PowerShell:

```powershell
Get-ChildItem .github -Recurse -Include *.yml | Select-String "(uses|runs-on|python-version|image): .*" | ForEach-Object { $_.Matches.Value } | Group-Object -CaseSensitive | Sort-Object Name | Format-Table Count, Name -Wrap
```

Depois escreva uma página no repositório, por exemplo `docs/pipeline.md`, com uma linha para cada coisa: o que é, quem cuida, onde saem as notícias e a próxima data.

## Resultados esperados

Só com o `tests.yml` de [Um pipeline mais rápido](../../m03/a-faster-pipeline/README.pt-BR.md), em uma máquina Linux, com os números longos encurtados. A sua lista é maior:

```text
      1 image: postgres:17-alpine@sha256:84962f84...
      3 python-version: "3.12"
      4 runs-on: ubuntu-latest
      3 uses: actions/checkout@3d3c42e5... # v7.0.1
      3 uses: actions/setup-python@6d4fd22b... # v7.1.0
```

Cinco coisas para acompanhar, e o `dependabot.yml` deste guia só procura actions e pacotes do Python. As outras três precisam de uma pessoa ou de um teste. Um calendário pequeno basta:

| Quando | O quê |
|---|---|
| Toda semana | Revisar as atualizações do Dependabot e o resultado de `next-python.yml` |
| Todo mês | Ler os avisos de uma execução verde e as [novidades do Actions](https://blog.github.com/changelog/?label=actions) |
| A cada três meses | Conferir as datas da página e se cada responsável ainda está na equipe |

## Erros comuns

Ler só execuções vermelhas: o aviso de que algo vai acabar aparece nas verdes. Fixar `ubuntu-24.04` para "resolver" um problema da imagem nova, sem data para sair: o problema volta quando aquela imagem acabar. Escrever "a equipe" como responsável: ninguém abre a página.

## Segurança

Perto de uma data, alguém vai achar uma variável ou configuração que mantém a versão antiga funcionando. Ela compra alguns dias e costuma manter uma versão sem correções de segurança. A do Node 20 tinha "unsecure" no nome e parou de funcionar no dia da remoção. Se usar uma, escreva a data de retirá-la no mesmo commit.

## Atividade guiada

Hoje é 27 de dezembro de 2026, e você recebe o pipeline de outra equipe. Isto é o que você encontra:

1. Um job de release usa `runs-on: ubuntu-22.04`. Ele só roda quando há uma tag, umas duas vezes por ano.
2. Uma action fixada por SHA tem `using: node20` no `action.yml`. O repositório dela não tem um commit há três anos.
3. Uma verificação de segurança semanal, por `schedule`, em um repositório público cujo último commit foi em agosto. A aba Actions não mostra nenhuma falha.
4. Os testes usam Python 3.12.

Para cada um, diga o que está acontecendo agora ou em que data vai quebrar, e o próximo passo. Depois coloque os quatro na ordem em que você trabalharia.

Mais um caso: é 30 de março de 2027, 15:00 UTC. Um job em `ubuntu-22.04` falha antes da primeira etapa. De madrugada, depois das 00:00 UTC, alguém executa de novo e fica verde. O que aconteceu, e o que o verde significa? O anúncio da imagem, na tabela acima, tem os dias. Compare com a [resposta](../answers/README.pt-BR.md#manter-um-pipeline-em-dia).

## Resumo

Liste do que o pipeline depende, dê a cada item uma pessoa responsável, uma fonte de notícias e uma data, e teste a próxima versão antes de ela ser obrigatória. O aviso quase sempre existe; o trabalho é ter alguém que o leia.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Uso e custo](../usage-and-cost/README.pt-BR.md)
