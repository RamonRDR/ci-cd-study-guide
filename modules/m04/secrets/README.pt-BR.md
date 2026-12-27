# Segredos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Passar um segredo fictício a um único step e explicar por que mascarar não é proteger

## Pré-requisitos

[Permissões do token](../token-permissions/README.pt-BR.md).

## Conceitos

O `GITHUB_TOKEN` só abre o seu repositório. Para conversar com outro sistema, um job pode precisar de uma senha ou chave. Ela não pode ficar no arquivo, que todo mundo lê, então o GitHub a guarda como um segredo, e o workflow pede pelo nome.

- **Segredo do repositório:** qualquer workflow do repositório pode pedir, de qualquer branch.
- **Segredo de ambiente:** só um job que declara aquele `environment` recebe, depois das regras do ambiente, como a aprovação de uma pessoa. Um módulo mais adiante usa ambientes.

No log, o GitHub troca o valor por `***`. Isso se chama mascarar, e é uma rede de segurança, não uma proteção. Ele procura o texto exato e algumas variações conhecidas. Um valor cortado, invertido ou juntado com outra coisa é um texto diferente, e passa.

A proteção de verdade é dar o segredo a poucas etapas. Passe por `env`, só na etapa que o usa.

## Exemplos

Duas etapas de um job. Só a primeira recebe `WAREHOUSE_KEY`. Os comandos dela são um exemplo ruim de propósito: nunca imprima um segredo, nem uma parte dele.

```yaml
      # Bad example: the value is invented and only shows the limits of masking.
      - name: Look at the masking
        env:
          WAREHOUSE_KEY: ${{ secrets.WAREHOUSE_KEY }}
        run: |
          echo "As it is: $WAREHOUSE_KEY"
          echo "Backwards: $(echo "$WAREHOUSE_KEY" | rev)"
          echo "First half: ${WAREHOUSE_KEY:0:8}"
      - name: Another step
        run: |
          echo "Value here: [$WAREHOUSE_KEY]"
```

A etapa certa usa o valor sem mostrar. Esta só confere se ele existe:

```yaml
      - name: Look for the key
        env:
          WAREHOUSE_KEY: ${{ secrets.WAREHOUSE_KEY }}
        run: |
          if [ -z "$WAREHOUSE_KEY" ]; then
            echo "::error::The secret WAREHOUSE_KEY does not exist"
            exit 1
          fi
          echo "The key arrived"
```

## Resultados esperados

Executado com o act, com o valor inventado `invented-key-123`. Primeiro o exemplo ruim:

```text
As it is: ***
Backwards: 321-yek-detnevni
First half: invented
Value here: []
```

Depois a etapa certa, primeiro com o segredo e depois sem ele:

```text
The key arrived
```

```text
::error::The secret WAREHOUSE_KEY does not exist
```

Um nome que não existe não é um erro para o GitHub. O valor chega vazio, então a etapa precisa conferir. O act mascara menos que o GitHub, que também conhece variações como base64. Mesmo assim, a [documentação](https://docs.github.com/en/actions/concepts/security/secrets) diz que mascarar não é garantido.

## Erros comuns

Colocar o segredo no `env` do workflow ou do job: toda action e todo pacote que roda ali também recebe. Guardar um arquivo JSON inteiro como um segredo: mascarar funciona mal com pedaços dele. Ler um segredo para ver se está certo: o GitHub não mostra de novo, então salve um valor novo.

## Segurança

Se um segredo aparece em um log ou commit, troque-o no sistema que o criou e depois atualize no GitHub. Isso se chama rotação. Apagar o log não basta, porque alguém pode ter lido. Faça a rotação de tempos em tempos mesmo sem acidente e use uma chave para cada finalidade, com o menor acesso.

## Atividade guiada

O workflow `practice/m04/secrets/start/warehouse.yml` mostra um segredo e o entrega a etapas demais. O arquivo é vulnerável de propósito: não copie para um repositório antes de consertar. Na pasta do guia:

```bash
python practice/check.py m04/secrets
```

```text
Checking practice/m04/secrets/start/warehouse.yml
problem: job check, step 4: secret inside the command: secrets.WAREHOUSE_KEY
problem: missing command: echo "The key arrived"
problem: env: expected (nothing), found {"WAREHOUSE_KEY": "${{ secrets.WAREHOUSE_KEY }}"}
problem: jobs.check.steps.3.env: expected {"WAREHOUSE_KEY": "${{ secrets.WAREHOUSE_KEY }}"}, found (nothing)
Result: 4 problem(s).
```

1. Quais etapas podem ler o segredo no arquivo inicial? Qual delas precisa dele?
2. Qual das duas linhas `echo` mostraria o valor no log?
3. Conserte o arquivo, com a última etapa do exemplo. Depois leve-o à `main` por um pull request, aperte "Run workflow" e preveja a cor antes de criar qualquer segredo.
4. Em Settings, Secrets and variables, Actions, crie `WAREHOUSE_KEY` com um valor inventado e execute de novo.

Compare com a [resposta](../answers/README.pt-BR.md#segredos).

## Resumo

Guarde a chave como segredo, entregue por `env` a uma única etapa e confira se não está vazia. Mascarar ajuda em acidentes e não segura quem executa código naquela etapa. Uma chave que vazou precisa ser trocada.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Permissões do token](../token-permissions/README.pt-BR.md) · [Próxima: Injeção de script](../script-injection/README.pt-BR.md)
