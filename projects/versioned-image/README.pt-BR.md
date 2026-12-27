# Versioned Image

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Construir, testar e publicar uma imagem que pode ser rastreada até o commit.

**Nível:** Mid-level · **Tempo:** 3-4 horas · **Antes:** [Tags, digests e labels](../../modules/m05/tags-digests-and-labels/README.pt-BR.md)

## Contexto

Na terça-feira um cliente da oficina relatou um número errado. A primeira pergunta era simples: qual código está rodando? O container dizia `0.2.0`. O registro tinha uma imagem com esse nome, e ela tinha sido substituída quatro vezes naquela semana. A equipe precisou de duas horas para encontrar o commit.

O workflow deles já tem um job chamado `trace` que escreve uma tabela bonita, e a tabela é falsa. Você deve fazer cada imagem publicada levar de volta ao seu commit, partindo só de um container que está rodando.

## Requisitos

1. A imagem é construída uma vez por execução, e diz nos labels a versão do código, o commit e o repositório. Ninguém digita a versão.
2. Antes de ser publicada, `tools/check_deployment.py` a testa. Estar saudável não basta.
3. O que é publicado é a imagem que foi testada, e só a partir do `main`.
4. A tag dela é legível e nenhuma outra execução pode ter a mesma: versão, os primeiros 12 caracteres do commit, o número da execução e o da tentativa, como em `0.2.0-ad34075b462a-17.1`.
5. `trace` só pode ler. Ele roda a imagem pelo digest e preenche a tabela com o que o container responde, não com o que o workflow já sabe. Ele fica vermelho quando o container e a execução discordam.

## Início

Leia [versioned-image.yml](../../practice/m09/versioned-image/start/versioned-image.yml). Para cada linha da tabela que `trace` escreve, descubra de onde vem o valor. Duas linhas não vêm de uma evidência do próprio container, ou aceitam um nome que pode mudar. O verificador não avisa sobre essas duas: elas são o centro do projeto.

Mantenha os jobs e a ordem das etapas. No seu repositório de prática, o arquivo vai em `.github/workflows/versioned-image.yml`. Ele publica com o mesmo nome que `image.yml`, com outras tags, então os dois podem conviver enquanto você compara.

Termine com o teste das duas horas. No seu computador, inicie a imagem publicada pelo digest. Feche o navegador e, só com `docker` e `git`, vá do container até o diff do commit dele. Meça o tempo.

## O que o verificador vê

```bash
python practice/check.py m09/versioned-image
```

Ele lê a construção, a verificação, a tag, a origem da imagem publicada e as permissões de cada job. O arquivo inicial dá 6 problemas. Ele não sabe se a tabela diz a verdade nem se o output tem um digest: o seu `trace` deve parar esses casos sozinho. Passar no verificador não prova que um workflow é seguro.

## Rubrica

| Critério | Precisa melhorar | Bom | Excelente |
|---|---|---|---|
| Uma imagem | Construída de novo para publicar | A imagem testada é a publicada | Prova isso comparando o digest ou os labels |
| Caminho de volta | Depende da página da execução | Vai do container ao commit | Faz isso em menos de cinco minutos e anota os comandos |
| Tabela honesta | Repete o que o workflow sabe | Cada linha vem do container | Um label falso deixa o job vermelho, e isso foi testado |
| Permissões | Uma lista para todos os jobs | Só `publish` pode escrever pacotes | Explica o que `trace` poderia estragar com mais uma |

## Extensões

1. Um colega pede a tag `latest` "para quem só quer experimentar". Você adiciona?
2. Depois de um ano há 400 imagens. Quais você pode apagar, e o que precisa olhar antes?
3. Os labels são só texto que a construção escreveu. O que convenceria uma pessoa que não confia na sua equipe?

Compare com a [solução](solution/README.pt-BR.md).

---

[Guia](../../docs/localized/README.pt-BR.md) · [Solução](solution/README.pt-BR.md) · [Anterior: Pipeline with PostgreSQL](../pipeline-with-postgresql/README.pt-BR.md) · [Próximo: Tagged Release](../tagged-release/README.pt-BR.md)
