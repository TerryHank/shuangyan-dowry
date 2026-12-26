import os,sys,hashlib,pathlib,zipfile,re,json,lxml.etree as E
from docx import Document
ref,final,work=map(pathlib.Path,sys.argv[1:])
m=json.loads((work/'film.json').read_text(encoding='utf-8-sig'))
a,b=zipfile.ZipFile(ref),zipfile.ZipFile(final)
sha=lambda x:hashlib.sha256(x).hexdigest()
assert a.testzip()==b.testzip()==None
assert set(a.namelist())==set(b.namelist())
diff=[f for f in a.namelist() if a.read(f)!=b.read(f)]
assert set(diff).issubset({'word/document.xml','word/_rels/document.xml.rels'})
ns={'w':'[REMOTE_URL_REMOVED]','wp':'[REMOTE_URL_REMOVED]'}
xml=lambda z:E.fromstring(z.read('word/document.xml'))
for selector in ['//w:sectPr','//w:tblPr','//w:tblGrid','//wp:extent']:
 sig=lambda z:[E.tostring(i,method='c14n',exclusive=True) for i in xml(z).xpath(selector,namespaces=ns)]
 assert sig(a)==sig(b),selector
d=Document(final)
assert len(d.inline_shapes)==17 and len(d.tables)==1 and len(d.tables[0].rows)==17 and len(d.tables[0].columns)==2
labels=[t.cells[0].text.strip() for t in d.tables[0].rows]
assert labels==[i['label'] for i in m['shots']]
assert labels==xml(b).xpath('//wp:docPr/@descr',namespaces=ns)
p=[i.text.strip() for i in d.paragraphs]
assert not any('〔' in x for x in p)
assert p[0]=='文案：' and p.count('旁白：')==6 and sum(i.startswith('案例底本') for i in p)==4 and sum(i.startswith('画面：') for i in p)==6
tm=lambda n:f'{n//60}:{n%60:02d}'
t=0
for s in m['sections']:
 end=t+s['seconds']
 assert any(x.endswith(s['title']+'｜'+tm(t)+'—'+tm(end)) for x in p)
 assert ('画面： '+s['visual']) in p
 assert all(v in p for v in s['voice'])
 t=end
assert t==240
print('Verified',t,'sec. Changed package parts:',diff,'File:',final,'bytes',final.stat().st_size)
print('SHA256',sha(final.read_bytes()))
(work/'artifact.md').write_text(f"""# 本次概念片模板复核
源模板 {ref}
模板 SHA256 {sha(ref.read_bytes())}
成品 SHA256 {sha(final.read_bytes())}
## 套用范围
模板首段标题 3 固定为“文案：”，标题 4 填入章序、章名与累计时间。第 0、1、2、3、7、10、12 号段落分别提供文案、章题、旁白标签、语句、停顿、画面、案例底本的原型。保留第 98、99 号空段、原生表格、尾段与节属性。序章与尾声没有案例底本。
版面沿用 A4 纵向单栏，宽高 11906 × 16838 twip，边距上下 1440、左右 1800，文档网格 312。文案标题 16 磅粗体，章题黑体及 Arial 14 磅粗体，正文主题宋体 10.5 磅。沿用标题与下段同页属性，正文按原样自然排版。无目录、页眉页脚、编号、额外封面。
双列宽度 4178、4296 twip，边框 4，单元格水平内边距 108 twip。17 行不设表头，左侧为镜头名，右侧保留可替换的透明图片。检查图片描述与文字逐项一致。原作未提供图片。
## 验证
共六段，计 240 秒。版心、表格样式、列宽与 17 个内嵌图形的尺寸已按规范化 XML 比较。一致。正文、镜头标题及无障碍描述与工作稿比对通过。
## 模板部件及成品关系
"""+'\n'.join(f'- {n}  {sha(a.read(n))}  '+('更新' if n in diff else '相同') for n in a.namelist()),encoding='utf-8')

