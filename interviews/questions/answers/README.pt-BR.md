# Perguntas de entrevista técnica: respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Questão 1

**Qual é a diferença entre um output, um cache e um artefato? Dê um uso para cada um.**

Primeiro eu faço uma pergunta: o que eu perco se isso sumir?

Um output é um texto curto que uma etapa ou um job entrega aos próximos, como um número de versão ou um digest. Se some, eu executo o job de novo. Um cache guarda arquivos que eu consigo obter de novo, normalmente pacotes baixados, e as execuções seguintes o usam. Se some, a próxima execução é mais lenta e o resultado é o mesmo. Um artefato é um arquivo que esta execução produziu, como um pacote ou o log de uma falha. Os jobs seguintes e as pessoas o usam. Se some, está perdido.

Por exemplo, em uma API pequena eu passei o digest da imagem como output, guardei os downloads do pip em um cache e enviei o pacote pronto como artefato, para que o job seguinte testasse aquele mesmo arquivo.

Um cache pode sumir a qualquer momento, então nada correto pode depender dele. E um artefato tem limite de retenção, então uma versão de que os clientes precisam vai para uma release ou um registry.

**Rubrica**

- Diz o que cada um leva: um texto curto, arquivos que podem ser obtidos de novo, arquivos que a execução produziu
- Explica o que acontece quando cada um some
- Dá um uso concreto para cada um
- Avisa que um cache não pode entregar um resultado, ou que um artefato não é um arquivo permanente

**Aulas:** [O que guardar de uma execução](../../../modules/m05/what-to-keep/README.pt-BR.md), [Cache de dependências](../../../modules/m03/caching-dependencies/README.pt-BR.md), [Outputs de steps e jobs](../../../modules/m02/step-and-job-outputs/README.pt-BR.md)

## Questão 2

**Um pull request tem um check verde. O que isso prova, e o que não prova?**

Prova que os comandos do workflow terminaram com código zero, naquela máquina, para o merge daquele commit com a branch de base naquele momento.

Então o valor dele depende dos comandos. Se os testes cobrem a mudança, verde é uma boa evidência. Se alguém executou só um teste com um filtro, ou se todos os testes foram pulados, verde não diz quase nada. Por isso eu também abro o log uma vez e olho a quantidade de testes, não só a cor.

Também há coisas que nenhum check desse tipo prova: que a regra é a que o negócio quer, que ninguém vai usar a API de outro jeito, ou que o serviço vai funcionar com a configuração de produção.

Por exemplo, uma vez revisei a mudança de um desconto que estava verde, e o teste repetia a mesma fórmula errada do código.

Uso o verde como permissão para começar uma revisão, não como a revisão. Em uma pequena correção de texto isso pode bastar; em uma regra de pagamento, nunca.

**Rubrica**

- Liga a cor ao código de saída dos comandos
- Cita um verde que diz pouco: testes pulados, filtrados ou ausentes
- Cita algo fora do check, como a regra do negócio ou a produção
- Diz como o verde se combina com uma revisão humana, conforme o risco

**Aulas:** [Testes no pipeline](../../../modules/m03/tests-in-the-pipeline/README.pt-BR.md), [Por que automatizar](../../../modules/m00/why-automate/README.pt-BR.md), [Cobertura e relatórios](../../../modules/m03/coverage-and-reports/README.pt-BR.md)

## Questão 3

**Um job do seu pull request está vermelho. Você executa de novo ou muda alguma coisa antes?**

Eu leio antes de apertar qualquer coisa. O log do primeiro erro decide.

Se a mensagem fala de algo fora do código, como um download que passou do tempo ou um serviço que respondeu 503, executar de novo é razoável, uma vez.

Se a mensagem compara dois valores, ou diz que falta um arquivo, uma segunda execução não ensina nada. Eu reproduzo na minha máquina com o mesmo comando, acho a causa e envio uma correção.

O caso difícil é o teste que falha e depois passa com o mesmo commit. Verde na segunda tentativa não quer dizer que o problema sumiu. Quer dizer que o check é instável. Por exemplo, tive um teste que dependia da ordem de uma lista. Anotei a falha no pull request, com o link da primeira tentativa, e ordenei a lista no teste.

Posso fazer o merge depois de uma nova execução em um momento urgente, mas abro uma issue para o teste instável, porque um time que aprende a apertar o botão para de acreditar no vermelho.

**Rubrica**

- Lê o primeiro erro antes de decidir
- Separa uma falha externa de uma falha do código, com um exemplo
- Diz que uma segunda tentativa verde prova instabilidade, não que o código está certo
- Deixa um registro da falha ou conserta o check instável

**Aulas:** [Novas execuções e checks instáveis](../../../modules/m08/reruns-and-flaky-checks/README.pt-BR.md), [Ler uma execução com falha](../../../modules/m08/reading-a-failed-run/README.pt-BR.md)

## Questão 4

