# Pipeline with PostgreSQL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Testar a API com um banco descartável, com cache e checks obrigatórios.

**Nível:** Mid-level · **Tempo:** 3-4 horas · **Antes:** [Um pipeline mais rápido](../../modules/m03/a-faster-pipeline/README.pt-BR.md)

## Contexto

O estoque da oficina agora vive no PostgreSQL, com dois anos de movimentos. No mês passado uma mudança renomeou uma coluna. Todos os testes passaram, porque cada teste cria um banco vazio com o código novo. Em produção a tabela já existia, com o nome antigo, e a API parou.

Um colega respondeu com `database.yml`: um job chamado `old-data` e outro chamado `upgrade`. Ele está verde desde então. Pedem que você o revise antes que a equipe o torne obrigatório.

## Requisitos

1. `tests` roda os testes do PostgreSQL em um banco descartável.
2. `old-data` roda o código que já foi aceito, não a proposta: em um pull request, a branch de destino; em um push no `main`, o commit que estava lá antes. Ele registra três movimentos e guarda o conteúdo do banco em um arquivo.
3. `upgrade` coloca esse arquivo em outro banco vazio. Um erro de SQL deve parar a etapa. Depois o código da proposta lê o estoque antigo, compara e registra mais um movimento.
4. Se não houver arquivo para enviar, o job que devia criá-lo fica vermelho. O arquivo é guardado por um dia.
5. Todo job que instala pacotes usa pacotes exatos e cache, e toda imagem tem tag e digest.
6. `database` é o único nome que o ruleset vai exigir. Ele só fica verde quando os três jobs são um sucesso. Um job que não rodou não é um sucesso.

## Início

Leia [database.yml](../../practice/m09/pipeline-with-postgresql/start/database.yml) e responda por escrito: qual código escreve os dados "antigos" em um pull request? O que `database` diz quando `old-data` falha?

Três coisas aqui são novas. `${{ job.services.db.id }}` é o container do serviço `db`, então uma etapa pode rodar `pg_dump` ou `psql` dentro dele, com a mesma versão do servidor. Por padrão, o `psql` continua depois de um erro e termina com zero; a variável `ON_ERROR_STOP` muda isso, e a opção `--set` dá um valor a ela. E `actions/download-artifact` traz um arquivo que outro job enviou: aqui ele só precisa do nome, e [Compartilhar artefatos entre jobs](../../modules/m05/sharing-artifacts/README.pt-BR.md) conta o resto.

Mantenha os jobs e a ordem das etapas. O arquivo vai em `.github/workflows/database.yml` do seu repositório de prática, ao lado de `tests.yml`. Depois renomeie a coluna `change` para `units` nos quatro lugares de SQL de `app/stock.py`, em uma branch que você não vai juntar, e veja qual job percebe.

## O que o verificador vê

```bash
python practice/check.py m09/pipeline-with-postgresql
```

Ele lê as versões, o cache, as condições, as dependências e os comandos. O arquivo inicial dá 9 problemas, e nenhum deles deixa a execução vermelha hoje.

Ele não sabe se três movimentos representam os seus dados reais, e não vê se `database` é exigido no ruleset. Passar nele não prova que um workflow é seguro.

## Rubrica

| Critério | Precisa melhorar | Bom | Excelente |
|---|---|---|---|
| Dados antigos | A proposta escreve e lê | O código aceito os escreve, nos dois eventos | Mostra a coluna renomeada parada pelo `upgrade` |
| Falhas que se escondem | Um erro de SQL ou um arquivo ausente passa | Cada uma para a sua própria etapa | Cada uma foi testada uma vez e mostrada |
| Check obrigatório | Aceita um job pulado | Só três sucessos ficam verdes | Explica por que uma lista de valores ruins não basta |
| Tempo | Tudo em fila, ou sem cache | Jobs independentes em paralelo, com cache | Medido, e diz quanto custam os jobs a mais |

## Extensões

1. Uma mudança realmente precisa do novo nome `units`. Quais pull requests você faz, para que `upgrade` fique verde em cada um?
2. Alguém propõe usar uma cópia dos dados de produção, "para ser mais realista". O que você responde?
3. `upgrade` prova que o código novo lê dados antigos. Qual pergunta sobre um rollback fica em aberto?

Compare com a [solução](solution/README.pt-BR.md).

---

[Guia](../../docs/localized/README.pt-BR.md) · [Solução](solution/README.pt-BR.md) · [Anterior: Broken Workflow Repair](../broken-workflow-repair/README.pt-BR.md) · [Próximo: Versioned Image](../versioned-image/README.pt-BR.md)
