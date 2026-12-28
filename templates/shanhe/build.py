"""Rebuild the trusted Shanhe sample on Windows with XeLaTeX."""
import argparse
import os
from pathlib import Path
import subprocess

os.chdir(Path(__file__).resolve().parent)
parser = argparse.ArgumentParser(description=__doc__)
for role, default in [('text', 'serif'), ('math', 'serif'), ('heading', 'sans')]:
    parser.add_argument('--' + role, choices=['serif', 'sans'], default=default)
parser.add_argument('--plain', action='store_true', help='Use plain text instead of optional seals')
parser.add_argument('--specimen', action='store_true')
args = parser.parse_args()
u = Path(os.environ['LOCALAPPDATA']) / 'Microsoft/Windows/Fonts'
w = Path(os.environ['WINDIR']) / 'Fonts'
defs = [rf'\def\UF{{{u.as_posix()}/}}', rf'\def\WF{{{w.as_posix()}/}}']
if not args.plain and all(Path(f'marks/m{i}.otf').is_file() for i in range(1, 4)):
    defs.append(r'\def\YBHMarks{1}')
else:
    print('Using plain text seals.')
for role in ['text', 'math', 'heading']:
    if getattr(args, role) == 'sans':
        defs.append(r'\def\YBH' + role + 'Sans{1}')
# Optional Windows fonts. Keep file paths local to machine.tex.
for family, files in [
    ('sansCJK', ['PlangothicP1-Regular.otf', 'PlangothicP2-Regular.otf']),
    ('lightCJK', ['PlangothicP1-Regular.otf', 'PlangothicP2-Regular.otf']),
    ('wkCJK', ['PlangothicP1-Regular.otf', 'PlangothicP2-Regular.otf']),
    ('song', [f'TH-Tshyn-P{i}.ttf' for i in (0, 1, 2, 16)]),
]:
    available = [name for name in files if (w / name).is_file()]
    if available:
        defs.append(r'\def\fallback' + family + '{' + ','.join(available) + '}')
    if len(available) != len(files):
        print('Incomplete CJK fallback:', family)
for role, filename in [('WKja', 'KleeOne-Regular.ttf'), ('WKtc', 'LXGWWenKaiTC-Regular.ttf'),
                       ('WKkr', 'LXGWWenKaiKR-Regular.ttf'), ('Emoji', 'NotoEmoji-Regular.ttf')]:
    font = next((base / filename for base in (Path('fonts'), u, w) if (base / filename).is_file()), None)
    if font:
        defs.append(r'\def\file' + role + '{' + filename + '}')
        defs.append(r'\def\path' + role + '{' + font.parent.as_posix() + '/}')
    else:
        print('Optional font not found:', filename)
# Bind regional faces by internal name, never by an assumed TTC order.
if (u / 'SourceHanSerif.ttc').is_file():
    try:
        from fontTools.ttLib import TTCollection
    except ImportError:
        print('Install fonttools for optional regional Serif variants.')
    else:
        with TTCollection(u / 'SourceHanSerif.ttc', lazy=True) as ttc:
            names = {face['name'].getDebugName(6): i for i, face in enumerate(ttc.fonts)}
            for region, suffix in [('ja', ''), ('kr', 'K'), ('tc', 'TC'), ('hk', 'HC')]:
                idx = names.get('SourceHanSerif' + suffix + '-Regular')
                if idx is not None:
                    defs.append(r'\def\serifIndex' + region + '{' + str(idx) + '}')
Path('machine.tex').write_text('\n'.join(defs) + '\n', encoding='utf8')
for _ in range(2):
    subprocess.run(['xelatex', '-no-shell-escape', '-halt-on-error',
                    '-interaction=batchmode', 'specimen.tex' if args.specimen else 'review.tex'], check=True)
