# Auditoria de descoberta e compatibilidade — Framework Evolution Kit v0.1.2

**Modo obrigatório: somente leitura.** Não instale, mova, sobrescreva, crie, edite, faça commit, execute Unity ou altere manifests nesta etapa.

## Objetivo

Reconhecer as skills **efetivamente disponíveis** para o Codex no ambiente atual e avaliar as três novas skills do Framework Evolution Kit **a partir de sua fonte**, mesmo que ainda não estejam instaladas. A ausência em um caminho pré-suposto não prova ausência na máquina nem inadequação do kit.

## 1. Resolver ambiente e fontes antes de classificar

1. Registre o diretório de trabalho, o usuário/sessão, `$HOME`, `$env:USERPROFILE` (Windows), `$env:CODEX_HOME` (quando definido), a raiz real do checkout e os `git remote -v` / HEAD dos repositórios envolvidos. Não utilize `C:\Users\renat` como caminho obrigatório. Não infira owner do diretório onde o Codex foi aberto.
2. Verifique, **sem varrer discos inteiros**, as roots plausíveis e acessíveis de skills: `$HOME/.agents/skills`, `$HOME/.codex/skills`, `$env:CODEX_HOME/skills` quando definido, `.agents/skills` e `.codex/skills` na raiz dos checkouts relevantes, e outras roots **explicitamente configuradas**. Diferencie `ROOT ABSENT`, `SKILL ABSENT AT ROOT`, `FOUND`, `INACCESSIBLE` e `NOT INSPECTED`.
3. Localize a fonte do kit v0.1.2 no diretório extraído indicado pelo usuário ou no checkout independente, se presente. Para auditar uma versão histórica recebida em ZIP, examine seu índice e conteúdo sem instalar; caso não esteja, registre `SOURCE KIT NOT AVAILABLE`. **Não exija que `framework-next-cut`, `framework-evolve` e `framework-closeout` já existam na pasta global.** Inspecione, quando disponíveis, os arquivos `skills/<nome>/SKILL.md` da **fonte**.
4. Procure `immersive-ecosystem`, `immersive-framework-package-general`, `immersive-framework-architecture-audit`, `immersive-framework-package-implementation` e `immersive-framework-core-architecture` somente nas roots existentes e acessíveis. O fato de serem mencionadas no PEGA não equivale a instalação nem prova de conteúdo. Se a instalação não for encontrada, marque as capacidades dessas skills `NOT ASSESSED` e avalie o kit por suas próprias declarações e fontes normativas verificadas.
5. Registre para cada skill encontrada: fonte/raiz, caminho, hash ou commit quando disponível, frontmatter `name`/`description`, gatilho, responsabilidade, restrição de escrita e evidências de linha. Se há duplicatas em roots distintas, indique precedência apenas quando demonstrada pela versão do cliente/ambiente; caso contrário, `NOT ASSESSED`.

## 2. Resolver as autoridades reais do produto

- Proprietário Framework: confirmar remote, branch, SHA e `package.json` no checkout `ImmersiveGames/com.immersive.framework`, não em cache ou pasta presumida.
- Ler `Documentation~/Architecture/README.md`, `Governance/IF-GOV-001-API-MATURITY-AND-VALIDATION-GOVERNANCE.md`, `Tracking/IF-TRACK-Framework.md`, `Documentation~/API/Public-API.md` e ADRs **relevantes ao escopo**. Verificar fatos e status atual no código/tracker; separar decisões aceitas, planos ativos, histórico e evidência de execução.
- QAFramework: registrar `git remote -v` e o caminho exato do checkout. Se o remote local for `rinnocenti/IMmersiveFramework` enquanto o repositório esperado for `rinnocenti/QAFramework`, classificar como discrepância a investigar, **não assumir equivalência ou mudar o remote**. Ler `Documentation~/ADR-001-QA-Framework-Certification-Architecture.md` e skills de QA no checkout efetivo.
- Em `Packages/manifest.json` e `Packages/packages-lock.json` do QA, registrar a fonte exata `file:`. Se indicarem `C:/Projetos/...` enquanto a fonte examinada estiver em `D:/Projetos/...`, classificar risco de resolução/proveniência, **não corrigir automaticamente** e não certificar teste contra o checkout em D:.
- Baseline Unity efetivo: `6000.5.0f1` conforme package e projeto, salvo evidência mais recente no ambiente. Referências genéricas de Unity 6.3 LTS não substituem essa linha.

## 3. Comparar capacidades (sem obrigatoriedade de oito skills instaladas)

Compare detecção do owner, package resolution, arquitetura, ADR, escopo de implementação, compatibilidade Stable/Experimental e serialização, Package/NUnit, QAFramework, consumidor real, evidência por SHA, documentação e release.

Para cada capacidade, produza as colunas: **autoridade normativa**, **skill efetiva encontrada**, **skill proposta do kit**, **sobreposição/conflito demonstrado**, **cobertura comprovada** (`EXISTENTE / PARCIAL / AUSENTE / NOT ASSESSED`), **evidência**. Uma mesma skill pode auxiliar outra; não exija uma skill owner nomeada quando sua existência não foi provada. Não transforme inexistência de instalação em falha de design.

Observe especialmente: owner/single-writer/lifetime, dependency direction, nenhum singleton/service locator, ADR antes de mudar boundaries públicas, migração e SemVer dos contratos Stable, QA só via APIs públicas, testes realmente executados vs escritos vs manuais, ausência de infraestrutura/menus de QA por padrão, performance somente com profiling e autorização explícita para writes/releases.

## 4. Entrega

1. **Inventário factual** de roots e skills: encontrada na instalação / encontrada somente na fonte ZIP / ausente nas roots inspecionadas / inacessível.
2. Matriz de comparação com evidência de linhas e conflitos concretos, não suposições.
3. Achados do **kit** separados de achados do **Framework/QA ambiente**; priorizar por impacto.
4. Até três mudanças mínimas propostas com owner do arquivo, risco, prova esperada e sem execução.
5. Gates independentes:
   - **Source review:** o kit pode ser avaliado por sua fonte? `GO / NO-GO / NOT ASSESSED`.
   - **Installation:** há segurança para instalar sem colisões? `GO / NO-GO / NOT ASSESSED`.
   - **Codex discovery:** reconhecimento real das skills no cliente? `PASS / FAIL / NOT EXECUTED`.
   - **Workflow validation:** execução diagnóstica read-only e comportamento no Codex? `PASS / FAIL / NOT EXECUTED`.

**Não emita `NO-GO` geral simplesmente porque as três skills novas ainda não foram instaladas.** Se a fonte do kit for inacessível, informe especificamente essa limitação. Não leia, imprima nem solicite segredos.
