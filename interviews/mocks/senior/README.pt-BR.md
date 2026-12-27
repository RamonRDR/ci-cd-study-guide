# Simulado de entrevista Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Dificuldade:** avançada · 60 minutos

Use um relógio e responda em voz alta. Não abra as respostas antes do fim. Dê um ponto para cada linha da rubrica que você cobriu.

## Contexto

Você se candidata a uma vaga senior em uma empresa cujo produto principal é uma API de estoque. Doze pessoas a modificam, ela funciona em três cópias e usa um PostgreSQL. O pipeline cresceu sem plano, e você seria responsável pela direção dele. Quem entrevista se importa menos com chaves de YAML e mais com riscos, ordem e razões. A empresa é fictícia; o log do deploy foi produzido em uma máquina de teste.

## Etapa 1: Do pull request à produção

**16 minutos**

Desenhe o caminho de uma mudança desta API, do pull request à produção. Você pode começar do zero. Diga quais perguntas faz primeiro, o que cada etapa prova, onde uma pessoa decide e o que deixa de fora no primeiro mês.

## Etapa 2: Um deploy que deu errado

**14 minutos**

Um cliente tem uma instalação menor, com um container e SQLite, que usa as mesmas imagens. A versão 0.3.0 passou em staging. Em produção, a verificação dá a primeira parte do log. A pessoa de plantão então executa a imagem anterior, 0.2.0, que funcionava de manhã, e recebe a segunda parte. As últimas linhas são do programa. No deploy de hoje, `compose.yaml` também recebeu a linha `user: "10002"`; a imagem normalmente usa o usuário 10001. Explique o que você vê e conduza os próximos trinta minutos.

```text
ok  healthy
ok  version 0.3.0
deployment refused: Remote end closed connection without response

ok  healthy
ok  version 0.2.0
deployment refused: Remote end closed connection without response

    quantity = self.stock.move(sku, change)
sqlite3.OperationalError: attempt to write a readonly database
```

## Etapa 3: Uma coluna obrigatória

**10 minutos**

Todo movimento agora deve dizer a qual armazém pertence. A tabela tem 40 milhões de linhas, as três cópias são trocadas uma por vez, e as linhas antigas pertencem ao único armazém que existia até hoje. Dê o plano e diga até que ponto você pode voltar.

## Etapa 4: Abrir a porta para contribuições

**10 minutos**

O repositório fica público no mês que vem, e pessoas desconhecidas vão enviar pull requests a partir de forks. Hoje os testes usam uma chave do sistema do armazém. Alguém propõe `pull_request_target` "para a chave funcionar nos forks". O que você decide, e o que mais revisa antes da abertura?

## Etapa 5: Ninguém mais acredita no vermelho

**10 minutos**

Quatro de cada dez execuções em `main` ficam vermelhas, e a maioria fica verde quando alguém aperta o botão de novo. As pessoas pararam de ler os logs. Uma pessoa da gerência pede que você tire a verificação obrigatória, porque ela atrasa todo mundo. O que você faz na primeira semana e no primeiro trimestre?

---

[Guia](../../../docs/localized/README.pt-BR.md) · [Respostas](../../../interviews/mocks/senior/answers/README.pt-BR.md)
