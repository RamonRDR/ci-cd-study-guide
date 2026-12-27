# M03: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Testes no pipeline

Resultados com Python 3.12 no Linux:

1. Nenhum teste e código 5. Os arquivos se chamam `test_stock.py` e `test_server.py`, e o padrão pede nomes que terminam em `_test.py`.
2. Um teste e código 0. A opção `-k` mantém só os testes com essa palavra no nome.
3. Nenhum teste e código 5, com a mensagem "set STOCKLINE_TEST_DB to the postgresql:// address of a test database". Esses testes precisam de um banco de dados e param em vez de serem pulados. Uma aula mais adiante dá um banco a eles.
4. Nenhum teste e código 5. A pasta `tests` não tem um arquivo `__init__.py`, então a busca a partir da raiz não entra nela.

O segundo é o mais perigoso. Os outros três ficam vermelhos, e alguém olha. O segundo fica verde e diz `OK`, embora oito testes não tenham rodado. Alguém pode colocar `-k` enquanto conserta um teste e esquecer de tirar.

[Voltar para a aula](../tests-in-the-pipeline/README.pt-BR.md)

## Lint e formatação

Parte um. `ruff check` acha o import que ninguém usa, e `ruff format --check` acha os espaços dentro dos parênteses. Cada um termina com código 1. A saída, encurtada:

```text
F401 [*] `os` imported but unused
 --> app/report.py:1:8
Found 1 error.

unformatted: File would be reformatted
 --> app/report.py:4:11
1 file would be reformatted, 10 files already formatted
```

Parte dois. `ruff check --fix` e `ruff format` corrigiram a cópia no runner e terminaram com código 0. A branch continuava com os dois problemas, e ninguém foi avisado. Use os dois comandos da coluna da direita.

O terceiro problema é `pip install ruff`, sem versão. Quando o arquivo inicial foi executado com o act em 27 de dezembro de 2026, ele instalou a 0.17.8, enquanto o projeto usa a 0.17.7. Naquele dia nada mudou; com a 0.16 teria mudado. O arquivo consertado está [aqui](../../../practice/m03/linting-and-formatting/answer/tests.yml).

[Voltar para a aula](../linting-and-formatting/README.pt-BR.md)

## Instalar dependências

1. Recusado, com código 1. A versão existe, mas o arquivo dela não é um dos registrados. Um arquivo trocado por alguém no caminho daria a mesma mensagem. Encurtado:

```text
ERROR: THESE PACKAGES DO NOT MATCH THE HASHES FROM THE REQUIREMENTS FILE.
        Expected sha256 29583a16c32c3472839df753e4297ce1b02511b3b0204d7f8e90c53de6a1d972
        Expected     or a0c6910e905c0bf28ece8a5c6374ecacdb21c32938dc376090add4b59b433440
             Got        d2d7d04a1ce6dab4f5b27316bea3b52585cafa2f2d631e5b09dd69823f5c26f6
```

2. Recusado, com código 1. A regra é tudo ou nada: um pacote sem hash impede a instalação de todos.

```text
ERROR: Hashes are required in --require-hashes mode, but they are missing from some requirements.
```

3. Aceito. Cada versão tem vários arquivos: um com o código-fonte e outros prontos para cada sistema. O hash que você apagou é o do código-fonte, e o pip escolheu o arquivo pronto, cujo hash continua lá. É também por isso que `psycopg-binary` tem uma lista longa: um hash para cada arquivo, e assim a mesma lista serve no Linux e no Windows.

[Voltar para a aula](../installing-dependencies/README.pt-BR.md)

## Cache de dependências

1. O `if` que pula a instalação quando a chave foi encontrada. O cache só tem downloads, então nada fica instalado. O mesmo job sem a etapa de instalação, executado com o act, termina assim:

```text
ModuleNotFoundError: No module named 'psycopg'
```

2. A chave feita de `postgres.in`. Quando muda só um pacote indireto, o `postgres.txt` muda e o arquivo curto não. A chave é a mesma, o cache antigo volta, e o pip baixa o arquivo novo em toda execução. O resultado continua certo.
3. A instalação sem `--require-hashes`. Com este arquivo o pip ainda conferiria, porque as linhas têm hashes. Mas, se um dia a lista perder os hashes, nada impede a instalação. A opção torna a regra explícita.

