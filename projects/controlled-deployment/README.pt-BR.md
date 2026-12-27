# Controlled Deployment

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Entregar um único artefato em homologação e produção com aprovação, verificações e rollback testado.

**Nível:** Senior · **Tempo:** 4-6 horas · **Antes:** [Correções urgentes](../../modules/m07/urgent-fixes/README.pt-BR.md)

## Contexto

Em uma sexta-feira às 18h alguém implantou a versão 0.2.1. O container estava saudável e respondia a versão certa. No sábado de manhã a oficina não conseguia vender o último parafuso: toda retirada da última unidade era recusada. O botão de rollback existia, mas ninguém nunca o tinha apertado. Ele também falhou, e o sábado foi perdido.

Você recebe os dois workflows daquele fim de semana. O seu deployment deve recusar um pedido estranho, testar a versão nova e o caminho de volta antes da produção, e voltar sozinho quando a produção não estiver boa. O botão deve funcionar para uma pessoa cansada, à noite.

## Requisitos

1. `request` aceita só um digest completo, `sha256:` e 64 caracteres de 0 a 9 ou de a até f, e uma versão de três números. Ele recusa todo o resto antes que qualquer outro job comece.
2. `staging` inicia a versão de hoje, registra uma entrega de 10 parafusos, coloca a versão nova e a verifica de fora.
3. Depois `staging` volta de verdade para a versão de hoje, também a verifica, e prova que os 10 parafusos continuam lá. O número conta, não só o nome.
4. `production` espera `staging` e a aprovação de uma pessoa. Duas execuções, de qualquer workflow, nunca mudam a produção ao mesmo tempo.
5. Se algo falhar depois que a versão nova foi tocada, `production` volta sozinho, verifica a versão antiga e fica vermelho. O resumo diz o que está rodando de verdade.
6. O botão de rollback pede só um motivo. A imagem vem das configurações, com um digest, e um valor sem digest é recusado na primeira etapa. O motivo é texto de fora.

## Início

Leia [deploy.yml](../../practice/m09/controlled-deployment/start/deploy.yml) e [rollback.yml](../../practice/m09/controlled-deployment/start/rollback.yml). O `rollback.yml` é vulnerável de propósito: quem escreve o motivo pode executar um comando no job. Corrija os dois arquivos aqui primeiro. Só depois eles vão em `.github/workflows/` do seu repositório de prática, com estes mesmos nomes. Se as aulas do módulo 7 deixaram arquivos com outros nomes que também mudam a produção, desative-os na página Actions enquanto faz este projeto.

Os dois ambientes precisam de variáveis. `CURRENT_IMAGE` e `CURRENT_VERSION` vão em `staging` e `production`; `PREVIOUS_IMAGE` e `PREVIOUS_VERSION` só em `production`. Uma imagem é escrita como `ghcr.io/owner/repository@sha256:...`. Como no módulo 7, a máquina do job faz o papel do servidor, e desaparece no final.

Mantenha as etapas de `deploy.yml` e a ordem delas. Em `rollback.yml`, adicione uma etapa no início. Depois construa no seu computador a versão ruim daquela sexta-feira, como `stockline:bad`: escreva `0.2.1` em `app/__init__.py` e troque `if quantity < 0:` por `if quantity <= 0:` em `app/stock.py`. Nunca faça commit dela. Escreva primeiro qual etapa de `production` vai pará-la, e depois execute essas etapas à mão com o Compose. No GitHub, rode um digest bom com uma versão que ele não tem.

## O que o verificador vê

```bash
python practice/check.py m09/controlled-deployment
```

Ele lê os dois arquivos juntos: a forma do pedido, o caminho de volta, os grupos, os ambientes e a condição do retorno. Os arquivos iniciais dão 12 problemas. Ele compara alguns comandos letra por letra, então um diferente também pode estar certo: leia o que ele esperava e decida.

Ele não vê se `production` tem um revisor, nem se as variáveis existem e são verdadeiras. Um ambiente sem regra aprova todo mundo. Passar no verificador não prova que um workflow é seguro.

## Rubrica

| Critério | Precisa melhorar | Bom | Excelente |
|---|---|---|---|
| Antes da produção | O staging só inicia a versão nova | Ele testa uma operação real e o caminho de volta | Uma versão errada foi parada ali, e a etapa foi prevista |
| Retorno sozinho | Só quando o container não inicia | Depois de qualquer falha da versão nova, com verificação | Medido em segundos, e a execução fica vermelha |
| Botão de rollback | Usa um nome que muda, ou pede um digest | Uma frase basta, e a imagem é exata | Outra pessoa o usou só com o README |
| Um de cada vez | Cada execução ou workflow tem o seu grupo | Os dois workflows dividem o grupo da produção | Explica quem espera quando os dois começam juntos |
| Verdade do resumo | Repete o que foi pedido | Diz o que está rodando, também depois de uma falha | Outra pessoa responde "o que está rodando?" em um minuto |

## Extensões

1. Depois de um deployment bom, uma pessoa precisa atualizar as quatro variáveis. O que acontece no próximo rollback se essa pessoa esquecer? Como você percebe?
2. Uma versão nova muda uma tabela, e o código antigo não consegue lê-la. Qual etapa descobre isso, e o que você faz com o deployment?
3. A aprovação deve vir antes ou depois do staging? Defenda a sua escolha para um gerente que quer menos cliques.

Compare com a [solução](solution/README.pt-BR.md).

---

[Guia](../../docs/localized/README.pt-BR.md) · [Solução](solution/README.pt-BR.md) · [Anterior: Tagged Release](../tagged-release/README.pt-BR.md) · [Próximo: Pipeline Security Review](../pipeline-security-review/README.pt-BR.md)
