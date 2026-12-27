# Escolher uma versão

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escolher o próximo número de versão pelo efeito de uma mudança para o usuário

## Pré-requisitos

[Atestados de origem](../../m05/provenance-attestations/README.pt-BR.md). O significado dos três números está no [guia de Git](https://github.com/RamonRDR/git-study-guide/blob/v1.0.0/professional-workflows/07-semantic-versioning/README.pt-BR.md), se você quiser revisar.

## Conceitos

Um número de versão responde a uma pergunta de quem usa o seu programa: posso atualizar sem mudar nada? O tamanho do diff não responde. Uma linha alterada pode quebrar todos os clientes, e uma semana de limpeza pode ser invisível.

Por isso, liste primeiro aquilo de que as pessoas podem depender. Essa é a parte pública, ou contrato. O Stockline tem duas:

- **A API:** os endereços, os campos de cada resposta, os códigos de status e os valores aceitos.
- **O comando:** as opções, as variáveis que ele lê, o texto de `--version` e os códigos de saída.

Depois, veja o efeito da mudança sobre elas. O [Semantic Versioning](https://semver.org/lang/pt-BR/) permite que tudo mude enquanto o primeiro número é 0. Isso não ajuda ninguém a decidir, então este projeto acrescenta uma regra própria para essa fase:

| Para quem usa | Depois de 0.2.0 | Depois de 1.4.2 |
|---|---|---|
| Algo que funcionava deixa de funcionar | 0.3.0 | 2.0.0 |
| Algo novo é possível, e o resto é igual | 0.3.0 | 1.5.0 |
| Um comportamento errado passa a fazer o que foi prometido | 0.2.1 | 1.4.3 |

Quando uma release tem várias mudanças, a de efeito mais forte decide. Uma ferramenta consegue contar commits, mas não sabe quem depende do quê. Esse julgamento é seu, e o lugar dele é o pull request, onde alguém pode discordar.

## Exemplos

Um parceiro do Stockline tem este pequeno cliente:

```python
import json
import urllib.request

with urllib.request.urlopen("http://127.0.0.1:8090/stock") as answer:
    stock = json.load(answer)
print("BOLT-M8:", stock.get("BOLT-M8", 0))
```

Alguém quer acrescentar mais dados a `/stock` no futuro e coloca as quantidades dentro de um campo. Em `app/server.py`, só o fim de uma linha muda, de `else quantities)` para `else {"items": quantities})`.

## Resultados esperados

O cliente foi executado em uma máquina Linux com um estoque de 10 unidades, contra a 0.2.0 e depois contra a cópia alterada:

```text
BOLT-M8: 10
BOLT-M8: 0
```

A segunda resposta está errada, e o código de saída continua 0. Nenhum erro, nenhum aviso: o parceiro pode comprar parafusos que já existem. Um teste do Stockline falha com essa mudança, e isso é útil. Mas quem atualiza o teste sem perguntar quem lê `/stock` esconde o único alarme. Isto é 0.3.0, não 0.2.1.

## Erros comuns

Escolher pelo esforço: "foi só uma linha, então é patch". Ficar em 0.x por anos para não prometer nada, enquanto outras equipes já dependem da API: a 1.0.0 diz que você sabe disso. Chamar uma mudança de correção porque o comportamento antigo era feio: se ele foi prometido, mudá-lo quebra alguém.

## Segurança

Um número é uma promessa, não uma proteção. Quando você é quem usa, um "patch" de uma dependência também pode quebrar ou atacar você. Mantenha as versões exatas e os hashes dos módulos anteriores, diga o número o que disser.

## Atividade guiada

Cada item é a única mudança de uma release. Escreva a próxima versão depois de 0.2.0 e depois de 1.4.2, e quem percebe a mudança:

1. Um endereço novo, `/movements` com GET, lista as últimas movimentações.
2. A maior movimentação passa de 1.000.000 para 500.000 unidades.
3. `--version` mostra `Stockline v0.2.0` e não mais `stockline 0.2.0`.
4. Quando o banco não pode ser lido, `/health` responde 503. Antes, a conexão fechava sem resposta.
5. Um `sku` só com espaços passa a ser recusado. A mensagem de erro sempre disse "1 to 40 printable ASCII characters" (de 1 a 40 caracteres ASCII imprimíveis), e o espaço é um deles.
6. A função `move`, em `app/stock.py`, passa a se chamar `record`.

Qual item parece uma correção e não é? Compare com a [resposta](../answers/README.pt-BR.md#escolher-uma-versão).

## Resumo

Liste aquilo de que as pessoas podem depender, pergunte o que deixa de funcionar para elas e deixe o efeito mais forte escolher o número. O tamanho da mudança não conta.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Uma só fonte da versão](../one-source-of-version/README.pt-BR.md)
