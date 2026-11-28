---
name: immersive-framework-player
description: "Cria um Player local mínimo em jogos Unity com Immersive Framework. Escolhe com o usuário entre Scene-Provided, Manager-Provisioned e Manager-Provisioned com Actor Composition."
---

# Criar um Player local mínimo

## Escolher o caminho

Inspecione em somente leitura o Framework resolvido, a Game Application, o Session Profile e a rota ou atividade alvo. Antes de criar assets ou habilitar Player Session, pergunte qual dos três caminhos usar, exceto quando o usuário já tiver escolhido:

- **Scene-Provided** é a recomendação para protótipo ou teste. A cena fornece a ocorrência física, e o Framework cuida da admissão.
- **Manager-Provisioned** é a recomendação para um jogo em desenvolvimento. O Framework provisiona o Host e prepara o Actor no runtime.
- **Manager-Provisioned com Actor Composition** usa a mesma admissão do Manager e acrescenta Base Content Parts ao Actor Profile. Recomende quando o jogo precisar de partes visuais ou módulos reutilizáveis. Confirme disponibilidade e maturidade na versão instalada.

Consulte Player-Usage.md, Actor-Composition-Usage.md e Public-API.md no pacote efetivo. Confirme campos, criadores e validadores no código resolvido. Se faltar o bootstrap do Framework, use immersive-framework-install para completar a base.

## Preparar a base comum

- Configure Player Session na Game Application ativa, Session Profile, Slot Profile e Actor Profile conforme a origem escolhida. Reuse as referências válidas e confirme a preparação requerida pela Activity. Inspecione o modo de admissão antes de definir Join ou associação de dispositivo.
- Use Local Player Host, PlayerInput, Input Gate e Actor Mount conforme o contrato da versão. Configure o Input Actions asset e o mapa exigido. Identifique a declaração canônica do Actor e seu Runtime Host. Quando houver câmera para o Player, confirme o Camera Subject e seu observation transform, a Session Camera Assignment do Slot, o Output e seu rig. O Output técnico com fallback do bootstrap por si só não prova câmera do Player.
- Preserve a composição existente, use os criadores oficiais para os itens ausentes e complete as referências que eles deixam para o jogo. Não contorne a admissão ligando PlayerInput diretamente, nem crie outro manager ou Host para suprir uma referência ausente.

## Autorizar a ocorrência pela origem escolhida

### Scene-Provided

Siga a [referência Scene-Provided da immersive-ecosystem](../immersive-ecosystem/references/scene-provided-player.md). Use o criador da versão instalada para montar o Host na cena alvo apenas se estiver ausente. Vincule Slot Profile, Actor Profile e o Actor físico no mount de acordo com o contrato. Confira autoria e proveniência do Actor, entrada e câmera. O Framework adota esse Host existente. Use a admissão normal documentada, sem acrescentar Join manual como fallback.

### Manager-Provisioned

Configure a composição técnica que o provisionamento do Framework usa para criar o Local Player Host e o Actor previsto para o Slot. Confirme no guia e nos validadores do pacote os requisitos do prefab do Host e do PlayerActorRuntimeHost, a seleção do Actor Profile e a política de preparação da Activity. Configure o LocalPlayerProvisioningAuthoring quando exigido pela versão. Siga o mecanismo de admissão configurado. Se for Join explícito, use o PlayerSessionJoinTrigger no escopo real da Route ou Activity e preserve o dispositivo quando a origem do pedido o fornecer. Não deixe um Host Scene-Provided concorrendo com o mesmo Slot.

Antes de dar Play, ajuste o limite gravado no PlayerInputManager para o número de Supported Slots do Player Session Profile. A partir da 1.2.3, use LocalPlayerProvisioningSetupCreator.TryApplyDerivedPlayerLimit na automação de Editor. Nas versões com a ação no Inspector, use Apply Derived Player Limit e salve o asset ou cena que contém o manager. Após salvar, confira o valor e execute o validador do Local Player Provisioning da versão instalada. O criador do endpoint pode deixar o limite em -1. Joining aberto e endpoint pronto ainda não demonstram um Join.

### Manager-Provisioned com Actor Composition

Complete Manager-Provisioned e, no Actor Profile, crie ou reutilize assets de Base Content Parts conforme Actor-Composition-Usage.md. Defina chaves únicas e os prefabs das partes. A versão de referência usa a chave visual para a parte visual opcional e materializa as partes no VisualContentMount do Actor criado pelo Framework. Confirme essa regra na versão instalada, sem duplicar o visual no Host. Use a migração oficial se o perfil ainda usar o esquema legado e a migração estiver no escopo. Contribuições dinâmicas de Activity ou gameplay só entram quando solicitadas.

## Verificar

Rode os validadores de autoria aplicáveis e confirme que a composição pode ser reaplicada sem duplicar assets, Hosts ou bindings. Quando Play Mode estiver autorizado, confirme origem e Slot admitido, Actor físico preparado, Input habilitado pelo gate e câmera atribuída quando fizer parte do cenário. No Manager, registre admissão e gameplay readiness separadamente. No caminho com composição, confirme que a parte foi materializada no mount correto. Indique o que foi verificado e o que depende do Editor ou de evidência de runtime.
