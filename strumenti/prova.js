// Controllo nel browser. Avvia prima: python3 -m http.server 8123 (dalla cartella principale), poi: node strumenti/prova.js
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const go=async(w,h,n,dark)=>{const c=await b.newContext({viewport:{width:w,height:h},colorScheme:dark?'dark':'light'}),p=await c.newPage(),o=[];p.on('pageerror',e=>o.push('ERR '+e.message));
await p.goto('http://localhost:8123/');await p.waitForSelector('.card');const t=()=>p.textContent('#cnt');o.push(await p.innerText('#lv'));
for(const k of 'vfe'){await p.click(`[data-l="${k}"]`);o.push(k+' '+await t()+' '+(await p.$$eval('.card .pr',x=>x.slice(0,3).map(y=>y.innerText.replace('\n',' / ')))).join(' | '));if(k=='v'){await p.evaluate(()=>document.querySelector('#cats').scrollIntoView());await p.waitForTimeout(700);}}
await p.click('[data-l="v"]');await p.click('[data-c="^"]');o.push('reg veloci '+await t());await p.selectOption('#rg','Lazio');o.push('lazio '+await t());await p.click('[data-c="~"]');o.push('light veloci '+await t());
await p.selectOption('#mt','15');o.push('entro15 '+await t());await p.click('.card a');await p.waitForTimeout(400);o.push(await p.innerText('.top p >> nth=1'));o.push(await p.evaluate(()=>document.documentElement.scrollWidth));
await p.goto('http://localhost:8123/#ricette');await p.waitForTimeout(200);o.push('torna '+await t());await p.fill('#q','zzz');await p.click('#rs');o.push('reset '+await t()+' '+await p.getAttribute('[data-l=""]','aria-pressed'));o.push('w '+await p.evaluate(()=>document.documentElement.scrollWidth));console.log(n+'\n'+o.join('\n'));await c.close()};
await Promise.all([go(1200,900,'d'),go(375,780,'p',true),go(320,700,'s')]);await b.close()})()
