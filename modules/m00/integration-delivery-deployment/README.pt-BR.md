# Integração, entrega e deploy

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Diferenciar integração contínua, entrega contínua e deploy contínuo em uma sequência real de etapas

## Pré-requisitos

[Por que automatizar](../why-automate/README.pt-BR.md).

## Conceitos

Três nomes costumam ser usados como se fossem um só. Cada um diz até onde uma mudança vai sozinha.

- **Integração contínua:** as pessoas juntam mudanças pequenas à branch principal com frequência, e um pipeline confere cada uma. A pergunta é: esta mudança funciona junto com o resto?
- **Entrega contínua:** além disso, a branch principal está sempre pronta para uma release, e lançar é uma ação segura e rotineira. Uma pessoa decide quando.
- **Deploy contínuo:** ninguém decide. Cada mudança que passa nas verificações vai para os usuários.

Mais duas palavras ajudam. Um artefato é o arquivo que o pipeline produz, por exemplo um pacote. Um deploy coloca uma versão dele para rodar em um ambiente.

Entrega e deploy são abreviados do mesmo jeito, CD, então pergunte de qual dos dois um texto fala. A [definição do DORA](https://dora.dev/capabilities/continuous-delivery/) também separa os dois: a entrega é a capacidade de lançar sob demanda, e ela não obriga a lançar toda mudança.

## Exemplos

Este é o caminho que uma mudança do Stockline segue no fim deste guia. Os nomes são etapas, não comandos:

```text
1. open a pull request
2. run the tests
3. join the change to main
4. run the tests on main and build the package once
5. store the package with its checksum
6. put the package to run in a test environment and check it
7. wait for the approval of a person
8. put the same package to run in production and check it
```

## Resultados esperados

As etapas 1 a 4 são integração contínua. Com as etapas 5 e 6, qualquer versão da `main` pode ser lançada: isso é entrega contínua, e na etapa 7 a pessoa decide. Se a equipe tira a etapa 7 e nada mais espera, isso vira deploy contínuo.

Repare em "build the package once" e "the same package": montar uma vez e usar o mesmo pacote. Se a etapa 8 montasse o código de novo, a produção poderia receber algo que ninguém testou.

## Erros comuns

Dizer "temos CI" porque uma ferramenta está configurada, enquanto as mudanças ficam semanas em branches separadas: a integração não é contínua. Tratar o deploy contínuo como o nível final a que toda equipe precisa chegar: um aplicativo de celular ou um produto regulado pode ter bons motivos para parar na entrega. Chamar de deploy uma etapa que só copia arquivos, sem conferir se a versão nova responde.

## Segurança

Quanto mais longe um pipeline vai sozinho, mais ele pode quebrar sozinho. Antes de tirar uma aprovação humana, você precisa de verificações em que confia e de um jeito testado de voltar à versão anterior. Um módulo mais adiante constrói os dois.

## Atividade guiada

Três equipes descrevem como trabalham. Para cada uma, diga quais das três práticas ela tem e aponte a frase que prova isso.

1. "Cada pull request executa os testes, e juntamos vários por dia. Uma vez por mês, uma pessoa monta o programa no notebook dela e copia para o servidor."
2. "Cada mudança na main vira um pacote, que é testado em um ambiente parecido com a produção. Às terças, a pessoa responsável pelo produto aperta um botão para publicar o mais recente."
3. "Temos um pipeline que publica tudo o que chega à main. Ainda não temos testes, e as branches duram cerca de um mês."

Depois, escreva o que a primeira equipe deveria mudar primeiro. Compare com a [resposta](../answers/README.pt-BR.md#integração-entrega-e-deploy).

## Resumo

A integração confere cada mudança pequena junto com o resto. A entrega mantém a `main` pronta, e uma pessoa decide quando lançar. O deploy contínuo lança cada mudança aprovada sem essa decisão. Nos três, monte uma vez e use o mesmo pacote.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Por que automatizar](../why-automate/README.pt-BR.md) · [Próxima: O projeto Stockline](../the-stockline-project/README.pt-BR.md)