**Como você escolhe os eventos que iniciam um workflow de testes?**

Eu parto do momento em que alguém precisa da resposta. Para testes há dois: antes de uma mudança entrar, e depois que ela está na branch principal.

Então o meu arquivo habitual tem `pull_request`, e `push` só para `main`. O primeiro testa o merge da mudança com a base, e também funciona para forks. O segundo testa o que realmente chegou, porque duas mudanças boas podem quebrar uma à outra. Se eu escrevo `push` sem uma branch, cada commit de um pull request do mesmo repositório inicia duas execuções que dizem quase a mesma coisa.

Um filtro de caminhos economiza tempo, mas, se o check é obrigatório, um pull request que mexe só na documentação espera para sempre por um check que nunca responde.

Um agendamento faz sentido quando algo de fora pode quebrar o projeto sem nenhum commit, como uma versão nova do Python. Uma vez por semana bastou em uma API pequena que eu mantinha.

Para uma suíte lenta eu decidiria de outro jeito: os testes rápidos em cada pull request, e os lentos em `main` ou à noite.

**Rubrica**

- Usa o pull request e a branch principal, com um motivo para cada um
- Percebe a execução dupla de `push` e `pull_request`
- Conhece o conflito entre um filtro e um check obrigatório
- Diz quando um agendamento ou uma suíte mais lenta muda a decisão

**Aulas:** [Eventos e filtros](../../../modules/m01/events-and-filters/README.pt-BR.md), [Checks obrigatórios](../../../modules/m03/required-checks/README.pt-BR.md), [Uso e custo](../../../modules/m08/usage-and-cost/README.pt-BR.md)

## Questão 5

**Um workflow só executa testes. Por que você ainda escreveria `permissions` nele?**

Porque o job recebe um token mesmo que eu nunca o use, e toda etapa roda ao lado dele. Um job de testes é justamente o lugar onde roda muito código de outras pessoas: os pacotes, as actions, o próprio código do pull request.

Se eu não escrevo nada, o token tem o que as configurações do repositório ou da organização dão. Eu não vejo no arquivo, e alguém pode mudar amanhã sem um commit. Com `contents: read` no arquivo, a decisão fica visível, passa por revisão, e toda permissão que eu não escrevi vira nenhuma.

Por exemplo, imagine que uma ferramenta de testes traga uma versão ruim de uma biblioteca. Com um token que lê um repositório público, ele não acha quase nada.

Quando outro job precisa de mais, eu dou só ali. Um job que abre uma issue recebe `issues: write`, e o job de testes continua como estava.

Não é uma proteção completa. O mesmo job ainda pode ter segredos ou acesso à rede, então eu confiro isso também.

**Rubrica**

- Sabe que o job recebe um token mesmo quando não o usa
- Explica que o job de testes roda código de outras pessoas
- Compara uma lista visível com um padrão que pode mudar
- Dá permissão a mais só ao job que precisa, e reconhece os limites

**Aulas:** [Permissões do token](../../../modules/m04/token-permissions/README.pt-BR.md), [O que um pipeline alcança](../../../modules/m04/what-a-pipeline-can-reach/README.pt-BR.md)

## Questão 6

**Quando você põe o trabalho em um job só, e quando divide em vários?**

Um job é uma máquina. Isso me dá a regra: trabalho que divide arquivos e precisa acontecer em ordem fica junto, e trabalho que pode acontecer separado pode ser dividido.

Eu divido por três motivos. O primeiro é o tempo: o lint e os testes não precisam um do outro, então rodam lado a lado e eu vejo as duas respostas. O segundo é a permissão: o job que publica pode escrever, e o que roda os testes não deveria. O terceiro é a máquina: uma verificação no Windows precisa da própria.

Dividir tem um custo. Cada job começa do zero, baixa o código e instala os pacotes de novo. Um arquivo não viaja com `needs`; preciso enviá-lo como artefato.

Por exemplo, eu tinha um job que fazia o lint, os testes e o build. Quando o estilo estava errado, ninguém via os testes com falha, porque o job parava antes. Separei o lint, e deixei o teste e o build juntos, já que o build levava três segundos.

Se o mesmo trabalho crescer para dez minutos, eu meço de novo.

**Rubrica**

- Sabe que cada job tem a própria máquina e que arquivos não passam por `needs`
- Dá dois bons motivos para dividir, como tempo e permissão
- Cita o custo de dividir
- Decide com uma medida ou um exemplo, não com uma regra fixa

**Aulas:** [Dependências entre jobs](../../../modules/m02/job-dependencies/README.pt-BR.md), [Um pipeline mais rápido](../../../modules/m03/a-faster-pipeline/README.pt-BR.md), [Jobs e runners](../../../modules/m01/jobs-and-runners/README.pt-BR.md)

## Questão 7

**O que significa fixar uma dependência de um pipeline, e o que isso não resolve?**

