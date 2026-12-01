const fs=require('fs'),path=require('path');
const {chromium}=require('C:/Users/31329/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const R=path.resolve(__dirname,'..');
(async()=>{
const browser=await chromium.launch({headless:true,executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe'});
const page=await browser.newPage({viewport:{width:1640,height:1050},deviceScaleFactor:1});let errors=[],failed=[];
page.on('pageerror',e=>errors.push(e.message));page.on('requestfailed',r=>failed.push({url:r.url(),error:r.failure()}));
await page.goto('file:///'+R.replace(/\\/g,'/')+'/reader.html',{waitUntil:'load'});await page.evaluate(()=>document.fonts.ready);await page.evaluate(()=>document.documentElement.style.scrollBehavior='auto');
await page.screenshot({path:path.join(__dirname,'reader_desktop.png')});
const desktop=await page.evaluate(()=>({width:innerWidth,scrollWidth:document.documentElement.scrollWidth,entries:document.querySelectorAll('.entry,.source-heading').length,figures:document.querySelectorAll('figure').length,pages:document.querySelectorAll('.page-title').length,mathErrors:document.querySelectorAll('.katex-error,.math-fallback').length,missingImages:[...document.images].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src),duplicateIds:[...document.querySelectorAll('[id]')].map(e=>e.id).filter((id,i,a)=>a.indexOf(id)!==i)}));
await page.locator('#query').fill('S0197');await page.locator('#find').click();let exact=await page.locator('#find-status').textContent();await page.screenshot({path:path.join(__dirname,'reader_equations.png')});
await page.locator('#query').fill('阈值');await page.locator('#find').click();const keyword=await page.locator('#find-status').textContent();
for(const id of ['toggle-english','toggle-note','toggle-text']){await page.locator('#'+id).click();if(await page.locator('#'+id).getAttribute('aria-pressed')!=='true')throw new Error('Toggle failed '+id);await page.locator('#'+id).click();}
await page.locator('#query').fill('T006');await page.locator('#find').click();await page.screenshot({path:path.join(__dirname,'reader_tableVI.png')});
await page.setViewportSize({width:390,height:844});await page.goto('file:///'+R.replace(/\\/g,'/')+'/reader.html',{waitUntil:'load'});await page.evaluate(()=>document.fonts.ready);await page.evaluate(()=>document.documentElement.style.scrollBehavior='auto');await page.screenshot({path:path.join(__dirname,'reader_mobile.png')});
const mobile=await page.evaluate(()=>({width:innerWidth,scrollWidth:document.documentElement.scrollWidth}));
await page.locator('#query').fill('S0109');await page.locator('#find').click();await page.screenshot({path:path.join(__dirname,'reader_mobile_paragraph.png')});
const report={desktop,mobile,exact,keyword,errors,failed};fs.writeFileSync(path.join(__dirname,'browser_validation.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report,null,2));await browser.close();
if(errors.length||failed.length||desktop.missingImages.length||desktop.mathErrors||desktop.duplicateIds.length||desktop.entries!==542||desktop.figures!==42||desktop.pages!==54||mobile.scrollWidth>mobile.width+1||desktop.scrollWidth>desktop.width+1)process.exitCode=1;
})().catch(e=>{console.error(e);process.exitCode=1;});
