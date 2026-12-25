import {createRequire} from 'node:module'
import assert from 'node:assert/strict'

// 운영 지도의 기존 사용자 세션만 관찰한다. 기관 요청, DB 쓰기, 타이머 변경, 가짜 응답이 없다.
const {chromium}=createRequire(new URL('../geo-workbench-web/package.json',import.meta.url))('playwright')
const base='https://geo-workbench-33r.pages.dev/'
const wait=process.argv[2]==='--wait-for-update'
if(process.argv.length!==(wait?3:2))throw Error('옵션 확인')
const time=at=>new Date(at+32400000).toISOString().slice(0,16).replace('T',' ')
const route=key=>r=>r.url()===base+'map-layers?layer='+key
async function observe(browser,width){
  const ctx=await browser.newContext({viewport:{width,height:858},serviceWorkers:'block'})
  const page=await ctx.newPage()
  const requests={navigation:0,errors:0,unsafe:0,versions:0,failed:0}
  const kind=width<720?'accident':'work'
  page.setDefaultTimeout(20000)
  page.on('pageerror',()=>requests.errors++)
  page.on('response',r=>{
    if(!route('versions')(r))return
    requests.versions++
    if(r.status()!==200)requests.failed++
  })
  await ctx.route('**/*',r=>{
    const q=r.request(),u=new URL(q.url())
    if(q.isNavigationRequest()&&q.frame()===page.mainFrame())requests.navigation++
    if(q.method()!=='GET'||['localhost','127.0.0.1','[::1]'].includes(u.hostname)){
      requests.unsafe++
      return r.abort()
    }
    if(u.href.startsWith(base)||['data:','blob:'].includes(u.protocol)||u.protocol==='https:'&&/\.vworld\.kr$/.test(u.hostname))
      return r.continue()
    return r.abort()
  })
  const panel=page.locator('.stats-panel')
  async function compare(data){
    await panel.getByText('교통 자료 기준 '+time(data.at)+' (한국)',{exact:true}).waitFor()
    const box=(await panel.locator('.extent').textContent()).match(/\d+\.\d+/g).map(Number)
    const [w,s,e,t]=box
    assert(w<e&&s<t)
    const independent=data.items.filter(p=>p.kind===kind&&p.x>=w&&p.x<=e&&p.y>=s&&p.y<=t).length
    const shown=Number((await panel.locator('[data-total]').innerText()).replaceAll(',',''))
    assert.equal(independent,shown)
    assert.equal(await panel.getByText('이전 자료 포함',{exact:true}).count(),Number(data.previous))
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1),false)
    assert.equal(requests.navigation,1)
    assert.equal(requests.unsafe+requests.errors,0)
    console.log(width,time(data.at),'돌발',data.items.length,kind==='work'?'공사':'사고',shown,'이전 자료',data.previous,requests)
    return box
  }
  try{
    await page.goto(base+'#chat',{waitUntil:'domcontentloaded'})
    const box=page.locator('#analysis-query')
    await box.fill(kind==='work'?'지도에 있는 공사 현장이 몇 군데야?':'이 화면에 사고가 총 몇 건이야?')
    await box.press('Enter')
    const first=page.waitForResponse(route('event'))
    await page.getByRole('button',{name:'통계지도에서 분석',exact:true}).click()
    const initial=await (await first).json()
    await panel.locator('.stamp').waitFor()
    for(let i=0;i<4;i++){
      const before=await panel.locator('.extent').textContent()
      await panel.getByRole('button',{name:'넓게 보기',exact:true}).click()
      await page.waitForFunction(old=>document.querySelector('.stats-panel .extent')?.textContent!==old,before)
      await page.waitForTimeout(750)
    }
    const bounds=await compare(initial)
    if(!wait)return
    // 실제 1분 타이머를 기다린다. 시각이 전진하지 않으면 실패한다.
    const seen=[]
    const start=Date.now()
    page.on('response',async r=>{
      if(route('versions')(r)&&r.status()===200){
        const meta=await r.json().catch(()=>null)
        if(meta?.event)seen.push(meta.event)
      }
    })
    const newer=await page.waitForResponse(async r=>{
      if(!route('event')(r)||r.status()!==200)return false
      return (await r.json()).at>initial.at
    },{timeout:32*60000})
    const next=await newer.json()
    await panel.getByText('교통 자료 기준 '+time(next.at)+' (한국)',{exact:true}).waitFor()
    assert(next.at>initial.at)
    assert(seen.some(([at,previous])=>at===next.at&&previous===next.previous))
    assert.equal(await panel.getByText('자동 갱신 확인 실패',{exact:false}).count(),0)
    assert.deepEqual(await compare(next),bounds)
    console.log(width,'동일 범위 갱신 확인 · 대기 초',Math.round((Date.now()-start)/1000))
  }finally{await ctx.close()}
}
const browser=await chromium.launch({channel:'chrome'})
try{
  const results=await Promise.allSettled([390,1360].map(width=>observe(browser,width)))
  for(const [i,result] of results.entries())if(result.status==='rejected'){
    const err=result.reason
    console.error([390,1360][i],err.name,err.code||'',err.stack?.match(/test-traffic-refresh.mjs:(\d+)/)?.[1]||'','갱신 검증 미완료')
    process.exitCode=1
  }
}finally{await browser.close()}
