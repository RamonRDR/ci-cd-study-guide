# M05: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## O que guardar de uma execução

Parte um:

1. Output. É um texto curto, e você o recupera executando o job de novo.
2. Cache. Sem ele, o pip baixa os pacotes de novo, e o resultado é o mesmo.
3. Artefato, por poucos dias. Outra execução pode não falhar do mesmo jeito, então o log estaria perdido.
4. Nenhum. Um artefato de um repositório público dura no máximo 90 dias. O lugar desse arquivo é uma release ou um registry.
5. Nenhum. Os três podem ser lidos por outras pessoas ou pelo código de um pull request. Cada job recebe a senha de um segredo.

Parte dois. O vazamento vem de `path: .` com `include-hidden-files: true`: vai o projeto inteiro, com `.git` e qualquer arquivo oculto que uma etapa tenha criado. Os 90 dias só gastam espaço, embora também deem mais tempo a um vazamento. A falta de `if-no-files-found: error` é o que esconde. Depois que você corrige `path` para `dist`, um build que escreve em outra pasta deixaria a execução verde, só com um aviso. O arquivo consertado está [aqui](../../../practice/m05/what-to-keep/answer/package.yml).

[Voltar para a aula](../what-to-keep/README.pt-BR.md)

## Compartilhar artefatos entre jobs

Parte um. O checksum falha, com código de saída 1, e o programa estragado ainda funciona:

```text
stockline.pyz: FAILED
sha256sum: WARNING: 1 computed checksum did NOT match
stockline 0.2.0
```

Executar o programa não prova que o arquivo é o certo. Por isso o job compara primeiro e executa depois. No PowerShell, os dois números são diferentes; quando são iguais, só mudam as letras maiúsculas e minúsculas.

Parte dois. O job `smoke` traz o código, constrói um segundo pacote e testa esse. Ele nunca toca no artefato e, sem `needs`, nem espera por ele. Por exemplo, se o primeiro job empacotou uma pasta incompleta, ou se uma etapa anterior mudou um arquivo antes do build, o arquivo guardado está ruim, e o `smoke` constrói um bom e diz sucesso.

O conserto tira o checkout e o segundo build e acrescenta `needs`, o download e a comparação. O arquivo consertado está [aqui](../../../practice/m05/sharing-artifacts/answer/package.yml).

[Voltar para a aula](../sharing-artifacts/README.pt-BR.md)

## Builds reproduzíveis

1. Diferente. O código é o mesmo, e só a data mudou. Os seus números não serão estes:

```text
f3904a91ff0b1cd0e0679fd3198be8cde68c711e90abb5624d12aa08c4d6d010  stockline.pyz
03a4cb2703eeb5460fd11e7700dc2acb965a3eb982f86ca69c1f02aa457fca52  stockline.pyz
```

2. Igual, e aqui até igual ao número correto, `c4caab74...`. Na nossa máquina, o sistema já listava a pasta em ordem alfabética. O erro existe e está invisível, porque o Python não promete nenhuma ordem. Ele apareceria um dia em outro sistema.
3. Diferente. `one` ainda dá `c4caab74...`, e `two` dá outro número, embora nenhuma palavra do programa tenha mudado:

```text
61c5de455eb21a0700d9a17fcb40651cf517596689e19640ecfe8086b75b8f71  stockline.pyz
```

No Windows, `one` já pode ser diferente, se o Git entregou os arquivos com esse fim de linha.

O job em uma máquina só acha o primeiro erro, e só se os dois builds não acontecerem quase no mesmo instante: um zip guarda a hora de dois em dois segundos. Os outros dois dependem do sistema. Para achá-los, construa no Ubuntu e no Windows e compare os dois checksums.

[Voltar para a aula](../reproducible-builds/README.pt-BR.md)

## Construir a imagem

Parte um. "Ask for the version" falha. A saúde passa, porque o comando dela roda dentro do container, onde `127.0.0.1` é o próprio container. De fora, ninguém consegue entrar. Depois, "Show the log of the container" e "Remove the container" ainda rodam. Este é o resultado com o act, encurtado:

```text
healthy
curl: (56) Recv failure: Connection reset by peer
stockline 0.2.0 listening on 127.0.0.1:8090
127.0.0.1 "GET /health HTTP/1.1" 200 -
stockline
```

