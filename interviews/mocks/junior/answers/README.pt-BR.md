# Simulado de entrevista Junior: respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Etapa 1: Um pipeline que você conhece

Vou usar meu repositório de prática, que tem uma pequena API de estoque. O workflow começa quando alguém abre ou atualiza um pull request, e de novo quando uma mudança entra em `main`. Ele tem jobs separados para o estilo, os testes de unidade e os testes com um PostgreSQL de verdade. Um último job, `result`, junta os três, e a regra da branch o exige.

Escolhi o pull request como primeiro evento porque quero a resposta antes do merge, não depois. Cada job começa em uma máquina limpa, então, se eu esquecer de fazer o commit de um arquivo, o pipeline descobre.

O verde me diz que os comandos terminaram com código 0. Não me diz que o programa está correto. Se ninguém escreveu um teste para uma entrega grande, o pipeline não vai fazer essa pergunta. Também olho o número de testes que rodaram, porque um filtro no comando pode deixar alguns de fora. Pratiquei isso sem uma equipe, então ainda não vi como funciona em um grupo grande, e gostaria de aprender como vocês fazem.

**Rubrica**

- Diz qual é o evento e por que ele vem antes do merge
- Descreve os jobs pelo que protegem, não só pelos nomes
- Explica que verde significa código de saída 0 e dá um exemplo do que ele não prova
- É honesto sobre o tamanho da experiência

## Etapa 2: Explique um workflow em revisão

Leio de fora para dentro. Ele começa só com um push em `main`, a permissão geral é de leitura, os dois jobs têm limite de tempo e as actions estão fixadas por um commit completo. Essas três últimas coisas são boas.

Depois sigo o pacote. `tools/package.py` grava em `dist`, mas o envio pega `build`. Essa pasta não existe. Por padrão a action só dá um aviso, então `package` ficaria verde e nada seria guardado. Este é meu primeiro comentário: trocar o caminho por `dist` e acrescentar `if-no-files-found: error`, para um pacote ausente ficar vermelho.

Meu segundo comentário é sobre a ordem. `smoke` não tem `needs`, então os dois jobs começam juntos, e ele procura um artefato que ainda não existe. Falta `needs: package`. Mesmo com o caminho certo, ele falharia ou dependeria da sorte.

Terceiro, isso roda depois do merge. Eu acrescentaria `pull_request`, para sabermos antes. E `smoke` usa o Python da imagem, enquanto `package` usa 3.12. Eu perguntaria se é de propósito, porque a resposta decide se isso é um problema.

Os dois primeiros precisam mudar antes do merge. Nos outros eu deixaria uma pergunta ou uma sugestão. E faria a construção uma vez na minha máquina antes de escrever, para ver a pasta com meus próprios olhos.

**Rubrica**

- Explica o objetivo do arquivo antes de procurar erros
- Percebe que o envio pega uma pasta que ninguém grava e que o job fica verde
- Percebe que falta `needs` e diz o que acontece sem ele
- Nota que nada roda antes do merge
- Separa o que impede o merge do que é sugestão

## Etapa 3: Um pull request vermelho

O primeiro erro de verdade é `No module named 'requests'`. O arquivo de teste nem pôde ser carregado, então isso não é um resultado errado de um teste. O número confirma: 7 e não 9. Os testes do servidor foram trocados por um erro de carregamento, e os outros passaram.

Funciona no meu notebook porque `requests` está instalado lá, provavelmente por outro projeto. O runner começa vazio e só tem o que o repositório pede. Então o pipeline está certo, e minha mudança está incompleta.

Para provar, eu criaria um ambiente virtual novo, sem esse pacote, e executaria o mesmo comando. Espero a mesma mensagem.

Depois há dois caminhos. O Stockline não tem bibliotecas no uso normal, então eu perguntaria primeiro se uma chamada vale a primeira dependência, porque `urllib.request` do Python consegue fazer isso. Se a equipe quiser a biblioteca, eu a acrescento à lista curta de requisitos, gero a lista completa com versões e hashes e instalo dessa lista no job. O que eu não faria é pôr `pip install requests` direto no workflow, sem versão: o pipeline ficaria verde e a próxima pessoa teria o mesmo problema. Depois do commit, confiro se a nova execução é dele e se os 9 testes rodaram, mais os novos.

**Rubrica**

- Aponta a linha exata e diz que um arquivo não foi carregado
- Usa o número de testes como evidência
- Explica a diferença entre o notebook e a máquina limpa, e como provar
- Conserta a lista de dependências, com versões, e não só o workflow
- Não propõe executar o job de novo nem pular o teste

## Etapa 4: Sexta-feira à tarde

Primeiro eu descobriria o que está vermelho, porque a resposta depende disso e leva dois minutos. Eu diria: "Me dê um momento para ler o primeiro erro, e volto com opções."

Se um teste achou um erro na minha mudança, juntar agora põe o erro em `main` logo antes do fim de semana. Eu proporia deixar essa parte de fora ou juntar na segunda. Se a verificação falha por uma razão que não é minha, por exemplo um servidor que não responde, uma nova execução é justa, e eu anoto que isso aconteceu.

Eu explicaria por que não quero `|| true`. Ele não pula só esta falha. Ele faz o comando sempre terminar bem, para todo mundo, e na segunda nada estará vermelho para nos lembrar. Se o negócio realmente não pode esperar, há caminhos melhores: juntar uma mudança menor, ou tirar a verificação da regra por um tempo definido, com uma issue, uma pessoa responsável e uma data, por decisão de quem responde pelo repositório. Isso deixa um rastro.

Se a pessoa insistir, eu não brigo e também não escondo. Digo que não me sinto à vontade para tomar essa decisão sem mais ninguém, pergunto a quem é responsável e escrevo o risco no pull request. Talvez me falte algum contexto, então também pergunto o que acontece se isso esperar até segunda.

**Rubrica**

- Lê a falha antes de tomar uma posição
- Explica que `|| true` esconde toda falha futura desse comando
- Oferece pelo menos uma alternativa real de escopo pequeno
- Deixa um rastro: uma issue, uma pessoa responsável e uma data
- Discorda com respeito e sabe a quem perguntar

**Aulas:** [Por que automatizar](../../../../modules/m00/why-automate/README.pt-BR.md), [De um check com falha à correção](../../../../modules/m00/a-failing-check/README.pt-BR.md), [Revisar um workflow](../../../../modules/m01/reviewing-a-workflow/README.pt-BR.md), [Dependências entre jobs](../../../../modules/m02/job-dependencies/README.pt-BR.md), [Instalar dependências](../../../../modules/m03/installing-dependencies/README.pt-BR.md), [Compartilhar artefatos entre jobs](../../../../modules/m05/sharing-artifacts/README.pt-BR.md)

---

[Guia](../../../../docs/localized/README.pt-BR.md) · [Voltar para os enunciados](../../../../interviews/mocks/junior/README.pt-BR.md)
