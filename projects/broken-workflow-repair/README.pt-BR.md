# Broken Workflow Repair

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Encontrar e corrigir todos os defeitos plantados em um workflow.

**Nível:** Junior · **Tempo:** 2-3 horas · **Antes:** [Funções de status e limpeza](../../modules/m02/status-functions-and-cleanup/README.pt-BR.md)

## Contexto

Toda manhã, a pessoa do balcão da oficina olha uma tabela: os testes passaram, e a API funciona? O workflow que a escreve foi mudado por quatro pessoas em uma semana. Agora não há tabela nenhuma, e cada pessoa diz que a sua mudança estava certa.

O arquivo tem 11 defeitos. Alguns param o arquivo inteiro, alguns escondem outros, e alguns deixam tudo verde. Estes são três logs reais do act, encurtados. O primeiro vem do arquivo como está:

```text
Error: workflow is not valid. 'morning.yml': yaml: line 4: did not find expected ',' or ']'
```

O segundo apareceu depois que os três defeitos que param o arquivo foram corrigidos:

```text
[Morning check/tests] 🏁  Job succeeded
[Morning check/api  ]   ✅  Success - Main Start the API
[Morning check/api  ]   | curl: (7) Failed to connect to 127.0.0.1 port 8097 after 0 ms: Couldn't connect to server
[Morning check/api  ]   ❌  Failure - Main Wait until it answers
[Morning check/api  ] 🏁  Job failed
```

Para o terceiro, mais dois foram corrigidos, e alguém quebrou uma regra do estoque de propósito:

```text
[Morning check/tests]   | FAILED (failures=3)
[Morning check/tests]   ✅  Success - Main Run the tests
[Morning check/tests] 🏁  Job succeeded
```

## Requisitos

1. Os três jobs rodam em cada pull request e em cada push no `main`.
2. `tests` fica vermelho quando um teste falha, e entrega a versão do código ao próximo job.
3. `api` inicia o Stockline na porta 8097, compara a versão, registra dois movimentos e compara o estoque. Ele mostra o log da API só depois de uma falha, e sempre para a API.
4. `report` sempre escreve a tabela, e só fica verde quando os dois jobs são um sucesso.
5. Corrija, não reescreva: mantenha os jobs, as etapas e a ordem, para que o revisor leia um diff pequeno.
6. Mantenha um diário com uma linha por defeito: a evidência, a causa, a correção e o que ficou visível depois dela.

## Início

Abra [morning.yml](../../practice/m09/broken-workflow-repair/start/morning.yml). Leia uma vez de cima a baixo e marque o que você suspeita, sem o verificador. Depois corrija na ordem de um caso real: primeiro o que para o arquivo, depois a primeira etapa vermelha, e por último as etapas que estão verdes pelo motivo errado.

O arquivo corrigido vai em `.github/workflows/morning.yml` do seu repositório de prática, por pull request. Para encontrar o último grupo, quebre o Stockline em uma branch e veja quais jobs percebem.

## O que o verificador vê

```bash
python practice/check.py m09/broken-workflow-repair
```

```text
Checking practice/m09/broken-workflow-repair/start/morning.yml
problem: line 5: this list is not supported: [main
Result: 1 problem(s).
```

Um problema, não 11: um arquivo que não pode ser lido não tem jobs para verificar. Depois que você corrige essa linha, o verificador dá o resto, e um número que cresce é progresso. Ele aceita uma correção para cada defeito, a mais simples. Ele não lê o seu diário, e passar nele não prova que um workflow é seguro.

## Rubrica

| Critério | Precisa melhorar | Bom | Excelente |
|---|---|---|---|
| Leitura antes da ferramenta | Começou pelo verificador | Encontrou sozinho pelo menos cinco defeitos | Encontrou os que deixam a execução verde |
| Ordem | Corrigiu de cima a baixo | Seguiu a evidência, um grupo de cada vez | Diz qual defeito escondia qual |
| Tamanho da correção | Reescreveu jobs ou removeu uma verificação | Uma mudança pequena por defeito | Cada mudança tem o motivo no pull request |
| Prova | Uma execução verde | Uma verde, e uma vermelha com o Stockline quebrado | Um exemplo vermelho para os testes, a API e a tabela |

## Extensões

1. Quais dos 11 o actionlint encontraria, e quais ninguém encontraria olhando só a cor da execução?
2. Quatro pessoas mudaram o arquivo em uma semana. Proponha uma regra para a equipe que teria evitado a maior parte disso, e diga quanto ela custa.

Compare com a [solução](solution/README.pt-BR.md).

---

[Guia](../../docs/localized/README.pt-BR.md) · [Solução](solution/README.pt-BR.md) · [Anterior: Two-System Matrix](../two-system-matrix/README.pt-BR.md) · [Próximo: Pipeline with PostgreSQL](../pipeline-with-postgresql/README.pt-BR.md)