Fixar é escrever exatamente o que vai rodar, para que o mesmo commit dê a mesma execução no mês que vem. Um pipeline tem vários tipos de dependência, e cada um se fixa do seu jeito: uma action pelo SHA completo do commit, um pacote do Python por versão e hash, uma imagem de container pelo digest.

Isso resolve as surpresas. Por exemplo, um formatador sem versão recebeu uma vez uma regra padrão nova, e todos os pull requests do time ficaram vermelhos na mesma manhã, sem nenhuma mudança nossa. Com a versão em um arquivo, essa atualização teria chegado em um pull request, com a própria discussão.

Isso não resolve a qualidade. O hash diz que o arquivo é o que eu registrei, não que ele é bom. Também não cobre tudo: a imagem do runner `ubuntu-latest` continua mudando.

Uma versão fixa fica velha, com os problemas de segurança conhecidos, até alguém trocá-la. Então eu só fixo junto com uma rotina de atualização, por exemplo o Dependabot uma vez por semana e uma pessoa que lê o que mudou.

**Rubrica**

- Explica que fixar faz o mesmo commit rodar as mesmas coisas
- Dá a forma certa para dois tipos: SHA, versão com hash, ou digest
- Diz que um arquivo fixo ainda pode ser ruim
- Junta a fixação com uma rotina de atualizações

**Aulas:** [Instalar dependências](../../../modules/m03/installing-dependencies/README.pt-BR.md), [Fixar actions](../../../modules/m04/pinning-actions/README.pt-BR.md), [Usar actions](../../../modules/m01/using-actions/README.pt-BR.md)

## Questão 8

**Os testes passam na sua máquina e falham no pipeline. Como você investiga?**

Eu trato os dois resultados como verdadeiros. O código é o mesmo, então a causa é uma diferença entre os dois lugares, e o meu trabalho é achar qual delas importa.

Vou do barato ao caro. Primeiro, é o mesmo commit e o mesmo comando? Depois `git status`: um arquivo que eu criei e nunca adicionei existe só para mim. Em seguida, os nomes: o Linux separa `Report.py` de `report.py`, e o meu notebook talvez não. Depois, as versões da linguagem e dos pacotes, e as variáveis que defini meses atrás. No fim, o que está fora: o fuso horário, a rede, a ordem dos testes.

Uma diferença é só uma suspeita. Eu mudo só aquilo do meu lado e vejo se recebo a mesma mensagem. Por exemplo, um teste meu lia um arquivo com acentos. Ele falhava no CI, e eu suspeitei da versão do Python. Era a codificação do sistema. Executei com a outra codificação e vi o mesmo erro, então escrevi a codificação no código.

**Rubrica**

- Aceita que os dois resultados são reais e procura uma diferença
- Segue uma ordem, das verificações baratas às caras
- Prova a causa mudando uma coisa de cada vez
- Conserta a causa ou deixa evidência para a próxima falha

**Aulas:** [Funciona localmente, falha no CI](../../../modules/m08/works-locally-fails-in-ci/README.pt-BR.md), [O projeto Stockline](../../../modules/m00/the-stockline-project/README.pt-BR.md)

## Questão 9

**Você faria o deploy de uma imagem pela tag ou pelo digest? Por quê?**

Pelo digest. Uma tag é um nome que alguém pode mover, e um digest é calculado a partir do conteúdo, então sempre quer dizer a mesma imagem.

A homologação testa `api:main` às dez, alguém faz um merge às dez e dez, e a produção pede `api:main` às dez e meia. A produção roda uma imagem que a homologação nunca viu, e as duas páginas dizem `main`. Com um digest passado do job que publicou para os jobs que fazem o deploy, isso não acontece.

Se o resumo de cada deploy tem o digest, consigo voltar exatamente para a imagem que funcionava ontem.

Eu não jogo as tags fora. Uma pessoa não consegue ler um digest, então uso `1.4.2` para achar uma versão e falar dela, e um label dentro da imagem para chegar ao commit.

Há casos em que uma tag é aceitável: uma demonstração, ou um registry que recusa mover uma tag que já existe. E um digest tem um custo: o deploy não recebe sozinho uma imagem base corrigida, então preciso de uma rotina que construa e faça o deploy de novo.

**Rubrica**

- Explica que uma tag pode mudar e um digest não
- Dá um caso concreto em que dois ambientes rodam imagens diferentes
- Mantém um uso para tags e labels
- Liga o digest ao rollback, ou cita o custo de imagens fixas

**Aulas:** [Tags, digests e labels](../../../modules/m05/tags-digests-and-labels/README.pt-BR.md), [Deploy em homologação](../../../modules/m07/deploying-to-staging/README.pt-BR.md), [Promover o mesmo artefato](../../../modules/m06/promoting-the-same-artifact/README.pt-BR.md)

## Questão 10

**Um pull request entrou sem que os testes dele rodassem, e o repositório tem um check obrigatório. Como isso é possível, e como você fecha essa porta?**

