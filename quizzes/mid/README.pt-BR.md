# Quiz Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escreva suas respostas antes de abrir a página de respostas. Compare de forma exata: uma letra, verdadeiro ou falso, ou o texto.

## Questão 1

Esta etapa tem `shell: bash`. Escreva a última linha que ela mostra. A versão é 0.2.0, e `wc -l` conta linhas.

```bash
python -m app.server --version > version.txt
grep "0.3.0" version.txt | wc -l | tr -d ' '
echo "checked"
```

## Questão 2

Um job deve anunciar só tags de versão, como `v0.3.0`. O workflow dele começa a cada push, e o job tem `if: contains(github.ref, 'release')`. Alguém envia a branch `fix-release-notes`. O que acontece?

- **A.** O job é pulado, porque `github.ref` fica vazio para uma branch
- **B.** O job roda, porque o nome da branch tem esse texto dentro
- **C.** O job é pulado, porque `contains` compara o nome completo
- **D.** O job falha, porque `contains` só funciona com uma lista

## Questão 3

O ruleset de `main` exige a verificação `test (3.12)`, que vem da matriz do job `test`. Um pull request troca a matriz de 3.12 para 3.13, e todos os jobs passam. O que a pessoa que abriu o pull request vê?

- **A.** O merge é permitido, porque a regra acompanha o job no nome novo
- **B.** O merge é permitido, porque uma verificação ausente conta como pulada
- **C.** O merge fica bloqueado, com uma verificação vermelha dizendo que 3.12 falhou
- **D.** O merge fica bloqueado, esperando uma verificação que nunca vai chegar

## Questão 4

O job roda direto no runner, sem `container`. O serviço dele está abaixo, e o PostgreSQL escuta na porta de sempre dentro do container. Qual endereço os testes devem usar?

```yaml
services:
  db:
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    ports: ["5544:5432"]
```

- **A.** `127.0.0.1:5544`
- **B.** `127.0.0.1:5432`
- **C.** `db:5432`
- **D.** `db:5544`

## Questão 5

O título de um pull request chegou à etapa por `env`. Estas duas linhas mostram o mesmo valor e o comando da etapa. Escreva exatamente o que é mostrado.

```bash
TITLE='fix $(date) in reports'
echo "Title: $TITLE"
```

## Questão 6

Um pull request chamado "update setup-python" tem só esta mudança, e as verificações estão verdes. O que muda no pipeline depois do merge?

```text
- uses: actions/setup-python@5fda3b95a4ea91299a34e894583c3862153e4b97 # v7.0.0
+ uses: actions/setup-python@5fda3b95a4ea91299a34e894583c3862153e4b97 # v7.1.0
```

- **A.** Ele usa v7.1.0, porque o GitHub lê a versão do comentário
- **B.** Ele usa v7.1.0, porque essa tag aponta para o mesmo commit
- **C.** A próxima execução é recusada, porque comentário e commit discordam
- **D.** Nada: o mesmo código roda, e o comentário agora está errado

## Questão 7

Uma matriz testa no Ubuntu e no Windows. No fim, cada job envia seu relatório com `actions/upload-artifact` e `name: report`. Os testes passam nos dois sistemas, mas um dos jobs fica vermelho. Qual é o melhor conserto?

- **A.** Pôr o sistema no nome: `report-${{ matrix.os }}`
- **B.** Acrescentar `overwrite: true`, para o último job não achar conflito
- **C.** Acrescentar `continue-on-error` ao envio, porque os testes passaram
- **D.** Executar de novo só o job que falhou, depois que o outro terminar

## Questão 8

`tools/package.py` empacota só os arquivos de `app`, sempre com a mesma data e na mesma ordem, e mostra o checksum do pacote. Escreva o que esta etapa mostra.

```bash
python tools/package.py one > one.txt
echo "# one more comment" >> tests/test_stock.py
python tools/package.py two > two.txt
if cmp -s one.txt two.txt; then echo "same"; else echo "different"; fi
```

## Questão 9

Você enviou a tag `v0.2.1`, e o primeiro job da release parou no comando abaixo. A mensagem foi `release stopped: the tag says 0.2.1, but app/__init__.py says 0.2.0 and the top of CHANGELOG.md says 0.2.0`. Nenhuma release nem rascunho foi criado. O que você faz?

```bash
python tools/check_release.py v0.2.1
```

- **A.** Juntar a mudança que sobe a versão e executar de novo o mesmo job que falhou
- **B.** Deixar o job gravar o número da tag no código, logo antes do pacote
- **C.** Juntar a mudança que sobe a versão, apagar a tag e criá-la nesse commit
- **D.** Levar a verificação para o fim, porque os arquivos do pacote já estão certos

## Questão 10

O Stockline está em 1.4.2. A próxima release tem três mudanças: um pedido que respondia 500 por erro agora responde 422, como diz a documentação; há um endereço novo para exportar o estoque; e `/movements` passa a recusar pedidos sem um campo novo, `reason`. Qual versão vem agora?

- **A.** 1.5.0, porque duas das três mudanças só acrescentam algo
- **B.** 1.4.3, porque a release existe para corrigir uma resposta errada
- **C.** 1.7.0, porque cada uma das três mudanças sobe o segundo número
- **D.** 2.0.0, porque um pedido que funciona hoje vai ser recusado

## Questão 11

O ambiente `production` pede a aprovação de uma pessoa. Com os jobs abaixo, nada muda em produção antes dessa aprovação.

```yaml
  migrate:
    needs: test
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - name: Change the tables of the production database
        run: ./migrate.sh
  deploy:
    needs: migrate
    environment: production
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - name: Start the new version
        run: ./deploy.sh
```

- Verdadeiro
- Falso

## Questão 12

Em um notebook com Windows, esta instalação funciona. No pipeline, no Ubuntu, alguém acrescentou `ls requirements` antes dela, e o log está abaixo. Qual é a causa?

```text
dev.in
dev.txt
postgres.in
postgres.txt
ERROR: Could not open requirements file: [Errno 2] No such file or directory: 'requirements/Dev.txt'
```

- **A.** O checkout não rodou, então o projeto não está lá
- **B.** O comando escreve o nome com letra maiúscula
- **C.** O Git ignora o arquivo, então ele só existe no notebook
- **D.** A etapa roda em outra pasta e precisa de `working-directory`

---

[Guia](../../docs/localized/README.pt-BR.md) · [Respostas](../../quizzes/mid/answers/README.pt-BR.md)
