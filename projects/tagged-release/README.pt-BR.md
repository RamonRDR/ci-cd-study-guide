# Tagged Release

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Publicar uma release a partir de uma tag e pará-la quando versão, notas ou arquivos não concordam.

**Nível:** Mid-level · **Tempo:** 3-4 horas · **Antes:** [Corrigir uma release](../../modules/m06/correcting-a-release/README.pt-BR.md)

## Contexto

A oficina vende a sua versão do Stockline para outras três oficinas. Elas baixam o arquivo da página de releases e anotam o checksum. Em novembro uma delas ligou: o arquivo da v0.2.0 tinha mudado, embora ninguém tivesse anunciado nada. Alguém tinha executado de novo um workflow antigo.

Os clientes também pedem um arquivo que diga de qual commit e de qual execução veio cada pacote. Esse pequeno arquivo muda uma regra que você conhece: agora duas execuções da mesma tag nunca produzem arquivos iguais, então "comparar e aceitar" não funciona mais.

## Requisitos

1. Só uma tag inicia a release, e só se o commit dela estiver no histórico do `main`.
2. A tag, o código e o changelog concordam, os testes passam, e o próprio pacote pronto responde a versão da tag.
3. A release tem três arquivos: `stockline.pyz`, `BUILD.txt` com o commit e a execução, e `SHA256SUMS`, que cobre os outros dois.
4. O pipeline cria um rascunho com as notas do changelog. Uma pessoa lê e publica.
5. Antes de terminar, ele baixa o rascunho e o compara com o que construiu.
6. Uma segunda execução da mesma tag joga fora um rascunho que ninguém publicou e o refaz. Se a release for pública, ela para em vermelho e não toca em nada.
7. Nenhuma execução é cortada no meio por outra.

## Início

[release.yml](../../practice/m09/tagged-release/start/release.yml) é o arquivo que a oficina usa. Antes de corrigi-lo, escreva uma tabela com três estados da página: nada, um rascunho, uma release pública. Para cada um, escreva o que uma execução faz hoje e o que deveria fazer. Uma dessas respostas explica a ligação de novembro.

O job `draft` já tem as suas oito etapas na ordem certa. Em `candidate`, você adiciona etapas. `git merge-base --is-ancestor` termina com zero quando o primeiro commit está no histórico do segundo. Ele precisa do histórico inteiro, e o checkout traz só um commit, a menos que você dê outro `fetch-depth`; o README dele tem o valor.

Este arquivo toma o lugar de `.github/workflows/release.yml` no seu repositório de prática, por pull request. Teste com o próximo número de versão livre, nunca movendo uma tag que já existe.

## O que o verificador vê

```bash
python practice/check.py m09/tagged-release
```

Ele lê os comandos de `candidate`, onde quer que você os coloque depois do checkout, e o texto exato da maioria das etapas de `draft`. O arquivo inicial dá 12 problemas. Ele não lê a ordem das suas etapas novas, a qualidade das notas nem a página do GitHub, e não pode publicar nada. Passar nele não prova que um workflow é seguro.

## Rubrica

| Critério | Precisa melhorar | Bom | Excelente |
|---|---|---|---|
| Concordância | Uma discordância é achada depois da construção ou nunca | Tag, histórico, notas e pacote são comparados antes do rascunho | Cada discordância foi provocada uma vez em uma máquina |
| Segunda execução | Pode mudar uma release pública | Os três estados têm três respostas diferentes | Explica por que comparar era uma boa resposta antes e agora não é |
| Arquivos | Um arquivo fica fora da lista | A lista cobre os dois, e é verificada na chegada e no rascunho | Mostra um byte alterado sendo recusado |
| Permissões | O job que roda os testes pode escrever | Só `draft` pode escrever | Diz que código roda em `draft`, e que nenhum é do projeto |

## Extensões

1. A execução fica vermelha com "Already published", e o pacote realmente tem um erro. O que você faz?
2. `BUILD.txt` poderia existir sem quebrar a comparação entre duas execuções? O que você perderia?

Compare com a [solução](solution/README.pt-BR.md).

---

[Guia](../../docs/localized/README.pt-BR.md) · [Solução](solution/README.pt-BR.md) · [Anterior: Versioned Image](../versioned-image/README.pt-BR.md) · [Próximo: Controlled Deployment](../controlled-deployment/README.pt-BR.md)
