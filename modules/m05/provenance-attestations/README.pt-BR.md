# Atestados de origem

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Verificar onde um artefato foi construído e dizer o que um atestado não prova

## Pré-requisitos

[Tags, digests e labels](../tags-digests-and-labels/README.pt-BR.md), com os jobs `package` e `smoke` no `package.yml`. Para verificar, instale o [GitHub CLI](https://cli.github.com/) e faça login com `gh auth login`.

## Conceitos

Um checksum diz que dois arquivos são iguais. Ele não diz quem os fez. Um atestado é uma frase assinada que diz: "o arquivo com este checksum foi produzido por este workflow, neste repositório, a partir deste commit". A assinatura usa uma identidade temporária do job, o mesmo mecanismo que você viu na última aula do módulo anterior, então não há chave para guardar nem para perder.

Quem recebe o arquivo verifica a frase. Nada melhora se ninguém verifica. E a frase é sobre a origem, não sobre a qualidade:

| Ele prova | Ele não prova |
|---|---|
| Qual repositório e workflow produziram o arquivo | Que o código está correto ou livre de linhas maliciosas |
| De qual commit e branch | Que alguém revisou esse commit |
| Que o arquivo não mudou depois da assinatura | Que os testes passaram ou que as bibliotecas não têm problema conhecido |

Em dezembro de 2026, workflows novos usam a action [`actions/attest`](https://github.com/actions/attest). A mais antiga, `actions/attest-build-provenance`, ainda funciona e, [desde a versão 4](https://github.com/actions/attest-build-provenance), só chama a primeira. Repositórios públicos têm atestados em todos os planos atuais.

## Exemplos

Adicione este job ao `package.yml`, dentro de `jobs`. `id-token: write` permite que o job peça a identidade temporária, e `attestations: write` permite guardar o resultado:

```yaml
  attest:
    needs: smoke
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions:
      contents: read
      id-token: write
      attestations: write
    steps:
      - name: Bring the tested package
        uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: stockline
          path: dist
      - name: Sign where it came from
        uses: actions/attest@1e69f48acb82d1966a394da916b4c1698aa569d6 # v4.2.2
        with:
          subject-path: dist/stockline.pyz
```

Depois que a mudança estiver na `main` e a execução ficar verde, verifique. O build é reproduzível, então você nem precisa baixar o arquivo: construa na sua máquina, a partir do mesmo commit, e pergunte ao GitHub sobre ele. Use a sua conta no lugar de `ana`:

```bash
python tools/package.py
gh attestation verify dist/stockline.pyz --repo ana/stockline-practice --signer-workflow ana/stockline-practice/.github/workflows/package.yml --source-ref refs/heads/main
```

## Resultados esperados

Não pudemos testar esta parte: o act não fornece a identidade temporária do GitHub, e assinar publicaria um registro. O job foi conferido com o actionlint e com a documentação da action, e as opções do comando, com o código-fonte do `gh`. Esse código mostra "Verification succeeded!" quando o arquivo tem um atestado que atende a todas as condições e termina com erro quando não tem. Anote o que você vê na sua execução.

## Erros comuns

Assinar antes dos testes: a assinatura dá boa aparência a um arquivo que talvez não funcione. Assinar o arquivo `SHA256SUMS` e verificar o pacote: o checksum assinado é o da lista. Verificar só com `--owner`: um arquivo de qualquer repositório daquela conta é aceito.

## Segurança

Em um repositório público, o atestado também vai para um [registro público que ninguém consegue apagar](https://docs.github.com/en/actions/concepts/security/artifact-attestations), com o nome do repositório e do workflow. Assine o que as pessoas vão usar, não todo build de teste. E não dê essas duas permissões a um job que executa código de um pull request.

## Atividade guiada

Parte um. Alguém executa a verificação do exemplo, com `ana/stockline-practice`. Para cada arquivo, diga se ele é aceito e se ser aceito basta para usá-lo com confiança:

1. O pacote assinado na `main`, com um espaço acrescentado no fim.
2. O mesmo pacote, sem mudanças, baixado de outro site com o nome `stock.pyz`.
3. Um pacote com uma linha de código a mais, assinado pelo mesmo workflow em um fork, `bia/stockline-practice`.
4. Um pacote cujo código deixa o estoque ficar abaixo de zero. A mudança entrou na `main` sem revisão.

Parte dois. Na pasta do guia:

```bash
python practice/check.py m05/provenance-attestations
```

```text
Checking practice/m05/provenance-attestations/start/package.yml
problem: job attest, step 2: action without a full commit SHA: actions/attest@v4
problem: job attest: permission not needed: contents: write
problem: jobs.attest.permissions.attestations: expected write, found (nothing)
problem: jobs.attest.needs: expected smoke, found package
problem: jobs.attest.if: expected github.ref == 'refs/heads/main', found (nothing)
Result: 5 problem(s).
```

Diga quais problemas param o job e quais produzem uma assinatura que merece menos confiança. Conserte o arquivo e compare com a [resposta](../answers/README.pt-BR.md#atestados-de-origem).

## Resumo

Um atestado liga um arquivo ao workflow e ao commit que o produziram. Assine o arquivo testado, só na `main`, e verifique com o repositório, o workflow e a branch. Depois julgue o código por outros meios.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Tags, digests e labels](../tags-digests-and-labels/README.pt-BR.md)
