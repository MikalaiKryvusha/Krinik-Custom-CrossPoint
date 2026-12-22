# One simulator run without a window: python run.py <pr11 dir> <exe> <card> <run> <pages>
import os, pathlib, re, shutil, subprocess, sys
P, exe, card, run, pages = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5])
r = P / 'runs' / run; shutil.rmtree(r, ignore_errors=True); (r / 'shots').mkdir(parents=True); shutil.copytree(P / 'cards' / card, r / 'sd')
s = ['0:WAIT:Entering activity: Home', '900:ENTER', '900:WAIT:Entering activity: EpubReader']
for i in range(pages):
    s += [f'{1500 if i == 0 else 1300}:SHOT:{(r / "shots" / f"p{i+1}.bmp").as_posix()}']
    t = 1700 if i == 0 else 1500
    s += [f'{t}:RIGHT', f'{t}:WAIT:Rendered page in'] if i < pages - 1 else [f'{t}:QUIT']
env = dict(os.environ, SDL_VIDEODRIVER='dummy', SDL_RENDER_DRIVER='software', CROSSPOINT_SIM_SD=(r / 'sd').as_posix(), CROSSPOINT_SIM_INPUT_SCRIPT=';'.join(s),
           PATH=r'F:\_devtools\msys64\ucrt64\bin;' + os.environ['PATH'], TEMP=str(P.parent), TMP=str(P.parent))
with open(r / 'log.txt', 'wb') as f:
    try: code = subprocess.run([str(P / 'bin' / exe)], env=env, cwd=P, stdout=f, stderr=subprocess.STDOUT, timeout=80).returncode
    except subprocess.TimeoutExpired: code = 'timeout'
from PIL import Image
for b in sorted((r / 'shots').glob('*.bmp')): Image.open(b).convert('RGB').save(b.with_suffix('.webp'), quality=90, method=6)
t = (r / 'log.txt').read_text('utf-8', 'replace')
print(run, 'exit', code, 'shots', len(list((r / 'shots').glob('*.webp'))), 'errors', len(re.findall(r'\[ERR\]|panic|Abort', t)))
