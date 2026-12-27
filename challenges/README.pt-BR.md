# Desafios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Conserte os arquivos da pasta `start`, execute o verificador e só então abra a solução. Passar no verificador não prova que um pipeline funciona nem que é seguro.

## 1. A branch de release esquecida

**Junior** · **Dificuldade:** fundamental · 15 minutos

O time corrige versões antigas do Stockline em branches como `release/0.2`. Na semana passada, uma correção quebrou o programa e ninguém foi avisado: nenhuma execução apareceu para o push nem para o pull request. Em `main`, nenhum push inicia este workflow também. Nas execuções de pull requests para `main`, a última etapa está sempre vermelha.

No final, um push para `main` ou para qualquer branch que começa com `release/` inicia o workflow, exceto quando muda só arquivos Markdown. Um pull request para uma dessas branches sempre inicia o workflow, porque o check dele será obrigatório. O pacote é construído e responde com a versão dele, e roda a partir da pasta `dist`. Mantenha a ordem das branches e das etapas.

**Arquivos para consertar:** [`release-branches.yml`](../practice/m11/a-forgotten-release-branch/start/release-branches.yml)

```bash
python practice/check.py m11/a-forgotten-release-branch
```

**Aulas:** [Eventos e filtros](../modules/m01/events-and-filters/README.pt-BR.md), [Steps e shells](../modules/m01/steps-and-shells/README.pt-BR.md), [Checks obrigatórios](../modules/m03/required-checks/README.pt-BR.md)

## 2. Os números que somem

**Junior** · **Dificuldade:** fundamental · 20 minutos

Este workflow deveria dizer a quem revisa quantas linhas o programa tem, e avisar quando passa de 150. O Stockline tem 165 linhas hoje. Toda execução fica verde, o resumo diz `Stockline has  lines, and the limit is 150`, e nenhum aviso apareceu até hoje.

No final, uma execução em um pull request escreve o número real no resumo e mostra o aviso. O limite está escrito em um só lugar do job e todas as etapas conseguem ler. As etapas mantêm a ordem, e a segunda entrega dois outputs, `total` e `big`. Os números passam de uma etapa para outra como outputs e entram no script por `env`.

**Arquivos para consertar:** [`size.yml`](../practice/m11/numbers-that-disappear/start/size.yml)

```bash
python practice/check.py m11/numbers-that-disappear
```

**Aulas:** [Variáveis e contextos](../modules/m02/variables-and-contexts/README.pt-BR.md), [Outputs de steps e jobs](../modules/m02/step-and-job-outputs/README.pt-BR.md), [Expressões e condições](../modules/m02/expressions-and-conditions/README.pt-BR.md)

## 3. Jobs fora de ordem

**Junior** · **Dificuldade:** intermediária · 20 minutos

Depois de cada merge, este workflow prepara uma candidata para a próxima release. Ontem um teste falhou em `main`. O job `package` ficou verde, e o job `warn`, que existe para dias assim, não rodou. Alguém também mudou um nome no job `version`, e a comparação da versão nunca reclamou.

No final, `package` começa só depois que `version` e `test` passaram, e recusa um pacote cuja resposta não é exatamente `stockline` e a versão do código. O job `warn` roda só quando algo falhou, qualquer que seja o job, e escreve o resultado dos três jobs no resumo. Em uma execução verde, ele não roda. Escreva as listas de jobs na ordem do arquivo.

**Arquivos para consertar:** [`candidate.yml`](../practice/m11/jobs-out-of-order/start/candidate.yml)

```bash
python practice/check.py m11/jobs-out-of-order
```

**Aulas:** [Dependências entre jobs](../modules/m02/job-dependencies/README.pt-BR.md), [Funções de status e limpeza](../modules/m02/status-functions-and-cleanup/README.pt-BR.md), [Outputs de steps e jobs](../modules/m02/step-and-job-outputs/README.pt-BR.md)

## 4. Cobertura na ordem errada

**Junior** · **Dificuldade:** fundamental · 20 minutos

Uma pessoa do time escreveu um workflow novo para a cobertura do Stockline. Na máquina dela aparece 98%, e o time sabe que o número real fica perto de 86%. No GitHub ele falha com `No module named coverage`, embora a etapa que instala o pacote esteja verde.

