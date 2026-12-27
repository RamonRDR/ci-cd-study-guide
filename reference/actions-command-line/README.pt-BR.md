# Actions na linha de comando

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Comandos do `gh`, a linha de comando do GitHub, para iniciar, ler e publicar do seu terminal ou de um job.

## gh workflow run

Inicia um workflow que tem `workflow_dispatch` e dá um valor a cada entrada com `-f`.

**Sintaxe**

```bash
gh workflow run FILE --ref BRANCH -f NAME=VALUE
```

**Exemplo**

```bash
gh workflow run daily.yml -f detail=full
```

**Cuidado:** Sem `--ref`, ele usa o arquivo da branch padrão, não o da branch em que você está.

**Aprenda:** [Execuções manuais e agendadas](../../modules/m01/manual-and-scheduled-runs/README.pt-BR.md) · [Documentação](https://cli.github.com/manual/gh_workflow_run)

## gh run list

Lista as últimas execuções, com o resultado e o número, que os outros comandos pedem.

**Sintaxe**

```bash
gh run list --workflow FILE --branch BRANCH --limit NUMBER
```

**Exemplo**

```bash
gh run list --workflow tests.yml --branch main --limit 5
```

**Cuidado:** Por padrão, mostra 20 execuções de todas as branches. Filtre por branch ou por `--commit` antes de dizer que a sua mudança passou.

**Aprenda:** [Ler uma execução com falha](../../modules/m08/reading-a-failed-run/README.pt-BR.md) · [Documentação](https://cli.github.com/manual/gh_run_list)

## gh run view

Mostra uma execução e os jobs dela. Com `--log-failed`, imprime só o log das etapas que falharam.

**Sintaxe**

```bash
gh run view RUN_ID --log-failed
```

**Exemplo**

```bash
gh run view 1234567890 --log-failed
```

**Cuidado:** O número é o da execução, vindo de `gh run list`, não o do pull request. O primeiro erro do log importa mais do que a última linha.

**Aprenda:** [Ler uma execução com falha](../../modules/m08/reading-a-failed-run/README.pt-BR.md) · [Documentação](https://cli.github.com/manual/gh_run_view)

## gh run rerun

Executa de novo todos os jobs de uma execução ou, com `--failed`, só os que falharam e os que dependem deles.

**Sintaxe**

```bash
gh run rerun RUN_ID --failed
```

**Exemplo**

```bash
gh run rerun 1234567890 --failed --debug
```

**Cuidado:** Ele repete o mesmo commit, então nunca testa uma correção feita depois. Funciona por 30 dias após a primeira execução.

**Aprenda:** [Novas execuções e checks instáveis](../../modules/m08/reruns-and-flaky-checks/README.pt-BR.md) · [Documentação](https://cli.github.com/manual/gh_run_rerun)

## gh secret set

Salva um segredo no repositório, ou em um ambiente com `--env`. Pede o valor sem mostrá-lo.

**Sintaxe**

```bash
gh secret set NAME
```

**Exemplo**

```bash
gh secret set WAREHOUSE_KEY
```

**Cuidado:** Não escreva o valor no comando com `--body`: ele fica no histórico do seu terminal. O GitHub nunca mostra de novo um segredo salvo.

**Aprenda:** [Segredos](../../modules/m04/secrets/README.pt-BR.md) · [Documentação](https://cli.github.com/manual/gh_secret_set)

## gh release create

Cria uma release para uma tag, com as notas e os arquivos.

**Sintaxe**

```bash
gh release create TAG --verify-tag --draft --notes-file FILE ASSET
```

**Exemplo**

```bash
gh release create v0.2.0 --verify-tag --draft --title "Stockline v0.2.0" --notes-file dist/notes.md dist/stockline.pyz dist/SHA256SUMS
```

**Cuidado:** Sem `--verify-tag`, ele cria sozinho uma tag que falta, no último commit da branch padrão. Sem `--draft`, a página fica pública na hora.

**Aprenda:** [Uma release a partir de uma tag](../../modules/m06/release-from-a-tag/README.pt-BR.md) · [Documentação](https://cli.github.com/manual/gh_release_create)

## gh attestation verify

Verifica se um arquivo tem uma declaração assinada do repositório que você indica.

**Sintaxe**

```bash
gh attestation verify FILE --repo OWNER/REPOSITORY
```

**Exemplo**

```bash
gh attestation verify dist/stockline.pyz --repo ana/stockline-practice --signer-workflow ana/stockline-practice/.github/workflows/package.yml --source-ref refs/heads/main
```

**Cuidado:** Só com `--owner`, um arquivo de qualquer repositório dessa conta é aceito. Indique também o workflow e a branch.

**Aprenda:** [Atestados de origem](../../modules/m05/provenance-attestations/README.pt-BR.md) · [Documentação](https://cli.github.com/manual/gh_attestation_verify)

---

[Guia](../../docs/localized/README.pt-BR.md) · [Referência](../README.pt-BR.md) · [Anterior: Ambientes e deploys](../environments-and-deployments/README.pt-BR.md) · [Próxima: Erros comuns](../common-errors/README.pt-BR.md)
