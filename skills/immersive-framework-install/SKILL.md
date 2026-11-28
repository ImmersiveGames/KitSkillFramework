---
name: immersive-framework-install
description: "Diagnostica instalações existentes do Immersive Framework em projetos Unity instala o pacote via OpenUPM e configura a composição mínima, incluindo Game Application e Logging Config, até o primeiro boot."
---

# Instalar o Immersive Framework via OpenUPM

Use para preparar um projeto Unity consumidor desde a instalação até o primeiro boot. Para integrar funcionalidades em um projeto já instalado, use `immersive-ecosystem`.

## Diagnosticar instalação

Use este modo quando pedirem para conferir uma instalação existente ou suspeitarem de instalação incompleta. Comece em somente leitura. Identifique a versão do Unity em `ProjectSettings/ProjectVersion.txt` e examine `Packages/manifest.json`, `Packages/packages-lock.json` e a origem efetiva do pacote. Para uma origem local, leia o `package.json` do caminho referenciado e informe se o checkout tem alterações locais. Para pacotes de registro, confira o registro, a versão e os metadados da cópia resolvida pelo Unity. Verifique também as dependências transitivas relevantes e o mínimo do Editor declarado pela versão efetiva.

Classifique a resolução do Framework com base na evidência:

| Estado | Evidência |
| --- | --- |
| Ausente | Nenhuma declaração, entrada no lockfile ou pacote efetivo identificado. |
| Declarado, resolução não confirmada | Existe declaração, mas falta lockfile ou evidência do pacote efetivo. Se houver referência quebrada ou falha registrada pelo UPM, cite o erro. |
| Divergente | A origem ou versão efetiva contradiz a declaração ou o lockfile. Inclua substituições por pacote embedded e entradas obsoletas quando observadas. |
| Resolvido | A declaração, o lockfile e os metadados do pacote efetivo são coerentes. |

Registre em separado o estado das dependências, a compilação, os validadores da composição e o boot em Play Mode. Use logs existentes somente quando corresponderem à versão, origem e estado atual do projeto. Sem evidência correspondente, marque a etapa como não verificada. Uma resolução coerente não confirma compilação ou boot.

Para um diagnóstico, encerre com o estado, as evidências e a menor ação que trataria cada problema. Execute Unity ou corrija arquivos quando isso fizer parte do pedido. Se houver pedido de reparo, preserve a origem existente quando ela atender ao objetivo. Trocar Git, arquivo local ou embedded por OpenUPM é migração e exige escopo que inclua a troca. Se o pacote estiver ausente e a instalação tiver sido solicitada, siga o fluxo abaixo desde a resolução. Se já estiver resolvido e a instalação ou complementação tiver sido solicitada, avance para a etapa 3.

## 1. Identificar o projeto e a versão compatível

- Localize o projeto consumidor pelo conjunto `Assets/`, `Packages/manifest.json` e `ProjectSettings/ProjectVersion.txt`. Leia o manifest e o lockfile, se existir. Preserve os registros e dependências existentes.
- Consulte a seção Installation e os requisitos da release no README oficial de `com.immersive.framework`. Confirme que a versão está publicada no OpenUPM e suporta o editor do projeto. Respeite uma versão solicitada. Sem versão solicitada, escolha uma release Stable compatível. Compare numericamente a versão do editor com o mínimo declarado pela release (campos unity e unityRelease nos metadados do pacote). O mínimo é inclusivo e aceita séries posteriores. Por exemplo, Unity 6000.6.10f1 atende ao mínimo 6000.5.0f1 do Framework 1.2.0. Uma série posterior pode prosseguir para resolução, compilação e boot. Registre a compatibilidade observada nesses passos. Se o editor estiver abaixo do mínimo ou não houver uma release publicada confirmada, informe o impedimento antes de editar.
- Se o Framework já estiver resolvido via Git, pacote local, embedded ou outro registro, trate uma troca de origem como migração. Se já estiver instalado via OpenUPM, reutilize a versão existente para o bootstrap quando compatível.

## 2. Instalar e conferir a resolução

