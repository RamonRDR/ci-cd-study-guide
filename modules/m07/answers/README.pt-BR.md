# M07: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## O que um deploy muda

Primeira parte:

1. Só uma release. Nada muda para quem usa a produção.
2. Só um deploy. A imagem muda. Talvez a configuração também precise mudar, e os dados gravados pela 0.2.1 ficam.
3. Nenhum dos dois. Uma imagem ficou mais fácil de achar. Seria um deploy de surpresa se um servidor usasse `:main` e reiniciasse hoje.
4. Um deploy, e a release pode ter acontecido antes. Mudam a imagem e os dados. Uma aula mais adiante mostra por que a coluna dificulta a volta.

Segunda parte. Na 8095, a mesma versão e os mesmos 10 parafusos: o container é novo, e o volume é o mesmo. Na 8090, ninguém responde:

```text
{"version": "0.2.0"}
{"BOLT-M8": 10}
curl: (7) Failed to connect to 127.0.0.1 port 8090 after 0 ms: Couldn't connect to server
```

Nenhum código mudou, nenhuma release aconteceu, e mesmo assim todo cliente com o endereço antigo parou de funcionar. Um deploy de configuração merece o mesmo cuidado que um de código.

[Voltar para a aula](../what-a-deployment-changes/README.pt-BR.md)

## Ambientes e aprovação

1. Ninguém pede. `prod` não é `production`, então o GitHub cria um terceiro ambiente, vazio e sem regras. Em Settings, ele aparece ao lado dos outros dois. O arquivo parece protegido, e isso é pior do que um arquivo sem `environment`.
2. `This job works with the  warehouse`. Sem `environment`, o job não recebe as variáveis do ambiente, e um nome que não existe vira um texto vazio. O job `production` tem o mesmo problema, porque `prod` não tem variáveis.
3. Pela documentação, os dois ambientes aceitam só a `main`, então `staging` é recusado e `production` não começa. Quem tem acesso de escrita pode mudar o workflow em uma branch, mas não as regras em Settings.

Sem o `needs`, a produção pede aprovação antes de a homologação terminar. `cancel-in-progress: true` corta um deploy no meio. Depois de uma aprovação, um job ainda pode esperar o grupo de concorrência dele, e um mais novo pode tomar o lugar, como você viu em [Concorrência](../../m02/concurrency/README.pt-BR.md). A documentação não diz se um job que espera aprovação já ocupa o grupo, então não monte um plano em cima disso. O arquivo consertado está [aqui](../../../practice/m07/environments-and-approval/answer/approval.yml). Apague o `approval.yml` do seu repositório por pull request e mantenha os dois ambientes.

[Voltar para a aula](../environments-and-approval/README.pt-BR.md)

## Deploy em homologação

1. A primeira execução publica e move a `main`. Antes de a homologação dela começar, a segunda execução também publica e move a `main`. Agora `:main` é a segunda imagem, e a primeira execução testa essa. A página mostra o primeiro commit em verde. O label `revision` no resumo conta a verdade, mas só para quem compara.
2. "Record what is running", na linha do `curl`: a etapa pergunta antes de o programa escutar. Em um dia rápido, o mesmo arquivo fica verde. Uma imagem que nunca fica saudável dá a mesma mensagem que uma que só é lenta.
3. Na página Deployments, porque o job não tem `environment`. Pelo mesmo motivo, a regra que aceita só a `main` não é consultada.

O arquivo também dá ao job permissão para escrever pacotes, de que ele nunca precisa, e esquece o container depois de uma falha. O arquivo consertado está [aqui](../../../practice/m07/deploying-to-staging/answer/image.yml).

[Voltar para a aula](../deploying-to-staging/README.pt-BR.md)

## Verificações depois do deploy

1. A segunda pergunta. O serviço está bom, e não é o que você queria:

```text
ok  healthy
deployment refused: expected version 0.2.1, found {'version': '0.2.0'}
```

2. A primeira. Na verdade, o Compose já para antes, com código 1, porque o programa terminou. No pipeline, a etapa da verificação nem rodaria:

```text
container stockline-api-1 exited (1)
deployment refused: not healthy after 5 seconds: <urlopen error [Errno 111] Connection refused>
```

O texto depois de "5 seconds" depende do seu sistema.

3. Nenhuma. Construímos essa imagem, e a verificação disse "The deployment works." Ela olha as quantidades que `/movements` devolve e nunca pergunta ao `/stock`. A pergunta que falta é: depois da movimentação de uma unidade, o `/stock` mostra `DEPLOY-CHECK` com essa unidade?

Não acrescente todas as perguntas que imaginar. Uma verificação depois do deploy precisa terminar em segundos, porque as pessoas esperam por ela para decidir se voltam atrás. Um erro em uma resposta é trabalho dos testes; esta verificação é para o que só o serviço rodando pode mostrar.

[Voltar para a aula](../checks-after-deployment/README.pt-BR.md)

## Voltar atrás

Primeira parte. A versão ruim está saudável e até responde a quantidade certa, 15, porque calcula antes de gravar. A verificação acha a mentira:

```text
{"sku": "BOLT-M8", "quantity": 15}
ok  healthy
ok  version 0.2.1
deployment refused: the two movements gave the quantities [1, 1]
```

Depois do rollback o serviço funciona, e o estoque continua errado:

```text
The deployment works.
{"BOLT-M8": 20, "DEPLOY-CHECK": 0}
```

Há 15 parafusos na prateleira. A versão ruim gravou 10 para uma entrega de 5, e o volume guardou isso. Corrija com uma movimentação nova de -5, que deixa rastro, e não editando a tabela. Em um caso real, você primeiro acha todas as movimentações registradas entre os dois deploys. É mais um motivo para anotar a hora de cada um.

