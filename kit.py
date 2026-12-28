"""macOS classroom kit. All action arguments come from the local Terminal."""
import time, hashlib, stat
import collections, datetime, html, http.server, json, os, queue, re, secrets
import shlex, shutil, subprocess, sys, threading, urllib.parse, webbrowser
from pathlib import Path

BASE = Path(__file__).resolve().parent
HOME = Path.home().resolve()
KIT = json.loads((BASE / 'menu.json').read_text(encoding='utf8'))
NAME, CLI = KIT['name'], KIT['cli']
MENU = KIT['actions']
BREW = shutil.which('brew')
PREFIX = Path(BREW).parent.parent if BREW else Path('/opt/homebrew')
VC = HOME / '.local/share/sodam-vercel'
ENV = dict(os.environ, HOMEBREW_NO_AUTO_UPDATE='1', HOMEBREW_NO_INSTALL_UPGRADE='1',
           PATH=f"{PREFIX}/opt/node@24/bin:{os.environ['PATH']}:{HOME}/.local/bin")
if CLI == 'vercel':
    ENV['PATH'] = str(VC/'bin') + ':' + ENV['PATH']
folder = None
recent = collections.deque(maxlen=10)
pending = queue.Queue(1)
busy = False
progress = ''
last = '작업을 고르면 터미널에서 확인을 요청합니다.'
def find(tool):
    return shutil.which(tool, path=ENV['PATH'])

def ask(label):
    text = input(label + ' (빈칸은 취소) > ').strip()
    if not text or text.startswith('-') or any(ord(c)<32 for c in text):
        raise ValueError('입력을 취소했습니다. 옵션으로 시작하는 이름은 사용할 수 없습니다.')
    return text

def confirm(label, word='진행'):
    if input(f'{label} · 계속하려면 {word} 입력 > ').strip() != word:
        raise ValueError('취소했습니다.')


# Config paths are selected here, never supplied by a web form.
def plain_dir(p):
    if HOME not in p.parents or '..' in p.parts or p.resolve()!=p or not p.is_dir() or p.is_mount():
        raise ValueError('홈 밖, 연결된 경로, 마운트 또는 없는 폴더입니다.')
    return p

def inventory(root):
    plain_dir(root)
    rows=[]
    def fail(e):raise e
    for path,dirs,files in os.walk(root,followlinks=False,onerror=fail):
        for name in ['.']+dirs+files:
            item=Path(path)/name
            st=item.lstat()
            if st.st_dev!=root.stat().st_dev:raise ValueError('다른 볼륨을 포함합니다.')
            if not (stat.S_ISREG(st.st_mode) or stat.S_ISDIR(st.st_mode) or stat.S_ISLNK(st.st_mode)):
                raise ValueError('특수 파일은 정리하지 않습니다.')
            rows.append((str(item.relative_to(root)),st.st_dev,st.st_ino,st.st_mtime_ns,st.st_size,st.st_mode))
    return sorted(rows)

def describe(p,rows):
    files=[r for r in rows if stat.S_ISREG(r[-1])]
    print('대상',repr(str(p)),len(files),'파일',sum(r[4] for r in files),'바이트')
    print('최상위 항목', [r[0] for r in rows if '/' not in r[0] and r[0]!='.'])
    print('링크는 따라가지 않습니다. 설정·로그인 토큰·사설 주소·환경변수가 포함될 수 있습니다.')

def gh_configs():
    paths=[HOME/'.config/gh']
    for var in ('GH_CONFIG_DIR','XDG_CONFIG_HOME'):
        if ENV.get(var):
            p=Path(ENV[var]).expanduser()
            if var=='XDG_CONFIG_HOME':p=p/'gh'
            if not os.path.lexists(p):continue
            if p not in paths:
                plain_dir(p)
                if p.name.lower()!='gh' and not (p/'config.yml').is_file():
                    raise ValueError('전용 폴더인지 확인되지 않는 사용자 지정 위치입니다. 별도로 백업하세요.')
                paths.append(p)
    return [plain_dir(p) for p in paths if os.path.lexists(p)]

