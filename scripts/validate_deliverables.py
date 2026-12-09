"""Verify final report/deck values and editable native exhibits against saved evidence."""
import json,zipfile,xml.etree.ElementTree as ET
import numpy as np
import pandas as pd
import pymupdf
from macrosignal.common import ROOT,sha,write_json
report=ROOT/'report/MacroSignal_Report.pdf';deck=ROOT/'report/MacroSignal_Presentation.pptx'
pdf=pymupdf.open(report);assert len(pdf)==12
text='\n'.join(p.get_text() for p in pdf)
m=pd.read_csv(ROOT/'artifacts/macrosignal-202611-v1/metrics.csv').query("period=='all'")
f=pd.read_csv(ROOT/'artifacts/macrosignal-202611-v1/scored_forecasts.csv')
domains=m[m.model_id.str.startswith('domain_')]
assert len(domains)==96 and (domains.skill_pct>0).sum()==48
for t in ['INDPRO','CPIAUCSL','UNRATE']:
    for h in [1,3,6,12]:
        for model in ['ar','global3','zero']:
            value=m.query('target==@t and horizon==@h and model_id==@model').iloc[0].rmse
            assert f'{value:.3f}' in text
for claim in ['6.93','28.63','58.82','86.43','37.313','221','26,520','7,956','156']:
    assert claim in text,claim
ns={'a':'http://schemas.openxmlformats.org/drawingml/2006/main','c':'http://schemas.openxmlformats.org/drawingml/2006/chart'}
checks=[]
with zipfile.ZipFile(deck) as z:
    slides=[n for n in z.namelist() if n.startswith('ppt/slides/slide') and n.endswith('.xml') and '/_rels/' not in n]
    notes=[n for n in z.namelist() if n.startswith('ppt/notesSlides/notesSlide') and n.endswith('.xml')]
    charts=[n for n in z.namelist() if n.endswith('.xml') and '/charts/chart' in n]
    assert len(slides)==len(notes)==10 and len(charts)==2
    for n in notes: assert len(''.join(ET.fromstring(z.read(n)).itertext()))>250
    table_owners=[]
    for i in range(1,11):
        root=ET.fromstring(z.read(f'ppt/slides/slide{i}.xml'))
        if root.findall('.//a:tbl',ns): table_owners.append(i)
    assert table_owners==[2,3,5,6]
    heatmap=ET.fromstring(z.read('ppt/slides/slide6.xml')).find('.//a:tbl',ns)
    rows=heatmap.findall('a:tr',ns)
    for group,row in enumerate(rows[1:],1):
        values=[''.join(c.itertext()) for c in row.findall('a:tc',ns)][1:]
        for horizon,cell in zip([1,3,6,12],values):
            value=m[(m.target=='INDPRO')&(m.horizon==horizon)&(m.model_id==f'domain_{group}')].iloc[0].skill_pct
            assert f'{value:+.1f}%'==cell
    for i,chart in enumerate(sorted(charts),1):
        root=ET.fromstring(z.read(chart));series=root.findall('.//c:ser',ns)
        observed=[[float(e.text) for e in s.findall('.//c:val//c:pt/c:v',ns)] for s in series]
        if i==1:
            expected=[[float(m[(m.target==t)&(m.horizon==h)&(m.model_id=='global3')].iloc[0].skill_pct) for h in [1,3,6,12]] for t in ['INDPRO','CPIAUCSL','UNRATE']]
        else:
            subset=f[(f.target=='INDPRO')&(f.horizon==12)&(f.origin=='2020-04')].set_index('model_id')
            expected=[[subset.loc['ar','yhat'],subset.loc['domain_8','yhat'],0,subset.loc['ar','actual']]]
        np.testing.assert_allclose(observed,expected,atol=1e-9,rtol=1e-10)
        checks.append(dict(chart=i,series=len(series),matched_saved_data=True))
    workbooks=[n for n in z.namelist() if n.startswith('ppt/embeddings/') and n.endswith('.xlsx')]
    assert len(workbooks)==2
script=json.loads((ROOT/'report/slide_source.json').read_text());assert len(script)==10 and sum(s['seconds'] for s in script)==600
slides_pdf=pymupdf.open(ROOT/'report/MacroSignal_Slides.pdf');assert len(slides_pdf)==10
write_json(ROOT/'docs/deliverable_validation.json',dict(passed=True,report_pages=12,report_sha256=sha(report),presentation_slides=10,presentation_sha256=sha(deck),speaker_note_parts=10,native_table_slides=table_owners,native_charts=checks,embedded_workbooks=2,planned_script_seconds=600,powerpoint_reading_copy_pages=10,checks='Report benchmark values and key claims; native atlas values; native chart caches; slide/notes/workbook counts. Visual review recorded separately in journal.'))
print('PASS: report values, 10 slides/notes, 4 native tables, 2 native charts and 2 embedded workbooks match the saved study.')
