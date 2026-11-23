# Framework Evolution Kit

**Versão:** `0.1.2` — kit inicial de coordenação para OpenAI Codex\
**Alvo:** Immersive Framework (`com.immersive.framework`), packages técnicos e consumidores de certificação\
**Data de referência da auditoria:** 2026-11-23

## Objetivo

Conduzir evolução sustentada de um framework Unity sem criar um segundo sistema de autoridade, auditoria ou QA. Este kit adiciona **três skills de coordenação**; reutiliza as skills especializadas do ecossistema quando instaladas e respeita a autoridade dos ADRs, da governança, do tracker e do código real.

Não é um fork de Codex-Game-Studios. Não copia suas 74 skills, não altera a arquitetura do Runtime e não introduz dependências Unity.

## Skills

| Skill | Uso | Escrita |
| --- | --- | --- |
| `$framework-next-cut` | Reconciliar estado atual e propor o próximo incremento prioritário | Não |
| `$framework-evolve` | Executar uma alteração autorizada com preflight, decisão, implementação e verificação | Só no repositório proprietário e no escopo autorizado |
| `$framework-closeout` | Verificar evidências, contrato, documentação e prontidão de entrega | Não por padrão; fechamento documental somente se explicitamente solicitado |

As skills existentes `immersive-ecosystem`, `immersive-framework-package-general`, `immersive-framework-architecture-audit`, `immersive-framework-package-implementation`, `immersive-framework-core-architecture` **não são copiadas nem substituídas** por este kit. A presença delas foi referenciada em repositórios consumidores, mas o conteúdo local precisa de auditoria antes de declarar cobertura consolidada.

## Fontes de verdade

1. **Código/instalação efetiva:** `package.json`, `manifest.json`, `packages-lock.json`, `.asmdef`, API pública e implementações; registrar SHA/ref/branch quando relevante.
2. **Decisões:** `Documentation~/Architecture/ADRs/` e `Governance/IF-GOV-001-...` — ler status e escopo, não inferir vigência de propostas.
3. **Status/evidência:** `Documentation~/Architecture/Tracking/IF-TRACK-Framework.md` — tracker mutável é referência de progresso, não prova de execução por si só.
4. **Contratos para consumidores:** `Documentation~/API/Public-API.md` e `Documentation~/Guides/`.
5. **QA:** `rinnocenti/QAFramework`, seus skills de certificação e `Documentation~/ADR-001-QA-Framework-Certification-Architecture.md`.
6. **Consumo real:** jogos consumidores como `ImmersiveGames/planet-devourer` ou PEGA, conforme versão efetivamente resolvida.

## Instalação local

A fonte de cada skill fica em [skills](skills/). O
[ADR-001 Proposed](docs/ADR-001-KIT-INDEPENDENTE.md) registra a organização.
A [documentação oficial](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)
documenta a root de usuário e a descoberta por links simbólicos.

Confirme a root do cliente e execute, a partir deste repositório, em PowerShell:

    python -B scripts/install.py --root "$HOME/.agents/skills" --check
    python -B scripts/install.py --root "$HOME/.agents/skills"

O instalador verifica os três destinos antes de criar links e recusa colisões.
Links simbólicos exigem a permissão correspondente no Windows.

## Ensaios no Codex

Abra uma nova sessão se a lista de Skills não atualizar. Na lateral, abra
Skills e confirme os três nomes. Selecione cada skill pelo seletor e envie:

- framework-next-cut — Priorize um corte após a 1.2.0. Somente leitura.
- framework-evolve — Diagnostique um defeito de lifecycle e indique o ADR aceito aplicável. Somente leitura, encerre após o diagnóstico.
- framework-closeout — Revise o registro de release 1.2.0 e separe execução de relato manual. Somente leitura.

Registre a seleção efetiva e compare o status Git antes e depois de cada
ensaio. Mantenha descoberta e comportamento pendentes até obter essas provas.

## Governança da entrega

- O dono de cada mudança é o repositório que mantém o contrato; não usar o workspace aberto como sinal de ownership.
- Um plano ou ADR aceito não autoriza qualquer implementação futura fora do escopo solicitado.
- Defeito de consumidor não autoriza alterar o Framework para acomodar um caller incorreto.
- Novos serviços, registries, buses ou managers precisam de necessidade demonstrada, não de preferência do kit.
- Classificar `Stable`, `Experimental`, `Internal` e demais maturidades segundo IF-GOV-001, sem promover automaticamente contratos pelo número de versão do package.
- Release não é sinônimo de certificação: exigir evidências proporcionais ao risco e rastreáveis ao artefato.

## Limitações

As cinco skills especializadas do Framework não foram encontradas nas roots
inspecionadas. Sua cobertura permanece NOT ASSESSED. As três skills de QA
continuam no checkout proprietário.

Pendências externas ao kit: resolução C: versus D: nos consumidores,
Unity 6000.6.9f1 no PEGA versus 6000.5.0f1 no QAFramework, e identidade
do remote QAFramework (rinnocenti/IMmersiveFramework no checkout verificado).

## Documentos

- [Auditoria inicial](docs/AUDITORIA-INICIAL.md)
- [Mapa de responsabilidades e dependências](docs/MAPA-DE-CAPACIDADES.md)
- [Contrato de entrega](docs/CONTRATO-DE-ENTREGA.md)
- [Plano de adoção](docs/PLANO-DE-ADOCAO.md)
- [Prompt para auditar as skills locais no Codex](docs/PROMPT-AUDITORIA-LOCAL.md)

## Validação

```sh
python -B scripts/validate.py
python -B -m unittest discover -s tests -v
```
