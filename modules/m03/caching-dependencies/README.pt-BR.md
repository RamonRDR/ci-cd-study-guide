# Cache de dependências

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escolher uma chave de cache que economiza tempo e nunca decide se o resultado está certo

## Pré-requisitos

[Instalar dependências](../installing-dependencies/README.pt-BR.md).

## Conceitos

Cada job baixa os mesmos pacotes de novo. Um cache guarda os arquivos baixados entre uma execução e outra. Ele tem uma chave, que é o nome dele: o job pede uma chave, recebe os arquivos se eles existem e, se não existem, guarda no fim.

A regra desta aula é curta: um cache só pode economizar tempo. Se você apagar todos os caches, o resultado precisa ser o mesmo, só que mais tarde.

Uma boa chave muda quando o conteúdo precisa mudar. A `actions/setup-python` monta a chave com o sistema, a versão do Python e um hash dos arquivos em `cache-dependency-path`. Aponte para o arquivo que lista as versões exatas.

O que ela guarda é a pasta de downloads do pip, não os pacotes instalados. A etapa que instala continua necessária e continua conferindo os hashes.

## Exemplos

No job `lint` do `tests.yml`, adicione duas linhas à etapa do Python:

```yaml
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
          cache: pip
          cache-dependency-path: requirements/dev.txt
```

Sem a segunda linha, a action procura um arquivo chamado `requirements.txt` ou `pyproject.toml`. O Stockline não tem nenhum dos dois, então a etapa falharia.

## Resultados esperados

Um job com as mesmas duas linhas, para `requirements/postgres.txt`, foi executado com o act duas vezes. Estas linhas vêm da primeira execução e depois da segunda, com a chave e o nome do arquivo encurtados:

```text
pip cache is not found
  Downloading psycopg_binary-3.3.10-cp312-...whl (3.9 MB)
Cache saved with the key: setup-python-Linux-x64-24.04-ubuntu-python-3.12.3-pip-b5057e02...
```

```text
Cache restored from key: setup-python-linux-x64-24.04-ubuntu-python-3.12.3-pip-b5057e02...
  Using cached psycopg_binary-3.3.10-cp312-...whl (3.9 MB)
```

A instalação levou 1,3 segundo nas duas. Com 4 MB não há quase nada para economizar, e restaurar um cache também leva tempo. Meça antes de decidir que um cache ajuda.

## Erros comuns

Usar uma chave fixa, como `packages`: um cache salvo [não pode ser mudado](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching), então os arquivos antigos ficam lá. Esperar que um pull request use o cache de outro: uma execução só lê os caches da própria branch, da branch base e da branch padrão. Contar com a existência de um cache: o GitHub remove o que ninguém usa por 7 dias.

## Segurança

Quem pode abrir um pull request pode ler o conteúdo de um cache, então nunca guarde uma senha em um. E não confie no conteúdo dele: `--require-hashes` também confere um arquivo que vem do cache.

## Atividade guiada

Em `practice/m03/caching-dependencies/start/tests.yml`, alguém quis economizar mais tempo. Na pasta do guia:

```bash
python practice/check.py m03/caching-dependencies
```

```text
Checking practice/m03/caching-dependencies/start/tests.yml
problem: missing command: python -m pip install --require-hashes -r requirements/postgres.txt
problem: jobs.driver.steps.1.with.cache-dependency-path: expected requirements/postgres.txt, found requirements/postgres.in
problem: jobs.driver.steps.2.if: expected (nothing), found steps.python.outputs.cache-hit != 'true'
Result: 3 problem(s).
```

Nesses caminhos, as posições começam em 0, então `steps.2` é a terceira etapa. Responda antes de consertar:

1. A primeira execução fica verde, e a segunda, no mesmo commit, fica vermelha. Qual problema causa isso, e o que a última etapa diz?
2. Qual problema só desperdiça tempo, e quando?
3. Qual deles pode mudar o que é testado sem nenhum aviso?

Compare com a [resposta](../answers/README.pt-BR.md#cache-de-dependências).

## Resumo

Guarde downloads em cache, nunca decisões. Tire a chave do arquivo com as versões exatas, sempre instale, sempre confira os hashes e meça se o tempo economizado é real.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Instalar dependências](../installing-dependencies/README.pt-BR.md) · [Próxima: Containers de serviço](../service-containers/README.pt-BR.md)
