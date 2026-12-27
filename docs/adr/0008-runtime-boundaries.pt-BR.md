# Limites de execução

[English](0008-runtime-boundaries.md) · [Português](0008-runtime-boundaries.pt-BR.md) · [Español](0008-runtime-boundaries.es.md)

**Estado:** proposta no PR de fundação e aceita só com o squash autorizado.

Toda aula pode ser lida sem conta e mostra os comandos e os resultados em texto. A prática tem dois lugares: a máquina do aluno e um repositório público de prática em uma conta gratuita do GitHub. Uma execução local não imita permissões do token, aprovação de ambiente, atestados nem o lockfile de workflows. Por isso, cada aula diz como o exemplo dela foi conferido: executado no GitHub, executado localmente ou só analisado.

Os deploys vão para um container descartável dentro do job e, depois, para a máquina do aluno. O guia nunca chama isso de servidor de produção. GitLab CI, Jenkins, Kubernetes, Terraform, provedores de nuvem, runners próprios e serviços pagos estão fora do escopo. Não há simulador, execução hospedada, correção por IA nem entrevistador por IA.

Mudanças passam por um ADR revisado, e as versões anteriores são mantidas.
