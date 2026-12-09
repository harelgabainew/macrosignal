// Native editable PowerPoint authored with the bundled @oai/artifact-tool.
import fs from 'node:fs/promises';
import path from 'node:path';
import {createRequire} from 'node:module';
import {fileURLToPath,pathToFileURL} from 'node:url';
const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const modules=process.env.RUNTIME_NODE_MODULES,skill=process.env.PRESENTATION_SKILL_DIR,python=process.env.RUNTIME_PYTHON;
if(!modules||!skill||!python)throw Error('Set RUNTIME_NODE_MODULES, PRESENTATION_SKILL_DIR and RUNTIME_PYTHON to the installed bundled presentation runtime.');
const req=createRequire(path.join(modules,'__runtime__.cjs'));
const {Presentation,PresentationFile}=await import(pathToFileURL(req.resolve('@oai/artifact-tool')).href);
const {resolvePresentationFont,applyPresentationChartFont,makeSpeakerNotesParagraphs,finalizePresentation}=await import(pathToFileURL(path.join(skill,'container_tools/artifact_tool_utils.mjs')).href);
const {defineLayoutSlot,fillLayoutSlot,addSlideNumber}=await import(pathToFileURL(path.join(skill,'container_tools/native_layout_slots.mjs')).href);
const D=JSON.parse(await fs.readFile(path.join(ROOT,'frontend/public/data/research.json'),'utf8'));
const tmp=path.join(ROOT,'tmp/slides'),out=path.join(ROOT,'report');await fs.mkdir(tmp,{recursive:true});await fs.mkdir(out,{recursive:true});
const font=resolvePresentationFont({availableFonts:['Arial']});
const P=Presentation.create({slideSize:{width:1280,height:720}});
P.theme.defaultFont=font;
const C={navy:'#153443',teal:'#126b87',orange:'#ad4b22',pale:'#f6f8f6',muted:'#627984',line:'#d3e0df',purple:'#8b3d76'};
const master=P.masters.add('MacroSignal body');
addSlideNumber(master,{position:{left:1190,top:675,width:35,height:20},style:{fontFamily:font,fontSize:'10pt',color:C.muted,alignment:'right'}});
const layout=P.layouts.add('Research exhibit');layout.setParentLayoutId(master.id);
const titleSlot=defineLayoutSlot(layout,{name:'Title',type:'title',index:0,position:{left:58,top:42,width:1164,height:61},style:{fontFamily:font,fontSize:'32pt',bold:true,color:C.navy,insets:0}});
const subSlot=defineLayoutSlot(layout,{name:'Subtitle',type:'subtitle',index:1,position:{left:60,top:113,width:1150,height:56},style:{fontFamily:font,fontSize:'17pt',color:C.muted,insets:0}});
const footSlot=defineLayoutSlot(layout,{name:'Source',type:'body',index:2,position:{left:60,top:674,width:1110,height:25},style:{fontFamily:font,fontSize:'9pt',italic:true,color:C.muted,insets:0}});
const scripts=[];
function text(slide,name,copy,x,y,w,h,size=18,color=C.navy,bold=false){const s=slide.shapes.add({name,geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:{style:'solid',fill:'none',width:0}});s.text=copy;s.text.style={fontFamily:font,fontSize:`${size}pt`,color,bold,insets:0,verticalAlignment:'top'};return s;}
function box(slide,name,x,y,w,h,fill=C.pale){return slide.shapes.add({name,geometry:'rect',position:{left:x,top:y,width:w,height:h},fill,line:{style:'solid',fill:C.line,width:1}})}
function note(slide,cues,sources,seconds){slide.speakerNotes.text=makeSpeakerNotesParagraphs({cues,sources});scripts.push({slide:scripts.length+1,seconds,cues,sources});}
function body(title,subtitle,source){const s=P.slides.add({layoutId:layout.id});s.background.fill='#ffffff';fillLayoutSlot(s,titleSlot,title);fillLayoutSlot(s,subSlot,subtitle);fillLayoutSlot(s,footSlot,source);return s;}
function table(slide,values,x,y,widths,rowHeight=43,fontSize=16){const t=slide.tables.add({rows:values.length,columns:values[0].length,left:x,top:y,width:widths.reduce((a,b)=>a+b),height:values.length*rowHeight,columnWidths:widths,values});t.borders.assign({style:'solid',fill:'#ffffff',width:2});for(let i=0;i<values.length;i++){t.rows[i].height=rowHeight;for(let j=0;j<values[i].length;j++){const c=t.getCell(i,j);c.fill=i===0?'#e8f0ee':(i%2?'#f7f9f7':'#ffffff');c.text.style={fontFamily:font,fontSize:`${fontSize}pt`,color:C.navy,bold:i===0,verticalAlignment:'middle',alignment:j===0?'left':'right',insets:8};}}return t;}
const metrics=D.metrics.filter(r=>r.period==='all');
const get=(t,h,m)=>metrics.find(r=>r.target===t&&r.horizon===h&&r.model_id===m);
const src='Source: MacroSignal frozen test, November 2026 FRED-MD vintage, 221 matched origins';
const refs=['report/MacroSignal_Report.pdf','artifacts/macrosignal-202611-v1/metrics.csv','artifacts/forecast_freeze.json'];

