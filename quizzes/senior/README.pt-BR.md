# Quiz Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escreva suas respostas antes de abrir a página de respostas. Compare de forma exata: uma letra, verdadeiro ou falso, ou o texto.

## Questão 1

`postgres` só roda quando o job `changes` diz que o código do banco mudou. Em um pull request que muda esse código, o nome do output tem um erro de escrita, então `postgres` é pulado. Os outros dois jobs têm sucesso. A verificação obrigatória é `result`, abaixo. O que ela mostra?

```yaml
  result:
    needs: [changes, test, postgres]
    if: always()
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Refuse a failure
        if: contains(needs.*.result, 'failure')
        run: exit 1
```

- **A.** Pulada, porque um dos jobs de que ela precisa foi pulado
- **B.** Vermelha, porque `always()` pede o sucesso de todos os jobs
- **C.** Pendente, porque `postgres` nunca informa um resultado a ela
- **D.** Verde, porque `skipped` não é a palavra que ela procura

## Questão 2

Uma nuvem dá acesso a jobs cujo `sub` termina em `environment:production` para o seu repositório. O ambiente `production` existe, mas ninguém configurou regras nele. Quem consegue esse acesso?

- **A.** Qualquer workflow do repositório que declare esse ambiente, de qualquer branch
- **B.** Só workflows de `main`, porque um ambiente nasce preso à branch padrão
- **C.** Ninguém, porque um ambiente sem revisores não entra no claim
- **D.** Qualquer repositório do mesmo dono que tenha um ambiente com esse nome

## Questão 3

Aqui um arquivo faz o papel da página de uma release: `publish` cria a página ou compara com o que está lá. A etapa tem `shell: bash`. Escreva a última linha que ela mostra.

```bash
publish() {
  if [ ! -e page ]; then
    cp "$1" page
    echo "created"
  elif cmp -s "$1" page; then
    echo "unchanged"
  else
    echo "refused"
    return 1
  fi
}
python tools/package.py one > log.txt
publish one/stockline.pyz
publish one/stockline.pyz
echo "# a small comment" >> app/stock.py
python tools/package.py two > log.txt
publish two/stockline.pyz
echo "finished"
```

## Questão 4

Um workflow com `pull_request` mede o pacote e guarda o número no artefato `size.txt`. Um segundo, com `workflow_run` e `pull-requests: write`, escreve esse número no pull request, também para forks. Como o segundo deve tratar o arquivo?

- **A.** Como arquivo próprio, porque um artefato é escrito por um workflow do repositório
- **B.** Como uma pista: trazer o código do pull request e medir o pacote de novo
- **C.** Como texto de fora: aceitar só dígitos e passar o valor por `env`
- **D.** Como seguro, se o primeiro workflow guardar um checksum e o segundo comparar

## Questão 5

Seu workflow assina o pacote em todas as branches. Um cliente verificou um pacote só com `--repo`, e o comando aceitou. Depois você descobre que ele veio da branch `experiment`, que ninguém revisou. O atestado está errado, e o que você muda?

- **A.** Está errado: executar os testes antes da assinatura, para ela cobrir a revisão
- **B.** Está certo: assinar só em `main` e verificar também com `--source-ref`
- **C.** Está certo: verificar com `--owner`, que olha a conta que assinou
- **D.** Está errado: publicar `SHA256SUMS`, que só combina com o pacote revisado

## Questão 6

De um commit, o pipeline constrói duas imagens: uma com `--build-arg TARGET=staging` e, depois da aprovação, outra com `--build-arg TARGET=production`. O argumento só grava o endereço do banco na imagem. A equipe diz que staging aprova o que vai para produção. Qual é a sua revisão?

- **A.** Aceitar: o mesmo commit e a mesma receita dão o mesmo programa
- **B.** Dar às duas imagens uma só tag, para a aprovação valer para as duas
- **C.** Construir uma vez, passar o endereço no início e promover esse digest
- **D.** Construir a segunda imagem antes e repetir nela os testes de unidade

## Questão 7

Uma versão nova acrescenta uma coluna opcional, e a versão anterior ainda está em execução. Os dois últimos comandos são a inserção da versão anterior, escrita de duas formas. Escreva a linha que o programa mostra.

```python
import sqlite3

table = sqlite3.connect(":memory:")
table.execute("CREATE TABLE movements (sku TEXT NOT NULL, change INTEGER NOT NULL)")
table.execute("ALTER TABLE movements ADD COLUMN reason TEXT")


def attempt(command):
    try:
        table.execute(command)
        return "accepted"
    except sqlite3.OperationalError:
        return "refused"


print(attempt("INSERT INTO movements VALUES ('NUT-M8', 5)"),
      attempt("INSERT INTO movements (sku, change) VALUES ('NUT-M8', 5)"))
```

## Questão 8

Quatro cópias de um serviço leem a mesma tabela. A versão nova grava um valor que não existia, `reserved`, na coluna `status`, e a versão atual para com um erro quando lê um valor desconhecido. As tabelas não mudam. Como você entrega isso com um deploy rolling?

- **A.** Em uma entrega, uma cópia por vez, com uma longa espera entre as cópias
- **B.** Em duas entregas: uma que só lê o valor e outra, depois, que o grava
- **C.** Em uma entrega com blue-green, que nunca tem duas versões ao mesmo tempo
- **D.** Em uma entrega, com volta automática no primeiro erro de uma cópia antiga

## Questão 9

Uma mudança ruim foi revertida em `main`, e o código agora é idêntico ao da última versão boa. A imagem que o pipeline publica a partir desse commit ainda precisa passar por staging, porque não é a imagem que funcionava antes.

- Verdadeiro
- Falso

## Questão 10

O workflow chamado, `deploy.yml`, precisa saber a região. Alguém escreveu o arquivo abaixo, que faz a chamada, e o GitHub o recusa. Como a região chega lá?

```yaml
name: Release
on:
  push:
    branches: [main]
permissions:
  contents: read
jobs:
  deploy:
    uses: ./.github/workflows/deploy.yml
    env:
      REGION: south
```

- **A.** Declarar uma entrada em `deploy.yml` e passar o valor por `with`
- **B.** Levar `env` para o topo do arquivo, onde todo job pode lê-lo
- **C.** Guardar a região como segredo e acrescentar `secrets: inherit` ao job
- **D.** Gravá-la em `GITHUB_ENV` em um primeiro job e acrescentar `needs` a este

## Questão 11

Oito verificações pequenas são feitas em oito jobs de um repositório privado. Cada job leva 15 segundos para preparar e 5 segundos para verificar. Você junta tudo em um job, que prepara uma vez e faz as oito verificações em sequência. Se cada job é arredondado para cima até um minuto inteiro, quantos minutos a menos cada execução custa? Escreva só o número.

## Questão 12

Uma verificação semanal de segurança, iniciada por `schedule`, parou há meses e ninguém percebeu. Ela já foi ligada de novo. O que torna visível o próximo silêncio?

- **A.** Uma última etapa com `if: failure()` que envia uma mensagem a toda a equipe
- **B.** Um intervalo menor, todo dia, para uma execução perdida ser logo substituída
- **C.** Um resumo em cada execução com o número e a data das verificações feitas
- **D.** Uma pessoa responsável, ou um monitor externo, que olha a data da última execução

---

[Guia](../../docs/localized/README.pt-BR.md) · [Respostas](../../quizzes/senior/answers/README.pt-BR.md)
