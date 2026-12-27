# Simulado de entrevista Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Dificuldade:** intermediária · 45 minutos

Use um relógio e responda em voz alta. Não abra as respostas antes do fim. Dê um ponto para cada linha da rubrica que você cobriu.

## Contexto

Você se candidata a uma vaga mid-level de backend. A equipe tem seis pessoas e publica uma API em Python toda semana a partir de uma tag. Você dividiria o cuidado do pipeline com mais uma pessoa. Quem entrevista traz problemas de um mês normal e quer ver a ordem em que você trabalha. A empresa, os tempos e as mudanças são inventados; a falha de teste abaixo foi produzida com um programa de verdade.

## Etapa 1: Vermelho, e ninguém mudou o código

**10 minutos**

Uma execução agendada em `main` estava verde em 24 de dezembro e está vermelha em 27 de dezembro. É o mesmo commit, o mesmo Python e os mesmos pacotes. Este é o log, encurtado. Como você acha a causa em geral, e o que você vê aqui?

```text
F.........
FAIL: test_a_new_order_is_on_time (test_orders.OrderTests.test_a_new_order_is_on_time)
    self.assertEqual(status("2026-12-24"), "on time")
AssertionError: 'late' != 'on time'
Ran 10 tests in 1.102s
FAILED (failures=1)
```

## Etapa 2: Revisão de um diff

**12 minutos**

A release falhou na semana passada quando alguém a executou pela segunda vez, e este pull request "a deixa robusta". As linhas com `-` saem e as linhas com `+` entram. No arquivo atual, `TAG` vem de `github.ref_name` por `env`, e `smoke` executa o pacote que foi construído. Todas as verificações estão verdes. Faça a revisão.

```text
 permissions:
-  contents: read
+  contents: write
 jobs:
   release:
-    needs: smoke
+    needs: package
     runs-on: ubuntu-latest
     timeout-minutes: 5
-    permissions:
-      contents: write
     steps:
       (download of the package, not changed)
       - name: Create the release
-        run: gh release create "$TAG" --verify-tag --draft --notes-file dist/notes.md dist/stockline.pyz
+        run: gh release create "${{ github.ref_name }}" --generate-notes dist/stockline.pyz || true
```

## Etapa 3: Vinte e cinco minutos

**8 minutos**

As pessoas reclamam que um pull request leva 25 minutos. Este é o plano dos jobs, com os tempos de sempre. Onde você olha primeiro, e quais tempos espera depois da sua mudança?

```text
lint       1 min    no needs
test      11 min    needs lint        (4 min install, 7 min tests)
postgres   5 min    needs test
image      8 min    needs postgres
```

## Etapa 4: Um segredo em um log

**9 minutos**

Chega uma mensagem: a senha do sistema do armazém está legível no log da execução de ontem. O repositório é público. A etapa a escreveu em base64 "para depurar", então o GitHub não a escondeu. Você é a única pessoa disponível. O que você faz, minuto a minuto, e o que muda depois?

## Etapa 5: Uma verificação de que ninguém gosta

**6 minutos**

Os testes no Windows falharam duas vezes neste mês por causa do runner, não do código. Metade da equipe quer apagá-los. Dois clientes usam o programa no Windows. Como você leva essa conversa a uma decisão?

---

[Guia](../../../docs/localized/README.pt-BR.md) · [Respostas](../../../interviews/mocks/mid/answers/README.pt-BR.md)