A regra conhece um nome e um resultado, não a minha intenção. Um job pulado não conta como falha, então pode satisfazer um check obrigatório. O caminho comum é uma corrente: `lint` falha, o job `test` precisa de `lint` e é pulado, e o ruleset que exige só `test` não vê nada vermelho. Um `if` com a condição errada dá o mesmo efeito.

Eu confirmaria isso na página daquele commit antes de mudar qualquer coisa: quais checks responderam, e com que resultado. Outra explicação é uma pessoa na lista de bypass, e isso é uma conversa, não uma mudança no arquivo.

Para fechar a porta, eu crio um job final que precisa de todos os outros, roda com `always()` e falha a menos que todo resultado seja `success`. O ruleset exige só esse nome.

Se alguém acrescenta um job e o esquece em `needs`, ninguém o exige, então olho essa lista na revisão. E não ponho filtro de caminhos neste workflow, porque aí o check nunca responde e mudanças corretas ficam bloqueadas.

**Rubrica**

- Sabe que um job pulado pode satisfazer um check obrigatório
- Olha a evidência daquele commit e considera o bypass
- Propõe um job final que confere todos os resultados
- Cita um limite: um job que falta em `needs`, ou um filtro que bloqueia para sempre

**Aulas:** [Checks obrigatórios](../../../modules/m03/required-checks/README.pt-BR.md), [Dependências entre jobs](../../../modules/m02/job-dependencies/README.pt-BR.md)

## Questão 11

**Quando você escreve uma action composta, e quando um workflow reutilizável?**

Eu olho o que se repete. Se são algumas etapas dentro de jobs diferentes, uma action composta. Se é o job inteiro, com a máquina, o limite de tempo e as permissões, um workflow reutilizável.

Por exemplo, em um projeto o job de lint e o do banco preparavam o Python e instalavam uma lista de pacotes. Isso foi uma action composta com uma entrada. Em outro caso, três serviços faziam exatamente a mesma verificação da imagem. Isso foi um workflow reutilizável, chamado uma vez por serviço.

Uma action composta roda no meu job, com o meu token e o meu disco, e eu a vejo como uma etapa no log. Ela não escolhe um runner nem lê segredos sozinha. Um workflow reutilizável tem os próprios jobs, declara as entradas e os segredos, e nunca recebe mais permissão do que quem chama deu.

Antes dos dois, pergunto se preciso de algum. Um arquivo compartilhado economiza edição, mas um erro nele quebra todo mundo ao mesmo tempo. Eu extraio quando as cópias precisam mudar juntas e alguém já esqueceu uma.

**Rubrica**

- Separa etapas repetidas de um job repetido
- Sabe quem escolhe a máquina, as permissões e os segredos em cada um
- Dá um exemplo real de cada um
- Considera não extrair, e o risco de um arquivo compartilhado

**Aulas:** [Actions compostas](../../../modules/m08/composite-actions/README.pt-BR.md), [Workflows reutilizáveis](../../../modules/m08/reusable-workflows/README.pt-BR.md)

## Questão 12

**A sua API usa PostgreSQL. No pipeline, você testa com um substituto, com SQLite ou com um servidor real?**

Uso mais de um, porque eles respondem perguntas diferentes.

A maioria dos testes é sobre regras: uma quantidade não pode ser zero, um nome tem tamanho máximo. Eles não precisam de banco, então testo a função direto.

Para o que depende do servidor, só o real é evidência: locks, tipos, restrições, o texto do SQL. Tive um teste de duas retiradas simultâneas que passava no SQLite e falhava no PostgreSQL, porque cada um bloqueia do seu jeito.

No GitHub Actions o servidor real é barato: um container de serviço, com a mesma versão principal da produção, um digest fixo e uma verificação de saúde, para que a primeira etapa espere até ele responder.

O que eu evito é um banco de testes compartilhado. Duas execuções mudam as mesmas linhas, as falhas parecem aleatórias, e uma senha precisa existir no pipeline.

A proporção depende do programa. Se ele é quase só consultas, mais testes vão para o servidor real. Um substituto eu guardo para sistemas que não consigo iniciar, como uma empresa de pagamentos.

**Rubrica**

- Separa testes de regras de testes que dependem do servidor
- Dá um comportamento em que SQLite e PostgreSQL são diferentes
- Descreve um serviço descartável com versão fixa e verificação de saúde
- Explica o perigo de um banco compartilhado, ou diz para que serve um substituto

**Aulas:** [Containers de serviço](../../../modules/m03/service-containers/README.pt-BR.md), [Atualizar dependências](../../../modules/m04/updating-dependencies/README.pt-BR.md), [Testes no pipeline](../../../modules/m03/tests-in-the-pipeline/README.pt-BR.md)

## Questão 13

**Um job precisa acessar um sistema externo para fazer o deploy. Como você dá esse acesso?**