Os testes do Stockline também acham esse erro, com 4 falhas. Você construiu a imagem à mão, sem eles, e é assim que uma versão dessas chega.

Segunda parte:

- O input entra direto no comando, e ninguém confere a forma dele. Um digest com um caractere a menos só é descoberto mais tarde, quando o download falha. Um texto com aspas vira parte do script.
- Sem `environment`, qualquer pessoa com acesso de escrita muda a produção sem aprovação. Uma porta de emergência sem tranca é usada todos os dias.
- Com o grupo `rollback`, um deploy que ainda está rodando pode terminar depois do rollback e recolocar a versão ruim.
- Sem a verificação, a execução fica verde quando o container inicia, mesmo que você tenha copiado o digest da versão ruim.

O arquivo consertado está [aqui](../../../practice/m07/rolling-back/answer/rollback.yml).

[Voltar para a aula](../rolling-back/README.pt-BR.md)

## Mudanças no banco

1. Tudo o que cita a coluna antiga para, até a 0.4.0, que só grava nela:

```text
contract  error  error  error  ok
```

2. Depois de `migrate`, para a 0.3.0 sem nenhum cuidado: ela grava as duas colunas. Para a 0.2.0 também, mas as linhas novas dela deixam `units` vazia, então preencha de novo antes de a 0.4.0 voltar. Depois de `contract`, para nenhuma. O único caminho é para a frente, com uma 0.5.1 corrigida, ou um backup e a perda do que veio depois dele.
3. `change INTEGER NOT NULL`. A versão 0.5.0 não grava mais `change`, e a tabela recusa uma linha sem ela: `NOT NULL constraint failed: movements.change`.
4. Deixar a coluna antiga ficar vazia. No PostgreSQL é um comando, que executamos em um banco descartável; a inserção que falhava antes dele funcionou depois:

```sql
ALTER TABLE movements ALTER COLUMN change DROP NOT NULL;
```

Assim a 0.4.0 e a 0.5.0 funcionam juntas, e você remove a coluna quando a 0.5.0 já tiver mostrado que está boa. Até lá dá para voltar à 0.4.0, mas as linhas da 0.5.0 não têm `change`, então não à 0.3.0. O SQLite só aceita o mesmo comando [desde a versão 3.53](https://www.sqlite.org/releaselog/3_53_0.html), de 2026: ele funcionou na 3.55 e deu erro de sintaxe na imagem de Python 3.12 do Stockline. Em uma versão mais antiga, é preciso copiar a tabela para uma nova, ou parar o serviço por um momento enquanto a coluna é removida. Com um servidor pequeno, uma parada curta e avisada pode ser o plano honesto mais simples.

[Voltar para a aula](../database-changes/README.pt-BR.md)

## Estratégias de deploy

Primeira parte. A green não conhece os parafusos:

```text
{"BOLT-M8": 10}
{"DEPLOY-CHECK": 0}
```

A primeira linha é a blue e a segunda é a green, que só tem o rastro da verificação. Cada projeto tem o próprio volume, então depois da troca o estoque parece ter sumido. Os dados precisam ficar fora das duas cópias, por exemplo em um PostgreSQL que as duas usem. Aí as duas versões precisam entender as mesmas tabelas.

Segunda parte. Outras respostas podem ser boas se os motivos forem:

1. Recriação, depois das 18. Ninguém está lá durante a parada, e não custa nada. O caminho de volta é recriar com o digest anterior.
2. Rolling. As cópias já existem, e não há parada. O caminho de volta é lento, mas cada mudança é pequena. O blue-green também serve, se a loja aceitar pagar por doze cópias durante a troca.
3. Canary, porque a dúvida é sobre pessoas, e nenhum teste responde a isso. Ele precisa de um número combinado antes, por exemplo os pedidos por hora, e de quem decide parar.
4. Nenhuma das quatro resolve. Em qualquer estratégia com duas versões juntas, a antiga quebra, e com a recriação você não consegue voltar. Primeiro divida a mudança em etapas, como na aula anterior. Depois qualquer uma serve.

[Voltar para a aula](../deployment-strategies/README.pt-BR.md)

## Correções urgentes

Primeira parte:

1. Só `stock.txt`. A tela não está nesta branch, porque ela começou da produção. O diff tem um arquivo:

```text
 stock.txt | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

2. A `main` ainda tem `limit = 100`, então o próximo deploy normal traria o erro de volta. Depois do merge, a `main` tem os dois arquivos, a tela inacabada e `limit = 1000`.

Segunda parte. A opção pula os testes e a verificação da homologação. Aqui, com o act, os 9 testes levaram cerca de um segundo, e a verificação, menos de um. A equipe entregou as duas provas em troca de quase nada. Em um projeto em que os testes levam uma hora, deixe-os mais rápidos em um dia calmo.

A produção não espera mais a homologação, e isso é o que mais economiza, mais ou menos o tempo de um deploy. É também o único ensaio da imagem. Sem `environment`, não há aprovação nenhuma.

O `if` que falta no `publish` é a porta aberta. Uma execução manual em qualquer branch, ou um pull request de uma branch do mesmo repositório, publica e segue até a produção. O outro `if` que falta move a tag `main` para uma imagem que não veio da `main`. O arquivo consertado está [aqui](../../../practice/m07/urgent-fixes/answer/image.yml), e ele também é o `image.yml` completo deste módulo.

[Voltar para a aula](../urgent-fixes/README.pt-BR.md)
