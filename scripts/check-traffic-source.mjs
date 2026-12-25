import {createHash} from 'node:crypto'
import {readStore} from '../geo-workbench-infra/scripts/transfer.mjs'
import {checkBatch} from '../geo-workbench-infra/scripts/traffic-model.mjs'

// 이번 ITS 스키마의 문자열 키와 유한 수에 대해 PostgreSQL jsonb 텍스트 표기를 맞춘다.
// 지수 표기 등 별도 처리가 필요한 자료는 대조 완료로 판정하지 않는다.
const compare=(a,b)=>Buffer.compare(Buffer.from(a),Buffer.from(b))
function canonical(v){
  if(Array.isArray(v))return '['+v.map(canonical).join(', ')+']'
  if(typeof v==='number'&&(!Number.isFinite(v)||/e/i.test(String(v))))throw Error('숫자 표기 확인')
  if(v===null||typeof v!=='object')return JSON.stringify(v)
  const keys=Object.keys(v).sort((a,b)=>Buffer.byteLength(a)-Buffer.byteLength(b)||compare(a,b))
  return '{'+keys.map(k=>JSON.stringify(k)+': '+canonical(v[k])).join(', ')+'}'
}
try{
  const expected=process.argv[2]
  if(process.argv.length>3||expected!==undefined&&!/^[a-f0-9]{64}$/.test(expected))throw Error()
  const batch=readStore('E:/geo_ai_data/traffic.sqlite')
  checkBatch(batch)
  const rows=batch.records.sort((a,b)=>compare(a.id,b.id))
    .map(r=>r.id+':'+r.at+':'+canonical(JSON.parse(r.body)))
  const digest=createHash('sha256').update(rows.join('\n')).digest('hex')
  if(expected===undefined)console.log('국내 수집본',rows.length,'항목 · 대조용 SHA-256',digest)
  else if(digest===expected)console.log('저장 시각과 화면용 자료 일치',rows.length,'항목')
  else{
    console.error('대조값 불일치 · 갱신 시각, 형식 및 누락을 확인하세요.')
    process.exitCode=1
  }
}catch{
  console.error('기존 수집 DB와 입력한 대조값을 확인하세요.')
  process.exitCode=2
}
