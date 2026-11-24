---
name: framework-architecture-review
description: "Audita em modo somente leitura a estrutura do runtime do Immersive Framework. Use para encontrar problemas concretos de SOLID, modularidade, acoplamento, coesão, dependências, ownership e lifetime, mesmo sem ADR aplicável."
---

# Framework Architecture Review

Use para investigar a estrutura do runtime, encontrar riscos de manutenção e propor melhorias com evidência. A auditoria estrutural é o modo padrão e pode questionar decisões vigentes. Para um pedido de conformidade, compare também o código com as decisões aceitas aplicáveis. Encerre sem editar arquivos, executar Unity ou iniciar implementação.

## Fixar o escopo

- Resolva o checkout proprietário, branch, SHA e alterações locais. Delimite o fluxo, módulo ou fronteira a examinar. Para alegações sobre um consumidor, confirme a resolução efetiva do package.
- Comece pelo código, pelos entry points reais e pelo grafo de dependências. Consulte ADRs, tracker e Public API quando ajudarem a explicar restrições, intenção, compatibilidade ou decisões de migração. A ausência de ADR permite concluir um achado estrutural sustentado pelo código.
- Se uma skill especializada do domínio estiver disponível, use-a para aprofundar a investigação. Julgue o recorte pelo impacto demonstrado.

## Examinar a estrutura

Quando a auditoria tocar Inspector, Editor, authoring ou fronteiras entre packages, use a [referência de auditoria de authoring](references/authoring-review.md).

1. Trace o fluxo entre módulos e assemblies, da entrada até efeitos externos, erros e liberações. Inspecione referências de asmdef, chamadas entre camadas e compartilhamento de estado.
2. Avalie **coesão e responsabilidade**. Procure componentes com motivos independentes para mudar, regras duplicadas em módulos e detalhes de Unity que vazam para o domínio. Identifique quais mudanças concretas se propagam por partes que deveriam evoluir separadamente.
3. Avalie **acoplamento e modularidade**. Procure ciclos, dependências invertidas, acesso global implícito, contratos que expõem detalhes internos e interfaces que obrigam callers a depender de operações que não usam. Confira se implementações e adapters preservam as garantias esperadas pelos callers. Use SOLID como lente para investigar consequências, sem exigir abstrações, interfaces ou separações por convenção.
4. Avalie **ownership e lifetime**. Para estado e recursos relevantes, rastreie quem cria, pode escrever, observa e libera. Inclua caminhos de erro, cancelamento e retry. Distinga vários pontos de chamada de vários escritores reais e procure retenção fora do escopo ou dependência de ordem implícita.
5. Use provas existentes para confirmar o alcance das consequências. Classifique observação no código, hipótese e comportamento exercitado. Quantidade de testes, tamanho de classe e preferência de estilo não bastam para sustentar um achado.

## Entregar o parecer

- Para cada achado, cite arquivo e linha, fluxo ou dependência observado, consequência concreta, alcance e confiança. Priorize pelo impacto. Quando houver decisão vigente, diga se ela explica a escolha, se o código a viola ou se o próprio desenho merece reavaliação. Reserve o rótulo de violação de ADR para uma divergência demonstrada contra uma decisão aplicável.
- Separe lacunas de evidência de problemas estruturais. Declare quais fronteiras ficaram fora da inspeção.
- Se houver problema material, recomende um corte mínimo, com ganho esperado, risco de regressão e prova de conclusão. Cubra o impacto em contratos públicos, dados serializados e lifetimes quando pertinente. Para mudanças em decisão vigente, encaminhe a revisão da decisão antes da implementação. Se a inspeção não demonstrar um problema material, registre o resultado e as incertezas.
