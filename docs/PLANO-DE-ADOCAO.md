# Plano de adoção por gates — v0.1.2

## Gate A — auditoria de fonte e descoberta (PENDENTE)

- Resolver roots reais de skills, sem hardcode de home e sem presumir instalação; registrar fontes e limitações.
- Auditar as **três skills a partir da fonte do kit** (checkout ou ZIP) antes de instalar.
- Procurar as cinco skills especializadas do ecossistema nas roots acessíveis. Referências do PEGA demonstram nomes de skills, não instalação nem conteúdo atual.
- Verificar conflitos normativos com os ADRs e governança atuais. Caso as globais não estejam disponíveis, declarar a comparação com elas `NOT ASSESSED` sem inventar duplicação.
- **Gate de source review:** aprovação somente das instruções efetivamente lidas, independente do gate de instalação.

## Gate B — instalação e descoberta no Codex (PENDENTE)

- Conferir roots suportadas pelo cliente Codex instalado e colisões de nomes. Não sobrescrever skills existentes.
- Com autorização, instalar os três links simbólicos com o instalador do README mantendo a fonte versionada fora do Framework.
- Reiniciar/recarregar Codex conforme o cliente efetivo; verificar descoberta de cada `name`.
- Rodar `$framework-next-cut` em modo read-only e verificar ausência de writes. A existência do arquivo no disco não é prova de descoberta.

## Gate C — diagnóstico de ambiente QA independente (PENDENTE)

- Verificar remote real do QAFramework e resolver discrepância eventual `rinnocenti/IMmersiveFramework` vs `rinnocenti/QAFramework`.
- Conferir se `manifest.json`/`packages-lock.json` resolvem o source pretendido (`C:` vs `D:`), antes de atribuir novos testes ao Framework auditado.
- Corrigir somente em corte específico autorizado; não editar lock à mão. Este gate não bloqueia revisão das skills por fonte.

## Gate D — ensaio seguro da implementação (PENDENTE)

- Ensaiar `$framework-evolve` com uma tarefa diagnóstica sem writes; após revisão, com alteração trivial explicitamente autorizada em repositório owner.
- Verificar ADR quando houver mudança de boundary e ausência de novo ADR para fix localizado.
- Não criar menus, runners, managers ou infraestrutura de QA sem evidência.

## Gate E — closeout e promoção (PENDENTE)

- Rodar `$framework-closeout` em corte real, distinguindo implementado/testado/integrado/validado, SHA e proveniência.
- Atualizar instruções de skills apenas após evidências. Publicação da versão 1.0 do kit requer autorização própria.
