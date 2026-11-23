---
name: framework-closeout
description: "Revisa a conclusão de um incremento do Immersive Framework confrontando implementação, testes, integração, documentação, maturidade e distribuição com evidências rastreáveis."
---

# Framework Closeout — prontidão de entrega

## Quando usar

Após um incremento de implementação, correção ou preparação de release. A auditoria é read-only por padrão; atualização documental ou publicação requer solicitação/escopo próprios.

## Evidência mínima

1. Identificar repo, commit, branch e diff exato; verificar se há edits alheios não integrados.
2. Ler ADR aceito ou justificativa de compatibilidade, IF-GOV-001, Public-API e tracker. Não deduzir contrato Stable de release Stable. Se o corte tocar contratos de consumidor, siga a [referência de revisão de maturidade](references/contract-maturity.md).
3. Inspecionar implementação no commit, testes e arquivos `.asmdef`/dependências afetados; procurar APIs inventadas, inversão de dependência, novos owners, vazamentos de lifecycle.
4. Reconciliar resultados NUnit Edit Mode, Unity Play Mode e QAFramework/consumer com a revisão de código/manifest/lock efetivamente testada. Registro manual sem SHA deve continuar descrito como manual.
5. Se houver impacto em consumidor, identificar release-source vs package-local vs versão registry; não alegar validação do `.tgz` com testes realizados contra source local.
6. Para distribuição, checar SemVer, tag, package.json, dependências, changelog, workflow, artefato e gates de OpenUPM — somente se o release estiver no escopo.
7. Evitar exigir novas infraestruturas de QA sem risco descoberto; utilizar `qa-certification-review` quando o owner da prova for QAFramework.

## Veredictos separados

Use o [contrato de entrega](references/delivery-evidence.md) para registrar escopo, provas e pendências do corte.

Relatar sempre quatro dimensões independentes:

| Dimensão | Critério |
| --- | --- |
| Implementado | código existe e foi inspecionado no SHA delimitado |
| Testado | verificações efetivamente executadas com resultado, escopo, ambiente e provenance |
| Integrado | consumidor/cenário real utilizou o contrato correto com evidência declarada |
| Validado | critério de aceitação e riscos/gates da mudança cobertos por evidência suficiente |

Use `PASS`, `FAIL`, `BLOCKED` ou `NOT ASSESSED` com motivo; `CONCERNS` quando houver risco residual conhecido sem falso PASS. Entregar achados por severidade e correção mínima, não refatoração especulativa.

## Saída

Resumo do boundary, tabela de evidências, contratos Stable/Experimental afetados, inconsistências docs/código, blockers, próximos gates, conclusão `READY / NOT READY / CONDITIONAL` apenas para o corte explicitamente examinado. Não publicar sem pedido explícito.
