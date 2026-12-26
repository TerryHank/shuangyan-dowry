from project import Project
from pathlib import Path
import json
p=Path('分镜工作/分镜素材/单镜')
paths=sorted(p.resolve().glob('*.png'))
r=Project.intake(request={'prompt':'按《回门那顶轿》原剧本与48镜定妆分镜制作4分钟中文电影短片，16:9，人物一致、旁白、对白、字幕和拟音，积分优先尝试Happywan。','duration_ms':240000},sources=[{'path':str(z),'source_id':'s'+z.stem,'type':'photo'} for z in paths],video_overview=False)
project=Project()
print(str(r)[:430]);print(str(project.paths())[:480])
