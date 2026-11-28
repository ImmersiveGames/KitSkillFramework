# Perfil mínimo para o primeiro boot

Aplique após confirmar a resolução do pacote em tarefas de instalação ou complementação. Use o código, a documentação e os validadores da versão efetiva para confirmar os requisitos. A lista abaixo foi derivada do Framework 1.2.1 e deve acompanhar diferenças verificadas na versão do consumidor.

| Item | Critério de conclusão |
| --- | --- |
| Framework Settings | Asset acessível pelo caminho Resources esperado pelo bootstrap. As Project Settings do Framework têm Frame Rate válido e uma Game Application ativa. |
| Game Application | Asset do jogo aponta para uma Startup Route com cena primária válida e carregável no perfil ativo. Startup Activity só entra se o jogo pedir. |
| Persistent Content | Cena própria do jogo, criada pelo template oficial quando faltar, atribuída à Game Application e habilitada na lista de cenas do perfil ativo. Valide a composição e o ambiente de câmera pelos validadores disponíveis. |
| Camera Session | Pelo menos um prefab de Camera Output válido, mesmo sem Player. Na versão de referência ele contém exatamente um CameraOutputAuthoring, Unity Camera e CinemachineBrain no mesmo GameObject e rig de fallback persistente válido. Materialize o rig com Apply/Rebuild do Camera Rig Composer e salve o prefab. Confirme que o Composer referencia a CinemachineCamera criada. A validação de configuração pode passar antes da materialização. A partir da 1.2.3, o Boot Status nas Project Settings detecta a CinemachineCamera ausente antes da inicialização. Em versões anteriores, a falha pode só aparecer quando o runtime tenta isolar os canais. |
| Logging Config | Parte do perfil padrão de instalação. Reutilize ou crie e atribua o asset nas Project Settings. O logger tem fallback padrão, então a ausência do asset não é um bloqueio de boot. |
| Progression Save | Em aplicação nova, mantenha desativado por padrão e sem perfil. Em aplicação existente, preserve a opção. Quando habilitado, o boot exige um Default Progression Save Profile válido. |
| Player e gameplay | Configure apenas quando exigidos pelo contrato da versão efetiva ou pelo pedido. O perfil de referência inicia sem Player. |

Primeiro inventarie assets e referências existentes. Vincule os assets válidos que estiverem sem referência e crie apenas os itens faltantes. Preserve o bootstrap e as escolhas funcionais existentes. Se houver mais de um candidato plausível para a aplicação ou cena ativa, resolva a intenção antes de trocar a referência.

Registre cada item como reutilizado, criado, vinculado, válido ou pendente, conforme o que foi observado. Rode os validadores oficiais e confirme em Play Mode que o host iniciou e a Startup Route foi efetivada. Sem permissão para executar Unity ou sem evidência de runtime, reporte composição e primeiro boot separadamente. A presença dos assets e a compilação não comprovam a inicialização do fluxo.

## Verificação pelo CLI

Fluxo observado com Framework 1.2.2 do OpenUPM e Unity 6000.6.10f1 em um projeto temporário:

1. Importe em batch com o Unity da versão do projeto e aguarde o processo terminar. Confira se o lockfile aponta para o registro esperado e se a versão no cache corresponde à resolvida. Na 1.2.2, Unity UI resolve como dependência transitiva.
2. Para authoring automatizado, use um método de Editor chamado por executeMethod. Prefira as ferramentas oficiais. Se uma ferramenta abrir diálogo de salvamento, use AssetDatabase, PrefabUtility, EditorSceneManager e SerializedObject para gravar assets e referências confirmadas no código da versão instalada. Use o template oficial de Persistent Content como fonte. Salve o prefab de Camera Output depois do Apply/Rebuild e confirme a CinemachineCamera materializada.
3. Abra a cena primária e entre em Play Mode pelo Editor. Em batch, mantenha o Editor ativo até observar o resultado do bootstrap ou atingir um prazo explícito. Use o diagnóstico da versão instalada para confirmar aplicação iniciada, Startup Route efetivada e zero bloqueios. Na 1.2.2, o resumo contém "Boot succeeded. Application Runtime started.", "routeSceneComposition='Succeeded'" e "blockingIssues='0'".
4. Preserve os logs de importação, authoring e Play Mode. Registre erros do Editor separadamente do resultado do Framework e indique quais etapas foram efetivamente observadas. Se a execução do Unity não estiver autorizada, entregue o diagnóstico estático e indique o que falta observar.
