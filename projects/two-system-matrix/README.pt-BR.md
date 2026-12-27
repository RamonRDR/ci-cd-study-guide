# Two-System Matrix

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Provar que o Stockline funciona no Ubuntu e no Windows sem repetir o job.

**Nível:** Junior · **Tempo:** 2-3 horas · **Antes:** [Matriz de execuções](../../modules/m02/matrix-builds/README.pt-BR.md)

## Contexto

A oficina tem dois tipos de máquina: o servidor é Linux, e os três computadores do balcão são Windows. A equipe copiou o job do Linux, trocou o runner e o chamou de `windows`. Desde então a cópia está vermelha, e as pessoas aprenderam a ignorá-la.

A etapa vermelha é "Record one delivery in a file", e a última linha dela é esta. Nós a produzimos no Linux, com uma pasta que não existe, porque não temos uma máquina Windows aqui:

```text
sqlite3.OperationalError: unable to open database file
```

No próximo ano querem experimentar o Python 3.13 e o 3.14. O balcão imprime etiquetas com um programa cujo fornecedor dá suporte ao Windows só até o Python 3.13.

## Requisitos

1. Um job, `tests`, roda em `ubuntu-latest` e `windows-latest` com Python 3.12, 3.13 e 3.14. Nenhuma etapa é escrita duas vezes.
2. O Windows com Python 3.14 não roda, e o arquivo mostra que isso é uma decisão.
3. Uma falha em uma combinação deixa as outras terminarem.
4. Cada combinação roda todos os testes e registra uma entrega em um arquivo de banco de dados. Descubra por que o caminho atual falha e use uma pasta que o GitHub promete em todos os sistemas.
5. Um segundo job, `systems`, dá uma única resposta para a matriz inteira, também quando uma combinação falha. Só o sucesso de todas é um sucesso.
6. As duas cópias não são mais iguais. No pull request, diga o que uma delas tinha deixado de testar.

## Início

Leia [systems.yml](../../practice/m09/two-system-matrix/start/systems.yml) e compare os dois jobs linha por linha, antes de apagar um deles. Depois pergunte ao Python como o Windows lê o caminho. Isto funciona em qualquer sistema:

```bash
python -c "from pathlib import PureWindowsPath as P; print(P('D:/work') / '/tmp/systems.db')"
```

Mantenha as quatro etapas na ordem delas. O arquivo do banco é `systems.db`, e o segundo job tem uma etapa, que recebe o resultado na variável `RESULT`. As condições de que você precisa estão em [Matriz de execuções](../../modules/m02/matrix-builds/README.pt-BR.md) e [Funções de status e limpeza](../../modules/m02/status-functions-and-cleanup/README.pt-BR.md). O arquivo vai em `.github/workflows/systems.yml` do seu repositório de prática, por pull request.

## O que o verificador vê

```bash
python practice/check.py m09/two-system-matrix
```

Ele lê a matriz, a combinação excluída, o caminho, os comandos e o texto exato dos dois jobs. O arquivo inicial dá 12 problemas, e a maioria só diz que algo ainda não existe.

Ele não prova que o Stockline funciona no Windows. Só a execução do seu pull request faz isso: abra um job do Windows e leia o log. Passar no verificador não prova que um workflow é seguro.

## Rubrica

| Critério | Precisa melhorar | Bom | Excelente |
|---|---|---|---|
| Matriz | Há etapas repetidas, ou um valor não é usado | Cinco combinações, e o log prova cada uma | A excluída tem o motivo e uma data para revisar |
| Diagnóstico do caminho | A etapa foi removida ou limitada ao Linux | O caminho funciona nos dois sistemas | Explica qual pasta o Windows procurou |
| Resultado | Pode ficar verde ou sumir depois de uma falha | Um nome, vermelho quando alguma combinação não é sucesso | Um exemplo vermelho aparece no pull request |
| Explicação | Diz só "corrigi o Windows" | Diz o que a cópia tinha deixado de testar | Diz como a nova forma evita que aconteça de novo |

## Extensões

1. O fornecedor anuncia suporte ao Python 3.14 no Windows. O que muda no arquivo, e em que ordem você faz isso?
2. A equipe quer rodar o Windows só no `main`, para ter resposta mais cedo nos pull requests. O que se ganha e o que se perde?

Compare com a [solução](solution/README.pt-BR.md).

---

[Guia](../../docs/localized/README.pt-BR.md) · [Solução](solution/README.pt-BR.md) · [Anterior: First Stockline Pipeline](../first-stockline-pipeline/README.pt-BR.md) · [Próximo: Broken Workflow Repair](../broken-workflow-repair/README.pt-BR.md)
