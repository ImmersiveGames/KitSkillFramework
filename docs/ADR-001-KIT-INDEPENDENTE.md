# ADR-001 — Repositório independente e distribuição local

Status **Proposed** · 2026-11-23

O kit coordena a evolução do Framework. Seu conteúdo proprietário fica em
D:/Projetos/KitSkillFramework/skills. A distribuição proposta usa links
simbólicos na root de usuário documentada pelo Codex. O instalador verifica o
lote inteiro antes de criar links e reverte somente os links que criou.

Copiar pastas criaria versões concorrentes. Manter as skills dentro de um
produto acoplaria sua descoberta a esse checkout. Links exigem suporte do
Windows e mantêm o checkout proprietário como alvo estável.

O KSF-001 autoriza a preparação e o ensaio local dessa distribuição. O status
do ADR permanece Proposed. Mudanças normativas futuras requerem decisão própria.
