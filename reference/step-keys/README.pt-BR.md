# Chaves de step

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Chaves de uma etapa: o que ela executa, onde, com quais valores e quando.

## steps

Lista as etapas de um job. Elas rodam de cima para baixo na mesma máquina.

**Sintaxe**

```yaml
steps:
  - uses: ACTION@SHA
  - run: COMMAND
```

**Exemplo**

```yaml
steps:
  - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
    with:
      persist-credentials: false
  - run: python3 -m app.server --version
```

**Cuidado:** A máquina começa sem o seu código: um comando antes do checkout não encontra arquivos. Depois de uma falha, as próximas etapas normalmente não rodam.

**Aprenda:** [Anatomia de um workflow](../../modules/m01/anatomy-of-a-workflow/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idsteps)

## uses

Executa uma action, um programa pronto que alguém publicou, como uma etapa.

**Sintaxe**

```yaml
- uses: OWNER/REPOSITORY@SHA
```

**Exemplo**

```yaml
- uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
  with:
    python-version: "3.12"
```

**Cuidado:** Uma tag como `v7` pode passar para outro código. Use o SHA completo do commit, obtido no repositório da action, e mantenha a versão em um comentário.

**Aprenda:** [Usar actions](../../modules/m01/using-actions/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsuses)

## run

Executa um ou mais comandos em um shell novo. A etapa fica vermelha quando esse shell termina com um código diferente de zero.

**Sintaxe**

```yaml
- run: COMMAND
```

**Exemplo**

```yaml
- name: Run the tests
  run: python -W error -m unittest discover -s tests
```

**Cuidado:** Uma variável do shell ou um `cd` de uma etapa não chega à próxima. Nunca escreva texto de fora com `${{ }}` dentro de `run`; passe por `env`.

**Aprenda:** [Steps e shells](../../modules/m01/steps-and-shells/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsrun)

## with

Dá valores às entradas de uma action. Os nomes válidos estão no `action.yml` dela.

**Sintaxe**

```yaml
- uses: OWNER/REPOSITORY@SHA
  with:
    INPUT: VALUE
```

**Exemplo**

```yaml
- uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
  with:
    persist-credentials: false
```

**Cuidado:** Uma entrada com erro de digitação gera só um aviso, e a action usa o valor padrão. Procure o aviso quando um valor parecer ignorado.

**Aprenda:** [Usar actions](../../modules/m01/using-actions/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepswith)

## id

Dá um identificador a uma etapa, para que as etapas seguintes leiam os outputs e o resultado dela.

**Sintaxe**

```yaml
- id: ID
  run: COMMAND
```

**Exemplo**

```yaml
- name: Read the version
  id: source
  run: echo "version=$(python3 -c 'import app; print(app.__version__)')" >> "$GITHUB_OUTPUT"
```

**Cuidado:** `name` não é um identificador. Sem `id`, `steps.source.outputs.version` é um texto vazio, sem erro.

**Aprenda:** [Outputs de steps e jobs](../../modules/m02/step-and-job-outputs/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsid)

## if

Executa uma etapa, ou um job, só quando a expressão é verdadeira. Senão, é pulado, o que não é uma falha.

**Sintaxe**

```yaml
if: EXPRESSION
```

**Exemplo**

```yaml
if: github.event_name == 'push' && github.ref == 'refs/heads/main'
```

**Cuidado:** Coloque a comparação inteira dentro da mesma expressão. `${{ github.event_name }} == 'push'` é um texto que nunca é vazio, então é sempre verdadeiro.

**Aprenda:** [Expressões e condições](../../modules/m02/expressions-and-conditions/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsif)

## shell

Escolhe o programa que executa os comandos da etapa, como `bash`, `pwsh` ou `python`.

**Sintaxe**

```yaml
- shell: SHELL
  run: COMMAND
```

**Exemplo**

```yaml
- name: Run the tests and keep the result
  shell: bash
  run: python -m unittest discover -s tests 2>&1 | tee result.txt
```

**Cuidado:** O padrão do Ubuntu não inclui `pipefail`: sem `shell: bash`, uma falha antes do `|` se perde e a etapa fica verde.

**Aprenda:** [Steps e shells](../../modules/m01/steps-and-shells/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsshell)

## working-directory

Escolhe a pasta onde os comandos da etapa são executados.

**Sintaxe**

```yaml
- working-directory: FOLDER
  run: COMMAND
```

**Exemplo**

```yaml
- name: Compare the checksum
  working-directory: dist
  run: sha256sum --check SHA256SUMS
```

**Cuidado:** Só funciona com `run`; uma action tem as próprias entradas para caminhos. O caminho começa na raiz do workspace, não na pasta da etapa anterior.

**Aprenda:** [Compartilhar artefatos entre jobs](../../modules/m05/sharing-artifacts/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsworking-directory)

## continue-on-error

Permite que o job continue quando esta etapa falha. Em um job, permite que a execução passe mesmo se o job falhar.

**Sintaxe**

```yaml
continue-on-error: ${{ CONDITION }}
```

**Exemplo**

```yaml
- name: Look for the changelog
  id: changelog
  continue-on-error: ${{ github.event_name == 'pull_request' }}
  run: test -f CHANGELOG.md
```

**Cuidado:** Um `true` fixo esconde a falha para sempre. Depois de uma falha permitida, `steps.changelog.outcome` diz `failure`, mas `conclusion` diz `success`.

**Aprenda:** [Timeouts e falhas](../../modules/m02/timeouts-and-failures/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepscontinue-on-error)

---

[Guia](../../docs/localized/README.pt-BR.md) · [Referência](../README.pt-BR.md) · [Anterior: Chaves de workflow e job](../workflow-and-job-keys/README.pt-BR.md) · [Próxima: Contextos](../contexts/README.pt-BR.md)