A minha primeira pergunta é se o outro sistema aceita OpenID Connect. Se aceita, não guardo nenhuma chave. O job pede ao GitHub uma identidade assinada, o outro sistema a compara com uma condição que eu escrevi, e dá um acesso que dura alguns minutos.

O cuidado passa para a condição. Ela precisa citar o meu repositório e o ambiente `production`. Uma condição que confere só a branch aceitaria um job de qualquer repositório que tenha uma `main`.

Se o sistema aceita só uma chave, eu a guardo como segredo do ambiente, não do repositório. Crio uma chave só para esse uso, com o menor acesso, passo por `env` para uma etapa, e anoto quem a troca e quando.

Por exemplo, em um projeto a mesma chave fazia o deploy e lia os relatórios de cobrança. Quando uma pessoa saiu do time, tivemos que trocá-la em quatro lugares no mesmo dia.

O mascaramento no log é só uma rede de segurança. Para um projeto pessoal com um serviço inofensivo, um segredo simples pode bastar.

**Rubrica**

- Prefere um acesso temporário com OpenID Connect e explica por quê
- Escreve uma condição que cita o repositório e o ambiente
- Limita uma chave guardada: ambiente, uma etapa, menor acesso, um uso
- Tem um plano para trocar a chave e não confia só no mascaramento

**Aulas:** [Segredos](../../../modules/m04/secrets/README.pt-BR.md), [Credenciais temporárias](../../../modules/m04/short-lived-credentials/README.pt-BR.md), [Ambientes e aprovação](../../../modules/m07/environments-and-approval/README.pt-BR.md)

## Questão 14

**Duas pessoas fazem merge no mesmo minuto. O que pode dar errado no pipeline, e como você controla isso?**

Eu separo o que pode ser repetido do que muda o mundo.

Duas execuções de testes juntas não fazem mal. Em um pull request eu até cancelo a execução antiga quando chega um commit novo, porque ninguém vai lê-la.

Dois deploys juntos são perigosos. Eles podem mudar o mesmo servidor em uma ordem que ninguém escolheu, e a versão mais antiga pode terminar por último. Então o job que faz o deploy tem um grupo de concorrência com o nome do ambiente, e nunca cancela o que está rodando.

Com a regra padrão, um roda e só o mais novo espera. A versão do meio é pulada, e isso costuma ser bom, porque a última a contém.

Um caso que eu vi: o grupo tinha o mesmo nome para o repositório inteiro, com cancelamento, e abrir um pull request parou um deploy. O nome do grupo decide quem compete com quem, então eu o leio com essa pergunta.

Há também o código: duas mudanças boas podem quebrar uma à outra, então os testes rodam de novo em `main`.

**Rubrica**

- Separa testes, que podem ser cancelados, de deploys, que não podem
- Usa um grupo para cada ambiente, sem cancelamento
- Sabe que uma versão que espera pode ser trocada por uma mais nova
- Lembra do conflito no código, ou dá um caso de nome de grupo errado

**Aulas:** [Concorrência](../../../modules/m02/concurrency/README.pt-BR.md), [Ambientes e aprovação](../../../modules/m07/environments-and-approval/README.pt-BR.md)

## Questão 15

**Um job de release falhou no meio. Você pode simplesmente executar de novo?**

Só se o job foi escrito para isso. Uma segunda execução começa com o mesmo commit e a mesma tag, mas não apaga o que a primeira tentativa deixou.

Então, antes de apertar qualquer coisa, olho o estado. A release existe? É um rascunho? Que arquivos ela tem? Se não existe nada, ou só um rascunho, repetir é seguro, porque ninguém baixou. Se já foi publicada, não posso mudar um arquivo.

O que eu quero é um job que faça as mesmas perguntas sozinho. Ele cria o rascunho só se não houver nenhum, envia todos os arquivos de novo enquanto é rascunho, e compara quando está publicada.

Por exemplo, um job nosso falhou entre dois envios por causa da rede. A segunda execução tentou criar a release de novo e parou com um erro, então uma pessoa terminou à mão e esqueceu os checksums.

Isso depende do destino. Alguns registries de pacotes nunca aceitam a mesma versão duas vezes, e aí o caminho honesto é um número novo.

**Rubrica**

- Olha o que a primeira tentativa deixou antes de repetir
- Separa um rascunho de uma release publicada
- Descreve etapas que garantem um estado, não etapas que só criam
- Sabe quando uma versão nova é a resposta certa

**Aulas:** [Releases que podem ser repetidas](../../../modules/m06/repeatable-releases/README.pt-BR.md), [Corrigir uma release](../../../modules/m06/correcting-a-release/README.pt-BR.md), [Uma release a partir de uma tag](../../../modules/m06/release-from-a-tag/README.pt-BR.md)

## Questão 16

**Você quer acrescentar um linter a um projeto antigo, e ele acha quatro mil problemas. O que você faz?**

Eu não o torno obrigatório no primeiro dia, e também não o deixo como aviso permanente.

