"""Remove auto-generated labels on the dense period chart; retain native chart data.

PowerPoint expands point overrides into unwanted category/series labels in this
runtime. The slide's adjacent editable callout supplies the selected 2020–21
values. Axes, legend, all bars and embedded workbook remain unchanged.
"""
import sys,zipfile
from pathlib import Path
from xml.etree import ElementTree as E
p=Path(sys.argv[1]);ns='http://schemas.openxmlformats.org/drawingml/2006/chart'
with zipfile.ZipFile(p) as z:files={n:z.read(n) for n in z.namelist()}
key='ppt/slides/charts/chart4.xml';root=E.fromstring(files[key])
for parent in root.iter():
 for child in list(parent):
  if child.tag==f'{{{ns}}}dLbls':parent.remove(child)
files[key]=E.tostring(root,encoding='utf-8',xml_declaration=True)
with zipfile.ZipFile(p,'w',zipfile.ZIP_DEFLATED) as z:
 for name,content in files.items():z.writestr(name,content)
