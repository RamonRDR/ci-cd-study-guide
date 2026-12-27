# Gatilhos de workflow

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Eventos que iniciam um workflow e os filtros que limitam esses eventos.

## push

Inicia o workflow quando uma branch ou uma tag recebe commits.

**Sintaxe**

```yaml
on:
  push:
    branches: [BRANCH]
```

**Exemplo**

```yaml
on:
  push:
    branches: [main]
```

**Cuidado:** Sem filtro, ele roda para toda branch e toda tag. O arquivo do workflow também precisa estar no commit que você envia.

**Aprenda:** [Eventos e filtros](../../modules/m01/events-and-filters/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#push)

## pull_request

Inicia o workflow quando um pull request é aberto, reaberto ou recebe commits.

**Sintaxe**

```yaml
on:
  pull_request:
    branches: [BRANCH]
```

**Exemplo**

```yaml
on:
  pull_request:
    branches: [main]
```

**Cuidado:** A execução usa o commit de merge do pull request, não só o seu último commit. Com um conflito de merge, nada inicia.

**Aprenda:** [Eventos e filtros](../../modules/m01/events-and-filters/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request)

## pull_request_target

Inicia o workflow da branch padrão para um pull request, com acesso ao repositório. Ele existe para colocar uma etiqueta ou um comentário em uma contribuição.

**Sintaxe**

```yaml
on:
  pull_request_target:
    types: [ACTIVITY]
```

**Exemplo**

```yaml
on:
  pull_request_target:
    types: [opened]
```

**Cuidado:** Nunca baixe nem execute o código do pull request neste evento: o código de uma pessoa desconhecida rodaria com os seus segredos. Para testar, use `pull_request`. Desde 2 de dezembro de 2026, repositórios públicos bloqueiam este evento, a menos que uma política o permita.

**Aprenda:** [Pull requests de forks](../../modules/m04/pull-requests-from-forks/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request_target)

## workflow_dispatch

Adiciona o botão "Run workflow", para que uma pessoa inicie o workflow manualmente e preencha entradas.

**Sintaxe**

```yaml
on:
  workflow_dispatch:
    inputs:
      NAME:
        type: choice
        options: [VALUE, VALUE]
```

**Exemplo**

```yaml
on:
  workflow_dispatch:
    inputs:
      detail:
        type: choice
        options: [short, full]
        default: short
```

**Cuidado:** O botão só aparece depois que o arquivo chega à branch padrão.

**Aprenda:** [Execuções manuais e agendadas](../../modules/m01/manual-and-scheduled-runs/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_dispatch)

## schedule

Inicia o workflow em horários fixos. Os cinco campos são minuto, hora, dia do mês, mês e dia da semana.

**Sintaxe**

```yaml
on:
  schedule:
    - cron: "MINUTE HOUR DAY MONTH WEEKDAY"
```

**Exemplo**

```yaml
on:
  schedule:
    # Monday to Friday, 09:43 UTC
    - cron: "43 9 * * 1-5"
```

**Cuidado:** O horário é UTC, a menos que você adicione `timezone`, e uma execução pode começar atrasada. Em um repositório público, o agendamento é desligado após 60 dias sem atividade.

**Aprenda:** [Execuções manuais e agendadas](../../modules/m01/manual-and-scheduled-runs/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)

## workflow_call

Permite que outro workflow chame este arquivo como um job, com entradas e segredos declarados.

**Sintaxe**

```yaml
on:
  workflow_call:
    inputs:
      NAME:
        type: string
        required: true
```

**Exemplo**

```yaml
on:
  workflow_call:
    inputs:
      python-version:
        type: string
        required: true
```

**Cuidado:** Cada entrada precisa de um `type`. Um segredo que quem chama envia e este arquivo não declara é um erro.

**Aprenda:** [Workflows reutilizáveis](../../modules/m08/reusable-workflows/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_call)

## branches

Limita um evento pelo nome da branch. Em `pull_request`, é a branch que vai receber a mudança.

**Sintaxe**

```yaml
on:
  push:
    branches: [PATTERN, PATTERN]
```

**Exemplo**

```yaml
on:
  push:
    branches: [main, "release/**"]
```

**Cuidado:** Um nome que não existe, como `master` em um repositório que usa `main`, não gera erro. A execução simplesmente nunca começa.

**Aprenda:** [Eventos e filtros](../../modules/m01/events-and-filters/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#onpull_requestpull_request_targetbranchesbranches-ignore)

## tags

Inicia o workflow só quando uma tag com um nome correspondente é enviada, por exemplo para publicar uma release.

**Sintaxe**

```yaml
on:
  push:
    tags: [PATTERN]
```

**Exemplo**

```yaml
on:
  push:
    tags: ["v*"]
```

**Cuidado:** Se você envia mais de três tags de uma vez, por exemplo com `git push --tags`, o GitHub não inicia nada. Envie uma tag pelo nome.

**Aprenda:** [Uma release a partir de uma tag](../../modules/m06/release-from-a-tag/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#onpushbranchestagsbranches-ignoretags-ignore)

## paths

Inicia o workflow só se pelo menos um arquivo alterado corresponder a um padrão.

**Sintaxe**

```yaml
on:
  push:
    paths: [PATTERN, PATTERN]
```

**Exemplo**

```yaml
on:
  push:
    branches: [main]
    paths: ["app/**", "tests/**", ".github/workflows/tests.yml"]
```

**Cuidado:** Não use no workflow de um check obrigatório. Se a execução nunca começa, o check fica pendente e bloqueia o merge.

**Aprenda:** [Checks obrigatórios](../../modules/m03/required-checks/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#onpushpull_requestpull_request_targetpathspaths-ignore)

## types

Escolhe quais atividades de um evento iniciam o workflow, como a abertura de um pull request.

**Sintaxe**

```yaml
on:
  pull_request:
    types: [ACTIVITY, ACTIVITY]
```

**Exemplo**

```yaml
on:
  pull_request:
    types: [opened, reopened, synchronize, edited]
```

**Cuidado:** A sua lista substitui a padrão. Só com `opened`, os commits que você envia depois nunca são testados; `synchronize` cobre esse caso.

**Aprenda:** [Eventos e filtros](../../modules/m01/events-and-filters/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#onevent_nametypes)

---

[Guia](../../docs/localized/README.pt-BR.md) · [Referência](../README.pt-BR.md) · [Próxima: Chaves de workflow e job](../workflow-and-job-keys/README.pt-BR.md)
