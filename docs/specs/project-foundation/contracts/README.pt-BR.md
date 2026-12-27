# Contratos preliminares

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Versão 0.1.0. Nenhuma integração está ativa.

## Manifesto do currículo

O [manifesto](../../../../curriculum/manifest.json) é o inventário planejado, conferido com o seu [schema](../../../../schemas/curriculum-manifest.schema.json).

- Os IDs das entradas seguem `mNN.semantic-slug` e não mudam com títulos ou traduções.
- A ordem é a de navegação. Os pré-requisitos só apontam para módulos e entradas anteriores, então ciclos são impossíveis.
- Títulos e objetivos existem em `en`, `pt-BR` e `es`, com o mesmo número de objetivos.
- Um caminho planejado ainda não pode existir. Uma entrada publicada precisa dos três arquivos, e uma aula publicada também precisa da estrutura fixa de seções.

## Referência

Doze categorias, com 100 registros no total. Os campos de cada registro são definidos no Sprint 5.

## Stockline

O [Stockline](../../../../stockline/app/server.py) 0.1.0 escuta na porta 8090 e oferece `GET /health`, `GET /version`, `GET /stock` e `POST /movements`. Uma movimentação tem um `sku` e um `change` diferente de zero; a quantidade de um `sku` é a soma das movimentações dele. Movimentações inválidas devolvem 422, uma retirada maior que o estoque, 409, caminhos desconhecidos, 404, e corpos acima de 4096 bytes, 413. `STOCKLINE_HOST`, `STOCKLINE_PORT` e `STOCKLINE_DB` configuram o processo, e `--version` mostra a versão e sai. A versão tem uma só fonte: `app/__init__.py`. Os próximos sprints ampliam este contrato por versão.

## Learning Hub

O consumidor, o lock e os casos negativos chegam no Sprint 7.
