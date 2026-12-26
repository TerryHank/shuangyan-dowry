from pathlib import Path
import json,re,zipfile,csv
from docx import Document
from docx.shared import Cm,Pt,RGBColor
from docx.oxml import OxmlElement as X
from docx.oxml.ns import qn
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT as VA
S=Path(__file__).resolve().parent
P=S.parent
F=S/'分镜素材'
data=json.loads((S/'分镜.json').read_text(encoding='utf8'))
shots=data['series'];cast={q[0]:q for q in data['cast']}
C=data['film']['sections'];T=data['chapters']
def tm(t):return f'{t//60:02d}:{t%60:02d}'
def ran(t):return '—'.join(map(tm,t))
def chapter(i):return next(k for k,m in enumerate([9,15,24,34,42,48]) if i<=m)
def sc(i):return data['captions'][next(k for k,m in enumerate(data['sceneEnds']) if i<=m)]
def cap(i):
 k=chapter(i)
 return T[k]+'　'+C[k]['title']
def ids(i):return '、'.join(cast[x][1] for x in shots[i-1][3])
base='横幅16:9，虚构宁朝嘉平十六年二月，江南水乡杏渡。写实古装剧情片剧照，35毫米胶片质感，灰瓦、旧木、洗旧的麻布，真实皮肤，自然天光与克制的表演。主色靛灰、烟褐、枣红，朱红只留给醒目道具。'
avoid='只出一个完整画面。无画框、水印、字幕、现代设施、宫廷冠服或多余首饰。避免人物互换、同一人重复出现、肢体畸变和道具增殖。'
checklines=[
('门口的左右','从冯家门内朝街看，左侧青呢轿系五色钱，右侧红轿顶着彩陶鸡。正帘绣魁，侧帘素红。红轿最后向右离场。'),
('铜销和碎银','春好含四颗铜销，落盆一颗，掌中三颗。巧云另付一粒二钱碎银。三百文是这趟生意的净损失。'),
('绣鞋和布鞋','红鞋先磨脚，后帮要折进去。外婆用热糠焐旧布鞋，天亮倒净。第33镜换上略宽的右鞋，从此只穿靛灰布鞋。'),
('喜鹊和绒花','门楣两只绒喜鹊始终嘴碰嘴。空心绒花另有两朵。巧云右袖藏红线绑的两根簪脚，低髻那支素银簪留在发间。'),
('披风和布兜','第38镜滑下的是薄灰披风。第39镜两人扯住的是旧麻布兜。巧云先用左手兜裙，再用右手挑结，丈夫只剩空布。'),
('抵债和工具','竹筘、线板、剪子、小木拐子都进裙兜。锁在染房的大花机留在原地。每条花带十五文，一天两条，三十文归巧云。')]
out=[]
for i,q in enumerate(shots,1):
 end,ref,title,roles,cam,pic,mov,speaker,say,cont=q
 start=0 if i==1 else shots[i-2][0];v,place,light=sc(i)
 role=''.join(f'{cast[x][1]}'+(str(cast[x][2])+'岁，' if cast[x][2] else '，')+cast[x][4]+cast[x][5] for x in roles)
 if i==45:role='巧云人在帘内，本镜不露脸。'
 if i in [4,6,8,17,18,19,23,24,27,34,41,42]:role+='局部特写，人物不露脸，只保留画面所需部位。'
 if i in [21,22]:role+='春好只留虚焦背影或肩。'
 if i==48:role+='外婆只见背影。'
 if i==40:role+='冯茂才只露虚焦肩颈。'
 if i==36:role='酒红长裙和浅底靛灰布鞋，只见下摆和鞋尖。'
 text=''.join([base,place,'。',light,role,cam.replace('  ','，'),'。',pic,cont if i in [2,3,4,8,15,16,24,25,28,30,31,32,35,36,39,41,42,45,48] else '',avoid])
 row=dict(i=i,name=title,chapter=cap(i),start=start,end=end,time=ran([start,end]),seconds=end-start,site=place,cast=ids(i),key=roles,cam=cam,pic=pic,mov=mov,say=speaker+'　'+say,cont=cont,prompt=text,ref=ref)
 out.append(row)
 (F/'图片脚本'/f'{i:02}.txt').write_text(f'{i:02}  {title}    {row["time"]}    {end-start}秒\n{cap(i)}    {place}\n\n单帧提示词\n{text}\n\n运镜与剪辑\n{mov}\n\n{speaker}\n{say}\n\n接戏\n{cont}\n',encoding='utf-8-sig')
