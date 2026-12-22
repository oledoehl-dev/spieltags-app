import zipfile,xml.etree.ElementTree as E, pathlib,subprocess,math
ns={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}; tag=lambda x:'{'+ns['m']+'}'+x
base=pathlib.Path('/mnt/data/e0944f/E4c-all.xlsx'); inp=pathlib.Path('/tmp/e4variants');out=pathlib.Path('/tmp/e4results');inp.mkdir(exist_ok=True);out.mkdir(exist_ok=True)
def cells(z,i):return {c.attrib['r']:c for c in E.fromstring(z.read(f'xl/worksheets/sheet{i}.xml')).findall('.//m:c',ns)}
def val(c):
 if c is None:return None
 if c.find('m:is',ns)is not None:return ''.join(c.find('m:is',ns).itertext())
 v=c.findtext('m:v',None,ns)
 try:return float(v)
 except:return v
with zipfile.ZipFile(base) as z:
 pm=cells(z,8); pos=cells(z,5); p=cells(z,6); m=cells(z,9); cols='C D E K L M G H O P Q R S'.split(); cases=[]
 for j,col in enumerate(cols):
  if j not in [int(x) for x in __import__("sys").argv[1:]]:continue
  for threshold in [0,20]:
   name=f'm{j}-{threshold}';cases.append((name,j,threshold,j%12));
   with zipfile.ZipFile(inp/(name+'.xlsx'),'w',zipfile.ZIP_DEFLATED) as w:
    for item in z.infolist():
     data=z.read(item.filename)
     if item.filename in ['xl/worksheets/sheet6.xml','xl/worksheets/sheet9.xml']:
      r=E.fromstring(data); cs={c.attrib['r']:c for c in r.findall('.//m:c',ns)}; c=cs['B2']; c.clear();c.attrib.update({'r':'B2','t':'inlineStr'});E.SubElement(E.SubElement(c,tag('is')),tag('t')).text=val(p['A'+str(18+j%12)]) if 'sheet6' in item.filename else val(m['D'+str(6+j)])
      if 'sheet9' in item.filename:cs['B4'].find('m:v',ns).text=str(threshold)
      for cell in cs.values():
       if cell.find("m:f",ns) is not None:
        for v in cell.findall("m:v",ns):cell.remove(v)
        cell.attrib.pop("t",None)
      data=E.tostring(r)
     w.writestr(item.filename,data)
 subprocess.run(['libreoffice','-env:UserInstallation=file:///tmp/e4lo2','--headless','--convert-to','xlsx','--outdir',str(out),*[str(inp/(n+'.xlsx')) for n,*_ in cases]],check=True,stdout=subprocess.DEVNULL)
 count=0;bad=[]
 def check(a,b,label):
  global count
  count+=1
  if not (abs(a-b)<1e-9 if isinstance(a,float) and isinstance(b,float) else a==b):bad.append((label,a,b))
 for name,j,threshold,k in cases:
  with zipfile.ZipFile(out/(name+'.xlsx')) as zz:
   a=cells(zz,9); b=cells(zz,6)
   for r in range(6,18):
    t=val(pm.get(('F' if j>=6 else 'B')+str(r-1)));v=val(pm.get(cols[j]+str(r-1)));v=v if isinstance(v,float) and isinstance(t,float) and t>0 and t>=threshold else '#N/A'
    for c,expected in [('B',v),('C',t if isinstance(t,float) else '–'),('E',v if isinstance(v,float) and v>=0 else '#N/A'),('F',v if isinstance(v,float) and v<0 else '#N/A')]:check(val(a.get(c+str(r))),expected,(name,c,r))
   import re
   for addr,c in p.items():
    f=c.findtext('m:f',None,ns)
    if f:
     col=re.search(r'\!\$(\w+)\$5:',f).group(1);v=val(pos.get(col+str(5+k)));check(val(b.get(addr)),v if isinstance(v,float) else '–',(name,addr))
 print('comparisons',count,'failures',len(bad));print(bad[:20]);assert not bad
