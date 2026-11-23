# Auditoria inicial das capacidades — 2026-11-23

**Natureza:** auditoria documental/boundary; não é auditoria do código fonte de todas as skills globais nem execução de testes.\
**Estado:** PARCIAL, com limites de acesso explícitos.

## Escopo examinado

| Fonte | Evidência acessada | Resultado |
| --- | --- | --- |
| [Codex-Game-Studios](https://github.com/ScrabyQ/Codex-Game-Studios) | README; `architecture-review`, `code-review`, `architecture-decision`, `adopt`, `tech-debt`; rules `engine-code` e `test-standards`; referência Unity | Coordenação e revisão úteis; arquitetura-review é GDD-first; hard rules exigem adaptação antes de uso no Framework |
| [Immersive Framework](https://github.com/ImmersiveGames/com.immersive.framework) | README; `package.json`; Architecture README; IF-ADR-001; IF-GOV-001; IF-ADR-047; Public-API; tracker | Já existe governança formal de owners, lifecycle, maturidade por contrato, SemVer, evidência e planos |
| [QAFramework](https://github.com/rinnocenti/QAFramework) | ADR-001 e as três skills `qa-certification-design`, `-implementation`, `-review` | Cobertura especializada de desenho/implementação/revisão de certificação em runtime real; evitar duplicação |
| [PEGA](https://github.com/ImmersiveGames/PEGA/blob/main/AGENTS.md) | AGENTS.md e `pega-production-governance/SKILL.md` | Referenciam as quatro skills globais `immersive-framework-*` e `immersive-ecosystem` para roteamento de tarefas |
| Skills globais do ambiente local | Conteúdo das skills não estava acessível nos repos consultados nem como arquivo deste chat | **NOT ASSESSED**: conteúdo, cobertura, conflitos e versão efetiva |
| Execução Unity/Codex das novas skills | Não realizada | **NOT ASSESSED**: descoberta, invocação real e eficácia de revisão |

## Capacidades já atendidas — não duplicar

- **Ownership e roteamento multi-repo:** skill `immersive-ecosystem` é referenciada como pré-requisito. Confirmar implementação local antes de consolidar.
- **Auditoria arquitetural e implementação do package:** quatro skills específicas do Framework são referenciadas no PEGA, mas precisam ser lidas antes de detalhar cobertura.
- **QA real:** as três skills QAFramework cobrem design, implementação e revisão de cenários a partir de contratos públicos, preflight e cleanup.
- **Governança:** IF-GOV-001 e IF-ADR-047 já definem maturidade, estabilidade, compatibilidade, evidência proporcionada e política de release.
- **Documentação/versionamento:** `Documentation~/API/Public-API.md`, guias de uso, ADRs, planos e tracker já têm autoridades distintas.

## Ajustes necessários no uso do Codex-Game-Studios

1. `architecture-review` tem como foco principal rastrear GDD → ADR → story → teste: útil em jogo, insuficiente como auditoria central de library/package framework.
2. `engine-code.md` prescreve zero alocações nos hot paths: para o Framework, tratar como indicador de investigação, não reprovação automática sem profiling.
3. `docs/engine-reference/unity/VERSION.md` está em Unity 6.3 LTS, enquanto o package do Framework declara Unity 6000.5.0f1. Resolver APIs pelo editor/package efetivo.
4. `adopt` verifica conformidade de artefatos com o template CGS; não deve migrar documentação canônica do Framework para formatos GDD/produção do CGS.
5. O CGS separa `NOT ASSESSED` de PASS quando faltam dados — princípio aproveitável.

## Lacunas observáveis nesta auditoria

**Não afirmamos que as skills locais carecem das capacidades abaixo.** Foram identificadas somente como partes que o kit proposto deve *orquestrar*, caso ainda não sejam cobertas:

- Seleção objetiva do próximo corte de engenharia a partir de tracker + código + risco + dependências.
- Um fluxo único que ligue diagnóstico, decisão, alteração autorizada, QA e atualização da documentação sem duplicar seu owner.
- Revisão de fechamento que mantenha separados: código implementado, teste executado, integração observada, certificação validada e artefato distribuído.

## Recomendação

Criar **três** skills de coordenação, sem runtime/código Unity e sem copiar as skills especializadas existentes. Antes de promover o kit para v1, ler as quatro skills globais do Framework e `immersive-ecosystem`, conferir conflitos e testar descoberta real no Codex. Se uma skill existente já implementar a mesma responsabilidade, **eliminar/mesclar a duplicata**, não criar manutenção paralela.

## Primeiro corte recomendado para exercitar o kit

**Verificar a proveniência do release 1.2.0 frente aos testes e ao consumidor do artefato publicado**. O tracker registra publicação assinada e correspondência do tarball OpenUPM; também distingue resultados de QA ligados a outro baseline e validação manual contra package local. A instalação de `1.2.0` pelo registry num consumidor não havia sido verificada no registro de 15/11/2026. Reexaminar o estado atual antes de transformar essa observação em tarefa aberta.

Isso é um exemplo de corte para `$framework-next-cut`, não uma obrigação nem um defeito funcional comprovado.
