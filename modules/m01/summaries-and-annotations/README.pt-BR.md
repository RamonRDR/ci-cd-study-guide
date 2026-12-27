# Resumos e anotações

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Publicar um resumo curto e anotações que mostram a causa de uma falha sem abrir o log

## Pré-requisitos

[Execuções manuais e agendadas](../manual-and-scheduled-runs/README.pt-BR.md).

## Conceitos

Um log responde "o que aconteceu, linha por linha". Uma pessoa com um pull request vermelho tem uma pergunta mais curta: o que está errado, e onde? Duas ferramentas [respondem](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands) sem abrir o log.

- **Resumo:** um texto em Markdown na página da execução. A variável `GITHUB_STEP_SUMMARY` tem o caminho de um arquivo, e o que uma etapa escreve nesse arquivo aparece lá. Use `>>`, que acrescenta uma linha; um só `>` apaga o que a etapa escreveu antes.
- **Anotação:** uma mensagem ligada a um arquivo e a uma linha. Uma etapa imprime uma linha em um formato especial, e o GitHub a mostra na página da execução e ao lado daquela linha no pull request. Existem três níveis: `error`, `warning` e `notice`.

```text
::error file=app/stock.py,line=5,title=Wrong limit::Use 1_000_000
```

Uma anotação é só uma mensagem. Nem mesmo `::error` faz a etapa falhar; quem faz isso é o código de saída. Escreva a mensagem e depois termine com `exit 1`.

## Exemplos

A primeira aula deste guia tinha um erro de digitação, `100_000`, que nenhum teste notou. Esta etapa protege aquela linha. Ela fica em `tests.yml`, depois do checkout:

```yaml
      - name: Check the limit
        run: |
          echo "### Limit of a movement" >> "$GITHUB_STEP_SUMMARY"
          grep "^LIMIT = " app/stock.py >> "$GITHUB_STEP_SUMMARY"
          if ! grep -q "^LIMIT = 1_000_000$" app/stock.py; then
            line=$(grep -n "^LIMIT = " app/stock.py | cut -d: -f1)
            echo "::error file=app/stock.py,line=$line,title=Wrong limit::Use 1_000_000"
            exit 1
          fi
```

`grep` acha uma linha, e `grep -n` também dá o número dela. O resumo é escrito antes da verificação, então ele existe mesmo quando a etapa falha. No PowerShell, o caminho é `$env:GITHUB_STEP_SUMMARY`:

```powershell
"### Limit of a movement" >> $env:GITHUB_STEP_SUMMARY
```

## Resultados esperados

Com `LIMIT = 100_000` no código, o act mostrou a anotação, a etapa vermelha e o resumo:

```text
::error file=app/stock.py,line=5,title=Wrong limit::Use 1_000_000
Failure - Main Check the limit
Summary - ### Limit of a movement
LIMIT = 100_000
```

As linhas estão reduzidas. A forma como o GitHub as desenha na página vem da documentação, porque o act não tem páginas.

## Erros comuns

Copiar o log inteiro para o resumo: ninguém lê, e cada etapa tem um limite de 1 MiB. Criar uma anotação para cada coisa pequena: o GitHub guarda [10 de cada nível por etapa e 50 por job](https://github.com/actions/toolkit/blob/main/docs/problem-matchers.md#limitations). Esquecer `file` e `line`: a mensagem aparece, mas não leva ao código.

## Segurança

Em um repositório público, todo mundo pode ler resumos e anotações, assim como o log. Nunca escreva ali uma senha, um token ou o ambiente inteiro "para investigar".

## Atividade guiada

Esta etapa deveria publicar a versão e falhar quando ela não é 9.9.9, um número inventado. Ela tem três erros:

```yaml
# Bad example: find three errors.
      - name: Check the version
        run: |
          echo "### Stockline" > "$GITHUB_STEP_SUMMARY"
          python -m app.server --version > "$GITHUB_STEP_SUMMARY"
          if python -m app.server --version | grep -q "9.9.9"; then
            echo "Version is right" >> "$GITHUB_STEP_SUMMARY"
          else
            echo "::error::Wrong version"
          fi
```

1. Preveja o conteúdo do resumo e a cor da etapa.
2. Copie as linhas de `run` para um arquivo chamado `check.sh`, na pasta `stockline` do guia, e execute no Bash (no Windows, no Git Bash). Desta vez a variável é sua:

```bash
GITHUB_STEP_SUMMARY=summary.md bash -e check.sh
echo $?
cat summary.md
```

3. Conserte os três erros, para que uma pessoa ache a linha errada sem o log. A versão está na linha 2 de `app/__init__.py`. Apague `summary.md` e repita; no fim, apague os dois arquivos.

Compare com a [resposta](../answers/README.pt-BR.md#resumos-e-anotações).

## Resumo

O resumo diz o que foi achado, a anotação diz onde, e o código de saída decide a cor. Escreva poucas linhas que uma pessoa possa usar, e escreva antes que a etapa possa falhar.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Execuções manuais e agendadas](../manual-and-scheduled-runs/README.pt-BR.md) · [Próxima: Revisar um workflow](../reviewing-a-workflow/README.pt-BR.md)
