# Mudanças no banco

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Planejar uma mudança de banco em etapas que deixam a versão anterior funcionando

## Pré-requisitos

[Voltar atrás](../rolling-back/README.pt-BR.md) e SQL básico. O guia de FastAPI mostra [como escrever uma migração](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.1.0/modules/m05/alembic-migrations/README.md), se você quiser revisar.

## Conceitos

Uma imagem volta em minutos. Um banco não, porque ele é um só e continua mudando. Então a pergunta antes de uma mudança de tabela não é "a versão nova funciona com ela?", e sim "a versão anterior ainda funciona com ela?". Se a resposta é não, você não tem rollback.

Suponha que a coluna `change` do Stockline deva se chamar `units`. Um comando muda o nome, e nesse segundo a versão que está rodando para. Divida a mudança em três etapas, em deploys diferentes:

1. **Expandir:** acrescente a coluna nova, que pode ficar vazia. A versão antiga nem percebe. A versão nova grava as duas colunas e ainda lê a antiga.
2. **Migrar:** quando nenhuma cópia da versão antiga estiver rodando, preencha os lugares vazios. Depois uma próxima versão lê a coluna nova e ainda grava as duas.
3. **Contrair:** quando tiver certeza de que não vai voltar, remova a coluna antiga.

A ordem tem uma regra simples. O que acrescenta vem antes da versão nova. O que remove vem depois da última versão que usava aquilo.

## Exemplos

Este script testa quatro versões contra os quatro estados do banco. Só a 0.2.0 existe; as outras são inventadas. Cada uma registra 5 unidades sobre um estoque de 10 e lê o total, e `ok` significa 15. Salve como `versions.py` em uma pasta vazia e execute `python versions.py`. Ele precisa do SQLite 3.35 ou mais recente, que `python -c "import sqlite3; print(sqlite3.sqlite_version)"` mostra:

```python
import sqlite3

# What each version writes for one movement, and what it reads.
BOTH = "INSERT INTO movements (sku, change, units) VALUES ('BOLT-M8', 5, 5)"
VERSIONS = {
    "0.2.0": ("INSERT INTO movements (sku, change) VALUES ('BOLT-M8', 5)", "change"),
    "0.3.0": (BOTH, "change"),
    "0.4.0": (BOTH, "units"),
    "0.5.0": ("INSERT INTO movements (sku, units) VALUES ('BOLT-M8', 5)", "units"),
}
STEPS = [
    ("start", "INSERT INTO movements (sku, change) VALUES ('BOLT-M8', 10)"),
    ("expand", "ALTER TABLE movements ADD COLUMN units INTEGER"),
    ("migrate", "UPDATE movements SET units = change WHERE units IS NULL"),
    ("contract", "ALTER TABLE movements DROP COLUMN change"),
]

data = sqlite3.connect(":memory:", isolation_level=None)
data.execute("CREATE TABLE movements (id INTEGER PRIMARY KEY, sku TEXT NOT NULL, change INTEGER NOT NULL)")
print("database  " + "  ".join(VERSIONS))
for step, command in STEPS:
    data.execute(command)
    results = []
    for write, column in VERSIONS.values():
        data.execute("BEGIN")
        try:
            data.execute(write)
            total = data.execute(f"SELECT SUM({column}) FROM movements").fetchone()[0]
            results.append("ok" if total == 15 else str(total))
        except sqlite3.Error:
            results.append("error")
        data.execute("ROLLBACK")
    print(f"{step:10}" + "  ".join(f"{result:5}" for result in results))
```

## Resultados esperados

Estas são as três primeiras linhas, em uma máquina Linux. A última é com você:

```text
database  0.2.0  0.3.0  0.4.0  0.5.0
start     ok     error  error  error
expand    ok     ok     5      error
migrate   ok     ok     ok     error
```

Leia uma linha da esquerda para a direita para ver quem pode conviver. Depois de `expand`, a 0.2.0 e a 0.3.0 funcionam, então dá para fazer o deploy e também voltar. O `5` é o resultado perigoso: a 0.4.0 chegou antes de as linhas antigas serem preenchidas e dá um total errado, sem nenhum erro.

## Erros comuns

Colocar as três etapas em uma release, "porque é só um nome": você perde o caminho de volta logo na primeira. Preencher a coluna nova enquanto a versão antiga ainda grava: as linhas novas dela ficam vazias, então preencha de novo antes de continuar. Esquecer a contração: anos depois, ninguém sabe qual coluna é a verdadeira. Atualizar milhões de linhas em um só comando: as pessoas esperam enquanto a tabela está ocupada.

## Segurança

Antes de remover qualquer coisa, tenha um backup que alguém já restaurou uma vez. O guia de SQL ensina [a fazer os dois](https://github.com/RamonRDR/sql-study-guide/blob/v1.0.1/modules/m10/backup-restore/README.md). Lembre quanto custa um backup: restaurá-lo também apaga tudo o que foi registrado depois dele. E não dê ao programa do dia a dia permissão para mudar tabelas; só a migração precisa dela.

## Atividade guiada

1. Antes de executar o script, escreva a linha `contract` para as quatro versões.
2. A produção roda a 0.4.0 depois de `migrate`, e ela tem um erro. Para quais versões você pode voltar? E depois de `contract`, com a 0.5.0 rodando?
3. O plano tem um furo. Olhe as colunas 0.4.0 e 0.5.0: não existe uma linha em que as duas funcionem, então o último deploy não acontece sem uma parada. Qual regra da coluna antiga causa isso? Leia o `CREATE TABLE` e descubra.
4. Escreva a etapa que falta entre `migrate` e `contract`.

Compare com a [resposta](../answers/README.pt-BR.md#mudanças-no-banco).

## Resumo

Acrescente primeiro, preencha no meio e remova no fim, cada um no próprio deploy. Depois de cada etapa, a versão anterior ainda precisa funcionar. Quando ela não funciona, você passou do ponto sem volta, então escolha esse momento de propósito.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Voltar atrás](../rolling-back/README.pt-BR.md) · [Próxima: Estratégias de deploy](../deployment-strategies/README.pt-BR.md)
