# Quiz Senior: respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Questão 1

**Resposta:** D. Verde, porque `skipped` não é a palavra que ela procura

A condição procura uma palavra, `failure`, e os três resultados são `success`, `success` e `skipped`. A etapa não roda, e o job fica verde, embora nenhum teste de banco tenha sido feito. `always()` fez `result` começar e não julga nada. Um job cancelado passaria do mesmo jeito. Peça o que você quer: todo resultado deve ser `success`, e aceite `skipped` em `postgres` só quando `changes` disser com um valor claro que não há nada para testar.

**Aulas:** [Checks obrigatórios](../../../modules/m03/required-checks/README.pt-BR.md), [Dependências entre jobs](../../../modules/m02/job-dependencies/README.pt-BR.md)

## Questão 2

**Resposta:** A. Qualquer workflow do repositório que declare esse ambiente, de qualquer branch

A condição da nuvem confia em um nome, e o ambiente decide quem pode usar esse nome. Sem uma regra de branches ou de revisores, uma pessoa que pode enviar uma branch escreve um workflow com `environment: production` e recebe um token válido. O token não prova que o código veio de `main`: quando o job tem um ambiente, `sub` mostra o ambiente no lugar da branch. O repositório também está em `sub`, então os outros ficam de fora. Feche a porta no ambiente, com branches permitidas e uma aprovação.

**Aulas:** [Credenciais temporárias](../../../modules/m04/short-lived-credentials/README.pt-BR.md), [Ambientes e aprovação](../../../modules/m07/environments-and-approval/README.pt-BR.md)

## Questão 3

**Resposta:** `refused`

A primeira chamada cria a página, e a segunda encontra os mesmos bytes e não muda nada. Depois o código muda, o pacote tem outros bytes, e a terceira chamada se recusa a trocar o que as pessoas talvez já tenham. Ela retorna 1, então a etapa para ali, e `finished` nunca aparece. É o comportamento que você quer de uma release repetida: livre quando nada mudou e vermelha quando o mesmo nome receberia outro conteúdo.

**Aulas:** [Releases que podem ser repetidas](../../../modules/m06/repeatable-releases/README.pt-BR.md)

## Questão 4

**Resposta:** C. Como texto de fora: aceitar só dígitos e passar o valor por `env`

Em `pull_request`, o GitHub usa o arquivo de workflow da mudança proposta, então uma pessoa desconhecida pode decidir tudo o que o artefato contém. São dados de fora que chegam a um job com um token que escreve. Se só dígitos são aceitos e o valor vai por `env`, o pior caso é um número falso. Trazer o código para medir de novo é exatamente o erro que essa divisão evita. Um checksum ou uma assinatura feitos na primeira execução falam de onde o arquivo veio, não da intenção dele.

**Aulas:** [Pull requests de forks](../../../modules/m04/pull-requests-from-forks/README.pt-BR.md)

## Questão 5

**Resposta:** B. Está certo: assinar só em `main` e verificar também com `--source-ref`

O atestado disse a verdade: este repositório fez o arquivo, a partir daquela branch. A pergunta do cliente é que foi ampla demais. Assine só o que vem de `main` e publique um comando de verificação que também pergunte pela branch, porque as assinaturas antigas continuam válidas. Uma construção mais longa não muda o que foi perguntado. Checksums e contas também não dizem de qual branch um arquivo veio.

**Aulas:** [Atestados de origem](../../../modules/m05/provenance-attestations/README.pt-BR.md)

## Questão 6

**Resposta:** C. Construir uma vez, passar o endereço no início e promover esse digest

A segunda imagem tem outro digest, e nenhum teste foi feito nela. A base, um pacote ou o próprio argumento podem ser diferentes, e a produção é o primeiro lugar onde alguém percebe. Se o endereço entra quando o container começa, um só digest passa pelos dois lugares. Uma tag dá o mesmo nome a duas imagens e não as torna iguais. Testar a segunda imagem antes da aprovação é melhor que nada, mas ainda são dois arquivos, e a diferença entre eles continua dentro da imagem.

**Aulas:** [Promover o mesmo artefato](../../../modules/m06/promoting-the-same-artifact/README.pt-BR.md)

