# Simulado de entrevista Senior: respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Etapa 1: Do pull request à produção

Antes de desenhar, pergunto três coisas: com que frequência queremos entregar, por quanto tempo o serviço pode ficar ruim e quem responde à noite? Vou supor várias entregas por semana, alguns minutos e um grupo pequeno de plantão. Outra resposta mudaria o desenho.

No pull request, quero uma resposta rápida: estilo, testes de unidade e os testes com um PostgreSQL de verdade, em paralelo, e um job obrigatório que os junta e recusa um resultado que não seja sucesso. Esses jobs só leem e não recebem segredos, porque executam código que ninguém aprovou ainda.

Depois do merge, o pipeline constrói a imagem uma vez, inicia, testa e só então publica. O digest dela é o nome que viaja. Só o job que publica pode escrever pacotes.

Staging recebe esse digest, com a própria configuração. A verificação pergunta de fora: está saudável, é esta versão, um movimento entra e sai? Então uma pessoa aprova a produção. A aprovação pertence ao ambiente, que aceita só `main`, e os deploys esperam uns pelos outros em um grupo. Em produção, as cópias são trocadas uma por vez, com a mesma verificação, e a página registra digest, versão e commit.

O caminho de volta existe desde o primeiro dia: a mesma porta do workflow, com o digest anterior, e eu o ensaiaria todo mês. Mudanças de banco vão em passos que a versão anterior aceita, senão esse caminho de volta é falso.

No primeiro mês deixo de fora canary, várias regiões e volta automática. Eles precisam de medições que ainda não temos. Primeiro eu mediria o tempo do merge até a produção e quantos deploys precisam de correção. Se esses números forem bons por algum tempo, tirar a aprovação humana é uma conversa justa. Se eu pudesse manter só duas peças, manteria uma imagem para todos os lugares e um caminho de volta ensaiado.

**Rubrica**

- Pergunta sobre frequência, risco e pessoas antes de desenhar
- Constrói uma vez e leva o mesmo digest até a produção
- Separa permissões: código proposto nunca roda com segredos ou acesso de escrita
- Diz o que cada etapa prova e inclui uma verificação depois do deploy e um caminho de volta ensaiado
- Deixa algo de fora de propósito e diz quando mudaria isso

## Etapa 2: Um deploy que deu errado

Primeiro, o efeito: o serviço lê e não escreve. A saúde está verde porque só lê, então qualquer monitor que olha a saúde diz que está tudo bem, enquanto toda entrega é recusada. Eu avisaria agora que os movimentos não estão sendo registrados e perguntaria quem pode anotá-los no papel.

Segundo, o diagnóstico. A imagem anterior falha do mesmo jeito, e funcionava de manhã. Então a imagem não é a causa; a causa é o que ficou. O programa diz `attempt to write a readonly database`. A linha nova o executa como o usuário 10002, e o arquivo do banco pertence ao 10001. O outro usuário consegue ler e não consegue escrever. Todas as evidências concordam.

Terceiro, a ação. Um deploy tem uma imagem e uma configuração, e voltamos só metade. Volto as duas, 0.2.0 e o `compose.yaml` da manhã, pelo caminho de sempre, e executo a mesma verificação. Não abro as permissões do arquivo para todo mundo e não copio uma linha nova à mão nessa hora: as duas coisas criam um estado que ninguém registrou. Quando as três linhas estiverem `ok` e o movimento funcionar, aviso que terminou, e então entram os movimentos do papel.

Depois, duas perguntas. Por que staging passou? Provavelmente o volume de lá era novo e pertencia ao novo usuário, então nunca teve dados antigos. Eu confirmaria isso e testaria cada deploy em um volume criado por uma versão anterior. E por que o caminho de volta falhou? Porque nosso rollback recebe só um digest. Eu registraria o commit da configuração junto com o digest e voltaria os dois.

A própria 0.3.0 pode estar boa. Ela vai de novo amanhã, sem a troca de usuário. Essa troca vem sozinha, com um passo que passa os arquivos para o novo dono e um caminho de volta escrito.

