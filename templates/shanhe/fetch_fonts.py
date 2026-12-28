"""Fetch optional OFL typefaces without installing them system-wide."""
import hashlib
from pathlib import Path
from urllib.request import urlopen
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.ttLib import TTFont

google = 'https://raw.githubusercontent.com/google/fonts/'
assets = [
    ('LXGWWenKaiTC-Regular.ttf', 'https://github.com/lxgw/LxgwWenKaiTC/releases/download/v1.530/LXGWWenKaiTC-Regular.ttf', '6662480a3f95b4a90c80b189c679617a48adce3a505118a6af63ce5a482b83fa'),
    ('LXGWWenKaiKR-Regular.ttf', 'https://github.com/lxgw/LxgwWenKaiKR/releases/download/v0.902/LXGWWenKaiKR-Regular.ttf', '202395030d07b078dfa5ae8f11f6ab0a5575dd5a49357fa560c319fef39bc5b0'),
    ('NotoEmoji-VF.ttf', google+'8b0a1d0f5983c89bc2b93f1b5fb55f9e252744b5/ofl/notoemoji/NotoEmoji%5Bwght%5D.ttf', 'de6c18832938afc99caf132b39d6a30a19bac7f2e812e28db2535b4608d27551'),
    ('MaShanZheng-Regular.ttf', google+'main/ofl/mashanzheng/MaShanZheng-Regular.ttf', '6d2546bb189c732a8ca29af9e22457b152387d158aa459e4ac2ce1e51788b7fb'),
    ('ZCOOLXiaoWei-Regular.ttf', google+'main/ofl/zcoolxiaowei/ZCOOLXiaoWei-Regular.ttf', 'a42b620140f493db42f741351dfbf343c0936d58588ee8004b8b2a218d997ff1'),
]
dest = Path(__file__).resolve().parent / 'fonts'
dest.mkdir(exist_ok=True)
for name, url, digest in assets:
    path = dest / name
    if path.exists():
        data = path.read_bytes()
    else:
        with urlopen(url, timeout=90) as res:
            data = res.read()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f'Unexpected file, check upstream and local copy: {name}')
    if not path.exists():
        path.write_bytes(data)
    print('Verified', name)
with TTFont(dest / 'NotoEmoji-VF.ttf') as vf:
    instantiateVariableFont(vf, {'wght': 400}).save(dest / 'NotoEmoji-Regular.ttf')
