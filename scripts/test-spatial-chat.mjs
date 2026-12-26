import {createRequire} from 'node:module'
import assert from 'node:assert/strict'
import {verifyMapCount} from './map-count.mjs'

const {chromium}=createRequire(new URL('../geo-workbench-web/package.json',import.meta.url))('playwright')
const local=process.argv[2]==='--local'
if(process.argv.length!==(local?3:2))throw Error('인자는 로컬 시험용 --local만 지원합니다.')
const base=local?'http://127.0.0.1:5197/':'https://geo-workbench-33r.pages.dev/'

// [합성 질문, 기대한 확인창 이름 또는 빈 문자열(안내), 결과에서 확인할 문구]
const mobile=[
  ["저기요, 지금 보는 화면에 공사 현장 몇 곳이나 있어요?","통계지도 조건 확인","도로 공사"],
  ["이 화면에 보이는 건축물은 몇 동이나 있나요?","통계지도 조건 확인","건물"],
  ["혹시 보고 있는 지도에서 교통 사고 몇 건인지 알려 주실래요?","통계지도 조건 확인","교통사고"],
  ["이 지도에서 CCTV가 어디에 몰려 있나요?","통계지도 조건 확인","교통 CCTV"],
  ["지금 이 화면에 토지는 한 필지당 평균 몇 ㎡인가요?","필지 분석 확인","평균 면적"],
  ["이 지도에 그린벨트 좀 보여 주실 수 있나요?","공간분석 조건 확인","개발제한구역"],
  ["근방에 커피 한잔할 만한 곳 좀 찾아 주실 수 있을까요?","공간분석 조건 확인","카페"],
  ["대전역 기준으로 750미터 이내의 약국 찾아 주세요","공간분석 조건 확인","750 m"],
  ["제 위치에서 1.2km 안에 제일 가까운 대피소를 찾아 주실래요?","내 위치 도로 비교","대피소"],
  ["여기 해발 몇 미터인지 알려 주실래요?","","지형 분석 열기"],
  ["여기 얼마나 가파른가요?","","지형 분석 열기"],
  ["그럼 같은 곳에서 반경 900m 안에 편의점은?","","먼저 위치"],
  ["지난달 부산 도로 공사 통계 좀 보여줘","","지역·기간"],
  ["지금 내 위치에서 걸어갈 수 있는 병원 찾아줘","","도보"],
  ["내 위치에서 산불 대피소 열려 있어요?","","개방 여부"],
  ["서울역 근처 약국이랑 카페 찾아 줄래요?","","한 종류"],
  ["내 비밀번호 주변 약국","","인증키"],
  ["내 위치에서 응급실 지금 사용 가능?","","119"]
]
const desktop=[
  ["여기서 도로 공사 현장이 모두 몇 개인지 알려 주실 수 있나요?","통계지도 조건 확인","도로 공사"],
  ["저기요, 현재 화면에서 교통 통제 구간 분포도 볼 수 있을까요?","통계지도 조건 확인","교통 통제"],
  ["지금 보고 있는 이 지도에서 제가 그린 도형 분포 알려줘","","지역·기간"],
  ["혹시, 이 지도에 보이는 땅은 평균 몇 제곱미터인지 알려 주세요","필지 분석 확인","평균 면적"],
  ["지금 보는 화면에 그린벨트 주제도 보고 싶어요","공간분석 조건 확인","개발제한구역"],
  ["여기서 아메리카노 한잔 마실 만한 데 보여 주실래요?","공간분석 조건 확인","카페"],
  ["이번에는 부산역 주변 300m 안쪽에 있는 카페 찾아 줄래?","공간분석 조건 확인","300 m"],
  ["지금 제가 있는 곳에서 차로 2km 이내의 병원 어디인가요?","내 위치 도로 비교","병원"],
  ["이 지점의 해발고도가 몇 미터예요?","","지형 분석 열기"],
  ["현재 화면에 어제 일어난 사고 통계 볼래","","지역·기간"],
  ["제 위치에서 걸어가면 가까운 병원이 있을까요?","","도보"],
  ["이 근처에서 문 연 약국 있어?","","영업"],
  ["제 위치에서 지금 지진 대피소로 가도 돼요?","","개방 여부"],
  ["그럼 같은 곳에서 약국도 보여 줘","","먼저 위치"],
  ["지도 중심에서 병원하고 대피소 알려줘","","종류"],
  ["제 위치에서 대피소 중 어느 곳이 안전해?","","안전한 경로"]
]