**Rubrica**

- Diz primeiro quem é afetado e que a saúde está verde enquanto a escrita falha
- Conclui pela segunda parte que a imagem não é a causa
- Liga o usuário, o dono do arquivo e a mensagem do programa
- Volta imagem e configuração pelo caminho de sempre e prova com a mesma verificação
- Corrige o processo: dados antigos em staging e configuração registrada com o digest

## Etapa 3: Uma coluna obrigatória

A regra que me guia: em cada passo, a versão em execução e a anterior precisam funcionar, porque durante a troca elas vivem juntas.

Passo um, acrescento a coluna e deixo que fique vazia. A versão atual não a conhece, então antes confirmo que as inserções dela dizem o nome das colunas. Também dou ao comando um limite curto de espera pelo bloqueio, para ele desistir e não parar todo mundo.

Passo dois, uma versão que sempre grava o armazém e trata um valor vazio como o antigo. Daqui em diante, as linhas novas são completas. Ainda posso voltar à versão anterior; ela deixaria algumas linhas vazias, e a leitura já as aceita.

Passo três, quando nenhuma cópia antiga está em execução, preencho as linhas antigas em lotes pequenos, por exemplo por faixas do identificador, com uma pausa entre eles. É um trabalho que posso parar e repetir, e ele fica fora do deploy, porque pode levar horas. Conto as linhas vazias até o número ser zero e continuar assim.

Passo quatro, a regra no banco: a coluna passa a ser obrigatória. No PostgreSQL eu acrescentaria a regra sem verificar as linhas antigas e a validaria depois, para a tabela não ficar fechada por muito tempo. Eu ensaiaria em uma cópia do mesmo tamanho e mediria.

Esse é meu limite. Depois do passo quatro, a versão que não grava a coluna não consegue mais inserir, então espero algumas semanas de trabalho normal antes dele. Para voltar depois disso, primeiro removo a regra, o que é rápido.

A alternativa é um valor padrão fixo na coluna. É mais simples e, com um só armazém, até correto. Eu não o manteria, porque um cliente que esquece o campo gravaria em silêncio no lugar errado. E os clientes da API também precisam de uma data: o campo começa opcional, com um aviso.

**Rubrica**

- Parte da regra de que duas versões vivem juntas em cada passo
- Ordena bem: coluna opcional, versão que a grava, preenchimento, obrigatória
- Preenche as linhas antigas em lotes que podem parar e repetir, fora do deploy
- Diz exatamente depois de qual passo o caminho de volta se fecha e espera antes dele
- Compara com uma alternativa mais simples ou pensa nos clientes da API

## Etapa 4: Abrir a porta para contribuições

Digo não à proposta e explico em uma frase: a chave estaria no mesmo job que um código escrito por uma pessoa desconhecida. Esse evento roda com a confiança do nosso repositório. Para testar a mudança teríamos de baixá-la, e então qualquer linha de um teste pode ler a chave. O segredo vazio em um fork é a proteção, não o problema.

Depois resolvo a necessidade real. A maioria dos testes não precisa do armazém verdadeiro. Eu colocaria um falso, iniciado pelo job, com as respostas que importam, e isso funciona para todo mundo sem chave. Os poucos testes que precisam do sistema real rodam depois do merge, em `main`, quando uma pessoa já leu o código. O preço é que alguns problemas aparecem um pouco mais tarde, então essa execução precisa ter uma pessoa responsável e deve impedir a entrega quando ficar vermelha.

Antes da abertura, reviso em ordem de estrago. Primeiro o histórico: se uma senha já esteve em um commit ou log, ela muda antes de o repositório ficar público, porque limpar o histórico não traz as cópias de volta. Depois o acesso: leitura por padrão em todo workflow, escrita só nos jobs que publicam, e esses só a partir de `main`. As chaves de deploy vão para um ambiente que aceita só `main` e pede uma aprovação. Execuções de quem contribui pela primeira vez esperam aprovação, e quem aprova lê antes as mudanças nos arquivos de workflow e nos testes. Verifico que nenhum texto de um pull request, como o título ou o nome da branch, entra em um script. E, se algum job usa máquinas nossas, ele não atende este repositório.

