from pathlib import Path
import json,re
from project import Project
p=Project()
bd=Path('分镜工作')
vs=json.loads((bd/'voice_data.json').read_text())
starts={1:620,7:40850,9:46500,15:77940,16:87220,18:95300,24:127500,26:140120,27:142200,28:145210,29:150870,30:150920,31:153280,35:179980,36:184540,37:188200,39:202400,40:204890,43:226660,44:231150}
spans=[]
subs=[]
for i,v in enumerate(vs,1):
 start=starts.get(i,v['window']['start_ms'])
 end=start+v['duration_ms']
 if spans and start<spans[-1][2] and i!=30: print('OVERLAP',i,spans[-1][2]-start)
 spans.append((i,start,end,v['who']))
 if i==30:continue
 u=v['utterances']
 clean=lambda s:re.sub(r'[，。、！：“”\s…？！?！]','',s)
 words=''.join(clean(w['text']) for w in u)
 script=clean(v['text'])
 if len(words)!=len(script):print('diff',i,words,script)
 ss=re.split('(?<=[，。！？])',v['text'])
 parts=[]
 for x in ss:
  x=x.strip()
  if not x:continue
  if parts and (len(clean(parts[-1]))<5 or len(clean(x))<4) and len(clean(parts[-1]+x))<=15:parts[-1]+=x
  else:parts.append(x)
 cut=[]
 for x in parts:
  text=x.rstrip('。，：')
  if len(text)>17:
   pos=min((i for i in range(6,len(text)-4)),key=lambda k:(0 if text[k] in '她他说我都给那省便是要' else 10)+abs(k-len(text)/2))
   cut.extend([text[:pos],text[pos:]])
  else:cut.append(text)
 cuts={2:'在杏渡，花四两八钱/能租我双燕铺一堂嫁妆/十六抬',5:'床围上那对胖娃娃/早起还在河东啃桃/晚上，得赶到河西去抱鱼',6:'我跟姑妈干了十来年/头一回有人问我/回去的路上，能不能捎个新娘子',10:'冯家的轿，送她去西桑里/她爹家/她花二钱银子，也去西桑里/去外婆家',15:'说好这间给我织带子/如今我娘的花机得拿去抵债/余下的，我去债主家织带子还',21:'我娘也教过我/新嫁娘身上得有能雇车回来的钱',28:'左边那顶青的，冯家请的/右边顶着只大公鸡的/才是我借来的',31:'两边都问我，哪个先走/我得先问问门上那两只鸟',40:'你就说，我一天能挣三十文/往后这三十文，我要自己收着'}
 if i in cuts:cut=cuts[i].split('/')
 assert clean(''.join(cut))==script,i
 off=0
 for n,line in enumerate(cut):
  at=0
  for w in u:
   at+=len(clean(w['text']))
   if at>off:break
  approx=round(off/len(script)*v['duration_ms'])
  a=start+((w['start_ms'] if abs(w['start_ms']-approx)<350 else approx) if n else 0)
  off+=len(clean(line))
  if n:subs[-1]['end_ms']=a-20
  subs.append(dict(text=line,start_ms=a,end_ms=end,own=i))
for i,c in enumerate(subs):
 if i+1<len(subs):c['end_ms']=min(c['end_ms']+95,subs[i+1]['start_ms']-18)
 if c['end_ms']-c['start_ms']<630:print('short',c)
print(len(subs),len(spans),[(t['own'],t['text']) for t in subs if len(t['text'])>=14])
td=lambda n:f'00:{n//60000:02}:{n//1000%60:02},{n%1000:03}'
(bd/'cut.json').write_text(json.dumps([spans,subs],ensure_ascii=False),encoding='utf8')
(bd.parent/'回门那顶轿_中文字幕.srt').write_text('\n\n'.join(f"{i}\n{td(c['start_ms'])} --> {td(c['end_ms'])}\n{c['text']}" for i,c in enumerate(subs,1))+'\n',encoding='utf-8-sig')
