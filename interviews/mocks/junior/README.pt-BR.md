# Simulado de entrevista Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Dificuldade:** fundamental · 30 minutos

Use um relógio e responda em voz alta. Não abra as respostas antes do fim. Dê um ponto para cada linha da rubrica que você cobriu.

## Contexto

Você se candidata a uma vaga junior de backend em uma equipe pequena que mantém uma API de estoque em Python. O código está no GitHub, e o GitHub Actions executa os testes. Ninguém espera que você saiba cada chave de cor. Quem entrevista quer ouvir como você pensa, como usa evidências e o que faz quando não sabe. Os nomes e as situações são fictícios.

## Etapa 1: Um pipeline que você conhece

**5 minutos**

Fale de um pipeline que você escreveu ou estudou. O que o inicia, o que ele faz e o que um resultado verde não diz?

## Etapa 2: Explique um workflow em revisão

**10 minutos**

Este arquivo chega em um pull request. Quem o escreveu diz: "Ele constrói o pacote uma vez, e um segundo job prova que ele inicia." Sem argumento, `tools/package.py` grava na pasta `dist`. Primeiro explique com suas palavras o que o arquivo faz, depois diga o que você comentaria. Pense em voz alta.

```yaml
# For the interview: this file has problems on purpose.
name: Package
on:
  push:
    branches: [main]
permissions:
  contents: read
jobs:
  package:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Build the package
        run: python tools/package.py
      - name: Keep the package
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: stockline
          path: build
  smoke:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: stockline
          path: dist
      - name: Start the package
        run: python dist/stockline.pyz --version
```

## Etapa 3: Um pull request vermelho

**7 minutos**

Você acrescentou uma chamada a outro serviço em `app/server.py`. No seu notebook, todos os testes passam. No pull request, o job está vermelho com o log abaixo, que está encurtado. O projeto normalmente executa 9 testes. O que aconteceu, e o que você faz em seguida?

```text
ERROR: test_server (unittest.loader._FailedTest.test_server)
ImportError: Failed to import test module: test_server
    from app.server import main, make_server
    import requests
ModuleNotFoundError: No module named 'requests'
Ran 7 tests in 0.072s
FAILED (errors=1)
```

## Etapa 4: Sexta-feira à tarde

**8 minutos**

É sexta-feira, 17:30. Uma verificação do seu pull request está vermelha, e alguém com mais experiência diz: "Ponha `|| true` nesse comando, precisamos juntar isso hoje. Consertamos na segunda." O que você responde? E se a pessoa insistir?

---

[Guia](../../../docs/localized/README.pt-BR.md) · [Respostas](../../../interviews/mocks/junior/answers/README.pt-BR.md)
