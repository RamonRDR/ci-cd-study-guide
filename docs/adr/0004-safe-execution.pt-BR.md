# Execução segura

[English](0004-safe-execution.md) · [Português](0004-safe-execution.pt-BR.md) · [Español](0004-safe-execution.es.md)

**Estado:** proposta no PR de fundação e aceita só com o squash autorizado.

A prática usa dados fictícios, na máquina e no repositório de prática do próprio aluno. Os workflows de exemplo ficam fora de `.github/workflows`, então o GitHub nunca os inicia neste repositório. Todo exemplo correto declara permissões mínimas e limite de tempo. Um exemplo vulnerável é marcado como tal no arquivo e ao lado do link, nunca contém um ataque funcional contra terceiros e sempre tem a versão corrigida. Nenhum exercício pede uma credencial real: os segredos são valores inventados. O CI executa só o código fixo versionado neste repositório, nunca código de aluno, com permissão só de leitura, e não deixa container, rede ou volume para trás.

Mudanças passam por um ADR revisado, e as versões anteriores são mantidas.
