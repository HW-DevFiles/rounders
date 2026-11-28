#!/usr/bin/env python3
"""Isolated simctl/XCUITest driver; standard library only."""
import hashlib, json, os, pathlib, shutil, subprocess, sys, time

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
KEY = hashlib.sha256(str(ROOT).encode()).hexdigest()[:12]
STATE = pathlib.Path('/tmp') / ('rounders-verify-' + KEY)
BUNDLE = 'dev.rounders.game'
NAME = 'rounders-verify-' + KEY

def run(*args, capture=False):
    p = subprocess.run(args, text=True, stdout=subprocess.PIPE if capture else None, check=True, timeout=300)
    return p.stdout.strip() if capture else None

def sim(*args, capture=False):
    return run('xcrun', 'simctl', *args, capture=capture)

def fingerprint():
    h = hashlib.sha256()
    for folder in ['Rounders', 'Packages', 'Config', 'Rounders.xcodeproj']:
        for p in sorted((ROOT / folder).rglob('*')):
            if p.is_file() and not any(x in p.parts for x in ['.build', 'xcuserdata', '.DS_Store']):
                h.update(str(p.relative_to(ROOT)).encode()); h.update(p.read_bytes())
    h.update((HERE / 'Driver.swift').read_bytes())
    h.update((HERE / 'driver.py').read_bytes())
    return h.hexdigest()

def load():
    m = json.loads((STATE / 'manifest.json').read_text())
    assert m['root'] == str(ROOT), 'WRONG CHECKOUT'
    ds = json.loads(sim('list', 'devices', 'available', '-j', capture=True))['devices']
    d = next(d for group in ds.values() for d in group if d['udid'] == m['udid'])
    assert d['name'] == NAME, 'WRONG SIMULATOR'
    return m, d

def built():
    return STATE / 'build/Build/Products/Debug-iphonesimulator/Rounders.app'

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def fresh(m):
    assert m['source'] == fingerprint(), 'STALE BUILD: run launch'
    installed = pathlib.Path(sim('get_app_container', m['udid'], BUNDLE, 'app', capture=True))
    assert digest(installed / 'Rounders') == m['binary'] == digest(built() / 'Rounders'), 'WRONG INSTALLED BUILD'

def xcode(m, action, *extra):
    log = STATE / (action + '-' + str(time.time_ns()) + '.log')
    args = ['xcodebuild', '-project', str(STATE / 'project/Rounders.xcodeproj'), '-scheme', 'Rounders',
            '-destination', 'platform=iOS Simulator,id=' + m['udid'], '-derivedDataPath', str(STATE / 'build'),
            '-parallel-testing-enabled', 'NO', *extra, action]
    print('xcodebuild log:', log, flush=True)
    with log.open('w') as f:
        p = subprocess.run(args, stdout=f, stderr=subprocess.STDOUT, timeout=600)
    if p.returncode:
        print(log.read_text()[-10000:]); raise RuntimeError('xcodebuild failed; see ' + str(log))