// 1. Plain academic cover, editable text, no data exhibit.
{
 const s=P.slides.add();s.background.fill=C.navy;
 text(s,'Course','CSCI E-116   /   DYNAMIC MODELING AND FORECASTING',66,65,1130,30,12,'#9bcbcf');
 text(s,'Title','MacroSignal',62,215,1140,100,60,'#ffffff',true);
 text(s,'Subtitle','Which economic domains\nimprove forecasts?',66,337,1080,130,32,'#e1ecee');
 text(s,'Author','Gabai',68,570,700,35,18,'#f2f6f5');
 const date=text(s,'Date','9 December 2026',68,617,700,26,13,'#acc4cc');date.text.italic=true;
 note(s,["This project begins with a simple question: when we add more information about the economy, do our forecasts actually improve? I compare eight economic domains across three outcomes and four horizons. The contribution is both an empirical comparison and an interactive research tool. The results are deliberately mixed. Some information helps relative to a fixed autoregressive model, but the simplest zero-change forecast is a demanding competitor for production and unemployment. I will show how the data and validation support that conclusion, then use the application to inspect a specific failure."],['Project briefs; report executive summary'],45);
}
// 2. Data and eight groups.
{
 const s=body('One monthly panel, eight economic domains','Official metadata defines the groups; an initial-history screen fixes the candidate set','Source: Federal Reserve Bank of St. Louis, November 2026 FRED-MD and updated appendix');
 table(s,[['Domain','Raw series'],...Object.entries(D.groups).map(([g,n])=>[n,String(D.catalog.filter(r=>r.group===+g).length)])],60,195,[640,125],43,16);
 text(s,'Panel heading','126 source series',845,218,365,55,28,C.teal,true);
 text(s,'Coverage','814 months\nJanuary 1959–October 2026',845,285,360,78,18);
 text(s,'Screening','125 screened candidates\n124 predictors per target\nExact target excluded',845,395,360,116,18);
 text(s,'Data scope','One revised snapshot\nPublication lags not reconstructed',845,550,360,65,17,C.orange);
 note(s,["FRED-MD supplies a documented macroeconomic panel. The downloaded vintage contains 126 series and 814 monthly observations. All identifiers, groups and transformation codes reconcile with the official appendix. I screen predictor coverage only in 1980 through 1998, before development. One series, ACOGNO, fails the coverage rule. Removing the exact outcome leaves 124 predictor candidates for each target. The raw data contain missing observations, so I preserve those gaps rather than interpolate. This is a revised-data study: it does not reconstruct the publication calendar or the values an analyst would actually have known at each historical date."],['https://www.stlouisfed.org/research/economists/mccracken/fred-databases','data/processed/raw_audit.json','data/processed/series_catalog.csv'],55);
}
// 3. Explicit target quantities.
{
 const s=body('Forecast cumulative changes at four horizons','Separate direct equations for 1, 3, 6 and 12 calendar months','Source: project definitions and FRED series metadata for INDPRO, CPIAUCSL and UNRATE');
 table(s,[['Outcome','Forecast quantity','Units'],['Production','100 × ln(Y[t+h] / Y[t])','Log points (%)'],['Consumer prices','100 × ln(Y[t+h] / Y[t])','Log points (%)'],['Unemployment','Y[t+h] − Y[t]','Percentage points']],60,210,[290,535,335],62,18);
 text(s,'Endpoint explanation','The app converts changes into an implied endpoint level',60,510,1150,40,22,C.teal,true);
 text(s,'Endpoint formulas','Index endpoint: Y[t] × exp(g/100)        Rate endpoint: Y[t] + d',60,566,1150,40,19);
 note(s,["The target is the total change over the selected horizon. Production and CPI use one hundred times the natural log of the endpoint-to-origin ratio. Unemployment uses a change in percentage points. These units must stay separate. A twelve-month CPI log change is close to ordinary percentage inflation, but is not identical. Every horizon has a separate regression, so the four forecasts do not form a monthly trajectory. The dashboard converts each predicted change back into an index level or unemployment rate for interpretation, and plots that endpoint without inventing the months in between."],['src/macrosignal/transforms.py','report/MacroSignal_Report.pdf, section 1','https://fred.stlouisfed.org/series/INDPRO','https://fred.stlouisfed.org/series/CPIAUCSL','https://fred.stlouisfed.org/series/UNRATE'],50);
}
// 4. Editable methodology diagram.
{
 const s=body('Factors summarize information before regression','Every fitted model retains the same six target-history values','Source: MacroSignal specification; Stock and Watson (2002), JASA and JBES');
 const a=box(s,'Predictor input',60,222,330,170),b=box(s,'Factor extraction',475,222,330,170),c=box(s,'Direct forecast regression',890,222,330,170);
 text(s,'Panel heading','Transform inputs',80,246,285,44,22,C.navy,true);text(s,'Transform body','Official FRED-MD codes\nTraining means and scales\nMean imputation',80,302,285,82,17);
 text(s,'Panel heading','Extract PCA factors',495,246,285,44,22,C.navy,true);text(s,'PCA body','Global: 3 components\nDomain: 1 component\nRefit at each cutoff',495,302,285,82,17);
 text(s,'Panel heading','Fit direct OLS',910,246,285,44,22,C.navy,true);text(s,'OLS body','Intercept and target history\nOptional factor block\nOne future endpoint',910,302,285,82,17);
 s.shapes.connect(a,b,{kind:'straight',fromSide:'right',toSide:'left',line:{style:'solid',fill:C.teal,width:2},tail:{type:'triangle'}});s.shapes.connect(b,c,{kind:'straight',fromSide:'right',toSide:'left',line:{style:'solid',fill:C.teal,width:2},tail:{type:'triangle'}});
 text(s,'Benchmarks','AR uses target history alone. Zero change is the sanity benchmark.',60,448,1160,50,22,C.teal,true);
 text(s,'Secondary comparisons','Fixed secondary comparisons: global1 and joint8. No test-set model search.',60,516,1160,46,18);
 text(s,'PCA interpretation','Explained predictor variance does not establish forecast accuracy.',60,581,1160,40,18,C.orange);
 note(s,["The method first applies the seven official predictor transformations. Within each fold it estimates means and scales, replaces missing predictors with their training means, and applies full singular-value decomposition. The global specification uses three principal components, while each domain uses one. All regressions retain the same current monthly target change and five previous changes, plus an intercept. The AR benchmark uses only that history. Global1 and joint8 are fixed secondary comparisons included after development established that runtime was small. None is selected by test performance. PCA maximizes explained predictor variance, so a visually strong factor can still add no predictive value."],['src/macrosignal/factors.py','src/macrosignal/models.py',...refs,'https://doi.org/10.1198/016214502388618960','https://doi.org/10.1198/073500102317351921'],60);
}
// 5. Validation timeline and actual count.
{
 const s=body('Forecast first, attach the outcome afterward','At origin t and horizon h, both training anchors and PCA fitting end at t−h',src);
 table(s,[['Stage','Forecast origins','Purpose'],['Screening','1980–1998','Fix predictor eligibility'],['Development','2000–2005','Validate implementation'],['Held-out evaluation','2007-01–2025-08','221 matched origins'],['Latest projection','2026-09','156 unscored endpoints']],60,203,[230,330,600],57,18);
 text(s,'Count explanation','34,476 test predictions. Zero invalid fits.',60,528,1150,50,28,C.teal,true);
 text(s,'Cutoff caveat','Five rule-based exclusions from the nominal window ending October 2025',60,588,1150,40,17,C.muted);
 note(s,["The key safeguard is outcome maturity. A twelve-month training label anchored six months before the origin would still end in the future, so it is excluded. I restrict training anchors and PCA fitting to the origin minus the horizon. Forecasts are saved and hashed before actuals are attached. Future-mutation tests confirm that later data cannot change an earlier prediction. Development ends in 2005, with its outcomes maturing before the test begins in 2007. Missingness rules exclude five dates from the nominal test window, leaving 221 common origins. The full run produces 34,476 test forecasts and 156 latest projections, with no numerical fit failures."],['artifacts/forecast_freeze.json','artifacts/macrosignal-202611-v1/run_manifest.json','tests/test_leakage.py','data/processed/origin_eligibility.csv'],65);
}
// 6. Native, editable heatmap table.
{
 const s=body('Production shows limited domain gains','RMSE skill against AR, with every domain and horizon retained',src);
 const vals=[['Economic domain','1m','3m','6m','12m'],...Object.entries(D.groups).map(([g,n])=>[n,...[1,3,6,12].map(h=>{const v=get('INDPRO',h,'domain_'+g).skill_pct;return(v>0?'+':'')+v.toFixed(1)+'%'})])];
 const t=table(s,vals,60,205,[385,110,110,110,110],46,16);
 for(let i=1;i<9;i++)for(let j=1;j<5;j++){const v=get('INDPRO',[1,3,6,12][j-1],'domain_'+i).skill_pct;const z=Math.min(Math.abs(v)/30,1),start=[249,248,244],end=v>=0?[18,107,135]:[173,75,34];t.getCell(i,j).fill='#'+start.map((a,k)=>Math.round(a+(end[k]-a)*z).toString(16).padStart(2,'0')).join('');t.getCell(i,j).text.color=Math.abs(v)>16?'#ffffff':C.navy;}
 text(s,'Domain result','48 / 96',940,228,280,60,34,C.teal,true);text(s,'Domain interpretation','domain cells improve AR\nacross all three outcomes',940,300,275,90,18);
 text(s,'Negative example','−28.6%',940,419,270,60,32,C.orange,true);text(s,'Negative interpretation','Labor factor, production,\none-month horizon',940,488,275,80,18);
 text(s,'Scale note','Orange: worse   Blue: better\nShared scale: −30% to +30%',940,578,275,58,12,C.muted);
 note(s,["Here is the actual production atlas. The color scale is centered on zero, and negative skill remains visible. Stock-market factors offer small gains across all four horizons. The labor factor performs worse throughout, including a 28.6 percent increase in RMSE at one month. Across all three target atlases, exactly 48 of the 96 domain comparisons are positive. That count does not establish statistical significance, and the largest positive domain result is only 6.93 percent for one-month unemployment using consumption, orders and inventories. The full report and application retain every cell. These are descriptive comparisons, not a rule for choosing a future winner."],['artifacts/macrosignal-202611-v1/metrics.csv, period=all, model_id=domain_1..domain_8','report/MacroSignal_Report.pdf, sections 5–7'],65);
}
// 7. Native chart with embedded data.
{
 const s=body('Global factors help unemployment forecasts','Global3 skill against AR varies by outcome and horizon',src);
 const ch=s.charts.add('line',{position:{left:55,top:210,width:810,height:415},categories:['1 month','3 months','6 months','12 months'],series:[['INDPRO','Production',C.teal],['CPIAUCSL','Consumer prices',C.orange],['UNRATE','Unemployment',C.purple]].map(([t,name,color])=>({name,values:[1,3,6,12].map(h=>get(t,h,'global3').skill_pct),line:{style:'solid',fill:color,width:3},marker:{symbol:'circle',size:7,fill:color,line:{style:'solid',fill:color,width:1}}})),lineOptions:{smooth:false},hasLegend:true,legend:{position:'top',textStyle:{fontSize:'14pt'}},xAxis:{tickLabelPosition:'low',textStyle:{fontSize:'14pt'}},yAxis:{min:-25,max:15,numberFormatCode:'0"%"',textStyle:{fontSize:'14pt'},majorGridlines:{style:'solid',fill:C.line,width:1}},chartFill:'#ffffff',plotAreaFill:'#ffffff'});applyPresentationChartFont(ch,{fontFamily:font});
 text(s,'Benchmark caution','A stricter comparison',925,236,290,60,23,C.navy,true);text(s,'Zero benchmark','Zero change beats AR\non all eight production\nand unemployment tasks.',925,320,285,140,19);
 text(s,'Inference','AR-relative improvement\nalone is insufficient.',925,490,285,95,22,C.orange,true);
 note(s,["Broad factors improve unemployment relative to AR at every horizon, but they worsen production and CPI at every horizon. The CPI result also reverses the gains observed in development. This highlights why the development result cannot substitute for held-out testing. The more serious qualification is the zero-change benchmark. It beats AR on all production and unemployment horizons, with larger full-period gains than the factor models. Global1 and joint8 do not provide a general solution. My conclusion is therefore narrower than saying that broad economic information forecasts unemployment well. It sometimes repairs part of the fixed AR model’s error, while a simpler benchmark still performs better."],['artifacts/macrosignal-202611-v1/metrics.csv, period=all; global3 and zero','artifacts/development-final/metrics.csv'],65);
}
// 8. Editable failure exhibit.
{
 const s=body('The April 2020 shock leads to a large failure','Industrial production, April 2020 origin, twelve-month cumulative log change',src);
 const ar=D.forecasts.find(r=>r.target==='INDPRO'&&r.horizon===12&&r.origin==='2020-04'&&r.model_id==='ar');const stock=D.forecasts.find(r=>r.target==='INDPRO'&&r.horizon===12&&r.origin==='2020-04'&&r.model_id==='domain_8');
 const ch=s.charts.add('bar',{position:{left:55,top:220,width:800,height:390},categories:['AR forecast','Stock factor','Zero forecast','Actual change'],series:[{name:'Log points (%)',values:[ar.yhat,stock.yhat,0,ar.actual],fill:C.teal}],barOptions:{direction:'column',grouping:'clustered'},hasLegend:false,dataLabels:{showValue:true,position:'outEnd',numberFormatCode:'0.0',textStyle:{fontSize:'17pt'}},xAxis:{tickLabelPosition:'low',textStyle:{fontSize:'14pt'}},yAxis:{min:-30,max:25,textStyle:{fontSize:'14pt'},majorGridlines:{style:'solid',fill:C.line,width:1}},chartFill:'#ffffff'});ch.series.getItemAt(0).points.add(3).fill=C.purple;applyPresentationChartFont(ch,{fontFamily:font});
 text(s,'Error value','+37.313',925,258,280,65,34,C.orange,true);text(s,'Error definition','AR error, log points\nActual minus predicted',925,338,280,85,18);
 text(s,'Failure interpretation','Additional stock-market\ninformation barely changes\nthis missed reversal.',925,470,280,120,19);
 note(s,["This is one recorded failure, selected after evaluation to explain the model’s behavior rather than to define a new scoring sample. At the April 2020 origin, the AR model forecasts a further 22 log-point production decline over the next year. The realized change is instead a 15.3 log-point increase, so the error is more than 37 log points. Adding the stock-market factor barely changes the prediction. The target-history model extrapolates an exceptional contraction poorly. The unemployment replay shows a related problem. No crisis month is removed and no prediction is clipped. These examples help explain why aggregate performance depends strongly on the benchmark and period."],['artifacts/macrosignal-202611-v1/scored_forecasts.csv, target=INDPRO, horizon=12, origin=2020-04','report/MacroSignal_Report.pdf, section 8'],65);
}
// 9. Real application screenshot, alongside editable demo directions.
{
 const s=body('Inspect the forecast, then reveal the outcome','A React research frontend reads the immutable run without refitting models','Source: actual MacroSignal application screenshot and frozen research artifacts');
 const png=await fs.readFile(path.join(ROOT,'report/screenshots/replay-desktop.png'));
 s.images.add({blob:png.buffer.slice(png.byteOffset,png.byteOffset+png.byteLength),contentType:'image/png',alt:'Actual MacroSignal historical replay showing a production forecast failure',fit:'contain',position:{left:50,top:190,width:760,height:455}});
 text(s,'Demo heading','A short evidence trail',870,223,345,50,24,C.teal,true);
 text(s,'Demo steps','Select a domain and horizon\nCompare AR and zero\nInspect the exact factor fit\nReplay April 2020\nReveal the realized endpoint',870,300,345,220,19);
 text(s,'Demo location','Local demonstration\nhttp://127.0.0.1:4173',870,568,345,65,16,C.muted);
 note(s,["For the demonstration, I start on industrial production at twelve months and choose the stock-market domain. Its modest positive atlas cell must be read beside zero change. Then I open historical replay at April 2020. The prediction is visible before the actual outcome. Revealing the endpoint exposes the large missed reversal. Next I open the factor inspector: its fit ends April 2019, exactly twelve months before the origin, and its history uses that same recorded transform. Finally, the latest origin is September 2026. The one-month projection already ends within the snapshot, whereas the longer endpoints extend beyond it. The app labels that distinction and leaves all latest outcomes unscored."],['report/screenshots/replay-desktop.png','frontend/src/App.tsx','frontend/tests/app.spec.ts','README.md'],80);
}
// 10. Qualifications and close.
{
 const s=body('More information does not reliably improve forecasts','The product makes modest gains, failures and benchmark weaknesses inspectable',src);
 text(s,'Conclusion heading','What the study establishes',60,220,560,50,25,C.teal,true);
 text(s,'Conclusion body','Domain skill varies by outcome and horizon.\nBroad factors help only unemployment relative to AR.\nThe zero-change benchmark changes the interpretation.',60,296,560,180,20);
 text(s,'Limits heading','What limits the conclusion',705,220,515,50,25,C.navy,true);
 text(s,'Limits body','Revised data and unmodeled publication lags\nOverlapping outcomes and many comparisons\nUnstable relationships and interval undercoverage',705,296,515,180,20);
 text(s,'Next study','Next study: historical vintages and stronger adaptive baselines, evaluated on a new prespecified test.',60,535,1160,90,22,C.orange,true);
 note(s,["The answer is conditional. Some domains add information relative to this AR model, but the gains are modest, inconsistent and sensitive to the comparator. The study does not establish causal mechanisms or a generally superior forecasting system. Empirical intervals also under-cover some tasks, and the period comparisons change substantially. A sensible next study would reconstruct real-time vintages and publication delays and compare robust or adaptive benchmarks under a new prespecified evaluation. I would not tune those choices on this test and call the result a fresh validation. The present contribution is a reproducible analysis and an application that makes the evidence, including its failures, easy to inspect."],['report/MacroSignal_Report.pdf, conclusions','AI acknowledgement: OpenAI Codex assisted new implementation, tests, graphics and drafting. Calculations were verified against saved forecasts. ERE supplied inspiration only; no code or submitted analysis reused.'],50);
}
await fs.writeFile(path.join(out,'presentation_script.md'),'# MacroSignal presentation script\n\nPlanned duration: 10 minutes including demonstration pauses. Timings are an estimate, not a claimed recorded rehearsal. Deliver live or record narration in PowerPoint; no recording is fabricated.\n\n'+scripts.map(s=>`## Slide ${s.slide} (${s.seconds} seconds)\n\n${s.cues.join('\n\n')}\n\nSources: ${s.sources.join('; ')}\n`).join('\n'));
await fs.writeFile(path.join(out,'slide_source.json'),JSON.stringify(scripts,null,2));
await (await PresentationFile.exportPptx(P)).save(path.join(tmp,'candidate.pptx'));
console.log('Exported',P.slides.items.length,'editable slides');
for(let i=0;i<P.slides.items.length;i++){
 const png=await P.export({slide:P.slides.items[i],format:'png',scale:1});await fs.writeFile(path.join(tmp,`slide-${String(i+1).padStart(2,'0')}.png`),new Uint8Array(await png.arrayBuffer()));
}
const finalPath=path.join(out,process.env.PRESENTATION_OUTPUT_NAME||'MacroSignal_Presentation.pptx');
const validation=await finalizePresentation({workspaceDir:ROOT,candidatePath:path.join(tmp,'candidate.pptx'),finalPath,pythonExecutable:python,integrityValidatorPath:path.join(skill,'container_tools/inspect_presentation_package_integrity.py'),layoutValidatorPath:path.join(skill,'container_tools/inspect_presentation_layout_geometry.py'),layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry',...[2,3,5,6].flatMap(n=>['--require-native-table-slide',String(n)])],explicitTotalSlideCount:10,maxTotalSlideCount:10,requiredNativeTableOwnerSlides:[2,3,5,6],requiredNativeChartOwnerSlides:[7,8],materializeLiteralChartWorkbooks:true,chartSources:{'ppt/slides/charts/chart1.xml':'MacroSignal metrics.csv, frozen run macrosignal-202611-v1, period=all, model=global3, horizons 1/3/6/12; relative RMSE skill percent.','ppt/slides/charts/chart2.xml':'MacroSignal scored_forecasts.csv, INDPRO, origin 2020-04, horizon 12; AR, domain_8, zero predictions and actual cumulative log change.'},fontPolicy:{basis:'design',families:[font]},verifyArtifactToolImport:true,receiptPath:path.join(tmp,path.basename(finalPath)+'.validation.json')});
console.log(JSON.stringify(validation));
