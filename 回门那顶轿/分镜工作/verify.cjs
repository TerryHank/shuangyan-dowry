const {chromium}=require('playwright'),{pathToFileURL}=require('url'),p=require('path');
(async()=>{const browser=await chromium.launch({executablePath:process.env.ProgramFiles+'\\Google\\Chrome\\Application\\chrome.exe',headless:true});try{
const pg=await browser.newPage({viewport:{width:1350,height:880}});pg.on('pageerror',e=>console.log(e.message))
await pg.goto(pathToFileURL(p.resolve(__dirname,'../回门那顶轿_分镜台.html')).href)
console.log(await pg.evaluate(async()=>{await Promise.all([...document.images].map(im=>im.decode()));return [document.images.length,document.querySelectorAll('#thumbs button').length,document.body.scrollWidth,document.querySelector('h2').textContent]}))
await pg.click('#play');await pg.waitForTimeout(470);await pg.click('#play');console.log(await pg.locator('#seek').inputValue())
await pg.locator('#thumbs button').last().click();console.log(await pg.locator('#title').textContent());await pg.keyboard.press('ArrowLeft');console.log(await pg.locator('#title').textContent());await pg.click('#cast');console.log(await pg.locator('dialog').isVisible()); await pg.keyboard.press('Escape');
await pg.setViewportSize({width:393,height:850});console.log(await pg.evaluate(()=>[document.documentElement.scrollWidth,innerWidth]))
}finally{await browser.close()}})().catch(e=>{console.log(e.message);process.exitCode=1})
