# Exemplos de utilização
Com skills instaladas, digite os comandos no Claude Code. Sem instalação, use [QUICKSTART.md](QUICKSTART.md) e [PROMPTS.md](PROMPTS.md). Use apenas operações autorizadas.

## Inicializar e resolver
```text
/eh-inicializar persistir; aprendizado habilitado
/eh-resolver auto Implemente paginação no endpoint de listagem, preservando o contrato atual.
```

## Exemplos por situação
| Situação | Comando |
|---|---|
| Entender o código | `/eh-resolver auto Explique como funciona o fluxo de criação de pedidos, sem editar.` |
| Investigar | `/eh-investigar Descubra por que alguns registros aparecem duplicados. Não edite.` |
| Diagnosticar falhas | `/eh-diagnosticar Investigue a primeira causa dos testes que falham.` |
| Criar testes | `/eh-testar Crie testes de regressão para o erro identificado. Não altere produção.` |
| Corrigir | `/eh-corrigir Corrija a causa confirmada com o menor diff e valide.` |
| Correção simples | `/eh-resolver rapido Corrija a validação do campo obrigatório.` |
| Concorrência | `/eh-resolver profundo Corrija a duplicidade sob requisições concorrentes, com regressão e revisão.` |
| Funcionalidade | `/eh-implementar Adicione filtro por status, seguindo as convenções existentes.` |
| Planejar | `/eh-planejar Proponha uma estratégia de migração sem editar código.` |
| Revisar | `/eh-revisar Revise o diff quanto a autorização, integridade e regressões.` |
| Performance | `/eh-performance Identifique o gargalo da listagem com medições, sem editar.` |
| Refatorar | `/eh-refatorar Simplifique a validação duplicada sem alterar comportamento.` |
| Aprender | `/eh-aprender Consolide apenas fatos novos verificados.` |
| Retomar | `/eh-aprender retomar` |
| Entregar | `/eh-entregar Confira critérios, diff, testes reais e riscos residuais.` |

## Fluxo manual
```text
/eh-investigar [sintoma]
/eh-testar [cenário de regressão]
/eh-corrigir [causa confirmada]
/eh-revisar
/eh-entregar
```

Para a maioria das tarefas basta `/eh-resolver`. Use `profundo` em operações críticas. O modo não altera o escopo nem concede permissões.
