# Atualizar dependências

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Revisar uma atualização automática de action ou pacote antes de aceitá-la

## Pré-requisitos

[Fixar actions](../pinning-actions/README.pt-BR.md) e [Instalar dependências](../../m03/installing-dependencies/README.pt-BR.md), por causa das listas de pacotes.

## Conceitos

Uma versão fixa não muda sozinha, e isso inclui as correções de segurança. Alguém precisa procurar versões novas, trocar o SHA e o comentário e testar. O Dependabot, um serviço do GitHub, faz a parte repetitiva: abre um pull request para cada atualização. A decisão continua sua.

Três configurações decidem se as pessoas leem esses pull requests ou os ignoram:

- **`schedule`:** com que frequência ele procura. Toda semana basta para um projeto pequeno.
- **`groups`:** várias atualizações em um só pull request, em vez de um para cada.
- **`cooldown`:** quantos dias uma versão nova espera. Uma versão maliciosa de um pacote popular costuma ser descoberta em horas, então esperar deixa que outros descubram primeiro. Sem essa chave, [desde julho de 2026](https://github.blog/changelog/2026-07-14-dependabot-version-updates-introduce-default-package-cooldown/) a espera é de 3 dias. Atualizações de segurança não esperam.

## Exemplos

Crie `.github/dependabot.yml` em uma branch nova do seu repositório de prática. Não é um workflow, então fica fora da pasta `workflows`:

```yaml
version: 2
updates:
  - package-ecosystem: github-actions
    directory: /
    schedule:
      interval: weekly
    cooldown:
      default-days: 7
    groups:
      actions:
        patterns: ["*"]
  - package-ecosystem: pip
    directory: /requirements
    schedule:
      interval: weekly
    cooldown:
      default-days: 7
```

Para actions, `/` já significa a pasta dos workflows. Os pacotes ficam sem grupo, porque um Ruff novo e um psycopg novo merecem decisões separadas. A [referência](https://docs.github.com/en/code-security/reference/supply-chain-security/dependabot-options-reference) tem as outras opções.

## Resultados esperados

Depois do merge, o Dependabot lê o arquivo e abre um pull request quando acha uma versão que já esperou o bastante. Se você já tem as mais novas, nada aparece, e isso está certo. Este arquivo foi só conferido com a documentação: o Dependabot roda apenas no GitHub.

Revise uma atualização sempre na mesma ordem:

1. **O que mudou nos arquivos?** Só versões e hashes devem mudar. Para uma action, pergunte ao repositório original se o SHA é da tag.
2. **O que mudou no programa?** Leia as notas da versão e compare o `action.yml`: entradas novas, outros padrões, downloads novos.
3. **O que dizem os testes?** Eles vêm por último, porque não olham para as duas primeiras perguntas.

## Erros comuns

Juntar toda atualização sem ler, porque o check está verde: assim o código novo de uma pessoa desconhecida entra sozinho. Deixar vinte pull requests abertos: agrupe ou procure com menos frequência. Esperar um alerta para uma action fixada por SHA: em dezembro de 2026, o Dependabot [não cria alertas](https://docs.github.com/en/actions/reference/security/secure-use) para essas, então é a atualização semanal que avisa.

## Segurança

O GitHub trata um pull request do Dependabot [como um de fork](https://docs.github.com/en/code-security/reference/supply-chain-security/troubleshoot-dependabot/dependabot-on-actions): o token só lê, e os segredos do Actions não chegam. Existe uma lista separada de segredos para o Dependabot. Não copie uma chave para lá só para deixar um check verde, porque a versão nova do pacote rodaria com essa chave.

## Atividade guiada

Três pull requests esperam a sua revisão, e todos os checks estão verdes. Para cada um, decida: aceitar, recusar ou pedir uma mudança. As linhas com `-` saem e as com `+` entram.

```text
A, from Dependabot: tests.yml
- uses: actions/setup-python@5fda3b95a4ea91299a34e894583c3862153e4b97 # v7.0.0
+ uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0

B, from a person, "update checkout": tests.yml
- uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
+ uses: actions/checkout@d23441a48e516b6c34aea4fa41551a30e30af803 # v7.0.2

C, from a person, "update Ruff": requirements/dev.in
- ruff==0.17.7
+ ruff==0.17.8
```

Use estes comandos e abra a [comparação do setup-python](https://github.com/actions/setup-python/compare/v7.0.0...v7.1.0) para procurar o `action.yml` dele:

```bash
git ls-remote https://github.com/actions/setup-python "refs/tags/v7*"
git ls-remote https://github.com/actions/checkout "refs/tags/v7*" "refs/tags/v6.1*"
```

Compare com a [resposta](../answers/README.pt-BR.md#atualizar-dependências).

## Resumo

Deixe o Dependabot procurar versões, com uma espera de alguns dias e poucos grupos. Você confere a origem do commit, o que mudou no programa e só então a cor dos testes.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Fixar actions](../pinning-actions/README.pt-BR.md) · [Próxima: Credenciais temporárias](../short-lived-credentials/README.pt-BR.md)
