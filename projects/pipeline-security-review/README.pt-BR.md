# Pipeline Security Review

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Revisar um pipeline vulnerável por risco e defender a ordem das correções.

**Nível:** Senior · **Tempo:** 4-6 horas · **Antes:** [Credenciais temporárias](../../modules/m04/short-lived-credentials/README.pt-BR.md), [Manter um pipeline em dia](../../modules/m08/keeping-a-pipeline-alive/README.pt-BR.md)

## Contexto

Outra oficina quer entrar no projeto e, antes, pede uma revisão do seu workflow. O arquivo entrega um pacote a um depósito, um serviço inventado que guarda os pacotes de todas as oficinas. Ele está verde há um ano. O dono diz: "Funciona, então só me diga que é seguro."

Não é seguro, e uma lista de 20 reclamações não vai ajudar o dono. Você deve dizer o que pode acontecer, quem pode fazer isso e o que corrigir primeiro. Depois você escreve o arquivo que aceitaria.

## Requisitos

1. Uma revisão escrita de uma ou duas páginas. Cada achado tem cinco partes: as linhas, o que uma pessoa poderia alcançar, quem é essa pessoa, quão provável é, e o custo da correção. Ela é ordenada pelo que fazer primeiro.
2. A revisão descreve o alcance e nunca um ataque que funciona. Ela também diz o que já está bom e o que você não conseguiu verificar.
3. Um novo `delivery.yml` com três jobs, um depois do outro: `tests`, `package` e `send`. Um pull request roda só o primeiro.
4. `package` tem quatro etapas: checkout, Python, construção e um artefato só com a pasta `dist`. `send` tem três: trazer o artefato, comparar o checksum, enviar.
5. Só a última etapa de `send` vê a chave. O job não tem nenhuma permissão no repositório e usa o ambiente `warehouse`.

## Início

Comece com [delivery.yml](../../practice/m09/pipeline-security-review/start/delivery.yml), e só leia. Ele é vulnerável de propósito: nunca o coloque em um repositório, nem em um privado. O arquivo novo também fica no seu computador, porque `warehouse.example` não existe. A revisão pode ir nos documentos do seu repositório de prática, com o nome `docs/delivery-review.md`.

Trabalhe nesta ordem. Primeiro escreva a revisão só com o arquivo. Depois rode zizmor e actionlint e compare: o que eles acharam e você não, e o que só você achou? Por último, escreva o arquivo novo e rode o verificador. Se você começar pelas ferramentas, vai escrever a lista delas e não a sua.

O depósito aceita a chave em um cabeçalho, e este é o comando inteiro que os donos dele fornecem. Com `--header @-`, o curl lê o cabeçalho da sua entrada, então a chave não está no endereço nem na lista de programas da máquina:

```bash
printf 'Authorization: Bearer %s' "$WAREHOUSE_KEY" | curl -sS -f --header @- --upload-file dist/stockline.pyz https://warehouse.example/packages/stockline.pyz
```

## O que o verificador vê

```bash
python practice/check.py m09/pipeline-security-review
```

Ele lê só o workflow: eventos, permissões, versões, dependências, onde a chave aparece e o que entra no artefato. O arquivo inicial dá 18 problemas. Vários têm a mesma causa, então o número não mede o perigo.

Só uma pessoa pode julgar a revisão, e a rubrica serve para isso. O verificador não vê as configurações do ambiente, nem se a chave antiga foi trocada. Passar nele não prova que um workflow é seguro.

## Rubrica

| Critério | Precisa melhorar | Bom | Excelente |
|---|---|---|---|
| Alcance | "Isto é má prática" | Diz o que pode ser lido ou mudado, e por quem | Une dois achados que juntos são piores |
| Ordem | A ordem das linhas ou da ferramenta | Por dano e chance, com o motivo | Tem algo que o dono pode fazer nos próximos dez minutos |
| Honestidade | Diz "seguro" ou "está tudo quebrado" | Separa o que foi visto do que foi suposto | Nomeia o que as ferramentas não acharam e o que você perdeu |
| Arquivo novo | Corrige cada linha e mantém o desenho | A chave vive em uma etapa de um job | Explica por que cada job tem o que tem, e nada mais |
| Tom | Culpa o autor | Curto e gentil, para alguém com pouco tempo | O dono pode decidir sem uma reunião |

## Extensões

1. O dono pergunta: "Alguém usou a chave?" O que você pode olhar, e o que não pode saber?
2. A equipe sente falta dos comentários que geravam um registro. Como você devolve isso sem o perigo?
3. O que você pediria ao depósito, para que nenhuma chave precise existir por meses?

Compare com a [solução](solution/README.pt-BR.md).

---

[Guia](../../docs/localized/README.pt-BR.md) · [Solução](solution/README.pt-BR.md) · [Anterior: Controlled Deployment](../controlled-deployment/README.pt-BR.md)
