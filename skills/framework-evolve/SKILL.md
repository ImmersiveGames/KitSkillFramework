---
name: framework-evolve
description: "Conduz um incremento autorizado do Immersive Framework desde o diagnóstico até implementação e handoff de QA, respeitando ADRs, contratos públicos e owner."
---

# Framework Evolve — evolução controlada

## Quando usar

Ao receber uma solicitação concreta de corrigir, evoluir ou refatorar um domínio do Framework. Não usar como licença para alterações amplas ou releases automáticos.

Se o pedido for diagnóstico, revisão ou ensaio read-only, faça somente a
inspeção permitida, informe os gates aplicáveis e encerre sem escrita.
Isso inclui ADR, código, tracker, plano, branch e alterações de configuração.

## 1. Descobrir a realidade

- Resolver o owner e baseline do repositório. Inspecionar status Git/branch/HEAD e preservar alterações existentes; não sobrescrever trabalho não relacionado.
- Inspecionar pacote Unity `package.json`, dependências técnicas, asmdefs, contratos afetados, testes e consumidores relevantes.
- Consultar o SDK/documentação da **versão Unity efetiva**; não tomar o pin 6.3 LTS do Codex-Game-Studios como fonte para um package `6000.5.0f1`.
- Reutilizar skills existentes `immersive-ecosystem` e `immersive-framework-package-general` quando disponíveis; para arquitetura, `immersive-framework-architecture-audit` e `immersive-framework-core-architecture` conforme escopo. A ausência deve ser relatada; não atribuir verificações a skills não executadas.
- Ler `IF-GOV-001`, tracker, Public-API e ADR(s) owner antes de propor modificação relevante.

## 2. Classificar a mudança

Identificar: defeito localizado, refatoração behavior-preserving, extensão Experimental, extensão Stable, quebra Stable ou mudança arquitetural transversal. Determinar um owner principal do estado, lifetime, writers, gates e direção de dependência.

Reutilize o ADR aceito quando ele cobrir a mudança, inclusive em corte
arquitetural. Para mudança normativa sem decisão aceita aplicável, proponha
um ADR com contexto, decisão, alternativas, compatibilidade e prova esperada.
Interrompa a implementação até a aprovação aplicável. Em pedido read-only,
descreva o gate no relatório, sem gravar ADR.

Quebra Stable exige decisão explícita aprovada, tratamento de migração e
SemVer conforme IF-GOV-001 e IF-ADR-047. Compare também o esquema serializado
protegido desde 1.1.0. Exija versão major ou exceção explicitamente aprovada.
O aceite da decisão não amplia o escopo de escrita autorizado.

## 3. Delimitar um corte verificável

- Uma hipótese e um risco principal por corte; escopo explícito e exclusões.
- Testes esperados: Edit Mode para domínio isolável; Play Mode/QAFramework para lifecycle, authoring, cross-feature ou runtime real; consumidor para happy path.
- Checar se há teste existente antes de criar fixture ou infraestrutura de QA. Delegar desenho/revisão de cenário às skills `qa-certification-*` no QAFramework, quando aplicáveis.
- Respeitar maturidade por **contrato** de IF-GOV-001 e compatibilidade/semver de IF-ADR-047. Se o corte tocar um contrato de consumidor, consulte a [referência de revisão de maturidade](../framework-closeout/references/contract-maturity.md) antes de alterar atributos ou documentação.

## 4. Implementar apenas escopo autorizado

Antes da primeira alteração, crie uma branch própria para o corte a partir da
revisão de base confirmada no checkout proprietário. Se estiver retomando o
mesmo corte, reutilize a branch dele após confirmar o estado. Preserve
alterações alheias. Se o estado atual impedir o isolamento, reporte o bloqueio.

Mantenha a implementação e os testes na branch do corte. A branch principal
(`master` ou `main`, conforme o repositório) só recebe a integração do corte
depois que todos os testes exigidos passarem sobre a revisão a integrar e
houver autorização para integrar. Teste falho, bloqueado ou pendente mantém o
corte na branch própria. Se a integração mudar o conteúdo verificado, repita
as verificações afetadas antes de atualizar a principal.

Preferir tipos C# comuns para lógica independente de Unity; `MonoBehaviour` somente quando realmente necessário. Composição sobre herança, baixo acoplamento, responsabilidades claras e APIs concretas. No núcleo, proíba singleton implícito, service locator e descoberta global. Evite `FindObjectOfType`, convenções ocultas de hierarquia e novos Managers/Factories/Buses desnecessários.

Alterar o menor conjunto de arquivos coerente com o boundary. Não adicionar tooling de Editor, menu, componente ou contrato público apenas para facilitar QA. Se uma falha estiver no consumidor, editar consumidor na tarefa correspondente; não colocar compatibilidade artificial no Framework.

## 5. Verificar sem exagerar o verdict

Builds são proibidos sem ordem expressa do usuário, inclusive como etapa de teste. Use as verificações dentro do Editor conforme a referência abaixo.

- Realizar as verificações disponíveis: compilação/import, testes e inspeção de chamadas públicas. Para testes Unity autorizados, siga a [referência de execução pela linha de comando](references/unity-test-cli.md) e acompanhe o resultado até o fim. Se a execução estiver bloqueada, registre a causa e a evidência disponível.
- Certificação runtime adversarial pertence ao QAFramework, via contratos públicos e baseline restaurável; happy path pertence ao consumidor. Evidência de manual owner-report permanece distinta de execução ligada ao SHA.
- Registrar regressões, cleanup, evidência e limitações. Não contar `implemented`, `tested`, `integrated` e `validated` como sinônimos.
- Não fazer commit, push, release, migration de Stable data ou update de contratos além do consentimento/escopo aplicável.

## Resultado

Arquivos alterados; contratos impactados; ADR ou justificativa para não criar; resultados e **não executados**; efeito para consumidor; passo de verificação seguinte; próximo gate. Fechar apenas o que foi observado.

Não iniciar outra skill automaticamente por mera recomendação.