Começo com as poucas regras que acham erros de verdade, como um nome que não existe, e deixo as regras de estilo de fora. Normalmente isso reduz milhares a dezenas. Corrijo essas dezenas em um pull request, e só então torno o check obrigatório. Desse dia em diante o projeto não piora.

Um formatador pode reescrever tudo de uma vez, então faço isso em um único commit sem nenhuma outra mudança, em um dia combinado com quem tem branches abertas.

Depois acrescento regras uma a uma. Em um projeto assim, acrescentamos um grupo a cada duas semanas, e cada pull request era pequeno o bastante para revisar.

Se algo precisa ser tolerado por um tempo, escrevo a lista dos problemas antigos ou uma data, para que a exceção tenha um fim.

Em um programa que vai ser desligado em seis meses, eu faria só a primeira parte.

**Rubrica**

- Começa com poucas regras que acham erros de verdade
- Torna o check obrigatório só depois que está limpo
- Separa a grande mudança de formato das outras mudanças
- Dá um fim a cada exceção, ou adapta o esforço ao projeto

**Aulas:** [Lint e formatação](../../../modules/m03/linting-and-formatting/README.pt-BR.md), [Timeouts e falhas](../../../modules/m02/timeouts-and-failures/README.pt-BR.md), [Checks obrigatórios](../../../modules/m03/required-checks/README.pt-BR.md)

## Questão 17

**A produção está ruim depois de um deploy. Você volta atrás ou corrige para a frente?**

O meu padrão é voltar atrás. A imagem anterior existe, foi testada e funcionava hoje de manhã, então devolve o serviço às pessoas em minutos, enquanto eu ainda não sei a causa.

Mas antes faço duas perguntas. O problema chegou com este deploy? Se tem dois meses, voltar uma versão não adianta nada. A versão anterior ainda consegue ler os dados? Se a nova removeu uma coluna, ou gravou um formato que a antiga não conhece, voltar quebra de outro jeito.

Se alguma resposta é ruim, corrijo para a frente: uma branch pequena a partir do que está rodando, uma correção, os mesmos testes e a mesma aprovação.

Em um incidente, a versão nova gravou alguns valores em dobro. Voltamos em cinco minutos, e essa foi a metade fácil. As linhas erradas continuavam lá, então listamos o que tinha sido escrito entre os dois deploys e corrigimos com novos lançamentos.

Nos dois casos executo a mesma verificação depois do deploy, porque a intenção de ter voltado não é uma prova.

**Rubrica**

- Tem um padrão com um motivo: as pessoas primeiro, a causa depois
- Cita condições em que voltar não ajuda ou quebra os dados
- Sabe que um rollback não corrige o que foi gravado
- Mantém os testes, a aprovação e a verificação nos dois caminhos

**Aulas:** [Voltar atrás](../../../modules/m07/rolling-back/README.pt-BR.md), [Correções urgentes](../../../modules/m07/urgent-fixes/README.pt-BR.md), [Mudanças no banco](../../../modules/m07/database-changes/README.pt-BR.md)

## Questão 18

**Uma pessoa do time quer usar uma action de terceiros que economiza vinte linhas. Como você decide se confia nela?**

Pergunto o que ela alcançaria no job em que vai rodar. Em um job que só lê um repositório público, uma action ruim pode desperdiçar o meu tempo. No que publica, pode entregar alguma coisa aos nossos clientes.

Depois olho a action. Quem mantém, quando saiu a última versão, o código faz o que a descrição diz, ela baixa outros programas ou chama outras actions por tag?

Se as vinte linhas são um comando que entendemos, prefiro as linhas.

Se eu aceito, limito: SHA completo do commit, só as permissões daquele job, nenhum segredo no job se for possível, e uma rotina que mostra o que muda em cada versão nova.

Por exemplo, recusamos uma action que comentava a cobertura. Ela queria acesso de escrita no job dos testes.

Para uma organização, uma decisão por pessoa não escala. Eu manteria uma lista de actions aprovadas com uma pessoa responsável, e um jeito rápido de pedir uma nova, ou as pessoas vão copiar o código sem avisar ninguém.

**Rubrica**

- Parte do que a action alcançaria naquele job
- Olha a autoria, o código e o que ela traz junto
- Compara com escrever as linhas, com o custo de cada lado
- Limita depois de aceitar: SHA, permissões, atualizações e uma pessoa responsável

**Aulas:** [Fixar actions](../../../modules/m04/pinning-actions/README.pt-BR.md), [O que um pipeline alcança](../../../modules/m04/what-a-pipeline-can-reach/README.pt-BR.md), [Atualizar dependências](../../../modules/m04/updating-dependencies/README.pt-BR.md), [Usar actions](../../../modules/m01/using-actions/README.pt-BR.md)

## Questão 19

**O pipeline leva quarenta minutos e a conta está crescendo. O que você corta, e o que se recusa a cortar?**

