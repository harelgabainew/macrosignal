import {test,expect} from '@playwright/test';
import path from 'node:path';
import {pathToFileURL} from 'node:url';

test('short slide-nine demonstration and static fallback agree with saved evidence',async({page,baseURL})=>{
 await page.route('**/*',r=>r.request().url().startsWith(baseURL!)||r.request().url().startsWith('file:')?r.continue():r.abort());
 await page.goto('/');await page.getByRole('tab',{name:'Predictive atlas'}).click();
 for(const [label,value] of [['Outcome','Unemployment'],['Horizon','12 months'],['Information set','Global PCA · 3 factors'],['Loss function','RMSE · large-error sensitive'],['Benchmark','AR · target history'],['Origin period','2020-2021']])await page.getByLabel(label,{exact:true}).selectOption({label:value});
 await expect(page.getByTestId('selected-skill')).toContainText('+15.59');
 await page.getByLabel('Benchmark',{exact:true}).selectOption({label:'Both baselines · lower aggregate loss'});
 await expect(page.getByTestId('selected-skill')).toContainText('-60.45');
 await expect(page.getByTestId('selected-evidence')).toContainText('5.4766');
 await page.getByRole('tab',{name:'Signal network'}).click();
 await page.getByTestId('edge-2-UNRATE').focus();await page.keyboard.press('Enter');
 await expect(page.getByTestId('selected-skill')).toContainText('-106.40');
 await expect(page.getByTestId('selected-evidence')).toContainText('7.0448');
 await expect(page.getByTestId('selected-evidence')).toContainText('3.4132');
 await page.screenshot({path:'../tmp/final-demo-network.png',fullPage:true});
 const root=process.env.MACROSIGNAL_PACKAGE_ROOT??path.resolve('..');
 await page.goto(pathToFileURL(path.join(root,'report/demo_fallback.html')).href);
 for(const value of ['+15.59%','-60.45%','-106.40%','5.4766','7.0448','3.4132'])await expect(page.locator('body')).toContainText(value);
 await page.screenshot({path:'../tmp/final-demo-fallback.png',fullPage:true});
});
