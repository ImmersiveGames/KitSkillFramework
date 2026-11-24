# Roteamento e resolução de packages

## Escolher o repositório proprietário

Resolva primeiro **qual artefato o pedido afeta**. Use a raiz Git, o remote, o contrato e as instruções locais para identificar o proprietário. Registre branch, SHA e alterações locais. Se o checkout ou a permissão de que a tarefa precisa estiver indisponível, registre o bloqueio. Preserve os projetos vizinhos.

| Pedido | Checkout e baseline |
|---|---|
| Corrigir o runtime ou contrato do Framework, a partir de qualquer workspace | Framework. Inspecione o package proprietário e use o projeto de teste autorizado para provar a correção. |
| Projetar, escrever ou revisar um cenário de certificação | QAFramework, com suas instruções de QA e sua própria resolução do Framework. |
| Corrigir gameplay, authoring ou integração específicos de PEGA ou outro jogo | Jogo proprietário, com os packages que esse jogo efetivamente resolve. |
| Comparar dois projetos ou investigar incompatibilidade | Resolva cada projeto separadamente e compare as evidências. Uma atualização de dependência exige escopo autorizado. |

## Confirmar a origem efetiva

1. Quando a alegação envolver consumo ou testes Unity, identifique o projeto que fornecerá a prova e leia `ProjectSettings/ProjectVersion.txt`, manifesto e lockfile. Para um checkout de package isolado, use o `package.json` para identidade e dependências declaradas.
2. Confira o conteúdo resolvido. Para embedded, examine `Packages/<nome>`. Para `file:`, resolva o caminho declarado conforme as regras do UPM e confirme que ele leva ao checkout esperado. Para Git ou registry, confira a origem e a revisão ou versão do lock, localize o conteúdo carregado pelo projeto e verifique seu `package.json`. Considere também dependências Immersive transitivas relevantes.
3. Registre o projeto, Editor, package, fonte, versão ou revisão conhecida e caminho observado. Se manifesto, lock e conteúdo divergirem ou forem inacessíveis, qualifique a alegação e suspenda verificações que dependam daquela resolução. Uma inspeção do checkout proprietário pode continuar com escopo próprio.
4. Mantenha o preflight somente leitura. Se a tarefa autorizar testes, siga a referência de execução do `framework-evolve`. Gerar build exige ordem expressa.

Exemplo de verificação: partindo do PEGA, um pedido de auditoria do Framework deve apontar para o checkout proprietário do Framework. O lock do PEGA só entra quando houver uma alegação específica sobre aquele consumidor.

Para verificar o comportamento do coordenador no Codex, use os [casos de ensaio de roteamento](routing-checks.md).