O log dá a causa: o programa escuta só em `127.0.0.1`. O que protege o runner é o `127.0.0.1` do `--publish`, não o de dentro do container.

Parte dois. O arquivo inicial ficou verde com o act, e estes são os dias em que ele não basta:

- Sem os argumentos do build, os labels dizem `unknown`. No dia em que você pergunta qual commit está rodando em produção, a imagem não responde.
- Com `sleep 2`, um runner lento faz uma imagem boa falhar. E um container que inicia, mas nunca fica saudável, segue para a próxima etapa.
- Sem `-f` e `grep`, uma página de erro ou uma versão antiga só é mostrada, e o job fica verde.
- Sem `always()`, o container fica depois de uma falha. Na sua máquina, ele segura o nome e a porta.

O arquivo consertado está [aqui](../../../practice/m05/building-the-image/answer/image.yml).

[Voltar para a aula](../building-the-image/README.pt-BR.md)

## Publicar em um registry

1. O job `image`. `packages: write` está no topo do arquivo, então todo job recebe essa permissão. Este job executa o `Dockerfile` e o programa da branch, então qualquer mudança neles poderia publicar.
2. Ele publica código que ninguém aprovou, porque `publish` não tem `if`. A partir de um fork, o token só lê por padrão, e o push falharia.
3. "Publish the tested image", na linha do `docker tag`, com a mensagem abaixo. Com `ana` funciona, mas cada publicação tira a tag `latest` da imagem anterior, e pelo nome você não sabe mais de qual commit cada uma veio.

```text
invalid reference format: repository name (Ana/stockline-practice) must be lowercase
```

O token escrito dentro do `run` é o último problema. O valor vira parte do script e da lista de processos; `env` e `--password-stdin` evitam os dois. O arquivo consertado está [aqui](../../../practice/m05/publishing-to-a-registry/answer/image.yml).

[Voltar para a aula](../publishing-to-a-registry/README.pt-BR.md)

## Tags, digests e labels

1. `second`. O push moveu a tag, sem nenhum aviso.
2. Sim, com `first`. A imagem perdeu a tag, não o conteúdo. Um registry pode apagar mais tarde as imagens sem tag, se alguém configurar isso.
3. `unknown`. Você não passou `VERSION`, e este é o valor padrão do `Dockerfile`. Um "unknown" honesto é melhor do que uma versão falsa.
4. Pelo digest de cada máquina ou pelo label `revision`. O nome `:main` é igual nas duas, então ele não responde. Se o deploy usasse o digest, a diferença estaria visível na própria configuração.

Estes são os labels que as duas perguntas mostram, na mesma ordem, aqui com um registry local de verdade:

```text
{"org.opencontainers.image.revision":"second","org.opencontainers.image.title":"stockline","org.opencontainers.image.version":"unknown"}
{"org.opencontainers.image.revision":"first","org.opencontainers.image.title":"stockline","org.opencontainers.image.version":"unknown"}
```

[Voltar para a aula](../tags-digests-and-labels/README.pt-BR.md)

## Atestados de origem

Parte um:

1. Recusado. O checksum é outro, e nenhum atestado fala dele.
2. Aceito, e está certo. A verificação usa o conteúdo, não o nome nem o site.
3. Recusado. Ele tem uma assinatura válida, mas de outro repositório. Por isso o comando precisa de `--repo`: uma assinatura sem a pergunta "de quem?" vale pouco.
4. Aceito, e isso não basta. A origem é verdadeira, e o programa está errado. A revisão e os testes respondem a essa parte.

Parte dois. Sem `attestations: write`, o job não consegue guardar o resultado e falha. Com `@v4`, o seu repositório recusa a execução, porque exige o SHA completo desde o primeiro módulo; onde ninguém exige isso, a tag pode apontar para outro código amanhã, dentro do job que assina. Os outros podem deixar uma execução verde:

- `needs: package` assina antes de o `smoke` executar o pacote, então um arquivo que nem inicia pode ser assinado.
- Sem `if`, o código de um pull request que ninguém aprovou também recebe uma assinatura do seu repositório.
- `contents: write` permite que este job mude o repositório, algo de que ele nunca precisa.

O arquivo consertado está [aqui](../../../practice/m05/provenance-attestations/answer/package.yml).

[Voltar para a aula](../provenance-attestations/README.pt-BR.md)