No final, a porcentagem fala do programa em `app`. O job usa o Python 3.12 e os mesmos pacotes, com hashes registrados, dos outros workflows. Quando a cobertura fica abaixo de 80%, o job fica vermelho e a tabela continua no resumo, porque é nesse dia que as pessoas precisam dela. Use seis etapas, e nenhum `if`.

**Arquivos para consertar:** [`coverage.yml`](../practice/m11/coverage-in-the-wrong-order/start/coverage.yml)

```bash
python practice/check.py m11/coverage-in-the-wrong-order
```

**Aulas:** [Cobertura e relatórios](../modules/m03/coverage-and-reports/README.pt-BR.md), [Instalar dependências](../modules/m03/installing-dependencies/README.pt-BR.md), [Usar actions](../modules/m01/using-actions/README.pt-BR.md)

## 5. Um nome para três artefatos

**Mid-level** · **Dificuldade:** intermediária · 25 minutos

O time quer uma tabela com o resultado dos testes em três versões do Python. Com este arquivo, um job da matriz envia o artefato dele e os outros dois ficam vermelhos no envio, com testes que passaram. Quando um teste falha de verdade em uma versão, as outras versões são canceladas e não há tabela.

No final, cada versão roda até o fim e envia o próprio texto, chamado `result-` mais a versão, também quando os testes dela falham. Dentro, o arquivo se chama `python-` mais a versão, com a extensão `.txt`. O job `table` traz todos para a pasta `results`, sem uma pasta para cada um, e mostra uma linha por versão mesmo quando uma delas falhou. Nada roda depois de um cancelamento. Um teste com falha ainda deixa a execução vermelha.

**Arquivos para consertar:** [`versions.yml`](../practice/m11/one-name-for-three-artifacts/start/versions.yml)

```bash
python practice/check.py m11/one-name-for-three-artifacts
```

**Aulas:** [Matriz de execuções](../modules/m02/matrix-builds/README.pt-BR.md), [Compartilhar artefatos entre jobs](../modules/m05/sharing-artifacts/README.pt-BR.md), [Funções de status e limpeza](../modules/m02/status-functions-and-cleanup/README.pt-BR.md)

## 6. O cache que nunca está pronto

**Mid-level** · **Dificuldade:** intermediária · 30 minutos

Este job deveria baixar os pacotes de `requirements/postgres.txt` uma vez, guardá-los em um cache e instalá-los sem a rede. A primeira execução em uma branch nova falha com `No matching distribution found for psycopg`. Alguém do time executou de novo várias vezes, em vários commits, e o cache nunca foi encontrado.

No final, o cache guarda a pasta `wheels`, e a chave dele tem o sistema, a versão do Python e o conteúdo da lista. O download roda sempre que a lista exata não foi encontrada. A instalação usa só a pasta e aceita só arquivos com hashes registrados, venham de onde vierem. Os nomes das etapas, e o `id` `wheels`, continuam.

**Arquivos para consertar:** [`wheels.yml`](../practice/m11/a-cache-that-is-never-ready/start/wheels.yml)

```bash
python practice/check.py m11/a-cache-that-is-never-ready
```

**Aulas:** [Cache de dependências](../modules/m03/caching-dependencies/README.pt-BR.md), [Instalar dependências](../modules/m03/installing-dependencies/README.pt-BR.md), [Expressões e condições](../modules/m02/expressions-and-conditions/README.pt-BR.md)

## 7. Atualizações que ninguém lê

**Mid-level** · **Dificuldade:** intermediária · 20 minutos

Este é o `dependabot.yml` do repositório de prática, onde as listas de pacotes estão na pasta `requirements` e o `Dockerfile` está na raiz. Toda manhã chegam pull requests novos de actions, um para cada uma, e as pessoas fecham sem ler. Em seis meses, não houve nenhum pull request de um pacote do Python nem da imagem base.

