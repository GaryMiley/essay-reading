from pathlib import Path
from playwright.sync_api import sync_playwright
import json
R=Path(__file__).resolve().parent.parent
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True,executable_path='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',args=['--disable-gpu'])
    page=browser.new_page(viewport={'width':1680,'height':1050},device_scale_factor=1)
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto((R/'reader.html').as_uri());page.wait_for_load_state('networkidle')
    page.screenshot(path=str(R/'work/qa_desktop.png'))
    page.locator('#S005').scroll_into_view_if_needed();page.screenshot(path=str(R/'work/qa_paragraph.png'))
    page.locator('#F005').scroll_into_view_if_needed();page.screenshot(path=str(R/'work/qa_figure.png'))
    page.locator('#critical-notes').scroll_into_view_if_needed();page.screenshot(path=str(R/'work/qa_analysis.png'))
    desktop=page.evaluate('''()=>({width:innerWidth,scrollWidth:document.documentElement.scrollWidth,blocks:document.querySelectorAll('article.block').length,brokenImages:[...document.images].filter(i=>i.naturalWidth===0).length,missingAnchors:[...document.querySelectorAll('a[href^="#"]')].map(a=>a.getAttribute('href').slice(1)).filter(id=>!document.getElementById(id))})''')
    page.set_viewport_size({'width':390,'height':844});page.locator('#S005').scroll_into_view_if_needed();page.screenshot(path=str(R/'work/qa_mobile.png'))
    mobile=page.evaluate('()=>({width:innerWidth,scrollWidth:document.documentElement.scrollWidth})')
    browser.close()
    result={'desktop':desktop,'mobile':mobile,'errors':errors}
    assert desktop['blocks']==250 and not desktop['brokenImages'] and not desktop['missingAnchors'] and not errors
    assert desktop['scrollWidth']==desktop['width'] and mobile['scrollWidth']==mobile['width']
    (R/'work/browser_qa.json').write_text(json.dumps(result,indent=2),encoding='utf8')
    print(json.dumps(result))
