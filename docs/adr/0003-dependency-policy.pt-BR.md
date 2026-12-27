# Actions, ferramentas e versões fixadas

[English](0003-dependency-policy.md) · [Português](0003-dependency-policy.pt-BR.md) · [Español](0003-dependency-policy.es.md)

**Estado:** proposta no PR de fundação e aceita só com o squash autorizado.

Os workflows deste repositório fixam cada action pelo SHA completo do commit, com a versão em um comentário. As aulas ensinam isso e o lockfile de workflows e dizem qual dos dois cada exemplo usa. As imagens são fixadas por tag e digest SHA-256, e os pacotes, por versão exata e hash. Os validadores e os testes deles usam só a biblioteca padrão do Python. Verificadores externos de workflow chegam no Sprint 2, com versão fixa e hash conferido; eles complementam as verificações do guia e não as substituem. As versões são revisadas antes de cada release, e uma atualização é um PR focado.

Mudanças passam por um ADR revisado, e as versões anteriores são mantidas.