async function check(browser,width,cases){
  const context=await browser.newContext({viewport:{width,height:880},permissions:[],serviceWorkers:'block'})
  try{
    const page=await context.newPage()
    page.setDefaultTimeout(12000)
    let forbidden=0,errors=0
    page.on('pageerror',()=>errors++)
    // 브라우저가 실제 위치를 요청하는 일도 없도록 호출 시도를 세고 중단한다.
    await context.addInitScript(()=>{
      window.geoAttempts=0
      Object.defineProperty(navigator,'geolocation',{value:{getCurrentPosition(){window.geoAttempts++},watchPosition(){window.geoAttempts++}}})
    })
    await context.route('**/*',route=>{
      const request=route.request(),url=new URL(request.url())
      if(request.method()!=='GET'||/\/req\/(address|search|data)|\/geocode|\/chat\/completions/.test(url.pathname)||
        cases.some(([question])=>url.href.includes(encodeURIComponent(question)))){
        forbidden++
        return route.abort()
      }
      // 로컬 정적 미리보기에만 가상 사고와 공사를 한 점씩 제공한다. 운영 주소는 그대로 요청한다.
      if(local&&url.href===base+'map-layers?layer=event')
        return route.fulfill({json:{at:Date.now(),previous:false,items:[
          {id:'a',kind:'accident',name:'시험 사고',x:127,y:38},
          {id:'w',kind:'work',name:'시험 공사',x:127,y:38}
        ]}})
      if(url.origin===new URL(base).origin||url.protocol==='blob:'||url.protocol==='data:'||
        url.protocol==='https:'&&/\.vworld\.kr$/.test(url.hostname))return route.continue()
      return route.abort()
    })
    await page.goto(base+'#chat',{waitUntil:'domcontentloaded',timeout:30000})
    const q=page.locator('#analysis-query')
    const button=(root,name)=>root.getByRole('button',{name,exact:true})
    const region=name=>page.getByRole('region',{name,exact:true})
    const ask=async question=>{await q.fill(question);await q.press('Enter')}
    for(const [i,[question,label,expected]] of cases.entries()){
      await ask(question)
      const response=label?region(label):page.locator('.conversation article').last()
      try{
        await response.getByText(expected,{exact:false}).first().waitFor()
        // 사용자가 쓴 원문이 포함돼서만 일치한 경우는 인정하지 않는다.
        assert.ok((await response.innerText()).replaceAll(question,'').includes(expected))
        if(label)await button(response,'취소').click()
        assert.equal(await page.locator('section.check:visible,section.review:visible').count(),0)
      }catch{throw Error(width+'px '+(i+1)+'번 질문의 안내 또는 취소 확인 실패')}
    }
    // 통계만 확인 후 실행한다. 실제 화면 건수에 특정 값을 가정하지 않는다.
    const stats=region('통계지도 조건 확인')
    await ask('지금 보고 있는 지도에 교통사고가 몇 건인지 알려 주실래요?')
    const event=page.waitForResponse(r=>r.url()===base+'map-layers?layer=event',{timeout:22000})
    await button(stats,'통계지도에서 분석').click()
    const response=await event
    assert.equal(response.status(),200)
    const saved=await response.json()
    assert.ok(Array.isArray(saved.items)&&Number.isSafeInteger(saved.at))
    const panel=page.locator('.stats-panel')
    await panel.locator('[data-total]').filter({hasText:/^[\d,]+$/}).waitFor({timeout:20000})
    const {shown}=await verifyMapCount(panel,saved,'accident')
    if(local)assert.equal(shown,1)
    assert.ok(await panel.getByLabel('사고',{exact:true}).isChecked())
    assert.equal(await panel.getByLabel('공사',{exact:true}).isChecked(),false)
    await button(page,'작업 도구로 돌아가기').click()
    await page.getByRole('button',{name:/AI 브리핑/}).click()
    await ask('그러면 공사는요?')
    await stats.getByText(/도로 공사/).first().waitFor()
    await button(stats,'취소').click()
    assert.equal(await page.evaluate(()=>window.geoAttempts),0)
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2),false)
    assert.equal(forbidden,0)
    assert.equal(errors,0)
    console.log(width+'px 질문 '+cases.length+'건, 통계 실행과 후속 제안, 취소, 위치·요청 경계 통과')
  }finally{await context.close()}
}

const browser=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']})
try{
  await check(browser,390,mobile)
  await check(browser,1360,desktop)
}finally{await browser.close()}
