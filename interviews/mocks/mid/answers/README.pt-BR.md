# Simulado de entrevista Mid-level: respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Etapa 1: Vermelho, e ninguém mudou o código

Se o código não mudou, algo em volta dele mudou. Abro a última execução verde e a primeira vermelha lado a lado e comparo do barato para o caro: o commit, a imagem e as versões em "Set up job", os pacotes instalados, depois as variáveis, os serviços de fora e, no fim, o próprio tempo.

Você já me disse que o commit, o Python e os pacotes são iguais, então leio a falha. O teste esperava `on time` e recebeu `late` para uma data fixa, 24 de dezembro. A máquina está bem. A única coisa que andou foi o calendário: o teste compara uma data escrita no arquivo com o dia de hoje. No dia 24 ainda era verdade, e desde o dia 25 é falso.

Minha evidência é a data do teste e as datas das duas execuções. Para confirmar, eu daria à função um dia escolhido e veria os dois resultados na minha máquina, sem mudar mais nada.

O conserto é parar de perguntar ao relógio dentro da regra. A função recebe o dia atual como um valor, e o teste dá a ela um dia fixo. Depois acrescento os casos do limite: o mesmo dia e o dia seguinte. Levar a data para 2027 deixaria verde e repetiria esta conversa daqui a um ano. Executar de novo não mudaria nada, porque amanhã é ainda mais tarde.

Se as imagens fossem diferentes, eu testaria esse suspeito primeiro, fixando o rótulo em uma branch.

**Rubrica**

- Compara a última execução verde com a primeira vermelha, em uma ordem clara
- Cita os suspeitos de sempre: imagem, versões, pacotes, serviços de fora e tempo
- Acha a data fixa comparada com hoje e aponta a evidência
- Confirma a causa mudando uma coisa só
- Conserta o desenho, e não só muda a data

## Etapa 2: Revisão de um diff

Começo pelo que a mudança quer: uma segunda execução não deve falhar. É um bom objetivo. Mas as verificações estão verdes porque um pull request não executa a release, então o verde não diz nada aqui.

A linha mais grave é `|| true`. Ela aceita mesmo uma segunda execução, e aceita também todo o resto: falta de permissão, falta de rede, um arquivo ausente. Veríamos uma release verde sem página. Por isso eu impediria o merge.

Segundo, `needs: package` no lugar de `smoke`. A release não espera mais o job que inicia o pacote, então um arquivo que não funciona pode chegar aos usuários. Isso não tem relação com o problema original.

Terceiro, `contents: write` foi para o topo. Agora o job que executa nosso código e nossas dependências pode escrever no repositório. Deve voltar só para o job `release`.

Quarto, `${{ github.ref_name }}` dentro de `run`. O nome de uma tag é texto que uma pessoa escolhe, e ali ele vira parte do script. `"$TAG"` estava certo. E sem `--draft` e `--verify-tag`, a página fica pública na hora, e ninguém lê as notas antes.

O que eu proporia é resolver o caso real. Antes de agir, olhar o que existe para a tag. Se não há nada, criar o rascunho. Se há um rascunho, enviar os arquivos de novo com `--clobber`. Se já foi publicada, comparar os arquivos: iguais, tudo bem; diferentes, é um erro, e nada muda. Eu testaria os três casos com uma tag de teste em um repositório de prática e me ofereceria para escrever junto, porque quem propôs a mudança achou um problema de verdade.

**Rubrica**

- Diz que verificações verdes não provam um workflow de release
- Impede `|| true` e explica quais falhas ele esconde
- Acha a dependência perdida de `smoke` e a permissão mais ampla
- Acha o texto da tag dentro do script e a falta do rascunho
- Propõe uma release repetível que olha o estado primeiro

## Etapa 3: Vinte e cinco minutos

As pessoas esperam pelo caminho mais longo. Aqui tudo é um caminho só: 1 mais 11 mais 5 mais 8 dá 25 minutos. Então, antes de acelerar qualquer coisa, pergunto quais esperas são reais.

Os testes não usam nada de `lint`, e os testes com PostgreSQL não usam nada de `test`. A imagem também não precisa deles para ser construída; é a publicação que deve esperar. Se os quatro começam juntos, o total passa a ser o do mais lento, 11 minutos, e nenhuma verificação foi tirada. Isso também mostra todos os erros de uma vez. O preço é que um erro de estilo não impede mais os outros jobs, então um commit ruim usa mais tempo de máquina.

Agora o caminho mais longo é `test`, e mais de um terço dele é instalação, 4 de 11 minutos. Eu olharia o cache: talvez a chave mude a cada execução. Se a instalação cair para cerca de 1 minuto, `test` leva 8, o mesmo que a imagem. Esse número é uma esperança até eu medir.

