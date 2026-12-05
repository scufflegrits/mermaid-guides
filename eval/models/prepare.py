"""Prepare one model run: a clean copy of the repository and the exact prompt.

Usage: python prepare.py PROMPT_ID RUN_DIR [COMMIT]   (for example B1-p1)

Creates RUN_DIR/work, a snapshot of COMMIT (default HEAD) as a fresh
git repository with one commit and no remote, without mermaid/eval/models/ and
matrix/model-runs.jsonl, so the agent cannot read the answer key or earlier
runs. Links mermaid/node_modules to this checkout's, creates RUN_DIR/tmp, and
writes RUN_DIR/prompt.txt (the prompt sent, placeholders filled) and
RUN_DIR/run.json (what score.py needs). Prints the prompt.

Refuses a prompt whose text changed after a run named it: copy the prompt file
to the next version instead (see prompts/B1-p1.md).
"""
import hashlib, json, re, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MERMAID = HERE.parent.parent
REPO = MERMAID.parent
RUNS = HERE.parent / 'matrix' / 'model-runs.jsonl'


def template(prompt_id):
    text = (HERE / 'prompts' / f'{prompt_id}.md').read_text(encoding='utf-8')
    m = re.search(r'^```text\n(.*?)^```$', text, re.S | re.M)
    if not m:
        sys.exit(f'{prompt_id}: no ```text block')
    return m.group(1).rstrip('\n')


def sha(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def main():
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__)
    prompt_id, run_dir = sys.argv[1], Path(sys.argv[2]).resolve()
    rev = sys.argv[3] if len(sys.argv) == 4 else 'HEAD'
    tpl = template(prompt_id)
    h = sha(tpl)
    if RUNS.exists():
        for line in RUNS.read_text(encoding='utf-8').splitlines():
            r = json.loads(line) if line.strip() else {}
            if r.get('prompt') == prompt_id and r.get('prompt_sha256') != h:
                sys.exit(f'{prompt_id} changed since a recorded run used it; copy it to a new version')
    if run_dir.exists():
        sys.exit(f'{run_dir} exists')
    work, tmp = run_dir / 'work', run_dir / 'tmp'
    work.mkdir(parents=True)
    tmp.mkdir()
    commit = subprocess.run(['git', '-C', str(REPO), 'rev-parse', '--short', rev],
                            capture_output=True, text=True, check=True).stdout.strip()
    arch = subprocess.run(['git', '-C', str(REPO), 'archive', rev], capture_output=True, check=True).stdout
    subprocess.run(['tar', '-x', '-C', str(work)], input=arch, check=True)
    shutil.rmtree(work / 'mermaid/eval/models', ignore_errors=True)
    (work / 'mermaid/eval/matrix/model-runs.jsonl').unlink(missing_ok=True)
    git = ['git', '-C', str(work), '-c', 'user.name=snapshot', '-c', 'user.email=snapshot@localhost']
    subprocess.run(git + ['init', '-q', '-b', 'main'], check=True)
    subprocess.run(git + ['add', '-A'], check=True)
    subprocess.run(git + ['commit', '-q', '-m', f'snapshot of {commit}'], check=True)
    (work / 'mermaid/node_modules').symlink_to(MERMAID / 'node_modules')
    std = sorted(p.name for p in (work / 'mermaid').glob('mermaid-standard-r*.md'))
    prompt = tpl.replace('{WORK}', str(work)).replace('{TMP}', str(tmp))
    (run_dir / 'prompt.txt').write_text(prompt + '\n', encoding='utf-8')
    info = {'prompt': prompt_id, 'prompt_sha256': h, 'docs_commit': commit,
            'standard': re.search(r'r\d+\.\d+\.\d+', std[-1]).group(0) if std else None,
            'work': str(work), 'tmp': str(tmp)}
    (run_dir / 'run.json').write_text(json.dumps(info, indent=1) + '\n', encoding='utf-8')
    print(prompt)


main()