(S/'shots.json').write_text(json.dumps(out,ensure_ascii=False),encoding='utf8')
with (F/'镜头总表.csv').open('w',encoding='utf-8-sig',newline='') as fo:
 w=csv.writer(fo);w.writerow('镜号 镜名 章节 入点秒 出点秒 时间码 时长秒 场景 角色 定妆代号 景别镜头 单帧构图 运镜剪辑 声音 接戏 完整提示词 原图位'.split());w.writerows(t.values() for t in out)
(F/'使用说明.txt').write_text('《回门那顶轿》  48镜  04:00\n\n单镜文件夹里的图片与图片脚本里的同号文本一一对应。出图时将相应人物定妆图与同号的画面一起用作参考。画面是实拍构图参考，拍摄运动和台词见脚本。焦距按全画幅估计。角色年龄和关系依据原著，五官、妆发细节和机位为本片设计。\n\n'+'\n'.join('  '.join(str(x) for x in c) for c in data['cast'][:4])+'\n\n'+'\n'.join(a+'　'+b for a,b in checklines),encoding='utf-8-sig')
with zipfile.ZipFile(P/'回门那顶轿_48镜图片与提示词.zip','w',zipfile.ZIP_DEFLATED,compresslevel=2) as z:
 for f in sorted(F.rglob('*')):
  if f.is_file():z.write(f,f.relative_to(F))
doc=Document()
sec=doc.sections[0];sec.page_width=Cm(29.7);sec.page_height=Cm(21);sec.orientation=1
sec.top_margin=Cm(1.38);sec.bottom_margin=Cm(1.26);sec.left_margin=sec.right_margin=Cm(1.6);sec.header_distance=Cm(.52);sec.footer_distance=Cm(.42)
sty=doc.styles['Normal'];sty.font.name='Times New Roman';sty.font.size=Pt(11);sty._element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'),'宋体')
sty.paragraph_format.space_before=Pt(0);sty.paragraph_format.space_after=Pt(0);sty.paragraph_format.line_spacing=1.1
ink='202726';red='983D2E';mut='415F60'
def run(p,s,size=11,b=False,c=ink):
 r=p.add_run(s);r.bold=b;r.font.name='Arial' if b else 'Times New Roman';r.font.size=Pt(size);r.font.color.rgb=RGBColor.from_string(c);r._r.get_or_add_rPr().rFonts.set(qn('w:eastAsia'),'微软雅黑' if b else '宋体');return r
def line(p,txt='',size=11,b=False,c=ink,ld=15):
 pf=p.paragraph_format;pf.space_after=pf.space_before=Pt(0);pf.line_spacing=Pt(ld);pf.keep_with_next=False;pf.keep_together=True
 if txt:run(p,txt,size,b,c)
 return p
def head(title,sub,br=True):
 p=doc.add_paragraph(style='Heading 1');line(p,title,16,True,ink,27);p.paragraph_format.page_break_before=br;p.paragraph_format.space_after=Pt(6);run(p,'     '+sub,10.5,False,mut)
def table(r,cols,pad=55):
 t=doc.add_table(rows=r,cols=len(cols));t.autofit=False
 for col,v in zip(t.columns,cols):col.width=Cm(v)
 for ro in t.rows:
  ro._tr.get_or_add_trPr().append(X('w:cantSplit'))
  for cell,v in zip(ro.cells,cols):cell.width=Cm(v);cell.vertical_alignment=VA.CENTER
 props=t._tbl.tblPr;mar=X('w:tblCellMar')
 for side,n in [('left',0),('right',95),('top',pad),('bottom',pad)]:
  a=X('w:'+side);a.set(qn('w:w'),str(n));a.set(qn('w:type'),'dxa');mar.append(a)
 props.append(mar);bo=X('w:tblBorders');a=X('w:insideH')
 for k,v in {'val':'single','sz':'5','color':'D7DEDA'}.items():a.set(qn('w:'+k),v)
 bo.append(a);props.append(bo);return t
def pic(p,path,w,desc):
 p.paragraph_format.line_spacing=1;p.paragraph_format.space_after=Pt(0);shape=p.add_run().add_picture(str(path),width=Cm(w));shape._inline.docPr.set('descr',desc)