Tempo e dinheiro são dois problemas, então meço os dois antes de cortar.

Primeiro tiro o trabalho que não dá informação: o mesmo commit testado por dois eventos, execuções antigas de um pull request, um agendamento que testa uma branch parada a cada hora, dependências baixadas de novo.

A matriz grande roda a cada merge ou à noite, e o pull request fica com as combinações que os nossos usuários realmente têm.

Só depois disso discuto tirar um check. Pergunto o que ele achou no último ano e quanto custaria um erro ali. Em um time, uma suíte lenta de navegador tinha achado dois problemas em doze meses, os dois na página de pagamento. Mantivemos os testes de pagamento no pull request e passamos o resto para a noite.

Recuso cortar os testes de dinheiro e de dados, a verificação depois do deploy e os limites de tempo.

É uma troca, então eu digo em voz alta: uma suíte noturna quer dizer que podemos saber de um erro um dia depois. O time precisa aceitar isso, não só eu.

**Rubrica**

- Mede tempo e custo separados antes de decidir
- Tira trabalho repetido antes de tirar checks
- Julga um check pelo que ele acha e pelo custo do erro
- Diz que confiança se perde e quem aceita isso

**Aulas:** [Uso e custo](../../../modules/m08/usage-and-cost/README.pt-BR.md), [Um pipeline mais rápido](../../../modules/m03/a-faster-pipeline/README.pt-BR.md), [Matriz de execuções](../../../modules/m02/matrix-builds/README.pt-BR.md)

## Questão 20

**Uma versão nova precisa renomear uma coluna que a versão em uso utiliza. Como você entrega isso?**

Eu não renomeio. No segundo da mudança de nome, a versão que está rodando para, e o caminho de volta também some.

Primeiro acrescento a coluna nova, vazia. Depois uma versão que grava nas duas e ainda lê a antiga. Quando nenhuma cópia mais velha está rodando, preencho as linhas do passado em grupos pequenos e comparo as contagens. A versão seguinte lê a coluna nova e ainda grava nas duas. Só quando tenho certeza de que não vou voltar paro de gravar na coluna antiga e, mais tarde, a removo.

Se a coluna antiga é obrigatória, a versão que para de gravá-la falha, então relaxo essa regra antes.

Em um caso real, com uma tabela de pedidos, o preenchimento levou três horas, e fizemos em uma manhã normal, porque ninguém percebeu.

São cinco deploys no lugar de um, então primeiro pergunto se a mudança de nome vale a pena. E, em uma ferramenta interna com janela de manutenção, uma parada de dez minutos, com um backup testado, é mais simples e honesta.

**Rubrica**

- Explica por que renomear direto quebra a versão em uso e o caminho de volta
- Ordena os passos: acrescentar, gravar nas duas, preencher, ler a nova, remover
- Cita um perigo prático, como uma coluna obrigatória ou um bloqueio
- Compara o custo com uma parada anunciada ou com não renomear

**Aulas:** [Mudanças no banco](../../../modules/m07/database-changes/README.pt-BR.md), [Voltar atrás](../../../modules/m07/rolling-back/README.pt-BR.md)

## Questão 21

**Como você escolhe entre recriação, rolling, blue-green e canary?**

Eu parto de três fatos, não dos nomes. O serviço pode parar? Qual é a minha dúvida sobre esta versão? E duas versões conseguem trabalhar juntas nos mesmos dados?

Se uma parada à noite não incomoda ninguém, eu recrio. Se já existem várias cópias, rolling não custa quase nada, mas o caminho de volta é tão lento quanto o de ida. Blue-green custa uma segunda cópia por algum tempo e me dá uma volta em segundos, então uso quando o caminho de volta é o que me preocupa. Canary responde outra pergunta: não "funciona?", mas "como as pessoas reais reagem?". Ele precisa de tráfego suficiente, de um número decidido antes e de alguém que possa parar.

Para o pagamento de uma loja usamos um canary com cinco por cento dos pedidos, porque um erro ali custa dinheiro a cada minuto, e os testes não sabiam dizer se as pessoas terminariam uma compra.

As três últimas põem duas versões no mesmo banco. Se a nova remove uma coluna, nenhuma delas ajuda, e a mudança precisa ser dividida antes.

**Rubrica**

- Decide pela parada, pela dúvida e pelos dados, não pela moda
- Dá o custo e o caminho de volta de cada estratégia
- Diz do que um canary precisa: tráfego, um número e alguém que decide
- Lembra que duas versões dividem os mesmos dados

**Aulas:** [Estratégias de deploy](../../../modules/m07/deployment-strategies/README.pt-BR.md), [Verificações depois do deploy](../../../modules/m07/checks-after-deployment/README.pt-BR.md)

## Questão 22

**Uma pessoa deve aprovar todo deploy em produção?**

