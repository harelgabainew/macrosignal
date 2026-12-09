// Validate the local research documents using the existing browser-test dependency.
import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
import {createRequire} from 'node:module';
const here=path.dirname(fileURLToPath(import.meta.url));
const require=createRequire(path.resolve(here,'../../frontend/package.json'));
const {chromium}=require('@playwright/test');
const browser=await chromium.launch({channel:'msedge',headless:true});
const records=[];
try{
  for(const width of [1440,390]){
    const context=await browser.newContext({viewport:{width,height:1000}});
    let external=0;
    await context.route(/^https?:\/\//,route=>{external++;return route.abort();});
    for(const name of ['FINDINGS','STORYTELLING_PLAN']){
      const page=await context.newPage();
      await page.goto(pathToFileURL(path.join(here,name+'.html')).href);
      await page.waitForFunction(()=>Array.from(document.images).every(i=>i.complete&&i.naturalWidth>0));
      const state=await page.evaluate(()=>({title:document.querySelector('h1').textContent,images:document.images.length,viewport:innerWidth,bodyWidth:document.documentElement.scrollWidth,headingCount:document.querySelectorAll('h2').length,tableCount:document.querySelectorAll('table').length,scripts:document.scripts.length,links:Array.from(document.querySelectorAll('a')).map(a=>a.getAttribute('href'))}));
      if(state.bodyWidth>width+1)throw Error('Unexpected page overflow: '+name+' '+width);
      if(state.scripts!==0||external!==0)throw Error('Reading copy depends on scripts or network');
      if(name==='FINDINGS'&&state.images!==5)throw Error('Missing findings figure');
      for(const href of state.links)if(!/^(https?:|#|data:)/.test(href))await fs.access(path.resolve(here,href));
      if(name==='STORYTELLING_PLAN'){
        const durations=await page.locator('table').first().locator('tbody tr td:nth-child(2)').allTextContents();
        if(durations.length!==10||durations.reduce((a,b)=>a+Number(b),0)!==570)throw Error('Story duration/count mismatch');
      }
      await fs.mkdir(path.join(here,'screenshots'),{recursive:true});
      await page.screenshot({path:path.join(here,'screenshots',name.toLowerCase()+'-'+width+'.png'),fullPage:false});
      records.push({file:name+'.html',width,...state,links:state.links.length,externalRequests:external});
      await page.close();
    }
    await context.close();
  }
}finally{await browser.close();}
await fs.writeFile(path.join(here,'reading_copy_validation.json'),JSON.stringify({passed:true,browser:'Microsoft Edge, headless',checks:records},null,2));
console.log(JSON.stringify({passed:true,documentViewportChecks:records.length,networkRequests:0},null,2));
