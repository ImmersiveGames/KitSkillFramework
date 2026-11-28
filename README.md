# Framework Evolution Kit

Kit de trabalho do Immersive Framework para Codex. Versão atual: `0.2.0`. A versão inclui as skills de instalação, diagnóstico e composição mínima de Player.

## Escolha a entrada pelo objetivo

| Quero… | Skill | Escrita |
|---|---|---|
| Diagnosticar a instalação do Framework ou instalar via OpenUPM até o primeiro boot | [$immersive-framework-install](skills/immersive-framework-install/SKILL.md) | Projeto Unity consumidor |
| Criar um Player local mínimo | [$immersive-framework-player](skills/immersive-framework-player/SKILL.md) | Projeto Unity consumidor |
| Usar as APIs e o authoring do Framework em PEGA ou outro jogo | [$immersive-ecosystem](skills/immersive-ecosystem/SKILL.md) | Apenas no jogo proprietário e no escopo autorizado |
| Conduzir auditoria, plano e um corte até fechamento | [`$framework-improvement`](skills/framework-improvement/SKILL.md) | Somente no corte autorizado |
| Entender se o desenho do runtime tem problemas | [`$framework-architecture-review`](skills/framework-architecture-review/SKILL.md) | Somente leitura |
| Escolher a próxima melhoria | [`$framework-next-cut`](skills/framework-next-cut/SKILL.md) | Somente leitura |
| Executar um corte já autorizado | [`$framework-evolve`](skills/framework-evolve/SKILL.md) | Apenas no checkout proprietário e no escopo autorizado |
| Avaliar se uma entrega pode ser encerrada | [`$framework-closeout`](skills/framework-closeout/SKILL.md) | Somente leitura por padrão |

Para **usar** o Framework em um jogo, comece com **$immersive-ecosystem**. Ela orienta a escolha da API pública da versão resolvida pelo jogo, bootstrap, cenas, Player e logging. Para **evoluir** o Framework, use as entradas de evolução da tabela. As duas frentes compartilham o [roteamento e a resolução de packages](skills/framework-improvement/references/owner-package-resolution.md), sem trocar o pacote do jogo automaticamente.

Para condução de ponta a ponta, comece com **`$framework-improvement`**. Ele coordena auditoria, plano, verificação, implementação autorizada, testes e fechamento de um corte. Para uma auditoria avulsa, use a entrada estrutural. Ela parte do código e examina SOLID, coesão, modularidade, dependências, ownership e lifetime. ADRs dão contexto quando relevantes. O parecer pode demonstrar um problema mesmo sem ADR aplicável e pode questionar uma decisão existente.

Use a priorização quando houver alternativas a comparar. Um corte já escolhido pode ir diretamente para implementação após autorização. Cada implementação começa em uma branch própria. A branch principal só recebe a integração autorizada depois que os testes exigidos passarem. A implementação executa os testes aplicáveis em uma versão do Unity por padrão, conforme a [referência de testes](skills/framework-evolve/references/unity-test-cli.md). O fechamento consulta o [contrato de entrega](skills/framework-closeout/references/delivery-evidence.md) e, quando houver API de consumidor afetada, a [referência de maturidade](skills/framework-closeout/references/contract-maturity.md). Use as skills do QAFramework para certificação especializada quando ela estiver no escopo.

**Builds exigem ordem expressa do usuário.** A autorização de testes permite o Test Runner dentro do Editor, com a compilação normal de scripts. Uma prova que dependa de gerar build fica pendente até a ordem expressa.

## Instalar no Codex

Os arquivos originais ficam em [skills/](skills/). O instalador cria links simbólicos na root de descoberta do usuário. O [ADR de distribuição](docs/ADR-001-KIT-INDEPENDENTE.md) registra a decisão proposta. [Documentação do Codex sobre descoberta](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)

No PowerShell, a partir da raiz do kit:

```powershell
python -B scripts/install.py --root "$HOME/.agents/skills" --check
python -B scripts/install.py --root "$HOME/.agents/skills"
```

O primeiro comando verifica destinos sem gravar. O segundo preserva links corretos e recusa colisões. Se o Windows retornar `WinError 1314`, use um PowerShell elevado. Após instalar, confirme os nomes no seletor de skills do Codex. Abra nova sessão se a lista não atualizar.

## Exemplo de primeiro uso

> `$framework-improvement` Audite a estrutura do runtime de Controlled Stop. Liste um plano de ação priorizado e detalhe como verificar o primeiro corte. Nesta sessão, encerre após o plano, somente leitura.

Para investigar o desenho sem priorizar um plano mais amplo:

> `$framework-architecture-review` Audite a arquitetura do runtime de Controlled Stop, do pedido de shutdown ao retry. Procure problemas concretos de coesão, modularidade, dependências e ownership. Cite código e impacto, recomende um corte mínimo se houver um problema demonstrado e encerre em modo somente leitura.

## Manutenção

- `skills/` contém as entradas e as referências operacionais usadas pelas skills.
- `docs/` guarda o ADR do kit. [Histórico da adoção](docs/archive/) preserva as auditorias e o plano inicial.
- `scripts/` e `tests/` cobrem instalação e validação da estrutura. Os checks estáticos não executam Unity ou simulam o comportamento de uma skill no Codex.

```powershell
python -B scripts/validate.py
python -B -m unittest discover -s tests -v
```
