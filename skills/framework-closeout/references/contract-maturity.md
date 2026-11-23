# Revisão de maturidade de contratos

Use ao revisar um incremento que acrescente, altere, deprecie ou remova uma garantia para consumidores do Immersive Framework. A unidade é o **contrato**, que pode abranger tipos, membros, comportamento, authoring ou dados serializados. `FrameworkApiStatusAttribute` declara maturidade por tipo e ajuda a localizar o contrato aplicável. Uma versão Stable do pacote não promove os contratos que ele distribui.

## Reconciliar o contrato

1. Resolva o checkout proprietário, a revisão e o diff. Liste somente os contratos afetados, com a operação, configuração ou comportamento que o consumidor observa.
2. Leia o IF-GOV-001, o IF-ADR-047 e o ADR aceito do domínio. Compare a implementação e seus atributos com `Documentation~/API/Public-API.md`, guias aplicáveis e tracker. Use o tracker para estado e evidência, observando a revisão e o escopo registrados.
3. Compare o antes e o depois para API, comportamento, lifecycle e dados serializados abrangidos pela garantia. Preserve a leitura e o significado dos dados de contratos Stable desde o baseline aplicável de `1.1.0`. Uma mudança Experimental ainda pode afetar configuração serializada coberta por um contrato Stable.
4. Registre divergências com arquivo e linha. Se atributo, documentação e comportamento diferirem, cite a decisão aplicável ou indique a autoridade que precisa reconciliar o caso. Separe evidência executada, evidência reportada e lacunas. Um teste aprovado sustenta a alegação que exercitou; a maturidade segue o processo de decisão da governança.

## Agir no escopo autorizado

- **Documentação divergente:** proponha a menor correção coerente com a decisão vigente e o comportamento observado. Aplique somente no escopo autorizado.
- **Mudança de maturidade, depreciação ou remoção:** identifique a decisão e o gate exigidos pelo IF-GOV-001 e pelo ADR owner. Preserve as garantias Stable aplicáveis durante a migração ou depreciação. Sem decisão aplicável, reporte a pendência e proponha o próximo gate. Em revisão, encerre com o parecer.
- **Quebra Stable:** exija decisão explícita aprovada e tratamento de migração, incluindo dados serializados quando afetados. Aplique o SemVer do IF-ADR-047, com versão major ou exceção explicitamente aprovada. A autorização do corte delimita os arquivos e contratos que podem mudar.

No parecer, registre **contrato, maturidade vigente, impacto, divergência, decisão aplicável, prova disponível e próximo gate**. Delimite cada conclusão à revisão e à garantia examinadas.