Depende do que essa pessoa consegue ver naquele momento. Uma aprovação é útil quando alguém sabe algo que o pipeline não sabe: que um cliente tem um evento hoje, que o suporte precisa ser avisado, que a migração precisa de uma janela.

Se a pessoa só olha checks verdes e aperta o botão, a aprovação acrescenta espera e nenhuma informação. Vi um time com duas aprovações obrigatórias que levavam em média trinta segundos.

Então pergunto do que temos medo, e procuro uma verificação que responda. Medo de um serviço inútil: uma operação real depois do deploy. Medo de não conseguir voltar: um rollback que praticamos. Quando isso existe e as mudanças são pequenas, aceito deploys automáticos.

Deixo a pessoa para o que é difícil de desfazer, como dados, preços ou contratos, e onde uma regra do setor exige duas pessoas. Aí faço valer alguma coisa: quem iniciou não aprova, e o pedido mostra a versão, as mudanças e o caminho de volta.

**Rubrica**

- Pergunta o que a pessoa sabe que o pipeline não sabe
- Descreve uma aprovação vazia e o custo dela
- Troca algumas aprovações por verificações e um rollback praticado
- Mantém uma pessoa onde a mudança é difícil de desfazer ou uma regra exige

**Aulas:** [Ambientes e aprovação](../../../modules/m07/environments-and-approval/README.pt-BR.md), [Verificações depois do deploy](../../../modules/m07/checks-after-deployment/README.pt-BR.md), [Correções urgentes](../../../modules/m07/urgent-fixes/README.pt-BR.md)

## Questão 23

**Vinte repositórios têm cópias do mesmo pipeline, e cada uma é um pouco diferente. Como você junta isso?**

Primeiro descubro por que são diferentes. Comparo os vinte arquivos e ponho cada diferença em um de dois grupos: um acidente, como uma versão antiga de uma action, ou uma necessidade real, como um banco.

Depois extraio a menor parte que precisa ser igual, normalmente a verificação da imagem e a publicação, como um workflow reutilizável em um repositório próprio. Os testes ficam em cada projeto, porque é ali que eles realmente diferem. Mantenho poucas entradas.

Experimento em dois repositórios, um simples e um estranho, por algumas semanas. Só então ofereço aos outros, com um pull request pronto.

Um erro no arquivo compartilhado para vinte times na mesma manhã. Então cada repositório o chama por um SHA completo de commit, e recebe a versão nova por um pull request que os próprios checks testam.

Também precisa de uma pessoa responsável, de um changelog e de um lugar para pedir ajuda.

Se os repositórios são de times que não dividem nada, um bom modelo pode bastar.

**Rubrica**

- Classifica as diferenças antes de escrever um arquivo compartilhado
- Compartilha uma parte pequena com poucas entradas, e experimenta antes
- Controla o risco de um erro para todo mundo, com versões fixas
- Cita uma pessoa responsável e suporte, ou diz quando um modelo basta

**Aulas:** [Workflows reutilizáveis](../../../modules/m08/reusable-workflows/README.pt-BR.md), [Manter um pipeline em dia](../../../modules/m08/keeping-a-pipeline-alive/README.pt-BR.md), [Fixar actions](../../../modules/m04/pinning-actions/README.pt-BR.md)

## Questão 24

**Como alguém que baixa o seu pacote pode saber que ele veio do seu pipeline, e o que isso não garante?**

Eu montaria isso em camadas, porque cada uma responde uma pergunta diferente.

Um checksum ao lado do arquivo acha um download danificado. Não diz quem fez o arquivo: quem consegue trocar o pacote consegue trocar o checksum na mesma página.

Um atestado vai além. O job assina, com a identidade temporária dele, uma frase que diz qual repositório, workflow e commit produziu um arquivo com esse conteúdo. A pessoa verifica com um comando, e precisa dizer qual repositório espera.

Nenhum deles diz que o programa é bom. O atestado de um commit com um erro é verdadeiro, e o pacote continua errado. Por exemplo, se alguém com acesso de escrita põe código ruim em `main` sem revisão, o pipeline assina com prazer.

Até onde vou depende de quem recebe. Para uma ferramenta interna, um checksum e um registry com controle de acesso podem bastar. Para uma biblioteca pública, eu assinaria e explicaria no README como verificar, porque uma prova que ninguém confere não protege ninguém.

**Rubrica**

- Diz o que um checksum prova e por que não prova a origem
- Explica um atestado e a necessidade de citar o repositório esperado
- Separa origem de qualidade, com um exemplo
- Adapta o esforço a quem recebe o pacote, e pensa em quem verifica

**Aulas:** [Atestados de origem](../../../modules/m05/provenance-attestations/README.pt-BR.md), [Compartilhar artefatos entre jobs](../../../modules/m05/sharing-artifacts/README.pt-BR.md)

---

[Guia](../../../docs/localized/README.pt-BR.md) · [Voltar para os enunciados](../../../interviews/questions/README.pt-BR.md)
