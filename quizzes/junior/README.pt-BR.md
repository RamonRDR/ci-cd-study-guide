# Quiz Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escreva suas respostas antes de abrir a página de respostas. Compare de forma exata: uma letra, verdadeiro ou falso, ou o texto.

## Questão 1

Uma etapa executa só o comando abaixo. Essa opção não existe, então o programa mostra `usage: stockline [--version]` e termina com código 2. O que o pipeline mostra?

```bash
python -m app.server --versions
```

- **A.** Uma etapa verde, porque o programa só mostrou uma ajuda
- **B.** Um aviso, porque só o código 1 significa falha
- **C.** Uma etapa vermelha, porque o código de saída não é zero
- **D.** Uma etapa verde, a não ser que outro comando leia a mensagem

## Questão 2

Cada mudança que entra em `main` é testada, empacotada uma vez e iniciada em um ambiente de teste pelo pipeline. Depois, a pessoa de plantão aperta um botão, e o mesmo pacote vai para produção. Qual mudança transformaria isso em deploy contínuo?

- **A.** Tirar o botão, para cada mudança aprovada ir para produção
- **B.** Construir um pacote novo para produção depois do botão
- **C.** Executar os mesmos testes em toda branch, não só em `main`
- **D.** Deixar o pipeline apertar o botão uma vez por dia, em hora fixa

## Questão 3

Você executou o actionlint, o verificador do guia e cada comando do workflow na sua máquina, e tudo estava certo. Qual problema ainda pode aparecer só no GitHub?

- **A.** Uma chave de um job está escrita com uma letra a menos
- **B.** Um job não tem limite de tempo e poderia durar horas
- **C.** O comando de teste aponta para uma pasta que não existe
- **D.** O token do job não tem permissão para uma das etapas

## Questão 4

Um workflow tem os eventos abaixo. No mesmo repositório, você envia a nova branch `add-report`, abre um pull request dela para `main` e depois envia mais um commit para `add-report`. Quantas execuções desse workflow começam?

```yaml
on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
```

- **A.** Quatro: cada envio inicia uma, e cada mudança do pull request também
- **B.** Duas: uma pelo pull request e uma pelo commit posterior
- **C.** Uma: o commit posterior só atualiza a execução que existe
- **D.** Nenhuma: `add-report` não está em nenhum dos dois filtros

## Questão 5

A primeira etapa de um job instala um programa em uma pasta do `PATH`. A segunda etapa do mesmo job é um shell novo, mas pode usar esse programa sem instalar de novo.

- Verdadeiro
- Falso

## Questão 6

Alguém da equipe fixou o checkout como no arquivo abaixo e diz que está seguro, porque o comentário tem a versão. Qual é o problema?

```yaml
name: Version
on:
  pull_request:
permissions:
  contents: read
jobs:
  version:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e # v7.0.1
        with:
          persist-credentials: false
      - run: python3 -m app.server --version
```

- **A.** O job não declara `permissions`, então pode escrever
- **B.** `persist-credentials: false` impede o download do código
- **C.** O job não tem `needs`, então pode começar antes do checkout
- **D.** O commit depois de `@` está encurtado, e precisa ser completo

## Questão 7

Quantos jobs esta matriz cria? Escreva só o número.

```yaml
strategy:
  matrix:
    os: [ubuntu-latest, windows-latest]
    python: ["3.12", "3.13", "3.14"]
    exclude:
      - os: windows-latest
        python: "3.14"
```

## Questão 8

O job tem um limite de 10 minutos. O programa que `Ask the warehouse` chama nunca responde. O que acontece?

```yaml
steps:
  - name: Ask the warehouse
    timeout-minutes: 2
    run: ./ask-warehouse.sh > answer.log
  - name: Use the answer
    run: ./use-answer.sh
  - name: Show the log
    if: failure()
    run: cat answer.log
```

- **A.** Depois de 10 minutos o job para, e só então a etapa conta como falha
- **B.** Depois de 2 minutos a etapa fica para trás, e `Use the answer` roda
- **C.** Depois de 2 minutos a etapa falha, `Show the log` roda, e o job fica vermelho
- **D.** Depois de 2 minutos o job inteiro para, e `Show the log` não roda

## Questão 9

Uma etapa executa o programa abaixo. Como 5 é maior que 4, o primeiro teste deixa a etapa vermelha.

```python
import unittest


class LimitTests(unittest.TestCase):
    def test_units_are_below_the_limit(self):
        5 <= 4

    def test_total(self):
        self.assertEqual(2 + 2, 4)


unittest.main()
```

- Verdadeiro
- Falso

## Questão 10

Um job está verde, mas hoje demorou um minuto a mais do que ontem. O log diz que o cache do pip não foi encontrado, e depois todos os pacotes foram baixados e instalados com seus hashes. Ninguém mudou o código. O que você faz?

- **A.** Nada: o resultado é bom, e a próxima execução deve voltar a ser rápida
- **B.** Executar de novo até achar o cache, porque este verde não é confiável
- **C.** Fazer o job falhar sem o cache, para ninguém esperar de surpresa
- **D.** Pular a instalação quando o cache faltar, para economizar o minuto

## Questão 11

Um workflow tem `contents: read` como permissão geral. Um job novo, `comment`, escreve um comentário no pull request e não usa o código. O que você acrescenta?

- **A.** `pull-requests: write` no topo, para todos os jobs ficarem iguais
- **B.** `pull-requests: write`, só no job `comment`
- **C.** `contents: write` no job, porque um comentário é conteúdo
- **D.** `write-all` no job, até você saber o que ele usa

## Questão 12

O programa compara checksums SHA-256. Escreva a linha que ele mostra.

```python
from hashlib import sha256
from pathlib import Path

one, two = Path("report.txt"), Path("copy-of-report.txt")
one.write_bytes(b"10 units")
two.write_bytes(one.read_bytes())
first = sha256(one.read_bytes()).digest() == sha256(two.read_bytes()).digest()
two.write_bytes(b"10 units\n")
second = sha256(one.read_bytes()).digest() == sha256(two.read_bytes()).digest()
print(first, second)
```

---

[Guia](../../docs/localized/README.pt-BR.md) · [Respostas](../../quizzes/junior/answers/README.pt-BR.md)
