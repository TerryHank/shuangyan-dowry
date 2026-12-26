import json,pathlib,sys
from project import Project
from editing import segment_script
p=Project()
out=pathlib.Path('分镜工作')
c=json.loads((out/'声音.json').read_text(encoding='utf8'))
jobs=[]
for i,line in enumerate(c['voices']):
 a,b=int(line['at']*1000),int(line['to']*1000)
 job,=segment_script(line['tx'],language='zh-CN',voice_resource_id=c['cast'][line['who']]['resource_id'],windows=[{'start_ms':a,'end_ms':b}])
 job.update(who=line['who'],segment_id=f'line{i+1:02}')
 ref=p.material_call('capcut_tts_submit',job['request'])
 jobs.append({'job':job,'ref':ref})
(out/'jobs.json').write_text(json.dumps(jobs,ensure_ascii=False),encoding='utf8')
print(len(jobs),jobs[0]['job']['request']['language'])