Depois disso, os dois precisam melhorar para haver ganho. Eu pediria os testes mais lentos com `--durations`, porque muitas vezes alguns só ficam esperando. E mediria algumas execuções antes e depois, não uma. Eu deixaria um job `result` que precisa dos quatro, para a verificação obrigatória continuar a mesma, e não tiraria testes para ganhar minutos sem dizer qual risco aceitamos.

**Rubrica**

- Soma o caminho mais longo antes de escolher um conserto
- Tira as esperas de que nenhum job precisa e dá o novo total de 11 minutos
- Olha em seguida a instalação e o cache e recalcula o caminho mais longo
- Cita um custo de executar em paralelo
- Mede várias execuções e não tira nenhuma verificação em silêncio

## Etapa 4: Um segredo em um log

Trato a senha como conhecida por estranhos desde ontem. Base64 é uma forma de escrever, não uma proteção.

Primeiro, eu a torno inútil: crio uma senha nova no sistema do armazém e desativo a antiga. Se não tenho esse acesso, ligo agora para quem tem. Apagar o log vem depois, porque já podem existir cópias. Se a troca parar algo em produção, digo isso em voz alta, e preferimos uma parada curta a uma porta aberta. Depois salvo o valor novo como segredo e vejo uma execução normal funcionar.

Segundo, reduzo o que ainda está visível. Anoto o endereço e a hora da execução, para a investigação, e apago o log dela. Procuro outras execuções da mesma etapa, porque ela pode ter mostrado o valor mais de uma vez.

Terceiro, pergunto se ela foi usada: os registros de acesso do armazém daquela hora até a troca, e o que aquela conta podia fazer. Escrevo com horários e aviso a pessoa responsável, mesmo se não achar nada.

Depois conserto a causa. A linha de depuração sai, só a etapa que precisa do segredo o recebe, e ele vira um segredo de ambiente se só a produção o usa. Para conferir se um segredo chegou, uma etapa pode dizer "presente" e nunca mostrá-lo. Uma conta mais restrita limita o próximo acidente e, onde o sistema aceita, um acesso curto por OIDC não deixa senha para vazar. Eu contaria a história à equipe sem culpar ninguém: a lição é que o GitHub esconde o texto exato, não as cópias dele.

**Rubrica**

- Troca a senha primeiro e apaga o log depois
- Sabe que base64 e o mascaramento não a protegem
- Procura uso entre o vazamento e a troca, e outros logs
- Avisa a pessoa responsável, com horários e fatos
- Previne o próximo: menos etapas com o segredo, uma conta mais restrita ou OIDC

## Etapa 5: Uma verificação de que ninguém gosta

Primeiro eu combinaria qual é a pergunta. Não é "gostamos deste job?", e sim "o que perdemos sem ele, e quanto ele custa?".

Para o valor, eu olharia os últimos meses: este job já achou um erro que o Ubuntu não achou? Diferenças de caminhos e de fim de linha são típicas. Para o custo, conto as duas falhas falsas, os minutos que as pessoas esperaram e o tempo para entender cada uma. Levo isso em uma lista curta, para não votarmos em uma sensação.

Dois clientes usam Windows, então apagar significa que eles passam a ser o nosso teste. Eu diria isso claramente a quem fala com eles, porque também é uma decisão de produto.

Entre "obrigatório" e "apagado" há outros lugares. Podemos executar o job do Windows a cada mudança de `main` e toda semana, fora da verificação obrigatória, com uma pessoa que olha o resultado. Ou o mantemos obrigatório e consertamos a causa, se as duas falhas tiverem a mesma. Eu proporia o primeiro por um mês, com uma data para rever os números.

Se a equipe decidir apagar mesmo assim, eu aceito e peço que a decisão seja escrita e que os clientes saibam que o Windows não é mais testado. O que quero evitar é o meio-termo: um job vermelho que todo mundo aprende a ignorar.

**Rubrica**

- Transforma a opinião em valor contra custo, com dados
- Lembra dos dois clientes e de quem fala por eles
- Oferece uma opção intermediária com uma pessoa responsável e uma data de revisão
- Aceita uma decisão contrária à própria opinião e a registra

**Aulas:** [Ler uma execução com falha](../../../../modules/m08/reading-a-failed-run/README.pt-BR.md), [Funciona localmente, falha no CI](../../../../modules/m08/works-locally-fails-in-ci/README.pt-BR.md), [Um pipeline mais rápido](../../../../modules/m03/a-faster-pipeline/README.pt-BR.md), [Segredos](../../../../modules/m04/secrets/README.pt-BR.md), [Injeção de script](../../../../modules/m04/script-injection/README.pt-BR.md), [Releases que podem ser repetidas](../../../../modules/m06/repeatable-releases/README.pt-BR.md), [Uma release a partir de uma tag](../../../../modules/m06/release-from-a-tag/README.pt-BR.md)

---

[Guia](../../../../docs/localized/README.pt-BR.md) · [Voltar para os enunciados](../../../../interviews/mocks/mid/README.pt-BR.md)
