---
name: framework-next-cut
description: "Prioriza o próximo incremento de engenharia do Immersive Framework a partir de código, ADRs, tracker, riscos e evidências atuais; somente leitura."
---

# Framework Next Cut — selecionar a próxima evolução

## Quando usar

Quando o usuário quer saber qual melhoria fazer agora, identificar pendências, converter dívida em cortes incrementais ou ordenar um backlog técnico do Immersive Framework.

**Esta skill é read-only.** Não escreve ADR, tracker, plano, card, issue, branch nem código.

Para investigar em profundidade um problema de desenho, use os achados de `framework-architecture-review` quando disponíveis. Esta skill prioriza candidatos e identifica o primeiro passo.

## Preflight obrigatório

1. Identificar o repositório proprietário e branch/commit observados. Não presumir que o workspace atual é o owner.
2. Aplicar `immersive-ecosystem` quando instalado, para resolver package, dependências e limites entre repositories. Se indisponível, fazer inspeção factual dos manifests e declarar que a skill não foi aplicada.
3. Ler `Documentation~/Architecture/README.md`, `Documentation~/Architecture/Tracking/IF-TRACK-Framework.md`, os ADRs relevantes, `Documentation~/API/Public-API.md`, `package.json`, `CHANGELOG.md` e os testes/trechos de código pertinentes. Não ler indiscriminadamente todos os ADRs; selecionar pelo domínio.
4. Separar explicitamente a **última evidência** (SHA, execução e origem) do último texto de status. Confirmar fatos conflitantes no código antes de tirar conclusões.
5. Verificar se as skills `immersive-framework-package-general`, `immersive-framework-architecture-audit` e `immersive-framework-core-architecture` estão disponíveis. Se a tarefa exigir seus contratos e eles estiverem disponíveis, reutilizá-los, sem inventar sua execução automática.

## Análise

Para cada candidato relevante, registrar:

- Problema reproduzido, lacuna de observabilidade ou oportunidade de manutenção; citar fonte e boundary.
- Owner do estado e lifetime; contratos e maturidade afetados.
- Dependências entre módulos, assemblies e packages (inclusive direction).
- Efeito potencial em Stable API, serialização, runtime, Editor e consumidores.
- Evidência existente: teste escrito, teste executado, integração manual, erro de compilação, log, provenance; **não confundir presença de arquivo com PASS**.
- Custo e risco qualitativos; impacto para consumidores e chance de regressão.
- A menor mudança coerente com YAGNI que reduza o risco ou entregue valor real.

Não priorizar exclusivamente por `TODO`, tamanho de arquivo, "clean architecture" genérica, stars de repos ou existência de um ADR. Não exigir otimização sem perfil.

## Resultado obrigatório

Entregar no máximo três candidatos ordenados com: impacto, risco, fontes, dependências e critério objetivo de conclusão. Indicar **um único próximo corte recomendado** e seu primeiro passo. Diferenciar fatos verificados, hipóteses e itens `NOT ASSESSED`.

Não executar `$framework-evolve` sem solicitação de implementação.
