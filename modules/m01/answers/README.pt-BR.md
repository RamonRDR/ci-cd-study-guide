# M01: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Anatomia de um workflow

1. Sempre. São etapas do mesmo job.
2. Às vezes. Os dois jobs começam juntos, e nada decide qual é mais rápido.
3. Nunca. `three` precisa de `one`, e B faz parte de `one`.
4. Às vezes. É raro, porque D espera um job inteiro, mas `two` pode demorar para receber uma máquina. Nunca dependa disso.
5. Sempre, se houver uma máquina disponível. `two` não sabe que `one` existe.
6. Nunca. B não roda, `one` falha e `three` é pulado.

Uma execução com o act deu a ordem A, C, B, D. A sua pode ser diferente na posição de C. Quando terminar, apague `order.yml`: ele rodaria a cada push.

[Voltar para a aula](../anatomy-of-a-workflow/README.pt-BR.md)

## Eventos e filtros

1. `branches: [master]`. O repositório não tem uma branch com esse nome, então o filtro de `push` nunca combina.
2. `paths` tem só `app/**`. Acrescente `tests/**` e o caminho do arquivo de workflow.
3. `types: [opened]`. Ela substitui a lista padrão, então `synchronize` sumiu. Tire a linha, e o padrão volta.

O actionlint conhece a linguagem do arquivo, e cada uma dessas linhas é válida. Ele não conhece o nome da sua branch, suas pastas nem sua intenção. O arquivo consertado está [aqui](../../../practice/m01/events-and-filters/answer/tests.yml). Repare que `pull_request` não tem `paths`: todo pull request é testado, e o filtro só economiza tempo na `main`.

[Voltar para a aula](../events-and-filters/README.pt-BR.md)

## Jobs e runners

Parte um. Esta é a saída de uma execução com o act, reduzida:

```text
[Two machines/write]   | 10 units
[Two machines/write]   | NOTE is:
[Two machines/write]   Job succeeded
[Two machines/read ]   | cat: report.txt: No such file or directory
[Two machines/read ]   Job failed
```

O arquivo fica no disco da primeira máquina, então a segunda etapa o lê. A variável morreu com o shell da primeira etapa. O job `read` tem outra máquina, onde o arquivo nunca existiu; `needs` dá a ordem, não os arquivos.

O conserto mais simples é mover a etapa "Look from another job" para o fim de `write` e apagar `read`. Se o trabalho depende dos mesmos arquivos, em geral é um job só. Artefatos podem levar um arquivo entre jobs, e um módulo mais adiante usa isso.

Parte dois:

1. `ubuntu-latest`. A versão que importa está fixada, e a imagem continua com suporte sem trabalho.
2. `ubuntu-24.04`, com uma nota do motivo e um plano para sair dela, porque essa imagem também será aposentada.
3. `windows-latest`. Só o Windows pode provar isso. Mantenha as outras verificações no Ubuntu.

[Voltar para a aula](../jobs-and-runners/README.pt-BR.md)

## Steps e shells

Os dois jobs ficam verdes, e os dois estão errados:

- **Ubuntu:** os testes vêm antes de `| tee result.txt`. O `tee` copia o texto para a tela e para um arquivo e termina com zero. Sem `pipefail`, só o `tee` conta.
- **Windows:** `shell: cmd` não para em uma linha que falha. O comando da versão vem por último e funciona, então a etapa termina com zero. Tirar só o `cmd` daria o PowerShell, com o mesmo resultado.

O bloco em `defaults` conserta o Ubuntu. A etapa do Windows tem o próprio `shell`, e o valor mais específico vence, então você também precisa tirar essa linha. Aí os dois jobs usam Bash com `pipefail`. O arquivo consertado está [aqui](../../../practice/m01/steps-and-shells/answer/shells.yml).

O job Ubuntu da resposta rodou com o act e ficou verde com os testes corretos. O job Windows só foi lido, porque o act não tem uma máquina Windows.

[Voltar para a aula](../steps-and-shells/README.pt-BR.md)

## Usar actions

1. A que a imagem tiver. A entrada está escrita `python_version`, com sublinhado, então a action não recebe nenhuma versão. Em uma execução com o act, ela disse:

```text
The `python-version` input is not set.  The version of Python currently in `PATH` will be used.
```

A etapa ficou verde mesmo assim. Na imagem de dezembro de 2026, isso seria o Python 3.14, não o 3.12. O actionlint também não acha esse erro, porque não conhece as entradas de uma action fixada por SHA.

2. O padrão de `persist-credentials` é `true`: ele deixa a chave configurada para os comandos Git das próximas etapas. Este job só lê o código uma vez, então não precisa disso.

3. Não. É uma linha, funciona na sua máquina, e uma action só acrescentaria código em que confiar.

