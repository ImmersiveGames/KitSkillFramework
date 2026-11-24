---
name: framework-improvement
description: "Coordena a melhoria estrutural do Immersive Framework: audita o código, lista um plano priorizado e conduz um único corte autorizado até testes e fechamento. Use quando o usuário quiser condução de ponta a ponta."
---

# Coordenação de melhorias do Framework

Conduza o fluxo no mesmo chat. Resolva o checkout proprietário, o escopo, a revisão e as alterações existentes antes de decidir o próximo passo. Use a [referência de roteamento e resolução de packages](references/owner-package-resolution.md), inclusive quando o chat começar em outro repositório. Use as skills abaixo como procedimentos do próprio agente. Passe para a próxima etapa quando o escopo e a evidência permitirem, preservando as decisões e provas já obtidas.

## 1. Encontrar problemas e montar o plano

Use [framework-architecture-review](../framework-architecture-review/SKILL.md) para começar pelo código. Rastreie problemas de SOLID, coesão, modularidade, direção de dependência, ownership e lifetime. Use ADRs como contexto quando relevantes. Registre achados demonstrados com arquivo e linha, consequência e alcance. Identifique hipóteses e áreas sem inspeção.

Use [framework-next-cut](../framework-next-cut/SKILL.md) para ordenar até três ações. Para cada ação, registre o problema, a mudança sugerida, dependências, risco e o que provaria a conclusão. Selecione um único primeiro corte e deixe os demais no plano. Se nenhum problema material estiver demonstrado, encerre com o parecer e as lacunas.

## 2. Verificar o corte antes de escrever

Confirme no código o caminho que o corte corrige, os callers e as garantias que deve preservar. Examine provas e testes existentes. Defina o limite de arquivos, o critério de aceitação e a menor verificação útil. Reproduza uma falha de forma focada antes de alterar o código quando isso for necessário e autorizado.

Em pedido somente leitura, entregue o plano e o gate, sem editar arquivos ou executar Unity. Se a implementação estiver autorizada e o corte couber nessa autorização, continue no mesmo chat. Pare antes de escrever se faltar autorização, se o trabalho precisar sair do escopo ou se uma decisão normativa nova precisar de aprovação conforme [framework-evolve](../framework-evolve/SKILL.md).

## 3. Implementar, testar e fechar um corte

Use [framework-evolve](../framework-evolve/SKILL.md) para criar a branch do corte antes da primeira alteração, implementar a menor mudança coerente e executar os testes aplicáveis. Acompanhe a execução e trate falhas recuperáveis dentro do escopo. Para Unity, siga a referência da skill e use uma única versão compatível por padrão. Preserve logs, resultados e limites da execução. Só planeje a execução de um build quando houver ordem expressa do usuário para aquele build. Se uma prova depender de build sem essa ordem, mantenha a prova pendente.

Use [framework-closeout](../framework-closeout/SKILL.md) para revisar o diff, confrontar a arquitetura entregue com o problema original e conferir o critério de aceitação. Separe implementação, testes, integração e validação. Informe o veredito e a próxima ação do plano. Termine após o primeiro corte, mesmo quando houver outras ações planejadas. Só integre na branch principal após os testes exigidos passarem na revisão a integrar e com autorização aplicável. Commit, push e release também exigem autorização aplicável.
