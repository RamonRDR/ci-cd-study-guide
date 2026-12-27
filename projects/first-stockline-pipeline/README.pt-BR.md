# First Stockline Pipeline

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Executar os testes do Stockline em cada pull request, com permissões mínimas e limite de tempo.

**Nível:** Junior · **Tempo:** 1-2 horas · **Antes:** [Revisar um workflow](../../modules/m01/reviewing-a-workflow/README.pt-BR.md)

## Contexto

Outra equipe usa uma cópia do Stockline para contar as peças de uma oficina. O repositório dela tem um workflow, que escreve "It works" a cada push. Na sexta-feira passada, alguém juntou uma mudança que deixava o estoque ficar abaixo de zero, e ninguém percebeu até segunda-feira. A equipe pede a você um pipeline de verdade.

Três pessoas escreveram o que precisam, cada uma com as suas palavras. Ninguém usou o nome de uma chave: essa tradução é o seu trabalho.

## Requisitos

1. **Lia, desenvolvedora:** "Quero saber antes do merge se quebrei uma regra do estoque, seja qual for o arquivo que mudei. Depois do merge, teste o `main` de novo, porque duas mudanças boas podem ser ruins juntas. As minhas outras branches são assunto meu."

2. **Lia:** "Quando ficar vermelho, quero ler no log o nome de cada teste, não só uma linha de pontos."

3. **Caio, revisor:** "Eu não abro logs. Na página da execução quero ver qual versão foi testada, também quando um teste falha. Se o programa nem inicia, me diga isso primeiro."

4. **Caio:** "Às vezes quero executar em uma segunda de manhã, sem inventar um commit."

5. **Nora, administradora:** "O robô lê o nosso código e mais nada, e não deixa nenhuma chave na pasta. Depois de cinco minutos, ele para. Ele usa Python 3.12, e nenhum programa que alguém possa trocar enquanto dormimos."

6. **Caio, no final:** "E se os testes falharem por causa do robô, deixe a mudança passar mesmo assim." Não construa este pedido. Responda em duas ou três frases, no pull request, e ofereça algo melhor.

## Início

Abra [checks.yml](../../practice/m09/first-stockline-pipeline/start/checks.yml), na pasta do guia. Ele está quase vazio de propósito. Antes de escrever, faça uma tabela com três colunas: a frase da pessoa, a chave ou o comando que a atende, e como você vai provar isso.

Mantenha um job, chamado `checks`, com quatro etapas: o código, o Python, a versão e os testes. Quando estiver pronto, copie o arquivo para `.github/workflows/checks.yml` do seu repositório de prática, em uma branch nova, e abra um pull request.

Depois, prove que ele protege. No mesmo pull request, troque `if quantity < 0:` por `if quantity < -1:` em `app/stock.py`, veja a execução vermelha e desfaça a mudança.

## O que o verificador vê

```bash
python practice/check.py m09/first-stockline-pipeline
```

Ele lê os eventos, a permissão, o limite de tempo, as versões das actions, os dois comandos e a ordem das duas primeiras etapas. O arquivo inicial dá 10 problemas. Para o comando dos testes, ele espera a forma das aulas, `python -m unittest discover -s tests`, com mais uma opção no final.

Ele não vê se a versão vem antes dos testes, se o pipeline inicia no GitHub nem o que você respondeu ao Caio. Passar nele não prova que um workflow é seguro.

## Rubrica

| Critério | Precisa melhorar | Bom | Excelente |
|---|---|---|---|
| Tradução dos pedidos | Falta um pedido, ou uma chave não responde a nenhum | Cada pedido tem uma chave ou um comando | A tabela também diz como cada um foi provado |
| Evidência | Só uma execução verde | Uma execução verde e uma vermelha, com o erro plantado | Também aponta a linha do log que nomeia a regra quebrada |
| Proteção | Alguma permissão ou versão é mais ampla que o necessário | Só lê, com limite de tempo e commits completos | Explica o que cada limite evita |
| O pedido recusado | Construído ou ignorado | Recusado com um motivo | Recusado com um motivo e uma alternativa útil |

## Extensões

1. Escreva um exemplo de duas mudanças no Stockline que passam sozinhas e falham juntas. Qual dos seus eventos encontra isso?
2. Nora quer saber quem é avisado quando a execução do `main` fica vermelha. O que o GitHub faz sozinho, e o que falta?

Compare com a [solução](solution/README.pt-BR.md).

---

[Guia](../../docs/localized/README.pt-BR.md) · [Solução](solution/README.pt-BR.md) · [Próximo: Two-System Matrix](../two-system-matrix/README.pt-BR.md)
