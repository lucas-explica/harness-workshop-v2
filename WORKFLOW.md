# Fluxo adaptativo de engenharia
Entrada principal: `/eh-resolver [modo] [tarefa]`.
- `rapido`: mudanças pequenas e verificações focadas, sem especialistas opcionais.
- `auto`: seleciona o fluxo por intenção e risco (padrão).
- `profundo`: riscos materiais, regressão e revisão independente quando disponível.

Entender → selecionar etapas → executar → validar → ajustar. Investigações e revisões não editam arquivos; criação de testes não altera produção. Em bugs: reproduzir → RED quando viável → corrigir → GREEN. Em funcionalidades: critérios → implementar → validar. Pare ao concluir, bloquear, não progredir ou alcançar três correções malsucedidas por problema (cinco por tarefa). Não repita sem evidência nova. Um escritor; especialistas de leitura apenas quando justificados. Validação crítica nunca é dispensada por economia.

Aprendizado: registre somente fatos novos verificados, deduplique, remova obsoletos e atualize checkpoint quando material e autorizado. Cada projeto tem sua memória. Reutilize o código, as evidências e os testes existentes. As regras e limites são instruções ao assistente, não controles programáticos rígidos. Não há motor de execução externo.
