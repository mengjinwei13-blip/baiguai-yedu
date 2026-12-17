"""Check the source ZIP by rebuilding in a new directory without art dependencies."""
import os, sys, shutil, tempfile, hashlib, json, re, subprocess, zipfile
from pathlib import Path

root=Path(__file__).resolve().parents[1]
def npm_command(env):
    command=shutil.which('npm.cmd' if os.name=='nt' else 'npm')
    if os.name=='nt' and not command:
        for folder in ('PROGRAMW6432','PROGRAMFILES','PROGRAMFILES(X86)'):
            if not env.get(folder):continue
            candidate=Path(env[folder])/'nodejs'/'npm.cmd'
            if candidate.is_file():
                command=str(candidate)
                env['PATH']=str(candidate.parent)+os.pathsep+env.get('PATH','')
                break
    if not command:
        raise SystemExit('未找到 npm。请安装带 npm 的 Node.js 并加入 PATH 后重试。')
    return command
def hashfile(p):return hashlib.sha256(p.read_bytes()).hexdigest()
src=root/'百怪夜渡-工程源码.zip'
env=os.environ.copy()
env.pop('PYTHON_FOR_ART',None)
npm=npm_command(env)
report={'source':hashfile(src),'offline':'--offline' in sys.argv}
with tempfile.TemporaryDirectory(prefix='bgyd-工程测试-') as temp:
    dst=Path(temp).resolve()
    with zipfile.ZipFile(src) as z:
        assert all((dst/f).resolve().is_relative_to(dst) for f in z.namelist())
        z.extractall(dst)
        assert all(hashfile(root/f)==hashfile(dst/f) for f in z.namelist())
        report['files']=len(z.namelist())
    links=[]
    for file in [dst/'README.md',*(dst/'qa/reports').glob('*.md')]:
        for ref in re.findall(r'\]\(([^)]+)\)',file.read_text(encoding='utf8')):
            if '://' in ref or ref.startswith('#'):continue
            target=(file.parent/ref).resolve()
            assert target.is_relative_to(dst) and target.is_file(),(file.name,ref)
            links.append(ref)
    report['local_links']=len(links)
    assert not (dst/'node_modules').exists() and not (dst/'game/lib').exists()
    def run(*args):
        print('npm',' '.join(args),flush=True)
        subprocess.run([npm,*args],cwd=dst,env=env,check=True)
    run('ci','--no-audit','--no-fund','--offline' if '--offline' in sys.argv else '--prefer-offline')
    run('run','build')
    run('run','check')
    run('run','release')
    content={}
    for f in (root/'发行版').rglob('*'):
        if f.is_file():
            p=f.relative_to(root)
            digest=hashfile(dst/p)
            assert digest==hashfile(f),str(p)
            content[str(p)]=digest
    assert len(content)>=5
    report['rebuilt']=content
print(json.dumps(report,ensure_ascii=False,indent=2))
(root/'qa/source-verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),'utf8')

