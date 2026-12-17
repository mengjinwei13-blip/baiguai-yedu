"""Package the offline edition or the reproducible source tree. Run from the project root."""
from pathlib import Path
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
import hashlib,sys,shutil,re,json

root=Path(__file__).resolve().parents[1]

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def package(out,files,origin,verify=False):
    dest=root/out
    files=sorted(set(files))
    for p in files:
        if not p.is_file() or not p.resolve().is_relative_to(origin):
            raise FileNotFoundError(p)
    with ZipFile(dest,'w',compression=ZIP_DEFLATED,compresslevel=7) as z:
        for p in files:z.write(p,p.relative_to(origin))
    with ZipFile(dest) as z:
        assert z.testzip() is None
        assert len(files)==len(z.infolist())
        if verify:
            folder=root/'qa'/'验包'
            z.extractall(folder)
            assert all(digest(p)==digest(folder/p.relative_to(origin)) for p in files)
            tgt=root/'qa'/'独立文件'
            tgt.mkdir(exist_ok=True)
            shutil.copy2(folder/'百怪夜渡.html',tgt/'夜渡 离线验证.html')
    print(out,len(files),dest.stat().st_size,digest(dest))

def source_files():
    for f in ['package.json','package-lock.json','build.mjs','README.md','requirements-art.txt','LICENSE','ASSETS.md','.gitignore','.gitattributes']:
        yield root/f
    for d in ('art','game/images','game/fonts','models','docs','src'):
        for p in (root/d).rglob('*'):
            if not p.is_file() or '__pycache__' in p.parts or p.name in ['adapt.py','reshape.py','skills.py','battle.py'] or p.suffix=='.blend1':continue
            yield p
    tests=root/'qa'
    for p in tests.iterdir():
        if p.suffix in ('.mjs','.py') and p.is_file() and p.name not in {'visual.mjs','sheet.py'}:yield p
    for d in ('interaction','reports','sound-audit','critic','pet-art','keepers','terrain','visualReview'):
        for p in (tests/d).iterdir():
            if not p.is_file():continue
            if d=='visualReview' and p.name not in ('scope.mjs','approach.mjs','landmarks.mjs','review-sheets.py'): continue
            if d=='pet-art' and p.name not in ('check.py','check-preview.mjs','preview.py','preview.template','灵兽形态与动作.html','rank-0.jpg','rank-3.jpg','audit.json','review.jpg'):continue
            if d=='terrain' and p.name not in ('check.mjs','check.json'):continue
            if d=='critic' and p.name!='opening-check.mjs':continue
            if d=='sound-audit' and p.suffix=='.json':yield p
            elif d=='pet-art' or d=='reports' and p.suffix=='.json':yield p
            elif p.suffix in ('.mjs','.py','.md'):yield p
    for f in ('findings.json','storage-result.json','schema-result.json'):
        yield tests/'interaction'/f
    for f in ('complete.json','seals.json','trace.json','ending.jpg','full-dex.jpg','lamps.jpg','all-wishes.jpg','puzzle.jpg','prologue.jpg'):
        yield tests/'tour'/f
    yield tests/'terrain'/'check.json'
    yield tests/'sound-audit'/'百怪夜渡·百声谱.html'
    # Keep linked evidence, excluding unrelated old trials, temporary pages and crash captures.
    for p in (tests/'reports').glob('*.md'):
        for name in re.findall(r'\]\(([^)]+)\)',p.read_text('utf8')):
            if '://' not in name and not name.startswith('#'):
                yield (p.parent/name).resolve()

def github_package():
    """Build a player ZIP containing the reviewed runtime and rights notices only."""
    version=json.loads((root/'package.json').read_text('utf8'))['version']
    if not re.fullmatch(r'\d+\.\d+\.\d+(?:-[0-9a-z.-]+)?',version):
        raise ValueError('Invalid release version')
    dest=root/'qa'/'github'/('v'+version)
    dest.mkdir(exist_ok=True,parents=True)
    archive=dest/f'baiguai-yedu-v{version}-offline.zip'
    prod=root/'发行版'
    files={name:(prod/name).read_bytes() for name in (
        '百怪夜渡.html','玩法说明.txt','授权说明/Three.js-LICENSE.txt',
        '授权说明/MaShanZheng-OFL.txt','授权说明/ZhiMangXing-OFL.txt')}
    if files['玩法说明.txt']!=(root/'docs'/'玩法说明.txt').read_bytes():
        raise ValueError('Please rebuild with npm run release')
    if b'window.__night=' in files['百怪夜渡.html']:
        raise ValueError('Development build is not for distribution')
    files['LICENSE']=(root/'LICENSE').read_bytes()
    rights=(root/'ASSETS.md').read_text('utf8').replace('game/fonts/','授权说明/')
    rights=rights.replace('安装依赖后可在 `node_modules/three/LICENSE` 查看全文，离线版随附副本。','详见 [Three.js](授权说明/Three.js-LICENSE.txt)。')
    files['ASSETS.md']=rights.encode('utf8')
    with ZipFile(archive,'w') as z:
        for name,data in files.items():
            # Fixed metadata lets clean checkouts reproduce the ZIP on the same toolchain.
            entry=ZipInfo(name,date_time=(1980,1,1,0,0,0))
            entry.create_system=3
            entry.external_attr=0o100644<<16
            z.writestr(entry,data,compress_type=ZIP_DEFLATED,compresslevel=7)
    with ZipFile(archive) as z:
        assert set(z.namelist())==set(files) and z.testzip() is None
        assert all(z.read(name)==data for name,data in files.items())
        assert all(link in files for link in re.findall(r'\]\(([^)]+)\)',rights))
    checksum=digest(archive)
    (dest/'SHA256SUMS.txt').write_bytes(f'{checksum}  {archive.name}\n'.encode('ascii'))
    print(archive.relative_to(root),len(files),archive.stat().st_size,checksum)

if __name__=='__main__':
    if '--github' in sys.argv:
        github_package()
    elif '--source' in sys.argv:
        package('百怪夜渡-工程源码.zip',source_files(),root)
    else:
        prod=root/'发行版'
        files=[prod/'百怪夜渡.html',prod/'玩法说明.txt',*sorted((prod/'授权说明').glob('*.txt'))]
        assert len(files)==5
        package('百怪夜渡-归灯卷-离线版.zip',files,prod,verify=True)
        shutil.copy2(root/'百怪夜渡-归灯卷-离线版.zip',root/'百怪夜渡-离线游戏.zip')

