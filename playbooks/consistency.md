# Consistência e concorrência (sob demanda)
Use apenas quando o domínio exigir integridade de efeitos, dinheiro, inventário, quotas ou processamento distribuído.

- Identifique a intenção e escopo da idempotência; mesma chave + payload diferente é conflito. Chaves distintas podem representar operações legítimas iguais.
- Procure check-then-act e await entre leitura/escrita; valide constraints/atualizações atômicas na persistência real. Não presuma PostgreSQL ou Redis.
- Se efeito e registro forem locais, avalie atomicidade transacional; se externos, identifique estados desconhecidos, idempotência do provedor e reconciliação. Outbox/inbox só quando existir mensageria relevante.
- Em valores monetários, preserve precisão, saldo, autorização, auditoria, estados de estorno e limites; não presuma um contrato específico.
- Testes: retry, simultaneidade, chaves distintas disputando recurso, falha antes/depois de commit, estados inválidos e titularidade.

## Prompt
```text
Investigue a consistência do fluxo [objetivo]. Identifique intenção, invariantes, fronteiras transacionais, efeitos externos e concorrência real. Prove falhas com evidência e testes comportamentais focados. Proponha o menor mecanismo que preserve o contrato, sem presumir infraestrutura. Não edite produção até validar causa e plano.
```
