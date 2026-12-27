# Especificação

[English](specification.md) · [Português](specification.pt-BR.md) · [Español](specification.es.md)

Meta: v1.0.0, ID do guia `ci-cd-study-guide`, público sob a licença MIT. Ao concluir o guia, o aluno monta um pipeline no GitHub Actions que testa, empacota e publica uma API, faz o deploy com aprovação e volta atrás quando algo dá errado.

## Escopo

- **Incluído:** GitHub Actions, checks, testes no pipeline, segredos e permissões, artefatos, imagens de container, versões, releases, deploy controlado, rollback e diagnóstico.
- **Fora:** GitLab CI, Jenkins, Kubernetes, Terraform, provedores de nuvem, runners próprios, macOS e serviços pagos.

## Pré-requisitos

- **Necessário:** noções de Git, executar comandos em um terminal e ler Python simples.
- **Recomendado a partir do M03:** noções de testes automatizados e SQL. A partir do M05: noções de containers.
- **Ferramentas:** Python 3.12 e Git. Uma conta gratuita do GitHub para ver execuções reais e o Docker para as aulas com containers. Cada aula também pode ser lida sem instalar nada.
- **Custo:** nenhum com um repositório público de prática. Repositórios privados têm limites, e o guia diz quais.

## Metas por senioridade

São metas de estudo, sem promessa de cargo ou certificação.

- **Junior:** cria um workflow que executa os testes em cada pull request, lê os logs e corrige uma falha.
- **Mid-level:** monta um pipeline com banco, cache, artefato versionado e release, com permissões mínimas.
- **Senior:** desenha o deploy com aprovação e rollback, revisa os riscos de um pipeline e explica o que ele não garante.

## Currículo planejado

| ID | Módulo | Entradas |
|---|---|---:|
| M00 | Primeiros passos | 7 |
| M01 | Workflows | 8 |
| M02 | Dados e fluxo | 8 |
| M03 | Testes e critérios de qualidade | 8 |
| M04 | Segurança do pipeline | 8 |
| M05 | Artefatos e imagens | 7 |
| M06 | Versões e releases | 7 |
| M07 | Deploy e rollback | 8 |
| M08 | Diagnóstico e manutenção | 7 |
| M09 | Projetos práticos | 8 |
| M10 | Referência de CI/CD | 12 |
| M11 | Prática e entrevistas técnicas | 8 |

Total: 96 entradas planejadas (68 aulas, 8 projetos, 12 categorias de referência, 8 capítulos de avaliação). O [manifesto](../../../curriculum/manifest.json) diz quais estão publicadas.

## Projetos

- Junior: First Stockline Pipeline. Executar os testes do Stockline em cada pull request, com permissões mínimas e limite de tempo.
- Junior: Two-System Matrix. Provar que o Stockline funciona no Ubuntu e no Windows sem repetir o job.
- Junior: Broken Workflow Repair. Encontrar e corrigir todos os defeitos plantados em um workflow.
- Mid-level: Pipeline with PostgreSQL. Testar a API com um banco descartável, com cache e checks obrigatórios.
- Mid-level: Versioned Image. Construir, testar e publicar uma imagem que pode ser rastreada até o commit.
- Mid-level: Tagged Release. Publicar uma release a partir de uma tag e pará-la quando versão, notas ou arquivos não concordam.
- Senior: Controlled Deployment. Entregar um único artefato em homologação e produção com aprovação, verificações e rollback testado.
- Senior: Pipeline Security Review. Revisar um pipeline vulnerável por risco e defender a ordem das correções.

Perfil Standard: 36 quizzes (12/12/12), 12 desafios (4/4/4), 24 perguntas técnicas (8/8/8), 8 projetos (3/3/2) e 3 simulados de entrevista (1/1/1; 30/45/60 minutos), na ordem Junior/Mid-level/Senior. São 75 registros de avaliação mais 8 projetos. Idiomas não multiplicam as contagens, e a dificuldade é registrada separadamente da senioridade recomendada.
