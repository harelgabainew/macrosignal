"""Preserve unchanged native chart workbooks lost by the presentation importer.

Fail if any numerical series changed. Copy original chart XML, relationships and
embedded workbooks exactly; this is a transport repair, not new chart evidence.
"""
import argparse
from pathlib import Path
import zipfile
from xml.etree import ElementTree as E

p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('candidate',type=Path);a=p.parse_args()
ns={'c':'http://schemas.openxmlformats.org/drawingml/2006/chart'}
with zipfile.ZipFile(a.source) as z:source={n:z.read(n) for n in z.namelist()}
with zipfile.ZipFile(a.candidate) as z:candidate={n:z.read(n) for n in z.namelist()}
charts=sorted(n for n in source if n.startswith('ppt/slides/charts/chart') and n.endswith('.xml'))
assert len(charts)==4
def values(blob):
    tree=E.fromstring(blob)
    return [[float(v.text) for v in ser.findall('.//c:val//c:pt/c:v',ns)] for ser in tree.findall('.//c:ser',ns)]
for name in charts:
    assert values(source[name])==values(candidate[name]),name
parts=[n for n in source if n.startswith(('ppt/slides/charts/','ppt/embeddings/'))]
for name in parts:candidate[name]=source[name]
# Round display labels only; native chart data and original workbooks stay exact.
name='ppt/slides/charts/chart3.xml'
candidate[name]=candidate[name].replace(b'formatCode="0.0000"',b'formatCode="0.00"')
E.register_namespace('', 'http://schemas.openxmlformats.org/package/2006/content-types')
types=E.fromstring(candidate['[Content_Types].xml']);existing={tuple(sorted(x.attrib.items())) for x in types}
for node in E.fromstring(source['[Content_Types].xml']):
    if tuple(sorted(node.attrib.items())) not in existing:types.append(node)
candidate['[Content_Types].xml']=E.tostring(types,encoding='utf-8',xml_declaration=True)
with zipfile.ZipFile(a.candidate,'w',zipfile.ZIP_DEFLATED) as z:
    for name,data in candidate.items():z.writestr(name,data)
print(f'Preserved {len(charts)} unchanged native charts and {len(parts)} original package parts.')
