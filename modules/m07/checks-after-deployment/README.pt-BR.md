# Verificações depois do deploy

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Decidir com saúde, versão e uma operação real se um deploy funcionou

## Pré-requisitos

[Deploy em homologação](../deploying-to-staging/README.pt-BR.md).

## Conceitos

Os testes rodaram antes de a imagem existir. Eles não têm como saber se a porta está aberta, se o volume aceita escrita ou se o servidor recebeu a imagem certa. Depois do deploy, algo precisa perguntar ao serviço que está rodando, de fora, como um cliente faz.

O `tools/check_deployment.py` faz três perguntas, nesta ordem, e para na primeira resposta ruim:

| Pergunta | O que acha | O que não acha |
|---|---|---|
| Está saudável? | Um programa que não iniciou ou não lê os dados | Um programa saudável que não consegue trabalhar |
| É a versão esperada? | A imagem antiga ainda rodando | A versão certa com uma configuração errada |
| Uma operação real funciona? | Um serviço que responde e é inútil | O que esta operação não toca |

A operação registra uma unidade de um produto inventado, `DEPLOY-CHECK`, e a retira. O estoque termina como começou. Escolha a operação que faria mais falta aos seus usuários.

## Exemplos

Este é um deploy com uma imagem boa e uma linha de configuração ruim. Faça o deploy de `stockline:local` como na primeira aula. Depois crie o arquivo `broken.yaml` no `stockline-practice`. Ele é um exemplo ruim de propósito: `:ro` deixa os dados só para leitura.

```yaml
# Bad example: the service cannot write its data.
services:
  api:
    volumes:
      - data:/data:ro
```

```bash
docker compose --file compose.yaml --file broken.yaml up --detach --wait
python tools/check_deployment.py http://127.0.0.1:8090 0.2.0
```

No pipeline, a verificação entra no `image.yml`. O job `image` entrega a versão que leu do código, antes dos `steps`:

```yaml
    outputs:
      version: ${{ steps.source.outputs.version }}
```

O job `staging` muda para `needs: [image, publish]` e ganha esta etapa, entre "Put the image to run" e "Record what is running":

```yaml
      - name: Check it from outside
        env:
          VERSION: ${{ needs.image.outputs.version }}
        run: python3 tools/check_deployment.py http://127.0.0.1:8090 "$VERSION"
```

Agora a produção pode existir. Copie o job `staging` inteiro para um job novo, `production`. Mude o nome, o `environment`, o grupo e o título do resumo, e escreva `needs: [image, publish, staging]`. Ele usa o mesmo digest e espera a sua aprovação.

## Resultados esperados

Em uma máquina Linux, o Compose disse `Healthy` para o deploy quebrado. A verificação não concordou e terminou com código 1:

```text
ok  healthy
ok  version 0.2.0
deployment refused: Remote end closed connection without response
```

`docker compose logs` mostra a causa: `attempt to write a readonly database`. Os 9 testes tinham passado, e estavam certos. O deploy bom deu isto, na máquina e também em `staging` e `production` do workflow executado com act, que não espera uma aprovação:

```text
ok  healthy
ok  version 0.2.0
ok  one movement in and one out
The deployment works.
```

## Erros comuns

Verificar de dentro do container: a porta e a rede ficam fora do teste. Perguntar a versão sem comparar: uma linha verde mostra o número antigo, e ninguém lê. Verificar só em homologação: a produção tem outra configuração, e é essa parte que pode estar errada.

## Segurança

Em uma produção de verdade, a verificação grava em dados reais. Combine um produto ou uma conta que exista só para ela, para que os relatórios possam deixá-la de fora. Se ela parar entre as duas movimentações, sobra uma unidade, e alguém precisa retirá-la. Nunca use um cliente real.

## Atividade guiada

Mais três deploys dão errado. Para cada um, preveja qual pergunta acha o problema, ou se nenhuma acha:

1. O servidor ficou com a 0.2.0, e a verificação espera a 0.2.1.
2. O endereço do banco aponta para uma pasta que não existe.
3. A imagem nova tem um erro em uma linha: `/stock` sempre responde `{}`.

Experimente os dois primeiros. No número 1, faça o deploy de novo sem o `broken.yaml` e execute a verificação com `0.2.1`. No número 2, coloque isto no `broken.yaml`, faça o deploy com ele e acrescente `--wait 5` à verificação:

```yaml
# Bad example: this folder does not exist in the image.
services:
  api:
    environment:
      STOCKLINE_DB: /missing/stockline.db
```

No número 3, escreva a pergunta que falta. Depois apague o `broken.yaml`, execute `docker compose down --volumes` e compare com a [resposta](../answers/README.pt-BR.md#verificações-depois-do-deploy).

## Resumo

Saudável quer dizer que o programa consegue responder. Compare a versão, faça uma operação real de fora e só então diga que o deploy funcionou. Saiba também o que a sua verificação não pergunta.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Deploy em homologação](../deploying-to-staging/README.pt-BR.md) · [Próxima: Voltar atrás](../rolling-back/README.pt-BR.md)