- No manifest existente, configure o registro `https://package.openupm.com` com o escopo `com.immersive`. Reutilize o registro se já estiver presente e preserve seus outros escopos. Identifique conflitos com outras origens antes de alterar a resolução.
- Adicione `com.immersive.framework` como dependência direta com a versão escolhida. Deixe o Unity resolver as dependências transitivas declaradas pelo pacote. Preserve as dependências diretas já existentes e investigue eventuais conflitos de versão ou origem.
- Use o Unity Package Manager para resolver os pacotes e gerar ou atualizar `Packages/packages-lock.json`. Nunca edite o lockfile à mão. Confira no lockfile e nos diretórios efetivos do Unity a origem e a versão do Framework e das dependências Immersive relevantes. Se a resolução falhar ou o conteúdo efetivo divergir, investigue antes de usar APIs.

## 3. Instalar ou completar a composição mínima

Se a tarefa for instalar ou completar o Framework mínimo, execute esta etapa mesmo quando o pacote já estiver resolvido. Preserve a origem e a versão atuais se forem adequadas ao projeto. Aplique o [perfil mínimo de composição](references/minimum-composition.md) para inventariar, criar, vincular e validar os itens exigidos.

- Nas Project Settings do Framework da versão efetiva, inspecione a Game Application ativa e o Logging Config atribuído. Confirme os nomes e a autoridade no Editor ou na documentação do pacote resolvido.
- Reutilize a Game Application e o Logging Config válidos que o projeto já possui. Crie somente o que faltar usando as ferramentas oficiais de authoring, como Create Game Application e Create Logging Config quando disponíveis, e confirme que as referências foram persistidas nas configurações do Framework. Preserve as opções de logging existentes.
- Use os assets e cenas existentes para o restante da composição. Complete apenas os itens exigidos pelo caminho mínimo da versão efetiva, incluindo Startup Route, cena primária, Persistent Content e sua entrada no Build Profile quando aplicáveis. Se houver mais de um candidato válido e a intenção do projeto não estiver clara, identifique a ambiguidade antes de trocar a referência ativa.
- Pela CLI, use o Unity Editor conforme as permissões do projeto e as ferramentas disponíveis. Quando não puder autorar ou validar pelo Editor, reporte os itens faltantes e a ação correspondente. Não improvise GUIDs, campos ou YAML serializado.

- Leia `Documentation~/README.md` e `Documentation~/Guides/Getting-Started.md` do Framework resolvido. Consulte o guia de fluxo e os validadores da mesma versão para confirmar os requisitos da composição mínima.
- Antes de criar ou mover assets, identifique a aplicação existente, a cena de entrada do Build Profile ativo, os hosts já presentes e as referências para Persistent Content, Startup Route e Startup Activity, quando aplicáveis. Confirme no código ou nas ferramentas da versão instalada quem inicia e encerra cada lifecycle usado, da aplicação até Session, Route e Activity. Reutilize os pontos de entrada e mantenha a autoria do jogo em `Assets/`, fora do pacote resolvido.
- Aplique os passos e validadores da versão instalada. Reutilize a composição existente quando válida. Não introduza outro bootstrap ou autoridade de lifecycle via callbacks Unity. Adicione Player, Input e Camera somente quando exigidos pelo caminho mínimo dessa versão ou pelo escopo solicitado.

## 4. Confirmar o primeiro boot

Para executar em batch, siga a seção Verificação pelo CLI do [perfil mínimo](references/minimum-composition.md#verificação-pelo-cli). Registre separadamente a resolução dos pacotes, a compilação sem erros, a validação da composição e o primeiro boot observado em Play Mode. Abra a cena de entrada prevista e confira pelos diagnósticos da versão o estado esperado da aplicação e da Startup Route, incluindo a Activity se configurada. Registre o primeiro erro que bloqueia o fluxo ou quais etapas ficaram sem evidência se o Unity não puder ser executado.

Com o bootstrap confirmado, use `immersive-ecosystem` para organizar a integração das funcionalidades do jogo.
