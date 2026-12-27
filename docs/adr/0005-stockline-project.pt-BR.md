# O projeto Stockline

[English](0005-stockline-project.md) · [Português](0005-stockline-project.pt-BR.md) · [Español](0005-stockline-project.es.md)

**Estado:** proposta no PR de fundação e aceita só com o squash autorizado.

Todos os módulos usam o Stockline, uma API de estoque fictícia escrita para este guia. A aplicação fica pequena de propósito, porque o que cresce é o pipeline dela. A versão 0.1.0 usa só a biblioteca padrão do Python e o SQLite e informa a própria versão, para que um deploy possa provar o que está rodando. O PostgreSQL chega no M03, e a imagem de container, no M05. O Stockline registra movimentações e recusa ficar abaixo de zero; ele não copia os projetos de estoque dos outros guias.

Mudanças passam por um ADR revisado, e as versões anteriores são mantidas.