## Questão 7

**Resposta:** `refused accepted`

A coluna nova aceita ficar vazia, então a expansão parece inofensiva. Mas a primeira inserção não diz o nome das colunas: dá dois valores a uma tabela que agora tem três, e o banco recusa. A segunda diz o que escreve e não percebe a mudança. Antes de acrescentar uma coluna, veja como a versão em produção escreve e lê. Um `SELECT *` que espera dois valores tem a mesma fraqueza.

**Aulas:** [Mudanças no banco](../../../modules/m07/database-changes/README.pt-BR.md)

## Questão 8

**Resposta:** B. Em duas entregas: uma que só lê o valor e outra, depois, que o grava

Durante um deploy rolling as duas versões vivem juntas, então a primeira cópia nova que gravar `reserved` quebra as antigas. Uma tabela compatível não basta: os valores também são um acordo entre versões. Primeiro toda cópia aprende a ler o valor, e só depois alguém o grava. Essa ordem também mantém aberto o caminho de volta. Uma cópia por vez alonga o período ruim, blue-green ainda tem as duas versões sobre as mesmas linhas, e uma volta de versão deixa as linhas que já foram gravadas.

**Aulas:** [Estratégias de deploy](../../../modules/m07/deployment-strategies/README.pt-BR.md), [Mudanças no banco](../../../modules/m07/database-changes/README.pt-BR.md)

## Questão 9

**Resposta:** Verdadeiro

Código igual não dá imagem igual: uma construção nova registra outras datas e outro commit, e pode receber outra versão do que baixa. Construímos a imagem do Stockline duas vezes a partir dos mesmos arquivos, sem cache, e os identificadores foram diferentes. A reversão conserta o futuro de `main`. Para voltar agora, execute o digest anterior, que já foi testado e é o único que realmente funcionou.

**Aulas:** [Voltar atrás](../../../modules/m07/rolling-back/README.pt-BR.md), [Tags, digests e labels](../../../modules/m05/tags-digests-and-labels/README.pt-BR.md)

## Questão 10

**Resposta:** A. Declarar uma entrada em `deploy.yml` e passar o valor por `with`

Um job com `uses` aceita poucas chaves, e `env` não é uma delas. Levar `env` para o topo do arquivo que chama torna o arquivo válido, e isso é pior: a variável não atravessa para o workflow chamado, que recebe um texto vazio sem nenhum erro. Uma entrada declarada é o contrato entre os dois arquivos, e com `required` um valor ausente impede a execução. `secrets: inherit` daria todos os segredos do repositório para passar uma palavra que não é secreta.

**Aulas:** [Workflows reutilizáveis](../../../modules/m08/reusable-workflows/README.pt-BR.md)

## Questão 11

**Resposta:** `7`

Oito jobs de 20 segundos viram oito minutos inteiros. O job único leva 15 segundos mais oito vezes 5, que são 55 segundos, então custa um minuto. A economia tem um preço: as pessoas esperam 55 segundos e não 20, e a primeira falha impede as verificações seguintes, a não ser que você dê uma condição a elas. Para verificações tão pequenas, costuma ser uma boa troca. Para as longas, não.

**Aulas:** [Uso e custo](../../../modules/m08/usage-and-cost/README.pt-BR.md), [Um pipeline mais rápido](../../../modules/m03/a-faster-pipeline/README.pt-BR.md)

## Questão 12

**Resposta:** D. Uma pessoa responsável, ou um monitor externo, que olha a data da última execução

Um workflow que não começa não consegue dizer que não começou. Uma etapa com `failure()`, um resumo e um intervalo menor vivem dentro daquilo que parou. O sinal precisa vir de fora: algo ou alguém que espera um resultado até uma data e reclama quando ele não chega. Uma pessoa com nome e um dia no calendário bastam para uma equipe pequena, e um monitor externo faz o mesmo trabalho sem depender da memória.

**Aulas:** [Manter um pipeline em dia](../../../modules/m08/keeping-a-pipeline-alive/README.pt-BR.md)

---

[Guia](../../../docs/localized/README.pt-BR.md) · [Voltar para os enunciados](../../../quizzes/senior/README.pt-BR.md)
