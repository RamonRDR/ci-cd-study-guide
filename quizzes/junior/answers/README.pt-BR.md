# Quiz Junior: respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Questão 1

**Resposta:** C. Uma etapa vermelha, porque o código de saída não é zero

O pipeline lê o código de saída, e qualquer número diferente de zero é uma falha. O código 2 costuma indicar uso errado do comando, mas para a etapa ele é tão vermelho quanto 1. O texto que o programa mostra é para pessoas: pode ser educado e vir com uma falha, ou parecer alarmante e vir com zero.

**Aulas:** [O projeto Stockline](../../../modules/m00/the-stockline-project/README.pt-BR.md)

## Questão 2

**Resposta:** A. Tirar o botão, para cada mudança aprovada ir para produção

O que separa a entrega do deploy contínuo é quem decide. Hoje uma pessoa decide, então isso é entrega contínua, e das boas. Sem o botão, cada mudança que passa nas verificações chega aos usuários. Construir de novo faria a produção receber um arquivo que ninguém testou, e testes em mais branches melhoram a integração, não o último passo. Um horário diário muda a hora da entrega, mas agrupa mudanças em vez de enviar cada uma.

**Aulas:** [Integração, entrega e deploy](../../../modules/m00/integration-delivery-deployment/README.pt-BR.md)

## Questão 3

**Resposta:** D. O token do job não tem permissão para uma das etapas

As ferramentas locais leem o arquivo ou executam os comandos com o seu próprio acesso. Nenhuma usa o token do job, então só uma execução real mostra uma permissão que falta. Uma chave escrita errada é achada pelo actionlint, um limite de tempo ausente pelo verificador do guia, e uma pasta errada quando você executa o comando.

**Aulas:** [Conferir workflows localmente](../../../modules/m00/checking-workflows-locally/README.pt-BR.md)

## Questão 4

**Resposta:** B. Duas: uma pelo pull request e uma pelo commit posterior

Em `push`, o filtro olha a branch que recebeu o commit. Essa branch é `add-report`, então nenhum dos dois envios combina. Em `pull_request`, ele olha a branch que vai receber a mudança, que é `main`. Abrir o pull request inicia uma execução, e o commit novo inicia outra, porque os tipos padrão incluem `synchronize`. Uma execução nova não apaga a anterior.

**Aulas:** [Eventos e filtros](../../../modules/m01/events-and-filters/README.pt-BR.md)

## Questão 5

**Resposta:** Verdadeiro

Duas coisas se misturam com facilidade aqui. O shell é novo em cada etapa, então variáveis e `cd` se perdem. A máquina é a mesma até o fim do job, então arquivos e programas instalados ficam. Outro job é o caso em que o programa faltaria.

**Aulas:** [Jobs e runners](../../../modules/m01/jobs-and-runners/README.pt-BR.md), [Steps e shells](../../../modules/m01/steps-and-shells/README.pt-BR.md)

## Questão 6

**Resposta:** D. O commit depois de `@` está encurtado, e precisa ser completo

Depois de `@` há só sete caracteres do commit. O GitHub não aceita um commit encurtado, e o verificador pede os 40 caracteres. O comentário informa pessoas e não decide nada. O workflow já declara `permissions`, e o único job do arquivo não precisa de `needs`. `persist-credentials: false` está certo para um job que só lê o código uma vez.

**Aulas:** [Usar actions](../../../modules/m01/using-actions/README.pt-BR.md)

## Questão 7

**Resposta:** `5`

Dois sistemas e três versões dão seis combinações. O item de `exclude` tem os dois valores, então remove exatamente uma: Windows com 3.14. Se tivesse só `python: "3.14"`, removeria essa versão nos dois sistemas, e sobrariam quatro jobs.

**Aulas:** [Matriz de execuções](../../../modules/m02/matrix-builds/README.pt-BR.md)

## Questão 8

**Resposta:** C. Depois de 2 minutos a etapa falha, `Show the log` roda, e o job fica vermelho

O limite da etapa chega primeiro e transforma uma etapa presa em uma etapa com falha. Daí em diante valem as regras de sempre: as etapas sem condição são puladas, a que tem `failure()` roda, e o job fica vermelho. O limite do job só importaria se a soma das etapas chegasse a 10 minutos. Um limite não é um `continue-on-error`, então nada é perdoado.

**Aulas:** [Timeouts e falhas](../../../modules/m02/timeouts-and-failures/README.pt-BR.md), [Funções de status e limpeza](../../../modules/m02/status-functions-and-cleanup/README.pt-BR.md)

## Questão 9

**Resposta:** Falso

O primeiro teste calcula uma comparação e não faz nada com a resposta. Sem uma asserção, um teste passa quando nenhum erro aparece, então os dois passam e o código de saída é 0. O pipeline não tem como notar: ele executa as perguntas que alguém escreveu, e aqui uma delas nunca foi feita. O conserto é `self.assertLessEqual(5, 4)`, que falha como deveria.

**Aulas:** [Testes no pipeline](../../../modules/m03/tests-in-the-pipeline/README.pt-BR.md)

## Questão 10

**Resposta:** A. Nada: o resultado é bom, e a próxima execução deve voltar a ser rápida

Um cache pode sumir a qualquer momento, e um job saudável só fica mais lento sem ele. Este fez todo o trabalho e provavelmente salvou um cache novo no fim. Uma segunda execução mostraria um verde que você já tem. Um job que falha sem o cache transforma algo opcional em dependência. Pular a instalação seria testar com pacotes que talvez não existam.

**Aulas:** [Cache de dependências](../../../modules/m03/caching-dependencies/README.pt-BR.md)

## Questão 11

**Resposta:** B. `pull-requests: write`, só no job `comment`

O job precisa de uma coisa, então a lista dele tem uma linha. A lista de um job substitui a geral, e aqui isso é bom: o job não precisa do código. No topo do arquivo, a mesma linha também chegaria ao job que executa os testes. `contents: write` trata de arquivos, branches e releases, não de comentários, e `write-all` dá tudo para evitar a leitura de uma mensagem de erro.

**Aulas:** [Permissões do token](../../../modules/m04/token-permissions/README.pt-BR.md)

## Questão 12

**Resposta:** `True False`

Um checksum é calculado a partir do conteúdo e não conhece o nome do arquivo. A cópia tem os mesmos bytes com outro nome, então a primeira comparação é verdadeira. Depois uma quebra de linha é acrescentada no fim. Ninguém a vê na tela, mas o conteúdo é diferente, e o checksum também.

**Aulas:** [Compartilhar artefatos entre jobs](../../../modules/m05/sharing-artifacts/README.pt-BR.md)

---

[Guia](../../../docs/localized/README.pt-BR.md) · [Voltar para os enunciados](../../../quizzes/junior/README.pt-BR.md)
