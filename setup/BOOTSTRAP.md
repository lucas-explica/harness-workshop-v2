# Inicialização única
Leia as instruções do repositório. Inspecione git status sem reverter alterações, README, manifestos, scripts, pontos de entrada e testes representativos. Comece por 8–12 arquivos relevantes; amplie apenas para resolver lacunas concretas. Ignore arquivos gerados, dependências, segredos e módulos irrelevantes. Identifique arquitetura, contratos, fluxo de dados, persistência, convenções, verificações locais e riscos. Execute uma verificação inicial segura se disponível e autorizada; registre falhas preexistentes ou diga que não executou. Pare quando houver evidência suficiente para a próxima decisão. Não altere produção, instale dependências, faça chamadas externas ou commits. Separe fatos observados de hipóteses.
Se houver autorização explícita para metadados locais, crie `.claude/eh/PROJECT.md` nesta estrutura exata (não sobrescreva perfil existente sem aprovação):
```markdown
# Perfil do projeto
## Stack e limites
- [fato verificado e caminho]
## Convenções e contratos
- [fato verificado e caminho]
## Verificações
- [comando e resultado observado ou não executado]
## Riscos e incógnitas
- [risco ou incógnita]
## Política de aprendizado
- Escrita: habilitada ou desabilitada (escolha explícita; padrão desabilitada)
```
Substitua todos os marcadores por conteúdo real. Na última seção use exatamente `- Escrita: habilitada` ou `- Escrita: desabilitada`. Até 12 tópicos factuais, cerca de 2200 caracteres; sem segredos. Se já houver perfil, reutilize e verifique fatos relevantes, sem repetir descoberta. Sem permissão, mantenha perfil na conversa. Não crie outros arquivos nesta etapa. No modo instalado, após gerar perfil e obter revisão do usuário, apresente o comando de finalização fornecido pelo instalador; não remova arquivos por conta própria. No modo sem instalação, nada precisa ser removido. Resuma em até 8 tópicos em português e aguarde a tarefa.
