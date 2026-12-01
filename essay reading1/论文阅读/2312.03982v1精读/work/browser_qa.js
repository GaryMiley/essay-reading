const {chromium}=require('C:/Users/31329/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('fs'),path=require('path');
const root=path.resolve(__dirname,'..');
(async()=>{
 const browser=await chromium.launch({headless:true,executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',args:['--disable-gpu']});
 const page=await browser.newPage({viewport:{width:1680,height:1050},deviceScaleFactor:1});
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.goto('file:///'+path.join(root,'reader.html').replace(/\\/g,'/'));await page.waitForLoadState('networkidle');
 await page.screenshot({path:path.join(__dirname,'qa_desktop.png')});
 for(const [id,name] of [['S005','paragraph'],['F005','figure'],['critical-notes','analysis']]){await page.locator('#'+id).scrollIntoViewIfNeeded();await page.screenshot({path:path.join(__dirname,'qa_'+name+'.png')});}
 const desktop=await page.evaluate(()=>({width:innerWidth,scrollWidth:document.documentElement.scrollWidth,blocks:document.querySelectorAll('article.block').length,brokenImages:[...document.images].filter(i=>i.naturalWidth===0).length,missingAnchors:[...document.querySelectorAll('a[href^="#"]')].map(a=>a.getAttribute('href').slice(1)).filter(id=>!document.getElementById(id))}));
 await page.setViewportSize({width:390,height:844});await page.locator('#S005').scrollIntoViewIfNeeded();await page.screenshot({path:path.join(__dirname,'qa_mobile.png')});
 const mobile=await page.evaluate(()=>({width:innerWidth,scrollWidth:document.documentElement.scrollWidth}));
 await browser.close();
 const result={desktop,mobile,errors};fs.writeFileSync(path.join(__dirname,'browser_qa.json'),JSON.stringify(result,null,2));console.log(JSON.stringify(result));
 if(desktop.blocks!==250||desktop.brokenImages||desktop.missingAnchors.length||errors.length||desktop.scrollWidth!==desktop.width||mobile.scrollWidth!==mobile.width)process.exit(1);
})().catch(e=>{console.error(e);process.exit(1)});
