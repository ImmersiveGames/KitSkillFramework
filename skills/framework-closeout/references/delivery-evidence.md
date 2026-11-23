# Contrato de uma entrega de engenharia

Preencher no relatório de cada incremento. Não é um formulário obrigatório armazenado em novo sistema; os dados podem constar da resposta ou PR.

**Escopo** — repositório owner, base SHA, branch, arquivos, problema, fonte, exclusões.

**Arquitetura** — owner/lifetime/writers; boundary e dependências; ADR aceito ou justificativa para não criar; API maturity; compatibilidade/serialização.

**Implementação** — diff conferido; comportamento entregue; riscos e rollback.

**Evidências** — aplique IF-GOV-001 §8. Registre propriedade, resultado, origem
e proveniência disponíveis. Diferencie inspeção estática, teste escrito, execução
automatizada, execução manual direta e resultado reportado. Declare campos
desconhecidos ou não verificados. Preserve evidência manual sem SHA como manual.
SHA, log e recibo são obrigatórios quando o gate específico exigir. Nesse caso,
mantenha o gate pendente enquanto faltar a prova requerida.

**Quatro dimensões independentes:**

| Dimensão | Estado permitido | Prova |
| --- | --- | --- |
| Implementado | YES / NO / NOT ASSESSED | arquivos e diff observados |
| Testado | PASS / FAIL / BLOCKED / NOT ASSESSED | execução e resultado no ambiente certo |
| Integrado | PASS / FAIL / BLOCKED / NOT ASSESSED | consumer efetivo e confirmação de contrato |
| Validado | PASS / CONCERNS / FAIL / NOT ASSESSED | cobertura suficiente de critérios/gates |

**Distribuição, quando aplicável** — tag, versão, origem/manifest/lock, .tgz, OpenUPM, hash e mesma revisão. Publicação pode estar concluída enquanto validação de consumidor segue pendente.

**Fechamento** — decisões, blockers, riscos aceitos explicitamente, documentação a atualizar, próximo passo único e owner da pendência.
