from pathlib import Path
import os,subprocess
os.chdir(Path(__file__).parent)
u=Path(os.environ['LOCALAPPDATA'])/'Microsoft/Windows/Fonts'
w=Path(os.environ['WINDIR'])/'Fonts'
marks = all(Path(f'marks/m{i}.otf').is_file() for i in range(1,4))
if not marks:
 print('Optional marks missing. Using plain text.')
Path('machine.tex').write_text(('\\def\\YBHMarks{1}\n' if marks else '')+'\\def\\UF{'+u.as_posix()+'/}\n\\def\\WF{'+w.as_posix()+'/}\n',encoding='utf8')
for i in range(2):
 subprocess.run(['xelatex','-no-shell-escape','-halt-on-error','-interaction=batchmode','review.tex'],check=True)
