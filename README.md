# Engineering Harness v2.3 — PT-BR
Toolkit adaptativo e enxuto para engenharia de software assistida por IA, independente de linguagem e domínio. Sem plugins, hooks ou dependências externas obrigatórias.

## Começar
- [INSTALL.md](INSTALL.md): instalar a partir do GitHub via prompt.
- [QUICKSTART.md](QUICKSTART.md): começar sem instalação.
- [EXAMPLES.md](EXAMPLES.md): exemplos por situação.
- [PROMPTS.md](PROMPTS.md): prompts rápidos e independentes.
- [WORKFLOW.md](WORKFLOW.md): ciclo adaptativo e limites.

## Instalação local
Na pasta do harness (fora do projeto de destino):
```bash
python3 install.py --project /caminho/do/projeto --setup --agents --dry-run
python3 install.py --project /caminho/do/projeto --setup --agents
```
Abra Claude Code no projeto e execute `/eh-inicializar persistir; aprendizado habilitado` (ou `aprendizado desabilitado`). Revise PROJECT.md e execute o comando `--finalize` apresentado pelo instalador. Ele remove apenas o setup temporário reconhecido e inalterado; não remove o toolkit nem o perfil. Mantenha a pasta do harness até finalizar. Recarregue a sessão se necessário. Se não puder instalar, use QUICKSTART.md.

Apenas runtime: `python3 install.py --project /caminho/do/projeto --agents`. Instalação pessoal: `python3 install.py --global --agents` (sem setup; conhecimento permanece por projeto). Seleção: `--skills resolver revisar aprender`. Flags em inglês são mantidas por compatibilidade do CLI; no Windows use `py -3` se disponível.

O instalador não sobrescreve arquivos diferentes; verifica conflitos antes da escrita, usa publicação exclusiva de arquivos completos e recusa caminhos simbólicos na árvore de destino. Se interrompido, repita o mesmo comando no mesmo local. Não execute instalações concorrentes. Em conflito ou filesystem sem hard links, use modo sem instalação ou revise manualmente. A validação do perfil é estrutural, não prova de correção. Esta edição usa nomes PT-BR; se atualizar uma instalação em inglês, preserve configurações e memória e revise as diferenças manualmente (não há migração automática de arquivos existentes). Ao atualizar o repositório fonte, substitua o conjunto anterior de prompts, skills e agentes em vez de apenas sobrepor o ZIP; remova somente arquivos antigos do próprio toolkit após conferir o diff.

## Uso diário
`/eh-resolver auto [tarefa]` escolhe etapas; `rapido` reduz trabalho opcional, `profundo` prioriza verificações de risco. Para controle explícito, use `/eh-investigar`, `/eh-testar`, `/eh-corrigir`, `/eh-revisar` e `/eh-entregar`. Retome com `/eh-aprender retomar`. Veja [exemplos](EXAMPLES.md).

## Memória e economia
`.claude/eh/PROJECT.md`: fatos estáveis (~2200 caracteres). `LEARNINGS.md`: até 10 fatos com evidência. `STATE.md`: checkpoint até 150 palavras. Escrita somente autorizada, incremental, sem segredos nem exportação de dados do projeto. Regras curtas, contexto progressivo, agentes opcionais, um escritor e menor mudança correta. O loop e seus limites são instruções, não garantias de execução. Economia de tokens ainda precisa ser medida.

Os [playbooks](playbooks/) são opcionais e não instalados por padrão; consulte apenas quando relevantes. [Ponytail](https://github.com/DietrichGebert/ponytail) é opcional; não é necessário para aplicar a política de simplicidade. Referência: [skills do Claude Code](https://code.claude.com/docs/en/skills) e [memória](https://code.claude.com/docs/en/memory).

Respeite políticas do ambiente, permissões e instruções do repositório. Não exporte dados nem grave informações sensíveis.