def backup_gh():
    sources=gh_configs()
    if not sources:
        print('기본 설정 폴더가 없습니다.')
        return
    base=HOME/'Sodam-GH-Backups'
    if any(p==base or p in base.parents or base in p.parents for p in sources):
        raise ValueError('백업 경로가 설정과 겹칩니다.')
    plans=[(p,inventory(p)) for p in sources]
    for p,rows in plans:describe(p,rows)
    print('목적지',base,'· hosts.yml 제외 · 별칭과 사용자 설정에는 비밀값이 포함될 수 있습니다. 평문 백업입니다.')
    confirm('백업 실패 시 제거가 중단됩니다. 백업은 공유하지 마세요','백업')
    base.mkdir(mode=0o700,exist_ok=True)
    plain_dir(base)
    target=base/(datetime.datetime.now().strftime('%Y%m%d-%H%M%S')+'-'+secrets.token_hex(4))
    target.mkdir(mode=0o700)
    print('백업 위치',target,'· 완료 표시가 없으면 불완전한 사본입니다.')
    for i,(p,rows) in enumerate(plans,1):
        dest=target/str(i)
        dest.mkdir(mode=0o700)
        print(i,repr(str(p)))
        for rel,dev,ino,mtime,size,mode in rows:
            if rel=='.' or 'hosts.yml' in [part.casefold() for part in Path(rel).parts]:continue
            if stat.S_ISLNK(mode):raise ValueError('설정 안에 링크가 있어 백업을 중단했습니다.')
            src=p/rel
            if src.resolve()!=src:raise ValueError('설정 경로가 바뀌었습니다.')
            out=dest/rel
            if stat.S_ISDIR(mode):out.mkdir(exist_ok=True,mode=0o700);continue
            with os.fdopen(os.open(src,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f, out.open('xb') as w:
                st=os.fstat(f.fileno())
                if st.st_nlink!=1 or (st.st_dev,st.st_ino)!=(dev,ino):raise ValueError('연결된 파일 또는 변경된 파일입니다.')
                digest=hashlib.sha256()
                for block in iter(lambda:f.read(65536),b''):
                    w.write(block)
                    digest.update(block)
            other=hashlib.sha256()
            with out.open('rb') as f:
                for block in iter(lambda:f.read(65536),b''):other.update(block)
            if digest.digest()!=other.digest():raise ValueError('백업 대조 실패')
        if inventory(p)!=rows:raise ValueError('백업 중 설정이 바뀌었습니다.')
    print('백업 대조 완료',target)

def clean_local(kind):
    if kind=='backup':
        backup_gh()
        return '백업 점검 종료 · 저장 여부와 위치는 터미널에서 확인하세요.'
    candidates=[]
    if kind=='ghdata':
        candidates=[(HOME/d,e) for d,e in [('.config/gh','계정 연결·별칭·설정이 사라집니다. hosts.yml은 백업에서 제외합니다.'),('.local/share/gh','설치한 gh 확장과 데이터가 사라집니다.'),('.local/state/gh','gh 로컬 상태가 초기화됩니다.')]]
    elif kind=='supaconfig':
        candidates=[(HOME/'.supabase','이 Mac의 Supabase 사용자 설정과 파일에 저장된 로그인이 사라집니다.')]
    elif kind=='npx':
        cache=HOME/'.npm/_npx'
        if cache.is_dir():
            for p in sorted(plain_dir(cache).iterdir()):
                if not re.fullmatch('[a-fA-F0-9]{8,64}',p.name) or p.is_symlink() or not p.is_dir():continue
                module=p/'node_modules/supabase'
                if module.is_dir() and module.resolve()==module:
                    candidates.append((p,'Supabase가 들어 있는 이 캐시 묶음 전체와 함께 설치된 의존성이 사라져 다시 다운로드할 수 있습니다.'))
    elif kind=='vcglobal':
        candidates=[(HOME/d,'Vercel 사용자 설정 및 파일 기반 로그인 상태를 잃을 수 있습니다.') for d in ('.vercel','Library/Application Support/com.vercel.cli','.local/share/com.vercel.cli')]
    elif kind=='vckit':
        candidates=[(BASE/'.vercel','이 키트 폴더의 .vercel 연결과 환경설정만 옮깁니다.')]
    elif kind=='vclocal':
        if not folder:raise ValueError('먼저 실습 폴더를 고르세요.')
        candidates=[(plain_dir(folder)/'.vercel','선택한 폴더의 연결 ID·받아 둔 환경설정·빌드 출력이 사라집니다. 서버 프로젝트는 유지됩니다.')]
    else:raise ValueError('알 수 없는 정리 요청입니다.')
    planned=[(p,why,inventory(p)) for p,why in candidates if os.path.lexists(p)]
    if not planned:return '기본 위치에 일치하는 대상이 없습니다.'
    print('휴지통으로 옮깁니다. 비우기 전까지 디스크에 남습니다. 키체인 및 서버의 권한은 철회되지 않습니다.')
    for p,why,rows in planned:
        describe(p,rows)
        print(why)
    if kind=='ghdata':
        backup_gh()
        if ENV.get('GH_CONFIG_DIR'):print('사용자 지정 GH_CONFIG_DIR은 정리 목록에 별도로 추가하지 않습니다.')
    chosen=[]
    for p,why,rows in planned:
        print(repr(str(p)),why)
        if input('선택하려면 이 폴더 이름을 입력하세요. Enter는 건너뜁니다 > ').strip()==p.name:chosen.append((p,rows))
    if not chosen:return '선택한 대상이 없어 취소했습니다.'
    trash=plain_dir(HOME/'.Trash')
    print('선택 목록', [str(p) for p,_ in chosen], '→',trash)
    confirm('선택 항목 전체를 휴지통으로 이동합니다. 다른 앱과 작업을 먼저 닫으세요','휴지통 이동')
    if any(inventory(p)!=rows for p,rows in chosen):raise ValueError('대상이 바뀌었습니다. 처음부터 다시 확인하세요.')
    moved=0
    for p,rows in chosen:
        dest=trash/('Sodam-'+secrets.token_hex(8)+'-'+p.name)
        if os.path.lexists(dest) or inventory(p)!=rows or plain_dir(trash)!=trash:raise ValueError('대상이 변경되었습니다. 앞선 이동 내역을 확인하세요.')
        p.rename(dest)
        moved+=1
        print('이동 완료',repr(str(p)),'→',repr(str(dest)))
    return f'{moved}개 휴지통 이동 완료 · 복구 경로는 터미널을 확인하세요.'

ERRORS=[
 ('docker daemon|docker api|docker is not running','Docker 엔진에 연결하지 못했습니다. Docker Desktop이 준비됐는지와 로컬 컨텍스트를 확인하세요.'),
 ('supabase init --force|config[.](toml|jsonc|json).*exists','이미 초기화한 폴더입니다. 설정을 덮어쓰지 말고 프로젝트 연결 단계로 이동하세요.'),
 ('password authentication failed|SUPABASE_DB_PASSWORD','DB 암호 인증에 실패했습니다. 로그인 계정과 DB 암호는 다릅니다. 실습 프로젝트의 암호를 확인하세요.'),
 ('cannot find project ref|supabase link|not linked','프로젝트 연결 정보가 없습니다. 폴더를 다시 고르고 프로젝트 연결을 확인하세요.'),
 ('missing_scope|provide --scope','Vercel 팀을 정하지 못했습니다. 팀 목록에서 대상 팀을 확인하고 팀 바꾸기를 선택하세요.'),
 ('project names can be up to|invalid project name','프로젝트 이름을 확인하세요. 영문 소문자와 숫자, 하이픈으로 짧게 정해 보세요.'),
 ('build failed|error: .*build|command .* exited with','빌드가 실패했습니다. 빌드 기록의 첫 오류와 프로젝트 루트, 환경변수 이름을 확인하세요.'),
 ('unauthorized|logged out|not logged in|not authenticated|access token not provided|invalid access token|token is not valid|no existing credentials|vercel login|http 401','로그인이 필요하거나 만료됐습니다. 계정 확인 후 해당 도구에서 다시 로그인하세요.'),
 ('http 403|forbidden|insufficient scope','접근 권한이 없습니다. 대상 계정과 조직 권한을 확인하세요.'),
 ('enotfound|econnrefused|econnreset|etimedout|eai_again|getaddrinfo|fetch failed|deadline exceeded|network|timed out|could not resolve','네트워크 또는 응답 지연 문제입니다. 연결과 서비스 상태를 확인하고 이미 반영된 작업은 반복하지 마세요.'),
 ('eperm|eacces|ebusy|permission denied|not writable','파일 접근이 거부됐습니다. 사용 중인 창과 실습 폴더의 쓰기 권한을 확인하세요. 보안 기능을 끄지 마세요.'),
 ('already exists|already installed','같은 이름의 항목이 있습니다. 기존 파일과 설치 버전을 확인한 뒤 다른 이름을 사용하세요.'),
 ('no available formula|no cask|no formula','Homebrew 목록에서 찾지 못했습니다. 패키지 이름과 지원 버전을 확인하세요.'),
 ('command not found|no such file|not found','명령이나 경로를 찾지 못했습니다. 설치 경로 점검을 누르고 터미널을 다시 여세요.'),
 ('no space left|enospc','저장 공간이 부족합니다. 추가 설치를 멈추고 필요한 여유 공간을 확인하세요.')]
def explain(code,raw=b''):
    if CLI=='gh' and code==4:return 'GitHub 로그인이 필요합니다. 계정 확인 후 로그인하세요.'
    text=(raw or b'').decode('utf8','replace') if isinstance(raw,bytes) else str(raw or '')
    for pattern,msg in ERRORS:
        if re.search(pattern,text,re.I):return msg
    return '터미널의 첫 오류와 대상 폴더를 확인하세요. 오류 안내에서 같은 증상을 찾으세요. 원문에 키가 있을 수 있습니다.'

def run(args, cwd=HOME, out=None, capture=False):
    print('→',shlex.join(args),flush=True)
    # Vercel CLI prints results and follow-up questions on stderr, so never hide it.
    interactive=CLI=='vercel' or args[1] in ('auth','login','logout','dev','init','link','switch','repo','pr','issue','gist','codespace','env','secrets','deploy','db','functions','migration','start','stop','remove','install','upgrade','uninstall')
    result = subprocess.run(args,cwd=cwd,env=ENV,stdout=subprocess.PIPE if capture else out,
                            stderr=subprocess.STDOUT if capture else (None if interactive else subprocess.PIPE))
    if result.returncode:
        raise subprocess.CalledProcessError(result.returncode,args,output=result.stdout if capture else None,stderr=result.stderr)
    if capture:
        return result.stdout.decode('utf8','replace')

def pick():
    global folder
    value = subprocess.check_output(['/usr/bin/osascript','-e',
        'POSIX path of (choose folder with prompt "실습 프로젝트 폴더를 선택하세요")'])
    p = Path(value.decode().rstrip('\n')).resolve(strict=True)
    blocked = [HOME,HOME/'Downloads',HOME/'Documents',HOME/'Desktop',BASE]
    if HOME not in p.parents or p in blocked or p in BASE.parents or BASE in p.parents or p.relative_to(HOME).parts[0] == 'Library' or any(x.startswith('.') for x in p.relative_to(HOME).parts):
        raise ValueError('홈 안에 별도로 만든 실습 폴더를 선택하세요. 키트와 숨김 폴더는 제외합니다.')
    folder = p
    return '폴더 선택 완료 · '+p.name

def packages(spec):
    if not BREW:
        raise ValueError('Homebrew가 필요합니다. 사용안내.txt를 확인하세요.')
    mode, *items = spec.split()
    if '*' in items:
        options = KIT['packages']
        for i,k in enumerate(options,1): print(i,k)
        ids = ask('번호를 공백으로 구분').split()
        if not all(x.isdecimal() and 1<=int(x)<=len(options) for x in ids):
            raise ValueError('표시된 번호만 입력하세요.')
        items = list(dict.fromkeys(options[int(x)-1] for x in ids))
    global progress
    if mode=='uninstall' and NAME=='Dev' and 'gh' in items:
        confirm('선택 목록의 GitHub CLI 제거 전 백업을 점검합니다')
        backup_gh()
    if mode=='uninstall' and NAME=='Dev':
        print('이전에 직접 설치했던 도구도 제거 대상입니다. 아래 패키지를 확인하세요.')
    print('Homebrew',{'install':'설치','uninstall':'제거','upgrade':'업데이트','check':'점검'}[mode], *items)
    confirm('설치 목록만 읽습니다' if mode=='check' else '기존 설치에도 영향을 줄 수 있습니다', '제거' if mode=='uninstall' else '진행')
    installed = {}
    for kind in ('--formula','--cask'):
        installed[kind] = set(run([BREW,'list',kind,'--full-name'],capture=True).split())
    report = []
    for item in items:
        progress=f'{len(report)+1}/{len(items)} · {item} 처리 중'
        kind = '--cask' if item.startswith('@') else '--formula'
        pkg = item.lstrip('@')
        found = any(x.split('/')[-1]==pkg.split('/')[-1] for x in installed[kind])
        if mode=='uninstall' and found and NAME=='Dev' and len(items)>1 and input(pkg+' 제거 승인 시 제거 입력 > ').strip()!='제거':
            report.append(pkg+' 건너뜀')
            continue
        if mode=='check' or found==(mode=='install'):
            result = '설치됨' if found else '없음'
            if found and mode=='check':
                result = run([BREW,'list',kind,'--versions',pkg],capture=True).strip() or result
        else:
            try:
                run([BREW,mode,kind,pkg])
                result = '완료'
            except subprocess.CalledProcessError as err:
                result = '실패 · '+explain(err.returncode,err.stderr or err.output)
                if mode=='install' and input(pkg+' 설치를 한 번 더 시도하려면 재시도 입력 > ').strip()=='재시도':
                    try:
                        run([BREW,mode,kind,pkg])
                        result='재시도 완료'
                    except subprocess.CalledProcessError:pass
        print(pkg,result)
        report.append(pkg+' '+result)
    summary=' · '.join(report)
    if NAME=='Dev':
        log = HOME/'Library/Logs/SodamDev'
        log.mkdir(exist_ok=True,parents=True)
        with (log/datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f.txt')).open('x') as f:
            print(mode,*report,sep='\n',file=f)
    return summary

def takes_back(folder):
    # True if an upload ignore file might re-include a file Vercel skips by default.
    # Instead of copying Vercel's matching rules, any non-comment line with "!" counts.
    for root,dirs,files in os.walk(folder):
        dirs[:]=[d for d in dirs if d not in ('.git','node_modules','.next','.vercel')]
        for n in files:
            if n.lower() in ('.vercelignore','.nowignore'):
                rules = (Path(root)/n).read_text(encoding='utf8',errors='replace').splitlines()
                if any('!' in r and not r.startswith('#') for r in rules):
                    return True
    return False

def token_only(path):
    # `vercel link` and `vercel env pull` write .env.local by themselves: a header, a comment
    # listing variable names, and a short-lived token. Any other line in it still blocks,
    # and so does an ignore rule that could put the file back into the upload.
    if CLI!='vercel' or path.is_symlink() or not path.is_file() or path.stat().st_size>16384 or takes_back(path.parent):
        return False
    lines = [x.strip() for x in path.read_text(encoding='utf8',errors='replace').splitlines()]
    return all(not x or x=='# Created by Vercel CLI' or x.startswith(('# vercel-env-pull: {','VERCEL_OIDC_TOKEN=')) for x in lines)

def guard(p):
    if not any((p/n).is_file() for n in ('package.json','vercel.json','index.html','requirements.txt','pyproject.toml','next.config.js','go.mod')):
        raise ValueError('프로젝트 루트 파일이 없습니다. 사용안내.txt를 확인하세요.')
    def fail(e): raise e
    for root,dirs,files in os.walk(p,onerror=fail):
        for n in dirs+files:
            if (Path(root)/n).is_symlink():
                raise ValueError('링크가 포함된 폴더입니다. 별도 실습 사본을 사용하세요.')
            if re.search(r'^([.]env($|[.])|[.]npmrc$|[.]ssh$|id_rsa|id_ed25519|credentials|service.account)|[.](pem|key|p12|pfx)$',n,re.I) and not (Path(root)/n==p/'.env.local' and token_only(p/'.env.local')):
                raise ValueError('민감 파일 의심 항목이 있습니다. 비밀값이 없는 실습 사본만 사용하세요.')
        dirs[:]=[d for d in dirs if d not in ('.git','node_modules','.next','.vercel')]


def wait_docker():
    global progress
    # A remote Docker context must not start or stop someone else's containers.
    if not find('docker'):
        raise ValueError('Docker Desktop과 docker 명령을 준비하세요.')
    if ENV.get('DOCKER_HOST') or ENV.get('DOCKER_CONTEXT'):
        raise ValueError('지정된 Docker 환경이 있습니다. 로컬 기본 환경에서만 진행하세요.')
    context=run(['docker','context','show'],capture=True).strip()
    if context not in ('default','desktop-linux'):
        raise ValueError('로컬 Docker 컨텍스트를 확인하세요.')
    endpoint=run(['docker','context','inspect',context,'--format','{{.Endpoints.docker.Host}}'],capture=True).strip()
    if not endpoint.startswith('unix://'):
        raise ValueError('로컬 Docker 소켓이 아닙니다.')
    print('Docker 대상',context,endpoint)
    deadline=time.monotonic()+180
    opened=False
    while time.monotonic()<deadline:
        progress='Docker 준비 확인 중 · 남은 시간 약 %d초' % max(0,deadline-time.monotonic())
        try:
            if subprocess.run(['docker','info'],env=ENV,cwd=HOME,stdout=subprocess.DEVNULL,
                              stderr=subprocess.DEVNULL,timeout=max(.1,min(5,deadline-time.monotonic()))).returncode==0:
                progress='Docker 준비 완료'
                return
        except subprocess.TimeoutExpired:pass
        if not opened:
            confirm('이 Mac에서 Docker Desktop을 열면 기존 컨테이너가 재시작될 수 있습니다','열기')
            run(['/usr/bin/open','-a','Docker'])
            opened=True
            deadline=time.monotonic()+180
        time.sleep(min(2,max(0,deadline-time.monotonic())))
    raise ValueError('Docker가 3분 안에 준비되지 않아 요청한 작업을 중단했습니다.')

def check_key(kind,raw):
    path=Path(raw).expanduser().resolve(strict=True)
    if not path.is_file() or path.stat().st_size>1024*1024:
        raise ValueError('공개키 파일을 선택하세요.')
    data=path.read_bytes().strip()
    if b'PRIVATE KEY' in data or b'SECRET KEY' in data:
        raise ValueError('개인키는 등록할 수 없습니다.')
    if kind=='ssh-key':
        if not re.fullmatch(rb'(ssh-|ecdsa-|sk-)[^ \r\n]+ [A-Za-z0-9+/=]+(?: [^\r\n]*)?',data):
            raise ValueError('한 줄짜리 SSH 공개키를 선택하세요.')
    elif not (data.startswith(b'-----BEGIN PGP PUBLIC KEY BLOCK-----') and data.endswith(b'-----END PGP PUBLIC KEY BLOCK-----')):
        raise ValueError('텍스트 형식의 GPG 공개키를 선택하세요.')
    return str(path),hashlib.sha256(data).hexdigest()

def api_request(kind,cwd):
    endpoint='graphql' if kind=='graphql' else ask('GitHub API 경로 (예 /repos/owner/repo)')
    if '://' in endpoint or endpoint.startswith('//') or any(c.isspace() for c in endpoint):
        raise ValueError('호스트를 제외한 API 경로만 입력하세요.')
    args=['gh','api',endpoint]
    payload=None
    if kind=='graphql':
        query=ask('GraphQL 한 줄 질의 또는 변경문 · 비밀값 금지')
        payload=json.dumps({'query':query})
        print('질의',query)
    elif kind=='POST':
        text=input('전송할 한 줄 JSON · 본문 없음은 Enter · 비밀값 금지 > ').strip()
        if text:
            payload=json.dumps(json.loads(text),ensure_ascii=False)
            print('본문',ascii(payload))
    if kind!='graphql':args+=['--method',kind]
    if payload is not None:args+=['--input','-']
    print('대상',ENV.get('GH_HOST') or 'github.com',shlex.join(args))
    confirm('결과가 터미널에 표시됩니다. POST와 GraphQL은 원격 데이터를 변경·삭제할 수 있습니다','요청')
    subprocess.run(args,cwd=cwd,env=ENV,input=payload,text=True,check=True)
    return 'API 처리 완료 · 출력은 터미널에서만 확인하세요.'

def project_ref(cwd):
    path=cwd/'supabase/.temp/project-ref'
    if path.is_file() and not path.is_symlink() and path.resolve()==path:
        value=path.read_text().strip()
        if re.fullmatch('[a-z0-9]{8,40}',value):return value
    raise ValueError('연결된 프로젝트 ID를 확인할 수 없습니다. 먼저 프로젝트를 연결하세요.')

def sensitive(args,cwd):
    print('대상',shlex.join(args))
    confirm('화면 공유와 녹화를 중지하세요. 민감 정보가 터미널 스크롤 기록에 남습니다','표시')
    subprocess.run(args,cwd=cwd,env=ENV,check=True)
    return '민감 정보 출력 종료 · 터미널 기록을 확인하세요.'

def github_target(args,cwd):
    print('GitHub 호스트', ENV.get('GH_HOST') or 'github.com')
    confirm('먼저 활성 계정과 필요한 대상 정보를 조회합니다','조회')
    run(['gh','auth','status'],cwd)
    if args[1] in ('ssh-key','gpg-key') and args[2]=='delete':
        run(['gh',args[1],'list'],cwd)
    if args[1:3]==['repo','delete']:
        if not re.fullmatch(r'[\w.-]+/[\w.-]+',args[3]):raise ValueError('소유자/저장소를 입력하세요.')
        run(['gh','repo','view',args[3],'--json','url,visibility'],cwd)
        confirm('저장소와 이슈·설정이 삭제됩니다. 대상 이름을 다시 입력하세요',args[3])
    if cwd!=HOME and args[1] in ('pr','issue','release','run','workflow','label','browse','codespace','repo') and args[1:3]!=['repo','clone']:
        target=run(['gh','repo','view','--json','nameWithOwner','--jq','.nameWithOwner'],cwd,capture=True).strip()
        if not re.fullmatch(r'[\w.-]+/[\w.-]+',target): raise ValueError('저장소를 확인하세요.')
        print('선택 폴더의 저장소',target)

def task(index):
    global progress
    progress="터미널에서 대상과 명령을 확인하세요."
    group,label,spec = MENU[index]
    print('\n',NAME,group,'/',label)
    if spec.startswith('care:'):return clean_local(spec[5:])
    if spec=='help-errors':
        for pattern,msg in ERRORS:print(pattern,'→',msg)
        return '터미널에서 오류별 안내를 확인하세요.'
    if spec=='folder': return pick()
    if spec=='doctor':
        tools = ['brew','git','node','npm','python3','docker'] + ([CLI] if CLI else [])
        return ' · '.join(t+(' 있음' if find(t) else ' 없음') for t in tools)
    if spec=='brew uninstall gh':
        confirm('GitHub CLI 제거 전 설정을 먼저 백업합니다. 로그인은 필요하면 먼저 직접 해제하세요.')
        backup_gh()
    if spec.startswith('brew '): return packages(spec[5:])
    if spec.startswith('npm '):
        mode = spec.split()[1]
        if not find('npm'): raise ValueError('먼저 Node.js를 설치하세요.')
        print('Vercel CLI',mode)
        confirm('전용 경로 '+str(VC), '제거' if mode=='uninstall' else '진행')
        run(['npm',mode,'--global','--prefix',str(VC),'vercel' if mode=='uninstall' else 'vercel@latest'])
        return '전용 경로 작업 완료'
    if spec=='docker':
        confirm('로컬 Docker 상태 확인 및 준비')
        wait_docker()
        return 'Docker 준비 완료'
    if spec=='versions':
        return packages('check '+' '.join(KIT['packages']))
    if not find(CLI): raise ValueError('설치 메뉴를 먼저 확인하세요.')
    local = spec.startswith('~')
    if local and (not folder or folder.resolve(strict=True)!=folder):
        raise ValueError('먼저 실습 폴더를 선택하세요.')
    cwd = folder if local else HOME
    print('작업 위치', cwd)
    if group in ('삭제','공개','원격 변경'):
        print('대상과 계정을 확인하세요. 외부 변경 또는 데이터 손실이 발생할 수 있습니다.')
    if spec.startswith('api:'):
        github_target(['gh','api'],cwd)
        return api_request(spec[4:],cwd)
    if spec=='~direct':
        print('셸 명령·토큰·비밀번호 금지. 실행 결과는 터미널에만 표시됩니다.')
        parts=shlex.split(ask(CLI+' 뒤에 올 하위 명령과 인수'))
        if not parts or not re.fullmatch(r'[a-z][a-z0-9-]*',parts[0]): raise ValueError('하위 명령을 입력하세요.')
        if CLI=='gh':
            github_target(['gh','direct'],cwd)
        elif CLI=='supabase':
            try:print('연결된 프로젝트',project_ref(cwd))
            except ValueError:print('연결 정보 없음 · 인수에서 프로젝트를 명시하세요.')
        print('직접 명령은 파일·원격 데이터 변경 및 삭제, 비용 발생, 확장 실행이 가능합니다.')
        print(shlex.join([CLI]+parts))
        confirm('현재 계정·대상을 확인하세요. 자동 보호 검사 없이 공식 CLI를 호출합니다','직접 실행')
        subprocess.run([CLI]+parts,cwd=cwd,env=ENV,check=True)
        return '직접 명령 종료'
    if local and CLI=='supabase':
        ref=cwd/'supabase/.temp/project-ref'
        if ref.is_file() and not ref.is_symlink():
            value=ref.read_text().strip()
            if re.fullmatch('[a-z0-9]{8,40}',value): print('연결 프로젝트',value)
    if local and CLI=='vercel':
        meta=cwd/'.vercel/project.json'
        project=None
        if meta.is_file() and meta.resolve()==meta:
            data=json.loads(meta.read_text())
            project=data.get('projectId')
            print('연결 조직과 프로젝트',ascii(data.get('orgId')),ascii(project))
        if not project:
            print('연결 정보 없음 · CLI에서 대상 확인')
            if spec.split()[0] in ('~deploy','~env','~pull'):
                raise ValueError('먼저 실습 폴더를 대상 프로젝트에 연결하세요.')
    tokens=spec.lstrip('~').split()
    save=tokens[-1]=='SAVE'
    if save: tokens.pop()
    args=[CLI]
    for t in tokens:
        if t.startswith('?'): args.append(ask(t[1:].replace('_',' ')))
        else: args.append(t)
    key_check=None
    if CLI=='gh' and args[1] not in ('--version','--help','auth'):
        github_target(args,cwd)
        if args[1] in ('ssh-key','gpg-key') and args[2]=='add':
            args[3],key_check=check_key(args[1],args[3])
            print('보낼 공개키 파일의 SHA-256',key_check)
        if args[1] in ('ssh-key','gpg-key') and args[2]=='delete':
            confirm('키를 삭제하면 기존 인증 또는 서명 검증에 영향이 있습니다. 키 ID 재입력',args[3])
    if CLI=='gh' and args[1:3] in (['auth','logout'],['auth','switch'],['auth','refresh']):
        github_target(args,cwd)
    if CLI=='gh' and args[1:3]==['auth','token']:
        github_target(args,cwd)
        return sensitive(args,cwd)
    if CLI=='supabase':
        pair=tuple(args[1:3])
        if pair==('projects','api-keys'):
            if not re.fullmatch('[a-z0-9]{8,40}',args[3]):raise ValueError('프로젝트 ID를 확인하세요.')
            return sensitive(args[:3]+['--remote='+args[3]],cwd)
        if args[1]=='local-reveal':
            confirm('로컬 Docker 상태를 확인합니다')
            wait_docker()
            return sensitive(['supabase','status'],cwd)
        if local and (args[1] in ('storage','domains','sso','secrets','inspect') or
                pair in (('db','pull'),('db','push'),('db','dump'),('functions','list'),('functions','delete'),('functions','deploy'),('migration','list')) or '--remote' in args):
            remote=project_ref(cwd)
            print('온라인 대상',remote)
            args=[a for a in args if a!='--remote']+['--remote='+remote]
        if args[1] in ('start','stop','status') or pair in (('db','reset'),('db','diff'),('db','lint'),('db','pull'),('db','dump'),('functions','serve'),('migration','up')) or '--local' in args:
            confirm('이 작업에 필요한 로컬 Docker 상태를 확인합니다')
            wait_docker()
            progress='Docker 준비 완료 · 터미널을 확인하세요.'
    if CLI=='vercel' and (group in ('공개','삭제','환경과 도메인') or args[1] in ('logout','switch','link','pull')):
        confirm('활성 Vercel 계정을 조회합니다','조회')
        run(['vercel','whoami'],cwd)
    if CLI=='vercel' and args[1] in ('deploy','dev','link','pull'): guard(cwd)
    if CLI=='supabase' and args[1:3]==['functions','deploy'] and len(args)==4:
        directory=cwd/'supabase/functions'
        if not directory.is_dir():raise ValueError('함수 폴더가 없습니다.')
        print('로컬 함수 후보', [f.name for f in directory.iterdir() if f.is_dir() and not f.name.startswith(('_','.'))])
    if CLI=='supabase' and args[1:3]==['db','push']:
        confirm('먼저 변경 예정 목록을 조회합니다')
        run(args+['--dry-run'],cwd)
    if CLI=='vercel' and args[1:3]==['env','pull'] and os.path.lexists(cwd/'.env.local') and not token_only(cwd/'.env.local'):
        raise ValueError('기존 .env.local 보호를 위해 중단했습니다.')
    if CLI=='supabase' and args[1:]==['start']:
        confirm('로컬 컨테이너를 시작하고 이미지 다운로드 및 키 출력이 발생할 수 있습니다. 화면 공유를 끄세요','시작')
    if CLI=='supabase' and args[1:]==['status']:
        confirm('상태만 확인합니다. 연결 정보와 키는 표시하지 않습니다')
        subprocess.run(args,env=ENV,cwd=cwd,stdout=subprocess.DEVNULL,check=True)
        return '로컬 상태 조회 성공'
    print(shlex.join(args))
    if save:
        suffix='.ts' if 'types' in args else '.sql'
        dest=cwd/('export-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S')+suffix)
        print('새 파일 저장',dest)
    warning={'삭제':'대상을 제거하거나 기존 데이터를 잃을 수 있습니다.',
             '공개':'외부 전송·공개 주소 변경 또는 비용이 발생할 수 있습니다.',
             '원격 변경':'계정이나 원격 프로젝트 내용·권한이 변경될 수 있습니다.'}
    effects={'db reset':'로컬 DB를 비우고 마이그레이션부터 다시 적용합니다.',
             'db push':'위 변경 목록을 원격 DB에 적용합니다.',
             'functions deploy':'선택한 함수 또는 모든 함수 코드를 원격 서버에 올립니다.',
             'secrets set':'파일에 담긴 비밀값을 전송합니다. 같은 이름의 값이 교체될 수 있습니다.',
             'deploy --prod':'현재 폴더를 업로드하고 운영 주소의 내용을 바꿉니다.',
             'deploy':'현재 폴더를 업로드하여 미리보기 URL을 만듭니다.',
             'ssh-key add':'이 계정에 SSH 인증용 공개키를 등록합니다.',
             'gpg-key add':'이 계정에 서명 검증용 공개키를 등록합니다.',
             'repo delete':'원격 저장소를 영구 삭제합니다.',
             'stop --no-backup':'백업 없이 중지하여 로컬 DB 데이터가 사라질 수 있습니다.'}
    action=' '.join(args[1:3])
    if action in effects:print(effects[action])
    print(warning.get(group,'위 대상에 표시된 명령을 실행합니다. 계정, 파일 또는 서비스 상태가 바뀔 수 있습니다.'))
    progress='터미널에서 최종 확인을 기다립니다.'
    confirm(label,'확인' if group in warning else '진행')
    if CLI=='supabase' and local and any(a.startswith('--remote=') for a in args):
        if '--remote='+project_ref(cwd) not in args:raise ValueError('대상 프로젝트가 변경되었습니다.')
    if CLI=='vercel' and local and args[1] in ('deploy','env','pull'):
        if meta.resolve()!=meta or json.loads(meta.read_text())!=data:raise ValueError('연결 정보가 변경되었습니다.')
    if key_check and check_key(args[1],args[3])[1]!=key_check:raise ValueError('선택한 공개키가 변경됐습니다.')
    progress=label+' 진행 중 · 상세 출력은 터미널에서 확인하세요.'
    if save:
        with dest.open('xb') as output: run(args,cwd,output)
        return '저장 완료 · '+dest.name
    if group=='조회' and CLI=='gh' and args[1] in ('pr','issue','release','run') and args[2]=='list':
        view=run(args,cwd,capture=True)[:4000] or '조회 결과 없음'
        print(view)
        return view
    run(args,cwd)
    return '완료 · '+label

def perform(i):
    global last
    try: last=task(i)
    except (json.JSONDecodeError,UnicodeError):last='입력 데이터 형식이나 문자 인코딩을 확인하세요.'
    except subprocess.CalledProcessError as e:
        last=f'중단 또는 실패 ({e.returncode}) · '+explain(e.returncode,e.stderr or e.output)
    except subprocess.TimeoutExpired:last='시간이 초과되었습니다.'
    except PermissionError:last='권한이 없습니다. 설정이나 휴지통 접근이 차단되면 작업을 멈추고 Finder에서 대상을 확인하세요.'
    except FileNotFoundError:last='실행 파일 또는 폴더가 없습니다. 경로 점검 후 다시 선택하세요.'
    except (OSError,ValueError,KeyboardInterrupt,AttributeError) as e: last='중단 · '+str(e) if isinstance(e,ValueError) else '중단 · 경로와 권한을 확인하세요.'
    print(last)
    recent.appendleft(MENU[i][1]+' / '+last.splitlines()[0][:65])

def terminal():
    while True:
        for i,(g,l,_) in enumerate(MENU,1): print(i,g,'·',l)
        choice=input('번호 입력 · 0 종료 > ').strip()
        if choice=='0': return
        if choice.isdecimal() and 1<=int(choice)<=len(MENU):
            perform(int(choice)-1)
            input('목록으로 돌아가려면 Enter > ')

def page():
    esc=html.escape
    rows={}
    for i,(g,l,s) in enumerate(MENU):
        rows.setdefault(g,[]).append(f'<button name="id" value="{i}">{esc(l)}</button>')
    groups=''.join('<section><h2>'+esc(g)+'</h2>'+''.join(btn)+'</section>' for g,btn in rows.items())
    state=progress if busy else last
    status='설치 경로 확인됨' if find(CLI or 'brew') else '설치 경로 없음'
    content=f'''<small>MAC / {NAME}</small><h1>{NAME} 실습</h1><p>{esc(KIT["flow"])}</p>
    <aside><b>{CLI or "Homebrew"} · {status}</b><p>작업 폴더 · {esc(folder.name if folder else "미선택")}</p>
    <pre role="status">{esc(state)}</pre><a href="/">상태와 결과 새로고침 ↻</a></aside>
    <form method="post" action="/run"><input type="hidden" name="nonce" value="{key}">
    <fieldset {"disabled" if busy else ""}>{groups}</fieldset></form>
    <details><summary>이번 창의 최근 작업</summary><pre>{esc(chr(10).join(recent.copy()))}</pre></details>'''
    helptext='<details><summary>오류별 원인과 해결 방법</summary>'+''.join('<p><b>'+esc(pattern)+'</b><br>'+esc(msg)+'</p>' for pattern,msg in ERRORS)+'</details>'
    return template.replace('<!--KIT-->',content).replace('<!--ERRORS-->',helptext).encode()

class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self,*args): pass
    def setup(self):
        super().setup()
        self.connection.settimeout(5)
    def reply(self,status,body=b'',mime='text/html; charset=utf-8'):
        self.send_response(status)
        self.send_header('Cache-Control','no-store')
        self.send_header('Content-Type',mime)
        self.send_header('Content-Security-Policy',"default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; frame-ancestors 'none'; connect-src 'self'; form-action 'self'; base-uri 'none'")
        self.send_header('Content-Length',str(len(body)))
        if status==303:self.send_header('Location','/')
        self.end_headers()
        self.wfile.write(body)
    def do_GET(self):
        if self.headers.get('Host')!=host:return self.reply(404)
        if self.path=='/state':
            data=dict(busy=busy,text=progress if busy else last,folder=folder.name if folder else '미선택',
                      installed=bool(find(CLI or 'brew')),recent=list(recent))
            return self.reply(200,json.dumps(data).encode(),'application/json')
        if self.path!='/':return self.reply(404)
        self.reply(200,page())
    def do_POST(self):
        global busy
        if self.path!='/run' or self.headers.get('Host')!=host or self.headers.get('Origin')!='http://'+host or self.headers.get_content_type()!='application/x-www-form-urlencoded':return self.reply(403)
        try:
            size=int(self.headers.get('Content-Length','0'))
            if not 0<size<=512:raise ValueError()
            data=urllib.parse.parse_qs(self.rfile.read(size).decode(),max_num_fields=2)
            if not secrets.compare_digest(data['nonce'][0],key):return self.reply(403)
            i=int(data['id'][0])
            if not 0<=i<len(MENU):raise ValueError()
        except (KeyError,ValueError,TypeError):return self.reply(400)
        if not busy:
            busy=True
            pending.put_nowait(i)
        self.reply(303)

if __name__=='__main__':
    os.umask(0o077)
    try:
        if '--terminal' in sys.argv:terminal()
        else:
            template=(BASE/'dashboard.html').read_text(encoding='utf8')
            key=secrets.token_urlsafe(32)
            try:server=http.server.HTTPServer(('127.0.0.1',0),Handler)
            except OSError:
                print('로컬 창을 열 수 없어 번호 메뉴로 이동합니다.')
                terminal()
                sys.exit()
            host='127.0.0.1:'+str(server.server_port)
            threading.Thread(target=server.serve_forever,daemon=True).start()
            print('http://'+host+' / 종료 Control+C · 창이 안 열리면 터미널.command를 사용하세요.')
            try:
                if not webbrowser.open('http://'+host+'/'):
                    server.shutdown()
                    terminal()
                else:
                    while True:
                        i=pending.get()
                        try:perform(i)
                        finally:busy=False
            finally:server.server_close()
    except (EOFError,KeyboardInterrupt):print('키트를 종료합니다.')