No final, o Dependabot olha três coisas, nesta ordem: as actions, os pacotes do Python e a imagem do `Dockerfile`. Ele olha às segundas-feiras, e cada versão nova espera 7 dias. Todas as actions chegam juntas, no grupo `actions`. `ruff` e `coverage` chegam juntos, no grupo `tools`, e o driver do banco chega sozinho. No máximo dois pull requests de pacotes ficam abertos ao mesmo tempo.

**Arquivos para consertar:** [`dependabot.yml`](../practice/m11/updates-nobody-reads/start/dependabot.yml)

```bash
python practice/check.py m11/updates-nobody-reads
```

**Aulas:** [Atualizar dependências](../modules/m04/updating-dependencies/README.pt-BR.md), [Fixar actions](../modules/m04/pinning-actions/README.pt-BR.md)

## 8. Uma action e quem a usa

**Mid-level** · **Dificuldade:** intermediária · 30 minutos

Dois jobs preparam o Python do mesmo jeito, então alguém passou as etapas para uma action composta, em `.github/actions/packages/action.yml`. Agora os dois jobs estão vermelhos, e cada um dá uma mensagem diferente. Um deles mostra `There is no list '' in the folder requirements` em uma anotação, e depois continua.

No final, a action recebe o nome de uma lista, `dev` ou `postgres`, para com código 1 quando esse arquivo não existe, prepara o Python 3.12 com um cache que pertence a essa lista e instala os pacotes. Ela tem três etapas, e os scripts leem o nome na variável `LIST`. O job `lint` usa a action com `dev`, e `driver` com `postgres`. Mude os dois arquivos.

**Arquivos para consertar:** [`action.yml`](../practice/m11/an-action-and-its-caller/start/action.yml), [`quality.yml`](../practice/m11/an-action-and-its-caller/start/quality.yml)

```bash
python practice/check.py m11/an-action-and-its-caller
```

**Aulas:** [Actions compostas](../modules/m08/composite-actions/README.pt-BR.md), [Cache de dependências](../modules/m03/caching-dependencies/README.pt-BR.md), [Usar actions](../modules/m01/using-actions/README.pt-BR.md)

## 9. Os dois lados de uma chamada

**Senior** · **Dificuldade:** avançada · 40 minutos

Os testes com PostgreSQL passaram para um workflow reutilizável, `database-check.yml`, e `candidate.yml` o chama para duas versões do Python antes de uma release. O GitHub recusa os dois antes de qualquer job começar. Depois de corrigir a primeira mensagem aparece outra, e alguém do time começou a acrescentar permissões em quem chama.

No final, quem chama mantém as permissões que tem, envia cada versão da matriz na entrada `python-version` e escreve no resumo qual servidor foi testado. O arquivo chamado declara o tipo da entrada, usa essa entrada, espera o banco responder antes da primeira etapa e devolve um output, `server`. Use as opções de saúde que você já tem em `tests.yml`, no job do PostgreSQL. Nada depende de uma variável de quem chama.

**Arquivos para consertar:** [`database-check.yml`](../practice/m11/both-sides-of-a-call/start/database-check.yml), [`candidate.yml`](../practice/m11/both-sides-of-a-call/start/candidate.yml)

```bash
python practice/check.py m11/both-sides-of-a-call
```

**Aulas:** [Workflows reutilizáveis](../modules/m08/reusable-workflows/README.pt-BR.md), [Containers de serviço](../modules/m03/service-containers/README.pt-BR.md), [Permissões do token](../modules/m04/token-permissions/README.pt-BR.md)

## 10. Uma tag para a correção mais nova

**Senior** · **Dificuldade:** avançada · 35 minutos

Algumas pessoas seguem a tag de imagem `0.2`, que deveria ser sempre a correção mais nova dessa versão. Quando alguém publica o rascunho da v0.2.1 na página de releases, este workflow deveria mover a tag. Ele nunca iniciou. Alguém do time testou com outro evento, e a imagem chamada `0.2` tinha um digest que ninguém havia testado. O arquivo também é vulnerável: não o copie para um repositório antes de corrigi-lo.

No final, o workflow inicia quando uma release é publicada. Cada imagem de `main` já está no registry com o commit como tag, e `0.2` passa a ser mais um nome dessa mesma imagem, sem construir nada de novo. Uma prerelease não move a tag. Só o job `tag` pode escrever pacotes, ele não baixa o código, e a primeira etapa dele é o login. Uma mudança que já começou não é cancelada.

