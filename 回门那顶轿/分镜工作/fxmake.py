from project import Project
from pathlib import Path
import json
p=Project();a=json.loads(Path('分镜工作/fxlist.json').read_text(encoding='utf8')); refs=[[k,n,p.material_call('search_capcut_material',r)] for k,n,r in a];print(json.dumps(refs));Path('分镜工作/fxrefs.json').write_text(json.dumps(refs))
