const {chromium}=require('C:/Users/31329/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('fs');
const path=require('path');
const {pathToFileURL}=require('url');
(async()=>{
 const root=__dirname;
 const browser=await chromium.launch({headless:true,executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe'});
 const page=await browser.newPage({viewport:{width:1600,height:1050},deviceScaleFactor:1});
 const errors=[];page.on('pageerror',e=>errors.push(String(e)));
 await page.goto(pathToFileURL(path.join(root,'reader.html')).href);
 await page.waitForFunction(()=>[...document.images].every(im=>im.complete&&im.naturalWidth>0));
 await page.screenshot({path:path.join(root,'preview_desktop.png')});
 const results={desktop:await page.evaluate(()=>({width:innerWidth,scrollWidth:document.documentElement.scrollWidth,blocks:document.querySelectorAll('article.block').length,originals:document.querySelectorAll('.en').length,translations:document.querySelectorAll('.zh').length,figures:document.images.length,brokenImages:[...document.images].filter(x=>x.complete&&x.naturalWidth===0).map(x=>x.alt),columns:getComputedStyle(document.querySelector('.columns')).gridTemplateColumns}))};
 for(const id of ['F003','T001','critical-notes']){
  await page.locator('#'+id).evaluate(e=>e.scrollIntoView({block:'start',behavior:'instant'}));
  await page.screenshot({path:path.join(root,`preview_${id}.png`)});
 }
 await page.setViewportSize({width:390,height:844});
 await page.goto(pathToFileURL(path.join(root,'reader.html')).href+'#S016');
 await page.locator('#S016').evaluate(e=>e.scrollIntoView({block:'start',behavior:'instant'}));
 await page.screenshot({path:path.join(root,'preview_mobile.png')});
 results.mobile=await page.evaluate(()=>({width:innerWidth,scrollWidth:document.documentElement.scrollWidth,columns:getComputedStyle(document.querySelector('.columns')).display}));
 results.links=await page.evaluate(()=>[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.getAttribute('href').slice(1))).map(a=>a.getAttribute('href')));
 results.errors=errors;
 fs.writeFileSync(path.join(root,'qa_browser.json'),JSON.stringify(results,null,2));
 console.log(JSON.stringify(results));
 await browser.close();
 if(errors.length||results.links.length||results.desktop.blocks!==146||results.desktop.brokenImages.length||results.mobile.scrollWidth>results.mobile.width)process.exitCode=1;
})();