O arquivo consertado está [aqui](../../../practice/m03/caching-dependencies/answer/tests.yml).

[Voltar para a aula](../caching-dependencies/README.pt-BR.md)

## Containers de serviço

A mensagem A é o endereço com `db`. Esse nome só existe na rede dos containers, e a etapa roda fora dela. A mensagem B é a falta de `ports`: o endereço está certo, mas nada escuta naquela porta do runner.

O escondido é a falta da verificação de saúde. Com o act, o job sem ela ficou verde, porque a instalação dos pacotes deu tempo para o banco iniciar. Com um banco mais lento ou uma instalação mais rápida, o mesmo arquivo pode falhar com a mensagem B. O verificador acha isso, e uma execução verde não.

`postgres:latest` também fica quieto até o dia em que chega uma nova versão principal. O arquivo consertado está [aqui](../../../practice/m03/service-containers/answer/tests.yml).

[Voltar para a aula](../service-containers/README.pt-BR.md)

## Cobertura e relatórios

O total é 86% antes e 86% depois, e os 8 testes passam. O job continua verde com a regra mais importante do Stockline removida:

```text
TOTAL               112     16    86%
TOTAL               111     16    86%
```

O teste apagado não rodava nenhuma linha que os outros não rodem. O que ele acrescentava era uma pergunta sobre retiradas ao mesmo tempo, e a cobertura não conta perguntas.

Com o teste de volta, a maioria das execuções falha. Aqui foram 9 de 10, e uma delas mostrou um estoque abaixo de zero:

```text
AssertionError: Tuples differ: ({'BOLT-M8': -1}, 2) != ({'BOLT-M8': 0}, 3)
```

[Voltar para a aula](../coverage-and-reports/README.pt-BR.md)

## Checks obrigatórios

Com o arquivo inicial:

1. Não. O filtro `paths` impede o workflow, `result` nunca dá resultado, e o pull request espera para sempre. Uma mudança correta fica bloqueada.
2. Pode ser que sim. `test` falha, então `result` é pulado, e um check pulado pode não bloquear. O ruleset não vê falha no nome que ele exige.
3. Sim. `result` não espera `postgres`, então diz sucesso enquanto o outro job está vermelho.

Depois do conserto, o primeiro pode receber o merge quando os três jobs passam, e os outros dois ficam bloqueados com `result` vermelho. O preço é que uma mudança no `README.md` também executa os testes. Para um projeto pequeno, isso custa menos que um filtro que bloqueia as pessoas. O arquivo consertado está [aqui](../../../practice/m03/required-checks/answer/tests.yml).

[Voltar para a aula](../required-checks/README.pt-BR.md)

## Um pipeline mais rápido

Parte um. Dê ao servidor um intervalo menor:

```python
thread = threading.Thread(target=self.server.serve_forever, args=(0.01,))
```

```text
0.020s     test_flow (test_server.ServerTests.test_flow)
0.018s     test_errors (test_server.ServerTests.test_errors)
Ran 9 tests in 0.160s
```

Continuam 9 testes, de 1,06 para 0,16 segundo em uma máquina Linux. Os testes não trabalhavam muito, só esperavam. Aqui o ganho é de um segundo, mas em um conjunto com 200 testes desse tipo seria mais de um minuto.

Parte dois. A opção `-k CheckMovement` tirou uma verificação: só 2 dos 9 testes rodavam, e o job continuava verde. Essa é a "melhoria", e ela precisa ser desfeita.

Os dois `needs` e a falta do cache só custam tempo. Os testes não usam nada de `lint`, então a ordem só acrescenta espera. Ela também esconde informação: com um erro de estilo, os testes não rodavam, e você só descobria o segundo problema depois de corrigir o primeiro. Sem o cache, o Ruff é baixado de novo em cada execução. O arquivo consertado está [aqui](../../../practice/m03/a-faster-pipeline/answer/tests.yml).

[Voltar para a aula](../a-faster-pipeline/README.pt-BR.md)
