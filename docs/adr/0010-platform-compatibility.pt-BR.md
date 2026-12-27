# Plataformas e versões

[English](0010-platform-compatibility.md) · [Português](0010-platform-compatibility.pt-BR.md) · [Español](0010-platform-compatibility.es.md)

**Estado:** proposta no PR de fundação e aceita só com o squash autorizado.

O CI verifica Python 3.12 nos runners `ubuntu-latest` e `windows-latest` do GitHub. Esses rótulos mudam de versão com o tempo, então um resultado vale para a data da execução. Containers Linux são verificados só no Ubuntu. macOS, máquinas ARM, runners próprios e GitHub Enterprise Server não são testados, e o guia diz isso. Os comandos aparecem em Bash e PowerShell quando são diferentes. O GitHub muda a plataforma com frequência: cada aula que depende de uma regra com data cita a página oficial e o dia em que ela foi lida.

Mudanças passam por um ADR revisado, e as versões anteriores são mantidas.
