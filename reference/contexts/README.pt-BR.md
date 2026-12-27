# Contextos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Grupos de valores que o GitHub Actions conhece sobre a execução e que você lê com `${{ }}`.

## github.event_name

Diz qual evento iniciou a execução, como `push` ou `pull_request`.

**Sintaxe**

```text
github.event_name == 'EVENT'
```

**Exemplo**

```yaml
- name: Greet the pull request
  if: github.event_name == 'pull_request'
  run: echo "Thank you for the change"
```

**Cuidado:** Em um workflow reutilizável, é o evento de quem chama, nunca `workflow_call`.

**Aprenda:** [Expressões e condições](../../modules/m02/expressions-and-conditions/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#github-context)

## github.ref

Traz o nome completo da branch ou tag da execução. O nome curto está em `github.ref_name`.

**Sintaxe**

```text
refs/heads/BRANCH
refs/tags/TAG
refs/pull/NUMBER/merge
```

**Exemplo**

```yaml
if: github.ref == 'refs/heads/main'
```

**Cuidado:** Comparar com `main` é sempre falso. O nome curto é um texto que alguém escolheu, então em um `run` ele precisa chegar por `env`.

**Aprenda:** [Expressões e condições](../../modules/m02/expressions-and-conditions/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#github-context)

## github.event

Traz todos os dados do evento, como o título do pull request. Os campos mudam conforme o evento.

**Sintaxe**

```text
github.event.OBJECT.FIELD
```

**Exemplo**

```yaml
- name: Check the title
  env:
    TITLE: ${{ github.event.pull_request.title }}
  run: echo "$TITLE" | grep -E "^(feat|fix|docs|refactor|test|ci):."
```

**Cuidado:** Títulos, comentários e mensagens de commit são escritos por outras pessoas. Dentro de `run`, poderiam virar um comando, então passe por `env` e use aspas.

**Aprenda:** [Injeção de script](../../modules/m04/script-injection/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#github-context)

## vars.NAME

Lê uma variável de configuração criada nas configurações do repositório. Ela muda sem um commit.

**Sintaxe**

```text
vars.NAME
```

**Exemplo**

```yaml
- name: Show the warehouse
  env:
    WAREHOUSE: ${{ vars.WAREHOUSE || 'north' }}
  run: echo "$WAREHOUSE"
```

**Cuidado:** Uma variável que não foi criada é um texto vazio, não um erro. O valor não é secreto: nunca guarde uma senha nela.

**Aprenda:** [Variáveis e contextos](../../modules/m02/variables-and-contexts/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#vars-context)

## secrets.NAME

Lê um segredo do repositório ou do ambiente do job. O GitHub troca o valor por `***` no log.

**Sintaxe**

```text
secrets.NAME
```

**Exemplo**

```yaml
- name: Look for the key
  env:
    WAREHOUSE_KEY: ${{ secrets.WAREHOUSE_KEY }}
  run: test -n "$WAREHOUSE_KEY"
```

**Cuidado:** Um nome que não existe chega vazio, assim como todo segredo que você criou, em um pull request de um fork. O GitHub não mascara um valor cortado ou alterado.

**Aprenda:** [Segredos](../../modules/m04/secrets/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#secrets-context)

## inputs.NAME

Lê um valor informado pela pessoa que iniciou o workflow manualmente ou pelo workflow que o chamou.

**Sintaxe**

```text
inputs.NAME
```

**Exemplo**

```yaml
- name: Show the detail
  env:
    DETAIL: ${{ inputs.detail || 'short' }}
  run: echo "$DETAIL"
```

**Cuidado:** Em uma execução agendada ninguém preenche as entradas, e `default` não é usado. Dê o valor desse caso com `||`.

**Aprenda:** [Execuções manuais e agendadas](../../modules/m01/manual-and-scheduled-runs/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#inputs-context)

## matrix.NAME

Lê o valor que este job recebeu da matriz.

**Sintaxe**

```text
matrix.NAME
```

**Exemplo**

```yaml
- uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
  with:
    python-version: ${{ matrix.python }}
```

**Cuidado:** Uma combinação que vem de `include` tem só os nomes escritos ali. Os outros ficam vazios.

**Aprenda:** [Matriz de execuções](../../modules/m02/matrix-builds/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#matrix-context)

## steps.ID.outputs.NAME

Lê um output de uma etapa anterior do mesmo job. O resultado dessa etapa está em `steps.ID.outcome`.

**Sintaxe**

```text
steps.ID.outputs.NAME
```

**Exemplo**

```yaml
- name: Show the version
  env:
    VERSION: ${{ steps.source.outputs.version }}
  run: echo "$VERSION"
```

**Cuidado:** Um job vê só as próprias etapas. Para o valor de outro job, use `outputs`, `needs` e `needs.JOB.outputs.NAME`.

**Aprenda:** [Outputs de steps e jobs](../../modules/m02/step-and-job-outputs/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#steps-context)

## needs.JOB.result

Traz o resultado de um job em `needs`: `success`, `failure`, `cancelled` ou `skipped`.

**Sintaxe**

```text
needs.JOB.result
```

**Exemplo**

```yaml
if: ${{ !cancelled() && needs.package.result != 'success' }}
```

**Cuidado:** Sem uma função como `failure()` ou `!cancelled()`, o job é pulado antes que a comparação importe. Só os jobs listados em `needs` aparecem aqui.

**Aprenda:** [Dependências entre jobs](../../modules/m02/job-dependencies/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#needs-context)

---

[Guia](../../docs/localized/README.pt-BR.md) · [Referência](../README.pt-BR.md) · [Anterior: Chaves de step](../step-keys/README.pt-BR.md) · [Próxima: Expressões e funções](../expressions-and-functions/README.pt-BR.md)
