from project import Project
from editing import receive_audio
from pathlib import Path
import json
p=Project();bd=Path('分镜工作');js=json.loads((bd/'jobs.json').read_text());vs=[]
for i,z in enumerate(js,1):
 j=z['job'];r=json.loads(Path(z['ref']['result_path']).read_text())
 v=receive_audio(j,native_result=r)
 if i==1: print(v.keys(),v.get('window'),str(v.get('utterances'))[:280])
 w=v['window'];duration=v['duration_ms']; available=w['end_ms']-w['start_ms']
 print(i,j['who'],duration,available,round(duration/available,2),v.get('next_action') if i==1 else '')
 vs.append(v)
(bd/'voice_data.json').write_text(json.dumps(vs,ensure_ascii=False),encoding='utf8')

