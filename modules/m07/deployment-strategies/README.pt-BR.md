# Estratégias de deploy

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar recriação, rolling, blue-green e canary por custo, risco e caminho de volta

## Pré-requisitos

[Mudanças no banco](../database-changes/README.pt-BR.md) e a imagem `stockline:local` da primeira aula.

## Conceitos

Entre a versão antiga e a nova existe um momento. Uma estratégia decide o que acontece nele: o serviço para, duas versões convivem, e quantas pessoas encontram um erro primeiro?

| Estratégia | O que acontece | Custo | Quem encontra um erro | Caminho de volta |
|---|---|---|---|---|
| Recriação | Para a antiga, inicia a nova | Nada a mais, mas há uma parada | Todos | Recriar de novo, com outra parada |
| Rolling | Troca as cópias uma por uma | Várias cópias e algo que divida os pedidos | Mais gente a cada cópia | Trocar uma por uma de novo, devagar |
| Blue-green | Inicia uma segunda cópia completa e depois troca o endereço | O dobro por algum tempo | Todos, mas depois de você verificar | Trocar o endereço de volta, em segundos |
| Canary | Entrega a versão nova a poucas pessoas primeiro | Divisão dos pedidos e boas medições | Poucas pessoas | Mandar essas poucas de volta |

`docker compose up` com outra imagem é uma recriação: o container antigo para antes de o novo estar pronto. No Stockline são alguns segundos. Nas três últimas estratégias, duas versões trabalham ao mesmo tempo, quase sempre sobre os mesmos dados, então ali as regras da aula anterior não são opcionais.

## Exemplos

Um pequeno blue-green na sua máquina. O Compose dá a cada projeto o próprio container, então dois projetos podem rodar lado a lado. Primeiro crie uma segunda versão: escreva `0.2.1` em `app/__init__.py`, construa e desfaça:

```bash
docker build --tag stockline:next .
git restore app
```

Agora inicie a blue com a versão atual e, ao lado dela, a green com a próxima. No Bash, um valor antes de um comando vale só para aquele comando:

```bash
STOCKLINE_IMAGE=stockline:local STOCKLINE_PORT=8091 docker compose --project-name stockline-blue up --detach --wait
STOCKLINE_IMAGE=stockline:next STOCKLINE_PORT=8092 docker compose --project-name stockline-green up --detach --wait
python tools/check_deployment.py http://127.0.0.1:8092 0.2.1
```

No PowerShell, dê os valores às duas variáveis antes de cada comando:

```powershell
$env:STOCKLINE_IMAGE = "stockline:local"; $env:STOCKLINE_PORT = "8091"
docker compose --project-name stockline-blue up --detach --wait
$env:STOCKLINE_IMAGE = "stockline:next"; $env:STOCKLINE_PORT = "8092"
docker compose --project-name stockline-green up --detach --wait
python tools/check_deployment.py http://127.0.0.1:8092 0.2.1
```

## Resultados esperados

Em uma máquina Linux, as duas responderam ao mesmo tempo, a 0.2.0 na 8091 e a 0.2.1 na 8092, e a verificação aceitou a green enquanto as pessoas ainda podiam usar a blue:

```text
ok  healthy
ok  version 0.2.1
ok  one movement in and one out
The deployment works.
```

O que falta aqui é a chave de troca. Em um sistema de verdade, um programa na frente recebe todos os pedidos e os manda para a blue ou para a green. Aqui você só escolhe a porta. Então isto mostra as duas cópias e a verificação, e não a troca de endereço.

## Erros comuns

Escolher canary sem olhar nenhum número: poucas pessoas sofrem, e ninguém percebe. Desligar a blue no mesmo minuto da troca: o caminho de volta rápido era o motivo de pagar por ela. Escolher a estratégia mais famosa para uma ferramenta que dez pessoas usam em horário comercial: uma parada à noite é mais barata e tem menos partes que podem falhar.

## Segurança

A cópia que espera também é uma porta. A green não pode ficar aberta ao público antes da verificação, e uma blue antiga que fica por semanas mantém as vulnerabilidades antigas. Dê a ela uma data para terminar. Em um canary, não escolha as primeiras pessoas por uma característica pessoal; sorteie ou peça voluntários.

## Atividade guiada

Primeira parte. Com as duas cópias rodando, registre 10 parafusos na porta 8091. Depois preveja o que o `/stock` responde na 8092 e olhe. O que seus usuários diriam um minuto depois da troca? Onde os dados precisam estar para isso não acontecer?

Limpe, ainda com algum valor na variável `STOCKLINE_IMAGE`, porque o Compose lê o arquivo de novo. No Bash:

```bash
export STOCKLINE_IMAGE=stockline:local
docker compose --project-name stockline-blue down --volumes
docker compose --project-name stockline-green down --volumes
```

Segunda parte. Escolha uma estratégia para cada caso e diga o motivo, o custo e o caminho de volta:

1. Um relatório interno, em um servidor, usado das 9 às 18.
2. Uma loja com seis cópias do programa, aberta dia e noite, com mudanças pequenas todos os dias.
3. Um cálculo novo de preços, para um milhão de usuários. Os testes passam, mas ninguém sabe como as pessoas vão reagir.
4. Uma versão que remove uma coluna que a anterior lê.

Compare com a [resposta](../answers/README.pt-BR.md#estratégias-de-deploy).

## Resumo

A recriação para e é simples, o rolling troca as cópias aos poucos, o blue-green paga o dobro por uma volta rápida, e o canary deixa poucas pessoas encontrarem o erro. Quando duas versões dividem os dados, o banco decide o que é possível.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Mudanças no banco](../database-changes/README.pt-BR.md) · [Próxima: Correções urgentes](../urgent-fixes/README.pt-BR.md)
