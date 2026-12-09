import {test,expect} from '@playwright/test';
import path from 'node:path';
import {pathToFileURL} from 'node:url';

test('static fallback opens without a server or external requests on desktop and mobile',async({page})=>{
 const failures:string[]=[];const errors:string[]=[];
 page.on('pageerror',e=>errors.push(e.message));
 await page.route(/^https?:\/\//,r=>{failures.push(r.request().url());return r.abort();});
 for(const width of [1440,390]){
  await page.setViewportSize({width,height:900});
  const root=process.env.MACROSIGNAL_PACKAGE_ROOT??path.resolve('..');
  await page.goto(pathToFileURL(path.join(root,'report/demo_fallback.html')).href);
  await expect(page.locator('h1')).toBeVisible();
  expect(await page.locator('img').evaluateAll(imgs=>imgs.every(i=>(i as HTMLImageElement).complete&&(i as HTMLImageElement).naturalWidth>0))).toBe(true);
  expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);
  await page.locator('summary').first().click();
  await expect(page.locator('details').first()).toHaveAttribute('open','');
  await page.screenshot({path:`../tmp/phase2-screenshots/fallback-${width}.png`,fullPage:true});
 }
 expect(failures).toEqual([]);expect(errors).toEqual([]);
});
