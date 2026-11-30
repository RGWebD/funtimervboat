import asyncio,sys
from playwright.async_api import async_playwright
BASE=sys.argv[1]; TAG=sys.argv[2]; OUT='/workspace/lead4/qa/shots'
JOBS=[('index.html',1440,900,None),('index.html',390,844,None),('index.html',1440,900,'#rigs'),('index.html',1440,900,'.roadtl'),('visit.html',1440,900,'.hsfr'),('consign.html',1440,900,'#form'),('buy.html',390,844,'.units'),('visit.html',1440,900,'.map')]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for pg_,w,h,sel in JOBS:
      ctx=await b.new_context(viewport={'width':w,'height':h})
      await ctx.add_init_script("try{sessionStorage.setItem('ftIntro',1)}catch(e){}")
      pg=await ctx.new_page(); await pg.goto(BASE+pg_,wait_until='domcontentloaded',timeout=60000); await pg.wait_for_timeout(1500)
      H=await pg.evaluate('document.documentElement.scrollHeight')
      for y in range(0,H,600): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(60)
      await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(400)
      if sel:
        y=await pg.evaluate(f"document.querySelector('{sel}').getBoundingClientRect().top+scrollY-90")
        await pg.evaluate(f'scrollTo(0,{y})')
      await pg.wait_for_timeout(2600)
      n=f"{OUT}/{TAG}_{pg_[:-5]}_{w}{'_'+sel.strip('#.') if sel else ''}.png"
      await pg.screenshot(path=n); print(n); await ctx.close()
    await b.close()
asyncio.run(m())
