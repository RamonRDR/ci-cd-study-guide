# Correções urgentes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Levar uma correção urgente à produção com rapidez sem pular as verificações que importam

## Pré-requisitos

[Estratégias de deploy](../deployment-strategies/README.pt-BR.md), com o `image.yml` fazendo deploy em `staging` e `production`, e o `rollback.yml`.

## Conceitos

A produção tem um erro que prejudica pessoas agora. Primeiro pergunte: ele chegou no último deploy? Então volte atrás e corrija com calma. Uma correção urgente é para quando voltar não ajuda: o erro é antigo, o banco já mudou ou a versão anterior tem um problema pior.

Se a `main` está pronta para ir à produção, faça a correção nela, como sempre. Se ela tem trabalho que não está pronto, comece uma branch pequena a partir do commit que está rodando em produção, por exemplo `hotfix/0.2.1`. A branch tem a produção e uma correção, e mais nada.

A urgência pode encurtar a espera, nunca a prova:

| Pode encurtar | Nunca pule |
|---|---|
| O tamanho: uma correção, sem limpeza | Os testes |
| A espera por quem revisa: chame alguém agora | Uma segunda pessoa que leia o diff, se você tem equipe |
| O wait timer e o dia da semana | A homologação com a mesma imagem e a aprovação |
| A explicação longa, que fica para amanhã | A verificação depois do deploy e o registro |

## Exemplos

O caminho precisa existir antes do dia ruim. No `image.yml`, por pull request:

1. Em `on.push`, escreva `branches: [main, "hotfix/*"]`.
2. No job `image`, depois do checkout, execute os testes. Até agora eles só rodavam no `tests.yml`, e o que protegia a `main` era o ruleset. Esta branch não tem essa proteção.

```yaml
      - name: Run the tests
        run: python3 -W error -m unittest discover -s tests
```

3. O job `publish` aceita os dois tipos de branch:

```yaml
    if: github.ref == 'refs/heads/main' || startsWith(github.ref, 'refs/heads/hotfix/')
```

4. A última etapa dele vira duas. A tag `main` só se move na `main`, e o digest é sempre registrado:

```yaml
      - name: Move the tag main
        if: github.ref == 'refs/heads/main'
        env:
          IMAGE: ${{ steps.name.outputs.image }}
        run: |
          docker tag "$IMAGE" "${IMAGE%:*}:main"
          docker push "${IMAGE%:*}:main"
      - name: Record the digest
        id: digest
        env:
          IMAGE: ${{ steps.name.outputs.image }}
        run: |
          digest="$(docker buildx imagetools inspect "$IMAGE" --format '{{.Manifest.Digest}}')"
          echo "Published: ${IMAGE%:*}@$digest" >> "$GITHUB_STEP_SUMMARY"
          echo "image=${IMAGE%:*}@$digest" >> "$GITHUB_OUTPUT"
```

Em Settings, adicione a branch `hotfix/*` aos ambientes `staging` e `production`. No dia ruim, pegue o commit no resumo do último deploy, no lugar de `COMMIT`:

```bash
git switch -c hotfix/0.2.1 COMMIT
```

Corrija o erro com um teste, aumente a versão, escreva a nota e faça o push da branch. Abra o pull request para a `main` no mesmo momento: ele mostra o diff a quem aprova, executa o `result` e traz a correção de volta. Depois desse merge, a `main` faz deploy em homologação e espera você na produção: não aprove antes de o trabalho inacabado dela estar pronto. A tag v0.2.1 vai no commit da correção.

## Resultados esperados

O `image.yml` novo rodou com o act em uma branch `hotfix/0.2.1`, com o registry na nossa máquina. Os quatro jobs rodaram. "Move the tag main" foi pulada, e homologação e produção receberam o digest do commit novo. O act não pede aprovação e não conhece as regras dos ambientes, então essa parte vem da documentação.

## Erros comuns

Começar de um commit mais antigo que os seus jobs de deploy, como a tag v0.2.0: a branch traz o próprio `image.yml` antigo, e nenhum deploy acontece. Colocar "só mais uma coisinha" na branch: se algo quebrar, você não sabe qual das duas foi. Esquecer de levar a correção para a `main`: o próximo deploy normal traz o erro de volta. Se o pull request tiver um conflito, os checks dele [não rodam](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request) até você resolver.

## Segurança

Quem quer passar um código ruim usa a palavra "urgente". Por isso o caminho rápido tem a mesma aprovação e nenhum botão secreto. Se um dia for mesmo preciso pular as regras, quem administra faz isso às claras, escreve o motivo, e a equipe lê no dia seguinte.

## Atividade guiada

Primeira parte, só com Git, em uma pasta nova e vazia. No Windows, use o Git Bash. A `main` tem uma tela inacabada, e a produção tem um erro no limite:

```bash
git init --initial-branch=main urgent
cd urgent
echo "limit = 100" > stock.txt
git add stock.txt
git commit -m "release in production"
git tag production-now
echo "new screen, not finished" > screen.txt
git add screen.txt
git commit -m "start the new screen"
git switch -c hotfix/0.2.1 production-now
echo "limit = 1000" > stock.txt
git commit -am "fix the limit"
```

1. Preveja quais arquivos existem agora e a saída de `git diff --stat production-now`. Depois olhe.
2. Qual limite a `main` tem? O que acontece no próximo deploy normal? Corrija com `git switch main` e `git merge --no-edit hotfix/0.2.1` e olhe os arquivos de novo. No seu repositório de verdade, esta etapa é o pull request.

Segunda parte. Depois de uma noite ruim, uma equipe acrescentou uma opção "hurry", de pressa. Na pasta do guia:

```bash
python practice/check.py m07/urgent-fixes
```

```text
Checking practice/m07/urgent-fixes/start/image.yml
problem: on.workflow_dispatch: expected (nothing), found {"inputs": {"hurry": {"description": "Skip what takes time", "type": "boolean"}}}
problem: jobs.image.steps.1.if: expected (nothing), found ${{ !inputs.hurry }}
problem: jobs.publish.if: expected github.ref == 'refs/heads/main' || startsWith(github.ref, 'refs/heads/hotfix/'), found (nothing)
problem: jobs.publish.steps.4.if: expected github.ref == 'refs/heads/main', found (nothing)
problem: jobs.staging.steps.3.if: expected (nothing), found ${{ !inputs.hurry }}
problem: jobs.production.needs: expected ["image", "publish", "staging"], found ["image", "publish"]
problem: jobs.production.environment: expected production, found (nothing)
Result: 7 problem(s).
```

Quais dos sete economizam tempo, e quanto? Qual deles deixa a branch de qualquer pessoa chegar à produção? Conserte o arquivo, apague a pasta `urgent` e compare com a [resposta](../answers/README.pt-BR.md#correções-urgentes).

## Resumo

Volte atrás se puder. Se não, parta do que roda em produção, corrija uma coisa e use o mesmo caminho: testes, uma imagem, homologação, aprovação, verificação. Depois leve a correção para a `main` no mesmo dia.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Estratégias de deploy](../deployment-strategies/README.pt-BR.md)
