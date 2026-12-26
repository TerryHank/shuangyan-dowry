from pathlib import Path
import sys,json
from editing import EditSession
bd=Path(r'.')/'分镜工作'
def main(manifest_path,output_path):
 src=json.loads(Path(manifest_path).read_text(encoding='utf8'))['sources']
 shots=json.loads((bd/'shots.json').read_text(encoding='utf8'))
 spans,subs=json.loads((bd/'cut.json').read_text(encoding='utf8'))
 from authoring import load_edit_session
 s=load_edit_session(manifest_path)
 clips=sorted(s.items(kind='VIDEO'),key=lambda x:x['start_ms'])
 assert len(clips)==48 and len(s.items(kind='TEXT'))==84 and len(s.items(kind='AUDIO'))==99
 # Each camera move keeps the eyes or decisive object inside the frame.
 cams=[(103,112,0,1,0,1),(110,104,0,0,1,1),(103,109,0,0,0,0),(106,102,0,0,0,0),(114,111,9,-8,0,0),(103,116,0,-4,0,2),
 (110,102,-5,0,5,0),(103,114,0,-2,0,0),(109,103,-3,0,0,0),(112,110,8,-7,0,-3),(102,115,0,0,0,0),(112,104,-4,0,1,0),
 (112,105,8,-3,0,0),(104,111,0,-5,0,1),(104,104,0,0,0,0),(110,104,1,-1,-5,0),(104,111,0,1,0,4),(110,117,6,-7,0,3),
 (104,111,0,0,0,3),(116,104,6,0,5,0),(103,109,0,2,0,0),(103,112,0,1,0,0),(111,104,-3,0,2,0),(103,107,0,0,0,3),
 (107,103,0,0,0,0),(108,105,6,-3,0,0),(106,109,2,-1,0,1),(103,114,0,0,0,1),(105,107,0,-1,1,1),(103,109,0,0,0,0),
 (111,102,-1,0,0,0),(109,113,5,-6,1,1),(104,110,0,2,0,1),(103,112,0,-2,0,0),(103,114,0,-4,0,-3),(109,106,-4,2,1,2),
 (103,108,0,0,0,0),(109,104,0,0,0,0),(112,108,7,-5,2,2),(104,115,0,-4,0,0),(102,109,0,-3,0,0),(108,103,0,0,-4,0),
 (112,105,-3,0,3,0),(109,112,5,-5,0,2),(103,107,0,0,0,1),(105,109,0,-2,0,1),(103,108,0,2,0,0),(111,104,-7,0,0,0)]
 def key(id,prop,seq):
  s.set_keyframes(id,prop,[dict(time_ms=t,value=k) for t,k in seq])
 with s.batch():
  for kind in ('TEXT','AUDIO'):
   for old in s.items(kind=kind):s.remove_item(old['id'])
  for index in (45,48):
   m=clips[index-1]['id'];a,b,x,y,j,k=cams[index-1];dur=clips[index-1]['duration_ms']
   for prop,mi,ma in [('scale_x',a,b),('scale_y',a,b),('position_x',x,y),('position_y',j,k)]:
    if mi!=ma:key(m,prop,[(0,mi/100),(dur,ma/100)])
  voices={}
  for i,start,end,who in spans:
   voices[i]=s.add_audio(('u' if i in (1,24,33,38) else 't')+'%02d'%i,start_ms=start,volume=(.54 if i in (29,30) else (.96 if i in (32,43) else .88)))
   d=end-start;v=.54 if i in (29,30) else (.96 if i in (32,43) else .88)
   key(voices[i],'volume',[(0,0),(22,v),(d-45,v),(d,0)])
  # Foley is placed on the action; quiet location beds carry the cuts.
  def fx(n,sec,length,gain,offset=0,fade=0):
   sid='fx'+str(n);da=round(length*1000);a=round(offset*1000);da=min(da,src[sid]['duration_ms']-a)
   m=s.add_audio(sid,start_ms=round(sec*1000),source_start_ms=a,source_end_ms=a+da,volume=gain)
   if not fade:fade=.026
   if fade:
    f=min(int(fade*1000),da//3)
    key(m,'volume',[(0,0),(f,gain),(da-f,gain),(da,0)])
  for x in [(18,0,15.8,.050,4,.9),(1,13.7,11.3,.046,3,1.4),(7,16.4,5.6,.14,0,.5),(25,22.1,1.75,.23),(31,26.2,2.7,.11,0,.4),(25,30.43,1.7,.19),(15,8,1,.40),(23,9.15,1.1,.11,0,.1),(19,39.78,1,.29),(18,32,18.6,.036,16,1),(1,49,22.3,.055,31,1.4),(18,52,17,.063,11,1),(13,71.63,1.92,.36),(31,79.62,3.4,.2,0,.2),(3,93.32,.95,.37),(25,94,1.5,.26),(18,94.55,11,.04,7,1),(19,102.6,.95,.22),(11,113.7,.95,.33),(11,114.96,.97,.18),(1,116.7,8.45,.054,17,.8),(20,120,15,.028,3,2),(25,122.5,1.83,.23),(7,122.85,3.7,.12,3,.4),(24,127,.85,.17),(21,131,6.75,.08,12,.75),(30,134.35,1.94,.24),(30,137.52,1.9,.2),(25,139.68,1.58,.5),(16,139.5,12,.065,0,.35),(18,140,35,.034,1,1),(25,153.08,1.9,.13),(27,160.9,3.4,.18,0,.4),(7,164.03,3.3,.16,.5,.2),(19,167,.9,.35),(16,162,12,.05,0,1),(24,174.56,.9,.24),(6,177.01,.7,.12),(24,183,.9,.23),(7,189,.86,.14,1,.1),(18,175.35,29,.029,4,2),(19,200.8,1,.18),(24,202.08,1,.26),(19,211.33,.86,.095),(6,213.36,.96,.36),(25,213.12,1.65,.32),(19,215.57,.85,.21),(19,216.4,.88,.18),(18,215.6,11.9,.043,19,.5),(16,220.3,6.9,.096,1,.23),(24,224.95,1,.45),(25,234.95,1.7,.28),(7,235,5,.23,1,.55),(27,236.2,3.74,.23,0,.4),(1,234.63,5.36,.023,4,1)]:fx(*x)
  caps=[dict(text=c['text'],owner=voices[c['own']],start_ms=c['start_ms'],end_ms=c['end_ms']) for c in subs]
  s.add_captions(caps,language='zh-CN',text_style={'font_size':7.2,'text_color':'#FFF9EC','alignment':1,'border_color':'#211D18','border_width':.078,'shadow_alpha':.68,'shadow_distance':2,'shadow_color':'#18140F'},layout={'position_y':-.775})
  title=s.add_text('回门那顶轿',start_ms=16350,duration_ms=5060,text_style={'font_size':11.5,'text_color':'#FFF9ED','border_color':'#48322B','border_width':.055,'shadow_color':'#1D1918','shadow_distance':2,'shadow_alpha':.7},layout={'position_x':-.48,'position_y':.655})
  key(title,'alpha',[(0,0),(520,1),(4480,1),(5050,0)])
 s.save(output_path)
if __name__=='__main__':main(*sys.argv[1:])
