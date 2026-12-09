// Native editable PowerPoint authored with the bundled @oai/artifact-tool.
import fs from 'node:fs/promises';
import {execFileSync} from 'node:child_process';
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
const tmp=path.join(ROOT,'tmp/slides-phase2'),out=path.join(ROOT,'tmp/phase2-delivery');await fs.mkdir(tmp,{recursive:true});await fs.mkdir(out,{recursive:true});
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
const raw=JSON.parse(await fs.readFile(path.join(ROOT,'frontend/public/data/phase2.json'),'utf8'));
const comparisons=raw.tables.comparisons.rows.map(row=>Object.fromEntries(raw.tables.comparisons.columns.map((c,i)=>[c,row[i]])));
const cmp=(t,h,m,metric='rmse',benchmark='ar',period='all')=>comparisons.find(r=>r.target===t&&r.horizon===h&&r.model_id===m&&r.metric===metric&&r.benchmark===benchmark&&r.period===period);
const fmt=(n,d=2)=>(n>0?'+':'')+n.toFixed(d);
const src='Source: MacroSignal frozen forecasts, November 2026 FRED-MD, 221 matched origins per task';
const refs=['artifacts/macrosignal-202611-v1/scored_forecasts.csv','analysis/phase2/tables/comparisons.csv'];
const episode=D.forecasts.find(r=>r.target==='UNRATE'&&r.horizon===12&&r.model_id==='domain_2'&&r.origin==='2020-04');
const chartSources={};let chartCount=0;
function chart(s,categories,series,pos,{min=0,max,format='0.00',legend=true,direction='column'}={}){
 const ch=s.charts.add('bar',{position:pos,categories,series,barOptions:{direction,grouping:'clustered'},hasLegend:legend,legend:{position:'top',textStyle:{fontSize:'15pt'}},dataLabels:{showValue:true,showLegendKey:false,showCategoryName:false,showSeriesName:false,showPercent:false,showBubbleSize:false,position:'outEnd',numberFormatCode:format,textStyle:{fontSize:'17pt'}},xAxis:{tickLabelPosition:'low',textStyle:{fontSize:'15pt'}},yAxis:{min,...(max===undefined?{}:{max}),textStyle:{fontSize:'14pt'},majorGridlines:{style:'solid',fill:C.line,width:1}},chartFill:'#ffffff',plotAreaFill:'#ffffff'});
 applyPresentationChartFont(ch,{fontFamily:font});chartSources[`ppt/slides/charts/chart${++chartCount}.xml`]='MacroSignal frozen scored forecast ledger and approved Phase II comparisons; values are exact aggregate losses or counts on matched origins. See native speaker notes for task, units and calculation.';return ch;
}
// 1. The brief explicitly asks for the historical question on the opening slide.
{
 const s=P.slides.add();s.background.fill=C.navy;
 text(s,'Course','CSCI E-116 / GABAI / DECEMBER 2026',65,45,1150,30,12,'#9bcbcf');
 text(s,'Title',"When More Information Isn't Enough",62,102,1150,120,42,'#ffffff',true);
 text(s,'Subtitle','MacroSignal: Mapping Economic Predictive Information Across Time',65,230,1130,75,23,'#cce2e6');
 text(s,'Question','Would you have predicted\nthe economic recovery?',65,350,800,140,36,'#ffffff',true);
 text(s,'Origin','14.8%',940,370,290,90,55,'#87d7cd',true);
 text(s,'Origin definition','Unemployment\nApril 2020',943,470,270,75,20,'#cce2e6');
 text(s,'Forecast setup','Labor factor: +23.6355 pp over 12 months',65,583,1140,55,20,'#d5e7e9');
 text(s,'Source','Source: frozen revised-data forecast, November 2026 FRED-MD',65,675,1130,24,10,'#acc4cc');
 note(s,["Imagine standing at April 2020 with unemployment at fourteen point eight percent. Would you predict another large increase, or a recovery? Keep your answer in mind. The labor-factor model in this study predicts an additional twenty-three point six percentage points over twelve months. That is an extraordinary forecast. Before I reveal the outcome, I want to explain where the prediction came from and what a fair comparison says about it. MacroSignal asks when more information about the economy actually reduces future forecast error. This is a revised-data historical experiment, not a reconstruction of the information available to a live analyst."],['Frozen scored ledger: UNRATE, h=12, origin=2020-04, domain_2. Origin 14.8; prediction 23.635525277314095 pp.'],40);
}
// 2. Native domain diagram and target definitions.
{
 const s=body('The economy offers many possible signals','126 source indicators grouped into eight economic domains','Source: Federal Reserve Bank of St. Louis, FRED-MD vintage and official group metadata');
 const domainLabels=['Output and income','Labor market','Housing','Consumption, orders, inventories','Money and credit','Interest and exchange rates','Prices','Stock market'];
 domainLabels.forEach((n,i)=>{const y=195+i*43;box(s,'Domain '+(i+1),60,y,430,34,i%2?'#ffffff':'#eff4f2');text(s,'Domain label '+i,n,72,y+5,405,30,17);});
 const center=box(s,'Forecast study',580,280,220,130,'#e6f0ee');text(s,'Study label','Compare\nforecasts',596,308,195,85,21,C.navy,true);
 text(s,'Information qualification','Candidate comparisons\nNo causal arrows',570,450,250,80,16,C.muted);
 const nodes=[];for(const [i,n] of ['Production','Consumer prices','Unemployment'].entries()){const b=box(s,'Target '+i,910,215+i*120,305,70);text(s,'Target label '+i,n,928,235+i*120,275,40,21,C.navy,true);nodes.push(b);s.shapes.connect(center,b,{kind:'straight',fromSide:'right',toSide:'left',line:{style:'solid',fill:C.teal,width:1}})}
 text(s,'Target definitions','Production / CPI: 100 ln(Y[t+h] / Y[t]) in log points\nUnemployment: Y[t+h] − Y[t] in percentage points',60,576,1160,72,18);
 note(s,["The information comes from one pinned FRED-MD snapshot. Its 126 indicators cover production, labor, housing, spending and orders, money, interest and exchange rates, prices, and stocks. The group definitions come from the official metadata. I forecast production, consumer prices and unemployment over one, three, six and twelve months. Production and prices use cumulative log changes. Unemployment uses percentage-point changes. These are horizon totals rather than the monthly rate at the endpoint. The connections here describe candidate predictive comparisons. They do not imply that one domain causes the outcome."],['data/processed/series_catalog.csv','src/macrosignal/transforms.py','https://www.stlouisfed.org/research/economists/mccracken/fred-databases'],40);
}
// 3. PCA and a readable editable equation.
{
 const s=body('PCA compresses variation, regression tests its value','Each horizon has a separate equation with the same target-history controls','Source: frozen MacroSignal specification; Stock and Watson (2002), JASA and JBES');
 const a=box(s,'Transform',60,207,330,148),b=box(s,'PCA',475,207,330,148),c=box(s,'Forecast',890,207,330,148);
 text(s,'Panel heading','Transform and scale',80,230,290,40,22,C.navy,true);text(s,'Transform description','Training means and SDs\nOfficial transformations',80,290,290,60,17);
 text(s,'Panel heading','Extract factors',495,230,290,40,22,C.navy,true);text(s,'Factor description','One PC per domain\nThree PCs for Global3',495,290,290,60,17);
 text(s,'Panel heading','Direct OLS forecast',910,230,290,40,22,C.navy,true);text(s,'Regression description','Target history + factors\nOne future endpoint',910,290,290,60,17);
 s.shapes.connect(a,b,{kind:'straight',fromSide:'right',toSide:'left',tail:{type:'triangle'},line:{style:'solid',fill:C.teal,width:2}});s.shapes.connect(b,c,{kind:'straight',fromSide:'right',toSide:'left',tail:{type:'triangle'},line:{style:'solid',fill:C.teal,width:2}});
 text(s,'Model equation','G(t,h) = a(h) + b(h)ᵀ R(t) + c(h)ᵀ F(t) + ε(t,h)',65,418,1150,60,27,C.navy,true);
 text(s,'Equation definitions','R(t): current one-month change and five previous changes\nF(t): recorded domain or global principal components',65,502,1150,75,18);
 text(s,'PCA limitation','PCA maximizes predictor variance, not forecast accuracy',65,604,1150,40,22,C.orange,true);
 note(s,["Many economic predictors move together. PCA compresses their standardized variation into a few components. For a domain model I add one component. Global3 adds three components from the broad panel. Every fitted model retains the same history block: the current one-month target change and five earlier changes, with an intercept. The equation predicts the future cumulative change directly, separately at each horizon. The autoregressive benchmark removes the factor term. Zero change predicts no change at all. Fixed Global1 and joint-eight models provide further context. Means, scales, missing-value replacements and PCA all come from the permitted training slice. The crucial distinction is that PCA maximizes predictor variance. A component can explain the panel beautifully and still fail to improve the target forecast. This is factor-augmented direct regression, not a state-space dynamic factor model."],['config/experiment.yaml','src/macrosignal/factors.py','src/macrosignal/models.py','https://doi.org/10.1198/016214502388618960'],60);
}
// 4. Chronological diagram with training and evaluation boundaries.
{
 const s=body('Every model faces the same chronological test','Save predictions first, then attach their future outcomes',src);
 const blocks=[['1980–1998','Screen candidates',60,305],['2000–2005','Develop and validate',455,345],['2007–2025','221 matched test origins',890,330]];
 const bb=blocks.map(([a,b,x,w])=>{const q=box(s,'Timeline '+a,x,210,w,125);text(s,'Timeline date',a,x+16,229,w-30,45,25,C.teal,true);text(s,'Timeline role',b,x+16,287,w-30,40,17);return q});
 s.shapes.connect(bb[0],bb[1],{kind:'straight',fromSide:'right',toSide:'left',tail:{type:'triangle'},line:{style:'solid',fill:C.teal,width:2}});s.shapes.connect(bb[1],bb[2],{kind:'straight',fromSide:'right',toSide:'left',tail:{type:'triangle'},line:{style:'solid',fill:C.teal,width:2}});
 table(s,[['At each forecast origin t','Allowed information'],['Scaling / PCA / training anchors','Through t − h'],['Training outcome endpoints','At or before t'],['Evaluation sample','34,476 forecasts = 221 × 3 × 4 × 13']],60,370,[510,650],53,18);
 text(s,'Chronology qualification','One revised snapshot. Historical publication lags and revisions are not reconstructed.',60,603,1160,47,18,C.orange);
 note(s,["Chronological alignment is the main safeguard. Screening uses an initial history before development. Development forecasts end in 2005, and their outcomes mature before testing starts in 2007. At each test origin, a training anchor is eligible only when its full horizon has ended. Scaling and PCA also stop at the origin minus the horizon. The model then projects the origin's predictors using that recorded transform. All thirteen specifications use the same 221 test origins per task, giving 34,476 scored forecasts. Five coverage exclusions leave the last common origin in August 2025. No forecast is removed because its error is large. Future-mutation tests and independent metric checks support the implementation. These controls avoid look-ahead within the pinned snapshot, but revised historical values and missing release calendars still prevent a real-time interpretation."],['artifacts/forecast_freeze.json','analysis/phase2/input_hashes.json','tests/test_leakage.py','artifacts/macrosignal-202611-v1/run_manifest.json'],55);
}
// 5. Native domain/horizon heatmap, explicitly conditional on CPI and AR.
{
 const s=body('Useful information depends on the horizon','Consumer prices: RMSE skill versus AR (%) across all eight domains',src);
 const labels=['Output / income','Labor','Housing','Consumption / orders','Money / credit','Interest / exchange','Prices','Stocks'];
 const vals=[['Domain','1m','3m','6m','12m'],...labels.map((n,i)=>[n,...[1,3,6,12].map(h=>fmt(cmp('CPIAUCSL',h,`domain_${i+1}`).skill_pct))])];
 const tab=table(s,vals,60,196,[275,125,125,125,125],45,17);
 for(let i=1;i<=8;i++)for(let j=1;j<=4;j++){const v=cmp('CPIAUCSL',[1,3,6,12][j-1],`domain_${i}`).skill_pct,q=Math.min(Math.abs(v)/5,1),start=[249,248,244],end=v>=0?[18,107,135]:[173,75,34];tab.getCell(i,j).fill='#'+start.map((a,k)=>Math.round(a+(end[k]-a)*q).toString(16).padStart(2,'0')).join('');tab.getCell(i,j).text.color=Math.abs(v)>3?'#ffffff':C.navy;}
 text(s,'Stock comparison','Stock factor',900,222,300,40,23,C.navy,true);text(s,'Stock values','+2.46% at 1 month\n−0.26% at 12 months',900,283,305,100,21,C.teal,true);
 text(s,'Horizon interpretation','No general gain\nfrom forecasting\nfurther ahead',900,439,310,140,23,C.orange,true);
 text(s,'Legend','Shared scale: rust −5%, pale 0, teal +5%. Negative results retained. Small gains are descriptive.',60,622,1150,28,13,C.muted);
 note(s,["This map keeps all eight domains and all four horizons visible for CPI. The stock factor adds about two point four six percent RMSE skill at one month, but its twelve-month skill is negative. Prices show a different horizon pattern. No CPI domain stays positive at all four horizons. The broader study also resists a simple horizon story: positive-domain counts for production are five, five, three and three, while unemployment has six, eight, five and five against AR. Global3 beats every individual domain for unemployment at three, six and twelve months, yet still loses to zero change. Global1, Global3 and joint-eight each beat both baselines in zero of twelve full-test RMSE tasks. These results describe the tested specifications. They do not establish that a domain has no economic information, or that a higher-ranked domain will win later."],['analysis/phase2/tables/horizon_patterns.csv','analysis/phase2/tables/global_domain_comparison.csv',...refs],65);
}
// 6. Native count chart on a common 0–96 scale.
{
 const s=body('48 positive comparisons become eight','Domain models with lower full-test RMSE than the named comparator',src);
 chart(s,['AR','Zero change','Both baselines'],[{name:'Positive comparisons',values:[48,32,8],fill:C.teal}],{left:55,top:220,width:800,height:390},{max:96,format:'0',legend:false});
 text(s,'Surviving gains','8 / 96',920,240,285,80,46,C.teal,true);text(s,'Gain qualification','All eight concern CPI\nSeven gains below 1%',920,342,290,95,21);
 text(s,'Comparator rule','Both = lower aggregate\nAR or zero-change loss',920,505,290,90,18,C.orange,true);
 text(s,'Comparator definition','Same target, horizon, period and loss. Retrospective aggregate comparison, never a per-observation oracle.',60,622,1155,35,13,C.muted);
 note(s,["Now change only the comparator. There are 96 domain comparisons: eight domains, three targets and four horizons. Forty-eight have lower RMSE than the fixed AR specification. Thirty-two beat zero change. Only eight beat both. The both-baseline comparator is the smaller aggregate loss of AR and zero on the same target, horizon and evaluation period. It never picks a different winner for each observation. It is also a retrospective comparison, not a baseline-selection method available in advance. All eight remaining RMSE gains concern CPI, and seven are below one percent. The largest is the one-month stock-factor result we just saw. For production and unemployment, zero change beats every domain model on full-test RMSE. Small positive cells therefore need their comparator, loss function and sample attached. They are not statistical significance findings or a validated recommendation."],['analysis/phase2/tables/benchmark_counts.csv','analysis/phase2/tables/rmse_both_winners.csv','Independent count: comparison rows with metric=rmse, period=all, domain models, skill_pct>0.'],70);
}
// 7. Native editable paired losses.
{
 const s=body('A model can win on MAE and lose on RMSE','Unemployment, twelve months: labor factor versus zero change',src);
 const labor=cmp('UNRATE',12,'domain_2','mae','zero'),rmse=cmp('UNRATE',12,'domain_2','rmse','zero');
 chart(s,['MAE','RMSE'],[{name:'Labor factor',values:[labor.model_loss,rmse.model_loss],fill:C.teal},{name:'Zero change',values:[labor.benchmark_loss,rmse.benchmark_loss],fill:C.orange}],{left:55,top:230,width:780,height:375},{max:3.4,format:'0.000'});
 text(s,'MAE gain','+2.86% MAE skill',900,260,315,50,25,C.teal,true);text(s,'RMSE loss','−40.01% RMSE skill',900,340,315,50,25,C.orange,true);
 text(s,'Loss definitions','MAE = mean(|e|)\nRMSE = √mean(e²)\ne = actual − forecast',900,449,310,115,18);
 text(s,'Metric explanation','Losses in percentage points. Squared loss gives large misses more influence.',60,622,1155,35,16,C.muted);
 note(s,["The loss function changes the answer too. For twelve-month unemployment, the labor model has MAE of about one point one seven eight percentage points, compared with one point two one two for zero change. That is a two point eight six percent improvement. But the same forecasts have RMSE of two point eight three five, compared with two point zero two five. That is forty percent worse. MAE averages absolute errors. RMSE squares errors before averaging, so large misses carry more weight. Five of the twelve tasks change their top-ranked model between these losses. Four have a domain model winning MAE and zero change winning RMSE. Lower average absolute loss does not prove a model wins on most months. To understand the reversal, we need the individual errors. Let us return to the forecast from the beginning."],['analysis/phase2/tables/metric_reversals.csv','analysis/phase2/tables/metric_rankings.csv',...refs],65);
}
// 8. Reveal the outcome only here.
{
 const s=body('The recovery reversed the model’s forecast','Unemployment change (pp), April 2020 to April 2021',src);
 const ar=D.forecasts.find(r=>r.target==='UNRATE'&&r.horizon===12&&r.model_id==='ar'&&r.origin==='2020-04');
 const ch=chart(s,['Labor factor','AR','Zero change','Realized'],[{name:'Change, percentage points',values:[episode.yhat,ar.yhat,0,episode.actual],fill:C.teal}],{left:55,top:225,width:780,height:365},{min:-15,max:30,format:'0.0000',legend:false});ch.series.getItemAt(0).points.add(3).fill=C.orange;
 text(s,'Concentrated error','58.87%',910,225,300,85,50,C.orange,true);text(s,'Contribution explanation','of labor-model squared\nerror across 221 origins',910,316,305,85,20);
 text(s,'Endpoint rates','Predicted rate: 38.4355%\nRealized rate: 6.1%\nAbsolute error: 32.3355 pp',875,440,345,130,19);
 text(s,'Retain failure','Keep the failure in the score. Omitting this origin is retrospective sensitivity analysis only.',60,622,1155,35,16,C.orange);
 note(s,["Unemployment fell by eight point seven percentage points, to six point one percent. The labor model predicted a rise of twenty-three point six three five five points, implying a rate of thirty-eight point four three five five percent. Its absolute error is thirty-two point three three five five percentage points. That single origin contributes fifty-eight point eight seven percent of the model's total squared error across 221 origins. Other months partly offset its disadvantage relative to zero. If I removed April 2020 alone, the labor model's zero-relative RMSE skill would turn positive, at about six point two percent. That is a retrospective influence calculation, not a correction. The primary full-sample score stays minus forty point zero one percent. The example explains error concentration without identifying a causal economic mechanism, and it remains in every main result."],['analysis/phase2/tables/metric_error_contributions.csv','analysis/phase2/tables/influence_sensitivity.csv; scenario=omit_2020_04_origin','Frozen ledger: UNRATE, h=12, origin=2020-04, domain_2'],65);
}
// 9. Static fallback is itself an editable empirical comparison.
{
 const s=body('Use the product to test a positive result','Live route: Discoveries, atlas, signal network, laboratory, historical replay',src);
 const periods=['2007–2009','2010–2019','2020–2021','2022 onward'],keys=['2007-2009','2010-2019','2020-2021','2022-onward'];
 const periodChart=chart(s,periods,[{name:'Versus AR',values:keys.map(k=>cmp('UNRATE',12,'global3','rmse','ar',k).skill_pct),fill:C.teal},{name:'Versus both',values:keys.map(k=>cmp('UNRATE',12,'global3','rmse','both',k).skill_pct),fill:C.orange}],{left:55,top:240,width:805,height:360},{min:-70,max:25,format:'0.0"%"'});
 text(s,'Demo fallback heading','Static demo fallback',910,222,300,45,23,C.navy,true);text(s,'Fallback state','Global3 unemployment\n12 months, RMSE\nChange benchmark and period',910,290,305,130,19);
 text(s,'Fallback conclusion','2020–2021:\n+15.59% versus AR\n−60.45% versus both',910,465,305,120,23,C.orange,true);
 text(s,'Demo access','Account-free local app: python scripts/serve.py   /   http://127.0.0.1:4173',60,626,1155,30,15,C.muted);
 note(s,["I will use the application to follow the evidence. From Discoveries, open the benchmark result, switch the loss function, then select a domain-to-target connection in the network. The evidence panel carries those controls into the factor inspector or laboratory. In the laboratory, selected, AR and zero forecasts remain visible together. Rolling performance distinguishes the last forecast origin from the first date its endpoints have matured. Neither chart reconstructs historical vintages. For the period comparison, select Global3 unemployment at twelve months. In 2020 and 2021 it improves on AR by fifteen point five nine percent, yet loses to both by sixty point four five percent. The chart on this slide preserves the demonstration if the app cannot be shown. End by reopening April 2020 and revealing the actual. The full score never changes."],['frontend/src/Experience.tsx','analysis/phase2/tables/comparisons.csv; Global3 UNRATE h=12 RMSE by period','Static fallback: this native chart and report/demo_fallback.html. Allow approximately 20 seconds of interaction within this slot.'],65);
}
// 10. Findings with their limits.
{
 const s=body('More information helps under specific conditions','The contribution is a reproducible map of predictive usefulness and forecasting risk',src);
 text(s,'Findings heading','What the evidence establishes',60,215,555,50,25,C.navy,true);
 text(s,'Findings','Benchmark and loss change rankings\n89 of 96 AR-relative signs vary by period\nNo domain beats both in every period',60,294,555,185,21);
 text(s,'Limits heading','Limits of the design',720,215,500,50,25,C.navy,true);
 text(s,'Limits','A generally superior future model\nCausal economic relationships\nHistorical real-time performance',720,294,500,185,21);
 text(s,'Next study','Next study: historical vintages and adaptive baselines, assessed on a new prespecified evaluation',60,528,1160,85,24,C.orange,true);
 text(s,'AI acknowledgment','OpenAI Codex assisted implementation, testing, graphics and drafting. All reported values trace to saved forecasts.',60,632,1150,30,11,C.muted);
 note(s,["The answer to the research question is conditional. Some domains reduce loss for particular targets and horizons, but the benchmark, metric and historical period all matter. Eighty-nine of ninety-six domain comparisons change the sign of AR-relative RMSE skill across the four periods. None beats both baselines in every period. Revised observations, unmodeled publication delays, overlapping outcomes and multiple comparisons limit the conclusions. The project therefore establishes an inspectable empirical comparison, not a durable winning model. Its practical value is making weak improvements and concentrated failures visible. A future study could test historical vintages and adaptive baselines under a new evaluation, rather than tuning this completed test. The frozen negative results remain part of the contribution."],['analysis/phase2/tables/period_stability.csv','AI acknowledgment: OpenAI Codex assisted implementation, tests, graphics and drafting. No previously submitted analysis was reused.'],45);
}
if(scripts.length!==10||scripts.reduce((a,b)=>a+b.seconds,0)!==570)throw Error('Slide timing contract failed');
let elapsed=0;
await fs.writeFile(path.join(out,'presentation_script.md'),"# When More Information Isn't Enough\n\nMacroSignal: Mapping Economic Predictive Information Across Time\n\nEstimated duration: **9 minutes 30 seconds (570 seconds)** including interaction and pauses. This is a timing plan, not a measured rehearsal or recording. Ten slides total. Slide 9 contains a static demo fallback.\n\n"+scripts.map(s=>{const start=elapsed;elapsed+=s.seconds;const stamp=n=>`${Math.floor(n/60)}:${String(n%60).padStart(2,'0')}`;return `## Slide ${s.slide} · ${stamp(start)}–${stamp(elapsed)} (${s.seconds} seconds)\n\n${s.cues.join('\n\n')}\n\nSources: ${s.sources.join('; ')}\n`}).join('\n'));
await fs.writeFile(path.join(out,'slide_source.json'),JSON.stringify(scripts,null,2));
await (await PresentationFile.exportPptx(P)).save(path.join(tmp,'candidate.pptx'));
for(let i=0;i<P.slides.items.length;i++){const png=await P.export({slide:P.slides.items[i],format:'png',scale:1});await fs.writeFile(path.join(tmp,`slide-${String(i+1).padStart(2,'0')}.png`),new Uint8Array(await png.arrayBuffer()));}
execFileSync(python,[path.join(ROOT,'scripts/normalize_slide9_labels.py'),path.join(tmp,'candidate.pptx')]);
const finalPath=path.join(out,process.env.PRESENTATION_OUTPUT_NAME||'MacroSignal_Presentation.pptx');
const validation=await finalizePresentation({workspaceDir:ROOT,candidatePath:path.join(tmp,'candidate.pptx'),finalPath,pythonExecutable:python,integrityValidatorPath:path.join(skill,'container_tools/inspect_presentation_package_integrity.py'),layoutValidatorPath:path.join(skill,'container_tools/inspect_presentation_layout_geometry.py'),layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry','--require-native-table-slide','4','--require-native-table-slide','5'],explicitTotalSlideCount:10,maxTotalSlideCount:10,requiredNativeTableOwnerSlides:[4,5],requiredNativeChartOwnerSlides:[6,7,8,9],materializeLiteralChartWorkbooks:true,chartSources,fontPolicy:{basis:'design',families:[font]},verifyArtifactToolImport:true,receiptPath:path.join(tmp,path.basename(finalPath)+'.validation.json')});
console.log(JSON.stringify(validation));
