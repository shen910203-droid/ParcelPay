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
 // v5.15：第一欄「派單總數」或「合計」，未送預設不顯示
 // 測試資料：第1天 我100 同事195 同事退5；第2天 我100 同事130 支援68 支援退2；第3天 我休 同事197 缺3
 S.ui.wv='settle';delete S.ui.s2;delete S.ui.sMiss;render();
 const head=()=>[...document.querySelectorAll('.tbl thead th')].map(x=>x.textContent),foot=()=>[...document.querySelectorAll('.tbl tfoot td')].map(x=>x.textContent);
 T('defaultNoMiss',[sMiss(),head().includes('未送')],[false,false]);
 // 1) 不勾兩人、不顯示未送：合計 = 我+同事+支援 = 200+522+68 = 790
 T('fullHead',head().slice(1,2),['合計']);T('fullFoot',foot()[1],'790');
 let tx=settleText();T('fullText',[tx.includes('合計：790 件'),tx.includes('未送')],[true,false]);
 // 2) 不勾兩人、顯示未送：派單總數 = 系統總件數 800 = 790 + 未送 10
 S.ui.sMiss=true;render();T('dispHead',head().slice(1,2).concat(head().includes('未送')),['派單',true]);T('dispFoot',foot()[1],'800');
 tx=settleText();T('dispText',[tx.includes('派單總數：800 件'),tx.includes('未送 10 件'),tx.includes('派單總數 300｜')],[true,true,true]);
 // 3) 只看兩人、不顯示未送：合計 = 我+同事 = 722
 S.ui.s2=true;S.ui.sMiss=false;render();T('twoHead',head().slice(1,2).concat(head().includes('支援')),['合計',false]);T('twoFoot',foot().slice(1,4),['722','200','522']);
 tx=settleText();T('twoText',[tx.includes('合計：722 件\nAiden 200 件｜Frankie 522 件'),tx.includes('｜支援')||tx.includes('｜S ')||tx.includes('68'),tx.includes('$'),tx.includes('扣款'),tx.includes('未送')],[true,false,false,false,false]);
 T('twoMeOff',tx.includes('合計 197｜Aiden 休假｜Frankie 197'),true);
 T('blocks',[tx.includes('\n\n'+md(addDays(ws,2))+'('+wd(addDays(ws,2))+')\n合計 197'),tx.split('\n\n').length],[true,9]);
 // 4) 只看兩人、顯示未送：合計 = 我+同事+兩人未送(5+3=8，不含支援退2) = 730
 S.ui.sMiss=true;render();T('twoMissFoot',foot()[1],'730');tx=settleText();T('twoMissText',[tx.includes('合計：730 件'),tx.includes('未送 8 件'),tx.includes('合計 300｜Aiden 100｜Frankie 195｜未送 5')],[true,true,true]);
 // 同事休假：顯示「休假」
 mk(addDays(ws,3),{total:'100',start:'1',end:'100',fOff:true});S.ui.sMiss=false;
 T('fOffText',settleText().includes('合計 100｜Aiden 100｜Frankie 休假'),true);
 return R}"""
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8765/');pg.evaluate("localStorage.clear()");pg.reload()
    print('version',pg.evaluate("APP_VERSION"))
    for k,v in pg.evaluate(JS).items(): print(k,v)
    print('errors',errs);b.close()
