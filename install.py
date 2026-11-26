#!/usr/bin/env python3
"""Instala harness do Claude Code sem sobrescrever arquivos nem acessar a rede."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
SKILL = Path('skills/eh-inicializar/SKILL.md')
RECEIPT = Path('eh/setup-receipt.json')
PROFILE = Path('eh/PROJECT.md')
HEADINGS = ('## Stack e limites', '## Convenções e contratos', '## Verificações', '## Riscos e incógnitas', '## Política de aprendizado')


def safe(dest, rel):
    chain = [dest] + [dest.joinpath(*rel.parts[:i]) for i in range(1, len(rel.parts)+1)]
    return not any(p.is_symlink() for p in chain) and all(not p.exists() or p.is_dir() for p in chain[:-1])


def digest(data):
    return hashlib.sha256(data).hexdigest()


def atomic_new(p, data):
    # Complete the write before publishing; link fails rather than overwriting.
    p.parent.mkdir(parents=True, exist_ok=True)
    fd, temp = tempfile.mkstemp(prefix='.eh-install-', dir=p.parent)
    try:
        with os.fdopen(fd, 'wb') as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.link(temp, p)
    finally:
        os.unlink(temp)


def validate_profile(dest):
    if not safe(dest, PROFILE) or not (dest / PROFILE).is_file():
        raise ValueError('Perfil ausente ou inseguro; nada removido')
    profile = (dest / PROFILE).read_text(encoding='utf-8')
    headings = HEADINGS if all(h in profile for h in HEADINGS) else ('## Stack and boundaries', '## Conventions and contracts', '## Checks', '## Risks and unknowns', '## Learning policy')
    if not all(h in profile for h in headings) or '[fato verificado' in profile or '[verified fact' in profile:
        raise ValueError('Perfil incompleto; nada removido')
    for h in headings:
        if not profile.split(h, 1)[1].split('\n## ', 1)[0].strip():
            raise ValueError(f'Seção vazia do perfil: {h}; nada removido')
    policy = profile.split(headings[-1], 1)[1]
    flags = [line.strip() for line in policy.splitlines() if line.strip() in ('- Escrita: habilitada', '- Escrita: desabilitada', '- Writes: enabled', '- Writes: disabled')]
    if len(flags) != 1:
        raise ValueError('O perfil deve conter exatamente uma política de aprendizado explícita; nada removido')


def finalize(dest, dry):
    for rel in (SKILL, RECEIPT):
        if not safe(dest, rel):
            raise ValueError(f'Caminho inseguro: {rel}; nada removido')
    if not (dest / SKILL).exists() and not (dest / RECEIPT).exists():
        validate_profile(dest)
        print('Já finalizado; perfil preservado.'); return
    validate_profile(dest)
    receipt = json.loads((dest / RECEIPT).read_text(encoding='utf-8'))
    if receipt.get('version') != 3 or receipt.get('path') != str(SKILL.as_posix()) or not isinstance(receipt.get('sha256'), str):
        raise ValueError('Recibo inválido; nada removido')
    if (dest / SKILL).exists():
        if not (dest / SKILL).is_file() or digest((dest / SKILL).read_bytes()) != receipt['sha256']:
            raise ValueError('Setup modificado; nada removido')
        print('REMOVERIA:' if dry else 'REMOVER:', dest / SKILL)
        if not dry: (dest / SKILL).unlink()
    print('REMOVERIA:' if dry else 'REMOVER:', dest / RECEIPT)
    if not dry:
        (dest / RECEIPT).unlink()
        try: (dest / SKILL).parent.rmdir()
        except OSErro: pass
    print('Runtime e perfil do projeto preservados.')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument('--project', type=Path)
    g.add_argument('--global', dest='global_scope', action='store_true')
    p.add_argument('--skills', nargs='+', default=['all'])
    p.add_argument('--agents', action='store_true')
    p.add_argument('--setup', action='store_true')
    p.add_argument('--finalize', action='store_true')
    p.add_argument('--dry-run', action='store_true')
    a = p.parse_args()
    if (a.setup or a.finalize) and a.global_scope: p.error('Setup/finalização exige --project')
    if a.setup and a.finalize: p.error('Escolha setup ou finalização')
    if a.project and not a.project.is_dir(): p.error('O projeto deve existir')
    dest = (Path.home() if a.global_scope else a.project.resolve()) / '.claude'
    if a.finalize:
        finalize(dest, a.dry_run); return
    runtime = ROOT / 'runtime'
    known = {d.name[3:]: d/'SKILL.md' for d in (runtime/'skills').iterdir() if d.is_dir()}
    names = sorted(known) if a.skills == ['all'] else sorted(set(a.skills))
    if any(n not in known for n in names): p.error('Skills conhecidas: '+', '.join(sorted(known)))
    srcs = [known[n] for n in names] + sorted((runtime/'rules').glob('*.md'))
    if a.agents: srcs += sorted((runtime/'agents').glob('*.md'))
    entries = {src.relative_to(runtime): src.read_bytes() for src in srcs}
    if a.setup:
        if not all(safe(dest, r) for r in (SKILL, RECEIPT, PROFILE)):
            raise ValueError('Caminho de setup inseguro')
        existing = (dest/PROFILE).exists()
        pending = (dest/SKILL).exists() or (dest/RECEIPT).exists()
        if existing and not pending:
            validate_profile(dest)
            print('Perfil já inicializado; setup não reinstalado.')
        else:
            args = [sys.executable, str(ROOT/'install.py'), '--project', str(a.project.resolve()), '--finalize']
            cmd = subprocess.list2cmdline(args) if os.name == 'nt' else shlex.join(args)
            data = ('---\nname: eh-inicializar\ndescription: Inicialização única do projeto\ndisable-model-invocation: true\n---\n\n' + (ROOT/'setup/BOOTSTRAP.md').read_text(encoding='utf-8') + f'\nComando de finalização (apresente ao usuário após revisão):\n```bash\n{cmd}\n```\n\nOpções: $ARGUMENTS\n').encode('utf-8')
            receipt = json.dumps({'version':3,'path':SKILL.as_posix(),'sha256':digest(data)}, sort_keys=True).encode('utf-8')
            if pending:
                # Recover only exact owned content; never adopt an unreceipted existing skill.
                if not (dest/RECEIPT).is_file() or (dest/RECEIPT).read_bytes() != receipt:
                    raise ValueError('Setup pendente não reconhecido; revise manualmente ou use modo sem instalação')
            # Receipt first: an interrupted setup can be retried safely.
            entries[RECEIPT] = receipt
            entries[SKILL] = data
            print('Finalize após revisar o perfil:', cmd)
    conflicts = []
    for rel, data in entries.items():
        path = dest / rel
        if not safe(dest, rel) or (path.exists() and (not path.is_file() or path.read_bytes() != data)):
            conflicts.append(str(path))
    if conflicts:
        raise ValueError('Caminhos conflitantes ou inseguros; nenhum arquivo escrito:\n'+'\n'.join(conflicts)+'\nUse modo sem instalação ou revise os arquivos existentes.')
    for rel, data in entries.items():
        path = dest / rel
        if path.exists(): print('INALTERADO:', path); continue
        print('COPIARIA:' if a.dry_run else 'COPIAR:', path)
        if not a.dry_run: atomic_new(path, data)
    print('Confira os comandos; recarregue se necessário. Se indisponíveis, use PROMPTS.md.')


if __name__ == '__main__':
    try: main()
    except (OSError, ValueError, AttributeError) as e: sys.exit(f'Erro: {e}')