p=sec.header.paragraphs[0];line(p,'新娘子，你的嫁妆到期了     /     第一卷    回门那顶轿',9,True,mut,12)
p=sec.footer.paragraphs[0];p.alignment=2;line(p,'图片分镜脚本     /     48 镜      04:00        ',9,False,mut,12);a=X('w:fldSimple');a.set(qn('w:instr'),'PAGE');p._p.append(a)
head('回门那顶轿　人物定妆','原著第 1 至 3 章改编　　人物年龄与关系依据原著，面貌、妆发和用色为本片设计。',False)
t=table(1,[6.62]*4,20)
for i,(_,name,age,job,face,look,act) in enumerate(data['cast'][:4]):
 ce=t.cell(0,i);pic(ce.paragraphs[0],next((F/'定妆').glob('*'+name+'.png')),5.95,name+'定妆')
 line(ce.add_paragraph(),name+'　'+str(age)+' 岁',13,True,red,23)
 line(ce.add_paragraph(),job,10,True,mut,16)
 line(ce.add_paragraph(),face+look,10.5,False,ink,15)
head('接戏与图位索引','原剧本 17 个参考图位展开为 48 镜。小图对应一个关键瞬间，运镜说明覆盖整段时间。')
t=table(6,[4.5,21.9],65)
for i,(a,b) in enumerate(checklines):
 line(t.cell(i,0).paragraphs[0],a,11,True,red,16);line(t.cell(i,1).paragraphs[0],b,11,False,ink,16)
line(doc.add_paragraph(),'六段时间线',13,True,ink,28)
t=table(6,[5.75,3.45,2.8,14.4],51)
for i,secdata in enumerate(C):
 rows=[z for z in out if z['chapter'].startswith(T[i])];a=rows[0];b=rows[-1]
 for j,v in enumerate([a['chapter'],ran([a['start'],b['end']]),f"{a['i']:02} 至 {b['i']:02} 镜",['巧云把第一句话说给床下的春好听。','用两处院子和一条小路交代她为什么非坐轿不可。','从鞋里硌脚的银子，切到外婆量出来的半指宽。','先验门上的暗号，再当着街坊的面喊新娘。','一脚退回门槛，一双簪脚挑开活结。','先看空布，再听见隔着轿帘也盖不住的那一声。'][i]]):
  line(t.cell(i,j).paragraphs[0],v,10.5,j==0,mut if j==0 else ink,16)
line(doc.add_paragraph(),'画幅与用光',12,True,ink,26)
line(doc.add_paragraph(),base+'焦距为全画幅参考。每镜括号中的图位对应原剧本双列表。',10.5,False,ink,16)
for z in range(0,48,3):
 unit=out[z:z+3]
 head(f"分镜  {z+1:02}—{z+3:02}   "+'  /  '.join(dict.fromkeys(r['chapter'] for r in unit)),ran([unit[0]['start'],unit[-1]['end']])+'　　'+sc(z+1)[1])
 t=table(3,[9.88,16.57],64)
 for n,r in enumerate(unit):
  i=r['i']; a,b=t.rows[n].cells
  pic(a.paragraphs[0],F/'单镜'/f'{i:02}.png',9.35,r['name'])
  p=line(b.paragraphs[0],f"{i:02}   "+r['name'],12,True,red,18.5);run(p,'     '+r['time']+'     '+str(r['seconds'])+' 秒',10,True,mut)
  line(b.add_paragraph(),r['cam']+'     '+(r['cast'] or ('巧云在帘内' if i==45 else '环境与道具'))+f"    （图位 {r['ref']:02}）",9.5,True,mut,15)
  for k,txt in [('画面',r['pic']),('运镜',r['mov']),('',r['say']),('接戏',r['cont'])]:
   pp=line(b.add_paragraph(),ld=14.1)
   if not k:k,txt=txt.split('　',1)
   run(pp,k+'　',10,True,mut if k=='接戏' else ink);run(pp,txt,10.5,False,ink)
doc.core_properties.title='回门那顶轿　48镜图片脚本'
doc.core_properties.author='回门那顶轿'
doc.save(P/'《回门那顶轿》48镜图片脚本.docx')
print(len(doc.inline_shapes),len(out),len(doc.tables))