def launch(args):
    STATE.mkdir(parents=True, exist_ok=True)
    if (STATE / 'manifest.json').exists():
        m, _ = load()
    else:
        runtimes = json.loads(sim('list', 'runtimes', '-j', capture=True))['runtimes']
        rs = [r for r in runtimes if r['isAvailable'] and '.iOS-' in r['identifier']]
        runtime = max(rs, key=lambda r: tuple(map(int, r['version'].split('.'))))['identifier']
        udid = sim('create', NAME, 'com.apple.CoreSimulator.SimDeviceType.iPhone-17', runtime, capture=True)
        m = {'root': str(ROOT), 'udid': udid}
        (STATE / 'manifest.json').write_text(json.dumps(m))
    _, d = load()
    if d['state'] != 'Booted': sim('boot', m['udid'])
    sim('bootstatus', m['udid'], '-b')
    project = STATE / 'project'
    project.mkdir(exist_ok=True)
    start_source = fingerprint()
    for folder in ['Rounders', 'Packages', 'Config', 'Rounders.xcodeproj']:
        if (project / folder).exists(): shutil.rmtree(project / folder)
        shutil.copytree(ROOT / folder, project / folder, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns('.build', 'xcuserdata'))
    # Replace the test sources only in the scratch project, never in this checkout.
    tests = project / 'RoundersUITests'
    tests.mkdir(exist_ok=True)
    shutil.copy2(HERE / 'Driver.swift', tests / 'Driver.swift')
    xcode(m, 'build-for-testing')
    assert start_source == fingerprint(), 'SOURCE CHANGED DURING BUILD: launch again'
    m.update(source=start_source, binary=digest(built() / 'Rounders'))
    sim('install', m['udid'], str(built()))
    subprocess.run(['xcrun','simctl','terminate',m['udid'],BUNDLE], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    sim('launch', m['udid'], BUNDLE, *args)
    (STATE / 'manifest.json').write_text(json.dumps(m, indent=2))
    print(json.dumps(m, indent=2))

def drive(m, actions):
    fresh(m)
    (STATE / 'project/RoundersUITests/plan.json').write_text(json.dumps(actions))
    result = STATE / ('proof-' + str(time.time_ns()) + '.xcresult')
    xcode(m, 'test', '-only-testing:RoundersUITests/VerificationDriver/testDrive', '-resultBundlePath', str(result))
    print('Evidence:', result)
    export = result.with_suffix('')
    run('xcrun','xcresulttool','export','attachments','--path',str(result),'--output-path',str(export))
    print('Attachments:', export)

try:
    command, *args = sys.argv[1:] or ['help']
    if command == 'help':
        print('driver.py launch|restart [app args...] | doctor | screenshot PATH | snapshot | tap ID | hold X Y SECONDS | drive PLAN.json | cleanup\nPlans: JSON array of {op: launch,args:[...]}, {op:tap,id:...}, {op:assert,id:...,contains:...}, {op:capture,name:...}, {op:hold,x:0.85,y:0.45,seconds:0.2}, {op:wait,seconds:...}, {op:orientation,value:left|right}. Evidence is outside repo under ' + str(STATE))
    elif command in ['launch','restart']: launch(args)
    else:
        m, d = load()
        if command == 'cleanup':
            if d['state'] == 'Booted': sim('shutdown',m['udid'])
            sim('delete',m['udid'])
            (STATE / 'manifest.json').unlink()
            print('Deleted owned simulator; retained evidence:', STATE)
        elif command == 'doctor':
            assert d['state'] == 'Booted', 'SIMULATOR NOT BOOTED'
            fresh(m)
            processes = sim('spawn',m['udid'],'launchctl','list',capture=True)
            assert any(BUNDLE in line and line.split()[0].isdigit() for line in processes.splitlines()), 'APP NOT RUNNING: launch'
            print('HEALTHY',json.dumps(m), 'simulator='+d['name'])
        elif command == 'screenshot':
            fresh(m)
            out = pathlib.Path(args[0]).resolve()
            assert ROOT not in out.parents, 'Keep proof outside repo'
            sim('io',m['udid'],'screenshot',str(out))
        elif command == 'snapshot': drive(m,[{'op':'capture','name':'snapshot'}])
        elif command == 'tap': drive(m,[{'op':'tap','id':args[0]},{'op':'capture','name':'after-tap'}])
        elif command == 'hold': drive(m,[dict(op='hold',x=float(args[0]),y=float(args[1]),seconds=float(args[2])),dict(op='capture',name='after-hold')])
        elif command == 'drive': drive(m,json.loads(pathlib.Path(args[0]).read_text()))
        else: raise ValueError('Unknown command: '+command)
except Exception as error:
    print('FAIL:',error,file=sys.stderr); sys.exit(1)
