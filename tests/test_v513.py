# v5.13：兩人合計（不含支援）= 我送達 + 同事送達（只算送達；我休假那天也算同事的）
from playwright.sync_api import sync_playwright
JS = r"""()=>{localStorage.clear();S.days={};S.weeks={};const R={},T=(k,got,exp)=>R[k]=JSON.stringify(got)===JSON.stringify(exp)?'OK':`FAIL got ${JSON.stringify(got)} expect ${JSON.stringify(exp)}`;
 const ws=weekStart(today()),mk=(dt,o)=>{const d=getDay(dt);Object.assign(d,o);touch('days',d)};
 // 第 1 天：我 100 號、同事倒推 = 300-100-5(退) = 195
 mk(ws,{total:'300',start:'1',end:'100',fReturns:[{id:'f',qty:5,reason:'x'}]});
 // 第 2 天：有支援，同事說 130、支援倒推 = 300-100-130-2 = 68（不算進兩人合計）
 mk(addDays(ws,1),{total:'300',start:'1',end:'100',sup:{on:true,name:'S',fDel:'130',sRet:'2'}});
 // 第 3 天：我休假，同事 = 200-0-3 = 197
 mk(addDays(ws,2),{offType:'me',total:'200',offMiss:'3'});
 S.ui.sFrom=ws;S.ui.sTo=addDays(ws,6);
 const {T:t}=settleData();T('settle',[t.me,t.f,t.me+t.f,t.sup],[200,522,722,68]);
 T('copyText',settleText().includes('（不含支援）：722 件'),true);
 const w=weeksAgg().find(x=>x.ws===ws);T('week',[w.me,w.f,w.me+w.f],[200,522,722]);
 S.ui.wv='settle';go('week');T('settleCard',document.getElementById('view').textContent.includes('兩人合計（不含支援）722 件'),true);
 S.ui.wv='pay';render();T('payCard',document.getElementById('view').textContent.includes('兩人合計（不含支援）722 件'),true);
 // v5.14：只看我們兩人
 S.ui.s2=true;S.ui.sMiss=true;S.ui.wv='settle';render();
 const th=[...document.querySelectorAll('.tbl thead th')].map(x=>x.textContent),ft=[...document.querySelectorAll('.tbl tfoot td')].map(x=>x.textContent);
 T('twoHead',th.slice(1,2).concat(th.includes('支援')),['兩人',false]);
 T('twoFoot',ft.slice(1,4),['722','200','522']);
 const tx=settleText();T('twoText',[tx.includes('合計：722 件\nAiden 200 件｜Frankie 522 件'),tx.includes('｜支援')||tx.includes('｜S ')||tx.includes('68'),tx.includes('$'),tx.includes('扣款')],[true,false,false,false]);
 // 第 3 天我休假：兩人 = 同事 197
 T('twoMeOff',tx.includes('兩人 197｜Aiden 休假｜Frankie 197'),true);
 // 未送：兩人模式不含支援退件 2 → 5(同事退) + 3(缺) = 8；完整模式 = 10
 T('twoMiss',tx.includes('未送 8 件'),true);S.ui.s2=false;render();T('fullMiss',settleText().includes('未送 10 件'),true);
 S.ui.sMiss=false;render();T('noMiss',[settleText().includes('未送'),[...document.querySelectorAll('.tbl thead th')].some(x=>x.textContent==='未送')],[false,false]);
 // v5.14：每天一段、Frankie 休假顯示「休假」
 T('blocks',[tx.includes('\n\n'+md(addDays(ws,2))+'('+wd(addDays(ws,2))+')\n兩人 197'),tx.split('\n\n').length],[true,9]);
 mk(addDays(ws,3),{total:'100',start:'1',end:'100',fOff:true});S.ui.s2=true;
 T('fOffText',settleText().includes('兩人 100｜Aiden 100｜Frankie 休假'),true);
 return R}"""
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8765/');pg.evaluate("localStorage.clear()");pg.reload()
    print('version',pg.evaluate("APP_VERSION"))
    for k,v in pg.evaluate(JS).items(): print(k,v)
    print('errors',errs);b.close()
