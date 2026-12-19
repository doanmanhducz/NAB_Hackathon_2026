"""Make a fresh, disposable Claude Code workspace with the local ATLAS skill."""
import shutil
import tempfile
from pathlib import Path

source = Path(__file__).resolve().parent
project = Path(tempfile.mkdtemp(prefix='atlas-portal-'))
skill = project / '.claude/skills/atlas'
skill.mkdir(parents=True)
for name in ('directory.py', 'portal.py'):
    shutil.copyfile(source / 'fixtures/employee_portal' / name, project / name)
shutil.copyfile(source / 'atlas.py', skill / 'atlas.py')
shutil.copyfile(source / '.claude/skills/atlas/SKILL.md', skill / 'SKILL.md')
(project / '.gitignore').write_text('.atlas/\n__pycache__/\n')
print(project)
