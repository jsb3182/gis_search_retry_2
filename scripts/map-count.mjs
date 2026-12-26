import assert from 'node:assert/strict'

export const time=at=>new Date(at+32400000).toISOString().slice(0,16).replace('T',' ')

// 화면에 표시한 경위도 범위와 받은 원본의 해당 종류만 사용해 건수를 따로 계산한다.
export async function verifyMapCount(panel,data,kind){
  await panel.getByText('교통 자료 기준 '+time(data.at)+' (한국)',{exact:true}).waitFor()
  const box=(await panel.locator('.extent').textContent()).match(/\d+\.\d+/g).map(Number)
  const [w,s,e,t]=box
  assert(w<e&&s<t)
  const independent=data.items.filter(p=>p.kind===kind&&p.x>=w&&p.x<=e&&p.y>=s&&p.y<=t).length
  const shown=Number((await panel.locator('[data-total]').innerText()).replaceAll(',',''))
  assert.equal(independent,shown)
  assert.equal(await panel.getByText('이전 자료 포함',{exact:true}).count(),Number(data.previous))
  return {box,shown}
}
