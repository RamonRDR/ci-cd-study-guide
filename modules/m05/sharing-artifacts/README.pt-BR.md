# Compartilhar artefatos entre jobs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Construir uma vez e usar o mesmo arquivo nos jobs seguintes

## Pré-requisitos

[O que guardar de uma execução](../what-to-keep/README.pt-BR.md), com o workflow `package.yml` no seu repositório de prática.

## Conceitos

O pacote existe, mas ninguém o executou. Um segundo job deve fazer isso, e ele começa em outra máquina, sem o arquivo. Existem dois jeitos de dar um a ele:

- **Construir de novo:** o job testa um arquivo que ele mesmo fez, e depois a máquina some. O arquivo que as pessoas recebem é outro, que ninguém testou.
- **Trazer o mesmo arquivo:** o job baixa o artefato e testa exatamente o que será entregue.

A regra é: construa uma vez e use esse arquivo em todos os jobs seguintes. Ela exige `needs`, porque um artefato só existe depois do job que o envia, e o mesmo `name` dos dois lados.

Para saber que é o mesmo arquivo, compare o checksum. Um checksum é um número calculado a partir do conteúdo: mude um byte, e ele fica completamente diferente. `tools/package.py` escreve esse número em `dist/SHA256SUMS`, ao lado do pacote. A action também compara um checksum do artefato inteiro quando baixa, e na versão 8 uma diferença [é um erro](https://github.com/actions/download-artifact/blob/v8.0.2/README.md). O `SHA256SUMS` continua útil, porque acompanha o arquivo quando ele sai do GitHub.

## Exemplos

Adicione este job ao `package.yml`, dentro de `jobs`:

```yaml
  smoke:
    needs: package
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Bring the package
        uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: stockline
          path: dist
      - name: Compare the checksum
        working-directory: dist
        run: sha256sum --check SHA256SUMS
      - name: Run the package
        run: python dist/stockline.pyz --version
```

Não há checkout, e isso é de propósito. Quem usa o pacote não tem o seu repositório. Se o pacote precisa de um arquivo que você esqueceu de incluir, este job falha, e um job com o código ao lado poderia passar.

## Resultados esperados

As duas últimas etapas do `smoke` mostram:

```text
stockline.pyz: OK
stockline 0.2.0
```

Os dois jobs foram executados com o act, cada um no seu próprio container. O upload e o download foram trocados por cópias para uma pasta compartilhada, pelo motivo explicado na aula anterior.

## Erros comuns

Esquecer `path` no download: os arquivos vão para a raiz do workspace, e `dist` não existe. Esquecer `needs`: os dois jobs começam juntos, e o artefato ainda não está lá. Mostrar o checksum com `sha256sum stockline.pyz` e chamar isso de verificação: nada foi comparado, então a etapa fica sempre verde.

## Segurança

Este checksum acha um acidente, não um ataque. A lista viaja no mesmo artefato, então quem consegue trocar o pacote também consegue escrever uma lista nova. Para saber quem produziu um arquivo, você precisa de uma assinatura, que é o assunto da última aula deste módulo.

## Atividade guiada

Parte um. Em `stockline-practice`, estrague um pouco o pacote: acrescente um espaço e uma quebra de linha no fim. Antes de executar as duas últimas linhas, preveja a resposta de cada uma. No Bash:

```bash
python tools/package.py
cd dist
echo " " >> stockline.pyz
sha256sum --check SHA256SUMS
python stockline.pyz --version
```

No PowerShell, compare você os dois números:

```powershell
python tools/package.py
cd dist
Add-Content stockline.pyz " "
(Get-FileHash stockline.pyz).Hash; Get-Content SHA256SUMS
python stockline.pyz --version
```

Parte dois. O arquivo `practice/m05/sharing-artifacts/start/package.yml` também tem dois jobs, e os dois ficam sempre verdes. Na pasta do guia:

```bash
python practice/check.py m05/sharing-artifacts
```

```text
Checking practice/m05/sharing-artifacts/start/package.yml
problem: jobs.smoke.needs: expected package, found (nothing)
problem: jobs.smoke.steps.1.uses: expected actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333, found actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1
problem: jobs.smoke.steps.1.with.name: expected stockline, found (nothing)
problem: jobs.smoke.steps.1.with.path: expected dist, found (nothing)
problem: jobs.smoke.steps.2.run: expected sha256sum --check SHA256SUMS, found python tools/package.py
Result: 5 problem(s).
```

Diga o que o job `smoke` testa de verdade e dê uma situação em que ele fica verde e o pacote guardado está ruim. Conserte o arquivo e compare com a [resposta](../answers/README.pt-BR.md#compartilhar-artefatos-entre-jobs).

## Resumo

Construa uma vez. Cada job seguinte espera o primeiro, traz o mesmo arquivo pelo nome, compara o checksum e só então o usa.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: O que guardar de uma execução](../what-to-keep/README.pt-BR.md) · [Próxima: Builds reproduzíveis](../reproducible-builds/README.pt-BR.md)
