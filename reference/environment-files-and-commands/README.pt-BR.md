# Arquivos de ambiente e comandos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Arquivos, variáveis e linhas especiais que uma etapa usa para falar com o GitHub.

## GITHUB_OUTPUT

Traz o caminho do arquivo onde uma etapa escreve os outputs, um `nome=valor` por linha.

**Sintaxe**

```bash
echo "NAME=VALUE" >> "$GITHUB_OUTPUT"
```

**Exemplo**

```yaml
- name: Make the name
  id: make
  run: echo "name=stockline-${GITHUB_SHA::7}" >> "$GITHUB_OUTPUT"
```

**Cuidado:** Use `>>`; um único `>` apaga o que a etapa já escreveu. No PowerShell, o caminho é `$env:GITHUB_OUTPUT`. Nunca coloque uma senha em um output.

**Aprenda:** [Outputs de steps e jobs](../../modules/m02/step-and-job-outputs/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands#setting-an-output-parameter)

## GITHUB_ENV

Traz o caminho do arquivo que define variáveis de ambiente para as próximas etapas do job.

**Sintaxe**

```bash
echo "NAME=VALUE" >> "$GITHUB_ENV"
```

**Exemplo**

```yaml
- name: Change the port
  run: echo "STOCKLINE_PORT=8092" >> "$GITHUB_ENV"
```

**Cuidado:** A etapa que escreve o valor não o vê; só as próximas veem. Nunca escreva texto de fora neste arquivo.

**Aprenda:** [Variáveis e contextos](../../modules/m02/variables-and-contexts/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands#setting-an-environment-variable)

## GITHUB_STEP_SUMMARY

Traz o caminho do arquivo cujo Markdown aparece na página da execução.

**Sintaxe**

```bash
echo "MARKDOWN" >> "$GITHUB_STEP_SUMMARY"
```

**Exemplo**

```yaml
- name: Show the version
  run: |
    echo "### Stockline" >> "$GITHUB_STEP_SUMMARY"
    python3 -m app.server --version >> "$GITHUB_STEP_SUMMARY"
```

**Cuidado:** Escreva antes que a etapa possa falhar. Cada etapa tem um limite de 1 MiB, e todos podem ler o resumo em um repositório público.

**Aprenda:** [Resumos e anotações](../../modules/m01/summaries-and-annotations/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands#adding-a-job-summary)

## GITHUB_SHA

Traz o commit completo da execução, por exemplo para escrevê-lo em uma imagem ou no nome de um arquivo.

**Sintaxe**

```bash
echo "$GITHUB_SHA"
```

**Exemplo**

```yaml
- name: Build the image
  run: docker build --tag stockline:test --build-arg REVISION="$GITHUB_SHA" .
```

**Cuidado:** Em um pull request, é o commit de merge temporário, que não está na sua branch. No PowerShell, escreva `$env:GITHUB_SHA`.

**Aprenda:** [Construir a imagem](../../modules/m05/building-the-image/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/variables#default-environment-variables)

## ::error::

Cria uma anotação vermelha, ligada a um arquivo e a uma linha se você informar os dois.

**Sintaxe**

```text
::error file=FILE,line=NUMBER,title=TITLE::MESSAGE
```

**Exemplo**

```yaml
- name: Look for the changelog
  run: |
    if ! test -f CHANGELOG.md; then
      echo "::error title=No changelog::Create CHANGELOG.md"
      exit 1
    fi
```

**Cuidado:** A mensagem não faz a etapa falhar. Imprima e depois termine com `exit 1`.

**Aprenda:** [Resumos e anotações](../../modules/m01/summaries-and-annotations/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands#setting-an-error-message)

## ::warning::

Cria uma anotação amarela, para algo que uma pessoa precisa ver e que não para o pipeline.

**Sintaxe**

```text
::warning file=FILE,line=NUMBER,title=TITLE::MESSAGE
```

**Exemplo**

```yaml
- name: Warn
  if: steps.changelog.outcome == 'failure'
  run: echo "::warning::No CHANGELOG.md"
```

**Cuidado:** Um aviso que aparece em toda execução logo é ignorado. Dê a ele uma data para virar erro ou remova-o.

**Aprenda:** [Timeouts e falhas](../../modules/m02/timeouts-and-failures/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands#setting-a-warning-message)

## ::notice::

Cria uma anotação que só informa, como a versão que foi testada.

**Sintaxe**

```text
::notice file=FILE,line=NUMBER,title=TITLE::MESSAGE
```

**Exemplo**

```yaml
- name: Show the version
  run: echo "::notice title=Tested version::$(python3 -m app.server --version)"
```

**Cuidado:** O GitHub guarda 10 anotações de cada nível por etapa e 50 por job. Para uma lista, use o resumo.

**Aprenda:** [Resumos e anotações](../../modules/m01/summaries-and-annotations/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands#setting-a-notice-message)

## ACTIONS_STEP_DEBUG

Mostra mais detalhes no log de cada etapa quando uma variável ou um segredo com este nome é `true`.

**Sintaxe**

```text
ACTIONS_STEP_DEBUG=true
```

**Exemplo**

```bash
gh variable set ACTIONS_STEP_DEBUG --body true
```

**Cuidado:** Vale para todos os workflows do repositório até você apagar. Para uma única execução, use `gh run rerun RUN_ID --debug`.

**Aprenda:** [Ler uma execução com falha](../../modules/m08/reading-a-failed-run/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/how-tos/monitor-workflows/enable-debug-logging#enabling-step-debug-logging)

---

[Guia](../../docs/localized/README.pt-BR.md) · [Referência](../README.pt-BR.md) · [Anterior: Expressões e funções](../expressions-and-functions/README.pt-BR.md) · [Próxima: Permissões](../permissions/README.pt-BR.md)
