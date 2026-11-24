# Testes Unity pela linha de comando

Use esta referência quando a tarefa autorizar executar testes Unity. Dentro desse escopo, descubra o ambiente, execute e acompanhe a suíte focada sem pedir ao usuário para operar o Editor. Em diagnóstico somente leitura, consulte evidências existentes.

## Limite de execução

Gerar qualquer build exige uma ordem expressa do usuário para aquele build. A autorização para implementar, testar, validar ou fechar um corte não inclui builds, nem por CLI, script, pipeline ou teste que gere um Player. A compilação normal de scripts durante importação e testes executados dentro do Editor é permitida quando esses testes estiverem autorizados. Se uma prova exigir build, registre a etapa como pendente de autorização e prossiga com as verificações permitidas.

## Escolher projeto, Editor e suíte

1. Resolva o repositório proprietário e escolha o projeto que fornece a prova: Package/NUnit, QAFramework para certificação runtime via contratos públicos, ou o consumidor para integração. Um checkout de package sem `ProjectSettings/ProjectVersion.txt` não é um projeto Unity.
2. Leia `ProjectVersion.txt`, `Packages/manifest.json` e `Packages/packages-lock.json`. Confirme a origem e a revisão do package quando o gate depender delas. Para uma dependência `file:`, confirme que o caminho existe e aponta ao candidato. Confira `testables` e a configuração do assembly quando afetarem descoberta.
3. Por padrão, execute em uma única versão: a revisão mais recente do Editor instalada e compatível com o projeto de teste. Em projeto descartável novo, configure a versão escolhida antes da primeira importação. Preserve a versão declarada dos projetos existentes. Inclua outra versão apenas quando houver gate explícito, exigência contratual de compatibilidade ou uma regressão dependente da versão que precise ser reproduzida. Registre a versão executada; o resultado cobre essa versão. Escolha Edit Mode ou Play Mode pela configuração da suíte. Um teste Edit Mode que chama `EnterPlayMode` continua na lane Edit Mode.
4. Prefira um projeto descartável quando importação, geração de assets ou isolamento forem necessários. Se o projeto estiver aberto, use uma cópia adequada ou informe o bloqueio; preserve a sessão do usuário. Guarde log e XML em uma pasta de evidências por execução.

## Executar

Se `unity` estiver disponível, consulte `unity test --help` e use a [referência oficial do Unity CLI](https://github.com/Unity-Technologies/skills/blob/main/skills/unity-cli/references/build-run-test.md) para selecionar versão, modo, filtro e caminho de saída. A skill oficial `unity-cli` pode orientar a execução quando estiver disponível.

Se o CLI estiver ausente, use o `Unity.exe` instalado. Exemplo PowerShell com os caminhos já resolvidos e a pasta de evidências já criada:

```powershell
$unityArgs = @(
    '-batchmode', '-nographics',
    '-projectPath', ('"{0}"' -f $projectPath),
    '-runTests', '-testPlatform', 'EditMode',
    '-testFilter', ('"{0}"' -f $testFilter),
    '-testResults', ('"{0}"' -f $resultsPath),
    '-logFile', ('"{0}"' -f $editorLogPath)
)
$run = Start-Process -FilePath $editorPath -ArgumentList $unityArgs -WindowStyle Hidden -PassThru
```

Acompanhe o processo pelo ID retornado e pelo log até o término, com prazo adequado à importação. Capture o exit code de `$run` depois da saída. Para testes via Editor, deixe o Test Runner encerrar o processo. Se houver timeout, encerre apenas a instância iniciada para a tarefa. Reaproveite o Editor instalado e a licença disponível; reporte instalação, licença, acesso ou resolução pendente quando impedirem a execução autorizada.

## Registrar o resultado

- Leia o XML NUnit e confirme lane, casos esperados e contagens. Um exit code zero sozinho não comprova a execução; XML ausente, zero casos ou filtro que não encontrou a suíte deixam a prova pendente.
- Diferencie falha de asserção, falha de setup/teardown e bloqueio de ambiente como importação, compilação, licença ou timeout. Atribua o resultado à etapa que produziu a evidência.
- Registre projeto, versão do Editor, filtro, caminho efetivamente resolvido e origem do resultado. Anexe XML e log acessíveis. Use SHA, lockfile e outros recibos quando conhecidos e conforme o gate; preserve limitações de proveniência de resultados externos.
- O piloto local comprovou execução direta de `Unity.exe` em `6000.6.10f1`, com 1/1 teste Edit Mode em um projeto temporário. Essa evidência cobre o runner naquele ambiente. Cada corte precisa da própria execução quando o gate exigir.
