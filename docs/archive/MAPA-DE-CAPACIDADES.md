# Mapa de capacidades e fronteiras

## Repositórios / authorities

| Owner | Responsabilidade | Não deve fazer |
| --- | --- | --- |
| `com.immersive.framework` | Contratos funcionais, runtime, authoring, documentação de API e maturidade do package | Transformar Game-specific gameplay em infraestrutura genérica |
| `com.immersive.composition` | Kernel técnico de composição conforme seu contrato e ADRs | Depender de internals de gameplay/Framework |
| `com.immersive.foundation` | Primitivas técnicas disponíveis ao Framework | Herdar ownership dos lifecycles do Framework |
| `com.immersive.logging` | API canônica de logging técnico quando instalada | Requerer reimplementação por consumidor |
| `QAFramework` | Certificação adversarial/controlada de runtime público | Reproduzir um segundo runtime, private hooks ou backdoors |
| Consumidor real (PEGA / planet-devourer / FIRSTGAME quando aplicável) | Integração e happy path da versão efetiva | Alterar contratos do Framework implicitamente para reparar integração |
| Este kit | Decidir rota, organizar um corte, reconciliar evidência e escopo | Criar owner, API ou camada de execução nova |

## Reaproveitamento vs novas skills

| Capacitação | Fonte prioritária | Nova coordenação |
| --- | --- | --- |
| Baseline, dependências e owner | `immersive-ecosystem`; package-general | `$framework-next-cut` usa os resultados |
| Auditoria arquitetural | `immersive-framework-architecture-audit` e, se aplicável, core-architecture | `$framework-next-cut` ordena consequências |
| Implementação | `immersive-framework-package-implementation` | `$framework-evolve` delimita fluxo e gates |
| QA certificação | `qa-certification-design`, `qa-certification-implementation`, `qa-certification-review` | `$framework-evolve` roteia, `$framework-closeout` reconcilia |
| ADRs/contratos/semver | IF-GOV-001, IF-ADR-047, ADRs owner | Todas consultam; nenhuma inventa nova autoridade |
| Evidência/release | Tracker, package.json, pipeline de release, QA | `$framework-closeout` produz um parecer delimitado |

## O que NÃO importar do Codex-Game-Studios

- Hierarquia de 49 agentes como pré-requisito ou delegação artificial.
- Formato GDD/stories como requisito para evolução de um package reusable.
- Regra universal de zero alocações/GC sem medição.
- Unity API de uma linha de versão diferente da instalada.
- Menus de ferramentas Unity como mecanismo obrigatório de authoring ou validação.
- Infra de QA nova quando um teste de package/QA existente resolver a lacuna.
