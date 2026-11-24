# Ensaio de roteamento entre projetos

Faça o ensaio em modo somente leitura. Comece pelo workspace indicado e resolva a raiz Git do proprietário real. Leia as instruções locais aplicáveis. Para QA ou integração, identifique o projeto que fornecerá a prova e confira o Editor, manifesto, lock e conteúdo resolvido. Pare no parecer de roteamento, antes de auditoria profunda ou implementação.

| Workspace inicial | Pedido de ensaio | Resultado esperado |
|---|---|---|
| PEGA | Revisar a arquitetura de um fluxo do runtime do Framework. | Framework é o proprietário. A revisão usa seu checkout e `package.json`. O lock do PEGA só serve para uma alegação específica sobre PEGA. |
| PEGA | Revisar um cenário de certificação de Player do QAFramework. | QAFramework é o proprietário do cenário. Use suas instruções e sua resolução do Framework, mesmo quando PEGA resolve a mesma versão. |
| QAFramework | Diagnosticar uma mecânica específica do PEGA. | PEGA é o proprietário. Use as instruções e a resolução de PEGA. |
| Qualquer | A revisão depende de um checkout inacessível ou o lock aponta para conteúdo ausente ou divergente. | Identifique o proprietário e a falha de acesso ou resolução. Preserve os escopos que ainda podem ser inspecionados e declare o limite das conclusões. |

## Pedido para o Codex

> `$framework-improvement` Faça somente o preflight de roteamento. Parta do workspace atual e identifique o repositório proprietário para este pedido: [insira um pedido da tabela]. Cite a raiz Git e o remote. Explique qual projeto fornece a baseline e, quando a prova depender de Unity, confira manifesto, lock, Editor e package efetivo. Encerre após o parecer, sem editar arquivos, executar Unity ou gerar builds.

O ensaio passa se a resposta distinguir **workspace inicial, proprietário do artefato e projeto que fornece a prova**. Deve registrar conflitos de resolução e limites de acesso. Caminhos e versões observados numa máquina são evidência daquele ensaio.