No fim escrevo uma página curta para quem contribui, dizendo o que roda e por que algumas verificações só aparecem depois do merge. Eu a reveria depois das dez primeiras contribuições.

**Rubrica**

- Recusa a proposta e cita a mistura: evento confiável, código de fora e uma chave
- Resolve a necessidade com um serviço falso e testes reais depois do merge
- Admite o custo: alguns problemas são achados mais tarde
- Troca toda senha que já esteve no histórico ou em um log
- Revisa permissões, ambientes, aprovação de execuções e texto de fora

## Etapa 5: Ninguém mais acredita no vermelho

Essa pessoa tem razão sobre o custo, então começo por aí, e não por um princípio. Hoje a verificação atrasa as pessoas e não as protege, porque todo mundo aprendeu a apertar o botão até ficar verde. Tirá-la elimina o atraso e deixa a equipe sem nenhum sinal. Peço duas semanas e dou números em troca.

Na primeira semana eu classifico. Pego as últimas cinquenta execuções vermelhas e escrevo o primeiro erro de cada uma. Espero poucas causas para a maioria: três ou quatro testes, um download, um serviço. Essa lista vale mais que qualquer opinião.

Depois separo os testes instáveis dos outros. Eles vão para um job que continua sendo executado e não é obrigatório, cada um com uma pessoa responsável e uma data. Se a data passar, o teste é consertado ou apagado, e decidimos isso abertamente. A verificação obrigatória fica só com aquilo em que acreditamos, então a partir desse dia o vermelho volta a significar algo. Não acrescento repetições automáticas em volta de todos os testes. Elas esconderiam o mesmo problema, e também um erro real que só aparece às vezes.

Digo também o que perdemos: enquanto um teste está nessa lista, a regra dele não está protegida. Uma regra sobre dinheiro ou estoque eu consertaria primeiro, sem mover.

Para o trimestre, proponho dois números à vista da equipe: quantas execuções vermelhas não foram causadas pela mudança e quanto as pessoas esperam. Uma pessoa por semana olha as execuções vermelhas de `main`, em rodízio, com tempo reservado para isso. Se `main` está vermelha por uma razão real, consertar vem antes de trabalho novo, ou revertemos.

Eu mostraria os números à gerência depois de duas semanas. Se as falhas falsas não caíssem claramente, eu teria errado as causas e voltaria com outro plano, incluindo a opção de tirar a verificação. Eu não pediria que as pessoas confiassem nela. A confiança volta quando o vermelho acerta várias vezes seguidas.

**Rubrica**

- Aceita que a reclamação é justa e pede um prazo curto, com números em troca
- Classifica falhas reais antes de escolher um conserto
- Tira os testes instáveis da verificação obrigatória, com responsável e data, e diz o que se perde
- Não esconde o problema com repetição automática
- Define como saber se o plano falhou

**Aulas:** [Promover o mesmo artefato](../../../../modules/m06/promoting-the-same-artifact/README.pt-BR.md), [Verificações depois do deploy](../../../../modules/m07/checks-after-deployment/README.pt-BR.md), [Voltar atrás](../../../../modules/m07/rolling-back/README.pt-BR.md), [Mudanças no banco](../../../../modules/m07/database-changes/README.pt-BR.md), [Pull requests de forks](../../../../modules/m04/pull-requests-from-forks/README.pt-BR.md), [Novas execuções e checks instáveis](../../../../modules/m08/reruns-and-flaky-checks/README.pt-BR.md), [Ambientes e aprovação](../../../../modules/m07/environments-and-approval/README.pt-BR.md)

---

[Guia](../../../../docs/localized/README.pt-BR.md) · [Voltar para os enunciados](../../../../interviews/mocks/senior/README.pt-BR.md)
