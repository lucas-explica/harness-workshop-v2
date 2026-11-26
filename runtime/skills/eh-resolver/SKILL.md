---
name: eh-resolver
description: Executar tarefa com workflow adaptativo
disable-model-invocation: true
---

Siga as instruções do projeto e as regras do harness; se ainda não carregadas, leia `.claude/rules/eh-runtime.md` ou as regras pessoais instaladas. Reutilize evidências e o perfil relevante.

Modo opcional no início: `rapido`, `auto` (padrão), `profundo`. Rápido evita especialistas opcionais e não dispensa verificações críticas; profundo não autoriza mudanças fora do escopo.
Selecione o fluxo conforme intenção e risco:
- Explicar: explorar → explicar. Investigar/diagnosticar: reproduzir → evidência → relatório, sem edições.
- Testes: inspecionar → criar testes → validar, somente testes.
- Bug: reproduzir → regressão (RED quando viável) → corrigir → validar (GREEN).
- Funcionalidade: critérios de aceite → implementar → validar.
- Refatoração: baseline → refatorar → regressão. Performance: medir → otimizar se solicitado → medir. Revisão: diff → achados, sem edições.
Identifique objetivo, critérios de aceite e invariantes; execute apenas etapas necessárias. Registre falhas preexistentes quando houver verificação segura. Execute a próxima menor ação útil, valide, ajuste se falhar. Não pare no plano quando foi solicitada implementação. Continue enquanto houver progresso verificável; pare ao cumprir critérios, enfrentar bloqueio/ambiguidade material, não obter progresso ou chegar a três tentativas malsucedidas para o mesmo problema (máximo de cinco correções malsucedidas por tarefa). Não repita ações sem nova evidência. Não peça aprovação para decisões rotineiras já autorizadas. Em alto risco, priorize regressão e revisão independente quando disponível. Use no máximo um especialista por vez: `eh-explorador`, `eh-designer-testes` ou `eh-revisor`. Um único escritor. Respeite a política de aprendizado e o escopo. Informe estado (concluído/parcial/bloqueado), alterações ou achados, verificações reais, riscos e próximo passo.

Tarefa: $ARGUMENTS
