import json,zipfile,xml.etree.ElementTree as ET,math
ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
count=0
for key in ['all','match','norm90']:
 d=json.load(open('E4c-'+key+'.json'))
 with zipfile.ZipFile('E4c-'+key+'.xlsx') as z:
  wb=ET.fromstring(z.read('xl/workbook.xml')); rel=ET.fromstring(z.read('xl/_rels/workbook.xml.rels')); paths={x.attrib['Id']:x.attrib['Target'] for x in rel}; sheets={x.attrib['name']:paths[x.attrib['{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id']] for x in wb.find('s:sheets',ns)}
  for sheet,rows in [('Spielerstatistik Roh',d['raw']),('Spielerstatistik',d['pretty']),('Plus-Minus',d['pm']),('Dashboard',d['dashboard'])]:
   path=sheets[sheet];path=path.lstrip('/') if path.startswith('/') else 'xl/'+path
   cells={c.attrib['r']:c for c in ET.fromstring(z.read(path)).findall('.//s:c',ns)}
   for i,row in enumerate(rows,1):
    for j,v in enumerate(row,1):
     if type(v) not in (int,float):continue
     col='';k=j
     while k:k,r=divmod(k-1,26);col=chr(65+r)+col
     c=cells[col+str(i)]; actual=float(c.find('s:v',ns).text);assert math.isclose(actual,v,rel_tol=1e-10,abs_tol=1e-10),(key,sheet,col,i,actual,v);count+=1
 print('PASS XLSX numeric cells',key,'cumulative',count)
print('TOTAL',count)
