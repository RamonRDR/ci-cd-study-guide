# Por que automatizar

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar quais problemas um pipeline resolve, quais não resolve e quanto custa mantê-lo

## Pré-requisitos

Ler Python simples e executar comandos em um terminal. Nada precisa ser instalado para esta aula.

## Conceitos

Antes de uma mudança chegar aos usuários, alguém repete as mesmas etapas: obter o código, executar os testes, montar um pacote, publicar. À mão, uma etapa é esquecida em um dia corrido, e o resultado depende da máquina de quem fez.

Um pipeline é essa lista de etapas escrita em um arquivo e executada por uma máquina a cada mudança. O arquivo fica no repositório, então a equipe revisa esse arquivo como qualquer outro código.

| Um pipeline dá | Um pipeline não dá |
|---|---|
| As mesmas etapas todas as vezes | Testes bons: ele executa só os que você escreveu |
| Uma máquina limpa a cada execução | Um programa correto |
| Um registro do que rodou e quando | Uma decisão sobre o que vale a pena lançar |

Ele também tem um custo. Alguém precisa consertá-lo quando uma ferramenta ou uma regra da plataforma muda. Um pipeline lento faz as pessoas esperarem, e um que falha sem motivo ensina todos a ignorá-lo. Ele pode guardar senhas e publicar software, então também precisa de proteção.

## Exemplos

O Stockline, o projeto deste guia, recusa qualquer movimentação acima de 1.000.000 de unidades. A regra é uma linha do código dele:

```python
LIMIT = 1_000_000
```

Suponha que uma pessoa da equipe digite `100_000` por engano. Agora uma entrega válida de 500.000 unidades é recusada. O pipeline executa todos os testes:

```bash
python -m unittest discover -s tests
```

## Resultados esperados

Este é o resultado real com o limite errado, em uma máquina Linux:

```text
Ran 9 tests in 1.064s

OK
```

Tudo passa. Os testes conferem que 1.000.001 unidades são recusadas, e isso continua verdade. Nenhum teste confere que uma movimentação grande e válida é aceita. O pipeline fez o trabalho dele; a pergunta que falta é nossa.

## Erros comuns

Ler um resultado verde como "o programa está correto": ele significa que as etapas que você escreveu terminaram bem. Automatizar um processo que ninguém consegue fazer à mão: primeiro faça funcionar uma vez, depois escreva. Colocar todas as verificações possíveis no primeiro dia: comece pela que pega os erros que você realmente tem.

## Segurança

Quem pode mudar o pipeline pode mudar o que é publicado. Trate o arquivo dele como código sensível: leia cada mudança antes de aceitar, mesmo uma pequena.

## Atividade guiada

Para cada situação, responda: um pipeline resolve, ajuda em parte ou não resolve? Escreva uma frase que explique por quê.

1. Alguém esquece de executar os testes antes de juntar uma mudança.
2. Os testes passam em um notebook, porque um arquivo de que eles precisam nunca foi commitado.
3. A API aceita uma retirada que o negócio não permite, e nenhum teste cobre isso.
4. A equipe quer saber qual versão está em uso e quem a publicou.
5. Um teste falha uma vez em cada dez, sem motivo conhecido.

Compare com a [resposta](../answers/README.pt-BR.md#por-que-automatizar).

## Resumo

Um pipeline repete etapas escritas em uma máquina limpa e guarda um registro. Ele não escreve seus testes nem toma suas decisões, e precisa de cuidado como qualquer outro código.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Integração, entrega e deploy](../integration-delivery-deployment/README.pt-BR.md)
