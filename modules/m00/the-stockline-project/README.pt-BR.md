# O projeto Stockline

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Executar o Stockline e os testes dele na sua máquina, com os comandos que o pipeline vai repetir

## Pré-requisitos

[Integração, entrega e deploy](../integration-delivery-deployment/README.pt-BR.md), [Python 3.12](https://www.python.org/downloads/) ou mais recente e [Git](https://git-scm.com/downloads).

## Conceitos

O Stockline é uma pequena API fictícia que registra o que entra e sai de um estoque. Ele nunca deixa uma quantidade ficar abaixo de zero. Não tem bibliotecas para instalar e fica pequeno de propósito: neste guia, o que cresce é o pipeline em volta dele.

Um pipeline só repete comandos. Então a primeira etapa é sempre conhecer os comandos e vê-los funcionar na sua máquina. Se um comando precisa de um clique escondido ou de um arquivo que só você tem, o pipeline não consegue repeti-lo.

Cada comando termina com um código de saída. Zero significa sucesso, e qualquer outro número significa falha. É esse número que um pipeline lê para decidir entre verde e vermelho. Ele não lê o texto.

## Exemplos

Baixe o guia e entre na pasta do projeto. Se `python` não existir na sua máquina Linux ou macOS, use `python3`:

```bash
git clone https://github.com/RamonRDR/ci-cd-study-guide.git
cd ci-cd-study-guide/stockline
python -m unittest discover -s tests
python -m app.server --version
python -m app.server
```

O último comando deixa a API rodando. Em outro terminal, registre uma entrega e leia o estoque. No Bash:

```bash
curl -X POST http://127.0.0.1:8090/movements -d '{"sku": "BOLT-M8", "change": 10}'
curl http://127.0.0.1:8090/stock
```

No PowerShell:

```powershell
Invoke-RestMethod http://127.0.0.1:8090/movements -Method Post -Body '{"sku": "BOLT-M8", "change": 10}'
Invoke-RestMethod http://127.0.0.1:8090/stock
```

Volte ao primeiro terminal e pressione Ctrl+C para parar a API.

## Resultados esperados

Os testes e a versão, em uma máquina Linux. O tempo muda a cada execução:

```text
Ran 9 tests in 1.076s

OK
stockline 0.2.0
```

As duas respostas da API, como o `curl` mostra. O PowerShell mostra os mesmos dados em forma de tabela:

```text
{"sku": "BOLT-M8", "quantity": 10}
{"BOLT-M8": 10}
```

## Erros comuns

"No module named app": você não está na pasta `stockline`. "Address already in use" ou uma mensagem parecida: outra cópia ainda está rodando, ou outro programa usa a porta 8090. Pare esse programa ou escolha outra porta com a variável `STOCKLINE_PORT`. Quantidades antigas depois de reiniciar: os dados ficam no arquivo `stockline.db`.

## Segurança

O Stockline não tem login, então ele escuta só em `127.0.0.1`, que outras máquinas não alcançam. Não mude esse endereço e use só dados inventados.

## Atividade guiada

Veja o código de saída com seus próprios olhos. Antes de executar cada par, escreva o número que você espera. No Bash, o código do último comando é `$?`:

```bash
python -m unittest discover -s tests
echo $?
python -m unittest discover -s test
echo $?
```

No PowerShell, use `$LASTEXITCODE` em vez de `echo $?`. Depois responda:

1. O que há de diferente no segundo comando, e o que diz a mensagem dele?
2. O que um pipeline mostraria em cada caso?
3. Qual dos comandos desta aula não serve para um pipeline do jeito que está, e por quê?

Compare com a [resposta](../answers/README.pt-BR.md#o-projeto-stockline).

## Resumo

Conheça os comandos antes de automatizá-los. No Stockline, eles são uma linha para os testes e outra para a versão. O pipeline vai executar as mesmas linhas e olhar só o código de saída.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Integração, entrega e deploy](../integration-delivery-deployment/README.pt-BR.md) · [Próxima: Seu repositório de prática](../practice-repository/README.pt-BR.md)
