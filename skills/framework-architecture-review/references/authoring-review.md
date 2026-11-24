# Auditoria de authoring e fronteiras de packages

Use quando o fluxo envolve Inspector, Editor, assets de configuração ou a fronteira entre o Framework e um package técnico. Comece pela superfície existente e pelo uso real. Consulte o contrato vigente quando ele delimitar a autoridade ou a compatibilidade.

- **Intenção e uso.** Trace como o usuário cria e configura a feature, qual asset ou componente expressa a intenção e onde encontra feedback quando a configuração falha. Procure caminhos de uso que dependem de conhecer detalhes internos, passar por um smoke ou editar dados gerados diretamente.
- **Materialização e autoridade.** Separe configuração, montagem técnica, validação e estado de runtime. Identifique quem materializa, quem escreve e quem libera cada recurso. Se houver Apply/Rebuild, verifique o efeito de repetir a operação e de interrompê-la no meio. Examine o efeito sobre dados serializados de consumidores.
- **Fronteiras de packages.** Verifique referências de assembly e chamadas concretas. Procure um package técnico absorvendo semântica do Framework, uma primitive técnica já disponível sendo reimplementada ou código de Editor acoplado a um assembly Runtime. Só proponha mover código se houver ganho identificável e destino coerente com os callers.
- **Parecer.** Cite o fluxo, o ponto de atrito ou a dependência e a consequência concreta. Priorize o menor ajuste ao caminho atual. Recipe, Composer, menu e validator novos exigem uma necessidade demonstrada. Testes e smokes ajudam a verificar o fluxo que o consumidor realmente usa.
