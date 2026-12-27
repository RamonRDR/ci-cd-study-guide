# O que um pipeline alcança

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Listar o que um atacante ganha ao controlar cada parte de um pipeline

## Pré-requisitos

[Um pipeline mais rápido](../../m03/a-faster-pipeline/README.pt-BR.md), com o workflow `tests.yml` na branch `main`.

## Conceitos

Um pipeline executa código sozinho, muitas vezes por dia, com um acesso que um visitante do repositório não tem. Isso faz dele um alvo. Antes de qualquer proteção, faça um mapa: o que este pipeline alcança, e quem pode mudar cada parte?

| Parte | Quem pode mudar ou receber | O que um atacante ganha |
|---|---|---|
| Código e testes | Quem abre um pull request | Comandos que rodam no job |
| Arquivo de workflow | Quem escreve em uma branch ou propõe uma mudança | A escolha de eventos, permissões e segredos |
| Actions e pacotes | Os donos deles, fora da sua equipe | O mesmo acesso das suas próprias etapas |
| `GITHUB_TOKEN` | Toda action do job e toda etapa que o recebe | O que `permissions` permitir neste repositório |
| Segredos | As etapas que os recebem | Acesso a outro sistema, até alguém trocar a chave |
| Cache e artefatos | As execuções que os salvam | Um arquivo em que um job posterior confia |

Duas fronteiras ajudam. Cada job nas máquinas do GitHub começa em uma máquina nova, então o que ele estraga some com ela. Dentro de um job não há fronteira: todas as etapas dividem o mesmo disco e o mesmo usuário.

## Exemplos

Veja a fronteira que falta com uma mudança inofensiva. Estas etapas vêm depois do checkout de um job. A primeira faz o papel de uma ferramenta que muda um arquivo que não é dela:

```yaml
      - name: A tool changes a file
        run: echo '__version__ = "9.9.9"' > app/__init__.py
      - name: Another step uses it
        run: python -m app.server --version
```

Um segundo job, com `needs` no primeiro, traz o código de novo e executa só o último comando.

## Resultados esperados

Os dois jobs foram executados com o act. Esta é a resposta do primeiro e depois a do segundo:

```text
stockline 9.9.9
```

```text
stockline 0.2.0
```

Tudo fica verde, e o primeiro job trabalhou com um arquivo que ninguém revisou. O segundo job não é afetado. Seria, se o primeiro tivesse passado o arquivo adiante como artefato ou cache.

## Erros comuns

Pensar só em segredos: um job sem nenhum segredo ainda pode mudar o que você publica. Achar que um projeto pequeno não interessa: muitos ataques são automáticos e não escolhem. Proteger tudo igualmente: comece pelo job que pode escrever ou publicar.

## Segurança

Coloque em um job o trabalho que executa código de outras pessoas, como os testes, e em outro o trabalho que escreve ou publica. Assim, um erro no primeiro não tem o poder do segundo. A [página de segurança](https://docs.github.com/en/actions/reference/security/secure-use) do GitHub é a referência deste módulo.

## Atividade guiada

Abra o seu `tests.yml`, com os jobs `lint`, `test`, `postgres` e `result`. Imagine cada situação abaixo. Escreva três coisas: qual parte do mapa mudou, o que o atacante alcança no seu repositório hoje e uma coisa que limita o estrago.

1. Uma versão nova de um pacote que o `lint` instala contém código ruim.
2. Uma pessoa desconhecida abre um pull request com um teste que lê todas as variáveis da máquina.
3. Alguém consegue a senha de uma pessoa da equipe que pode escrever em branches.
4. O dono de uma action move a tag dela para outro código.

Qual das quatro fica muito pior no dia em que este workflow também publicar um pacote? Compare com a [resposta](../answers/README.pt-BR.md#o-que-um-pipeline-alcança).

## Resumo

Liste o que o pipeline alcança e quem pode mudar cada parte. As etapas de um mesmo job confiam totalmente umas nas outras, então o job é a unidade que você protege. Separe os jobs que só conferem dos que escrevem.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Permissões do token](../token-permissions/README.pt-BR.md)