**Arquivos para consertar:** [`short-tag.yml`](../practice/m11/a-tag-for-the-newest-correction/start/short-tag.yml)

```bash
python practice/check.py m11/a-tag-for-the-newest-correction
```

**Aulas:** [Tags, digests e labels](../modules/m05/tags-digests-and-labels/README.pt-BR.md), [Uma release a partir de uma tag](../modules/m06/release-from-a-tag/README.pt-BR.md), [Injeção de script](../modules/m04/script-injection/README.pt-BR.md), [Permissões do token](../modules/m04/token-permissions/README.pt-BR.md)

## 11. Um local de cada vez

**Senior** · **Dificuldade:** avançada · 40 minutos

O Stockline roda em dois depósitos, norte e sul. Este workflow faz o deploy nos dois. No mês passado os dois pararam juntos por causa de uma imagem ruim. Em outro dia, o sul começou enquanto o norte estava no meio, e o norte foi cancelado. E uma vez os dois rodaram imagens diferentes depois da mesma execução, porque alguém fez um merge no meio.

No final, um job `image` faz o login, lê uma só vez o digest da imagem deste commit, em uma etapa com o `id` `digest`, e o entrega no output `image`. O job `deploy` vai para o norte e depois para o sul, e o sul não começa se o norte falhou. Cada local tem o próprio ambiente e o próprio grupo de concorrência, `stockline-` mais o nome dele, e nenhum deploy é cortado. Depois que a imagem inicia, a verificação do projeto pergunta ao serviço pela versão do código. A limpeza é a última etapa e sempre acontece. Escreva `fail-fast` com o valor dele, mesmo que seja o padrão.

**Arquivos para consertar:** [`sites.yml`](../practice/m11/one-site-at-a-time/start/sites.yml)

```bash
python practice/check.py m11/one-site-at-a-time
```

**Aulas:** [Deploy em homologação](../modules/m07/deploying-to-staging/README.pt-BR.md), [Verificações depois do deploy](../modules/m07/checks-after-deployment/README.pt-BR.md), [Ambientes e aprovação](../modules/m07/environments-and-approval/README.pt-BR.md), [Concorrência](../modules/m02/concurrency/README.pt-BR.md)

## 12. Um comentário para um fork

**Senior** · **Dificuldade:** avançada · 45 minutos

O time quer um comentário com o tamanho do programa em cada pull request, também nos que vêm de forks, cujo token só lê. Alguém dividiu o trabalho em dois: `measure.yml` roda com o pull request, e `comment.yml` roda depois dele, com um token que escreve. O segundo arquivo é vulnerável, e também nunca inicia. Não o copie para um repositório.

No final, `measure.yml` só lê e envia um arquivo pequeno, `facts/size`, com o número do pull request, dois-pontos e a quantidade de linhas. `comment.yml` inicia depois do workflow com o nome `Measure`, baixa esse arquivo da execução que o chamou e nada mais, recusa um texto que não seja dois números de até 9 dígitos com os dois-pontos entre eles, e comenta. O token dele tem só o que o job `comment` usa. A primeira etapa é o download e a segunda é a conferência, em uma linha de Bash.

**Arquivos para consertar:** [`measure.yml`](../practice/m11/a-comment-for-a-fork/start/measure.yml), [`comment.yml`](../practice/m11/a-comment-for-a-fork/start/comment.yml)

```bash
python practice/check.py m11/a-comment-for-a-fork
```

**Aulas:** [Pull requests de forks](../modules/m04/pull-requests-from-forks/README.pt-BR.md), [Permissões do token](../modules/m04/token-permissions/README.pt-BR.md), [Compartilhar artefatos entre jobs](../modules/m05/sharing-artifacts/README.pt-BR.md), [O que um pipeline alcança](../modules/m04/what-a-pipeline-can-reach/README.pt-BR.md)

---

[Guia](../docs/localized/README.pt-BR.md) · [Respostas](../challenges/answers/README.pt-BR.md)
