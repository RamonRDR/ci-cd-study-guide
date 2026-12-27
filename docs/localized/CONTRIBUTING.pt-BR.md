# Como contribuir

[English](../../CONTRIBUTING.md) · [Português](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md)

Todo PR passa pelos mesmos gates: escopo aprovado, base conferida, branch focada, implementação com testes, logs do Actions lidos no HEAD exato, Codex Review no HEAD exato, achados corrigidos e revalidados, auditoria final separada, autorização explícita do squash e conferência da `main` depois do merge. Sem push direto na `main`, auto-merge, bypass, force push ou conversa de revisão sem resolver. Sinal verde não é autorização, e nenhum check é desativado para fazer merge. Os commits usam Conventional Commits em inglês e o e-mail noreply do mantenedor.

Um PR pode reunir os módulos de um mesmo sprint, com pelo menos um commit por módulo. Colaboradores podem escrever em paralelo, cada um em sua pasta; um só integrador altera os arquivos comuns, revisa o conjunto e responde pelo PR.

## Verificações

Você precisa do Python 3.12 e do Git. Estas usam só a biblioteca padrão:

```bash
python scripts/validate.py
python -m scripts.validate_curriculum
python -m scripts.presentation
python -m scripts.validate_assets
python -m unittest discover -s tests -v
python -m scripts.pipeline_smoke
python -m scripts.practice_contract --run
```

Este baixa o actionlint e o zizmor, e precisa de Linux ou Windows x86-64:

```bash
python -m scripts.external_checkers
```

Este precisa de Linux com Docker. Ele inicia um PostgreSQL descartável, executa os testes do Stockline com ele e o remove:

```bash
python -m scripts.postgres_smoke
```

Este também precisa de Linux com Docker. Ele constrói a imagem do Stockline, testa um container dela e remove os dois:

```bash
python -m scripts.image_smoke
```

Este também precisa de Linux com Docker e Compose. Ele faz o deploy do Stockline, faz o deploy de uma versão com defeito, volta atrás e remove tudo:

```bash
python -m scripts.deployment_smoke
```

As páginas dos quizzes, desafios e entrevistas vêm dos arquivos de `assessments`. Edite esses arquivos, crie as páginas de novo e prove os quizzes que têm uma conferência, o que precisa do Bash:

```bash
python -m scripts.assessments --write
python -m scripts.assessments --run
```