O arquivo consertado está [aqui](../../../practice/m01/using-actions/answer/tests.yml). O terceiro problema do verificador é a entrada com erro de digitação: troque o sublinhado por um hífen.

[Voltar para a aula](../using-actions/README.pt-BR.md)

## Execuções manuais e agendadas

O arquivo inicial roda todos os dias às 03:17 UTC, que é 00:17 em Brasília. O comentário do arquivo diz outra coisa, e ninguém confere comentários. Os cinco consertos:

- `cron: "17 6 * * 1"`: some três horas para chegar ao UTC, e 1 no último campo é segunda-feira.
- `type: choice` com `options`. Como texto livre, alguém poderia escrever `3,12` e só descobrir em uma execução vermelha. As versões precisam de aspas.
- `inputs.python || '3.12'`: sem isso, a execução agendada dá uma versão vazia, e os testes usam o Python da imagem.
- `REASON` em `env`, com `scheduled run` como valor quando não há entrada.
- `echo "Reason: $REASON"`: o texto de uma pessoa chega como dado. Escrito direto dentro de `run`, ele viraria parte do script.

O arquivo consertado está [aqui](../../../practice/m01/manual-and-scheduled-runs/answer/python-check.yml). Com o act, ele mostrou `Reason: scheduled run` para o agendamento. Só a versão 3.12 foi testada.

[Voltar para a aula](../manual-and-scheduled-runs/README.pt-BR.md)

## Resumos e anotações

1 e 2. A etapa fica verde e o título se perde. Esta é a saída real:

```text
::error::Wrong version
0
stockline 0.2.0
```

3. Os três erros:

- O segundo `>` apagou o título. Use `>>` em todas as linhas.
- `::error` não faz a etapa falhar. Acrescente `exit 1`.
- A anotação não tem arquivo, linha nem o valor encontrado.

```yaml
      - name: Check the version
        run: |
          version=$(python -m app.server --version)
          echo "### Stockline" >> "$GITHUB_STEP_SUMMARY"
          echo "Found: $version" >> "$GITHUB_STEP_SUMMARY"
          if [ "$version" != "stockline 9.9.9" ]; then
            echo "::error file=app/__init__.py,line=3,title=Wrong version::Expected stockline 9.9.9, found $version"
            exit 1
          fi
```

Agora os mesmos três comandos mostram:

```text
::error file=app/__init__.py,line=3,title=Wrong version::Expected stockline 9.9.9, found stockline 0.2.0
1
### Stockline
Found: stockline 0.2.0
```

[Voltar para a aula](../summaries-and-annotations/README.pt-BR.md)

## Revisar um workflow

1 e 3. Os achados, na ordem da tabela:

- **Evento:** não há `pull_request`, e `push` não tem branch. Um pull request de um fork não seria testado antes do merge.
- **Permissões:** `write-all` dá todas as permissões a um job que só lê.
- **Versões:** `checkout@main` roda o que estiver naquela branch hoje. `3.x` significa qualquer Python 3. `ubuntu-22.04` perde o suporte [em 17 de abril de 2027](https://github.com/actions/runner-images/issues/14254).
- **Limite de tempo:** nenhum job tem um.
- **Resultado:** o pipe esconde um teste que falha, e o job `report` procura um arquivo que ficou em outra máquina.

Os dois erros do resultado são fáceis de ver em uma execução. Uma cópia do arquivo, só com as versões corrigidas, rodou com o act em um Stockline com um erro plantado. A saída está reduzida:

```text
[Stockline checks/test]   | FAILED (failures=1)
[Stockline checks/test]   Job succeeded
[Stockline checks/report]   | tail: cannot open 'result.txt' for reading: No such file or directory
[Stockline checks/report]   Job failed
```

O job com o teste quebrado fica verde, e o que fica vermelho dá um motivo que não tem nada a ver com isso. Com o arquivo consertado e o mesmo erro plantado, o job `test` falhou, como deveria.

2. Uma boa escolha é `write-all` com `checkout@main`, a falta de `pull_request` e a falha escondida. Por exemplo: "Na etapa `Run the tests`, o resultado dos testes se perde no pipe, então um teste que falha dá um check verde. Acrescente `shell: bash` à etapa. Isso deveria mudar antes do merge." A imagem antiga pode ser uma sugestão.

4. O comentário ao lado de `setup-python` diz `v6.0.0`, mas aquele commit é a versão 7.1.0, como você viu em [Usar actions](../using-actions/README.pt-BR.md). O código que roda está certo; a informação para as pessoas é falsa.

5. O arquivo consertado está [aqui](../../../practice/m01/reviewing-a-workflow/answer/checks.yml). O job `report` desapareceu, e a etapa dele foi para o fim de `test`. Quando um teste falha, essa última etapa não roda; o próximo módulo mostra como mantê-la. Passar no verificador não prova que um workflow é seguro.

[Voltar para a aula](../reviewing-a-workflow/README.pt-BR.md)
