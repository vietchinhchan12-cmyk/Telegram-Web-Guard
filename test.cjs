const assert = require('node:assert/strict')
const rules = require('./rules.json')
const manifest = require('./manifest.json')
assert.deepEqual(manifest.permissions,['declarativeNetRequest'])
assert.equal(manifest.declarative_net_request.rule_resources[0].enabled,true)
for(const type of ['main_frame','sub_frame']){
  for(const [expect,urls] of Object.entries({
    allow:['https://web.telegram.org/','https://WEB.telegram.org/a/','https://web.telegram.org/k/#42'],
    block:['https://example.com/','http://web.telegram.org/','https://web.telegram.org:8443/','https://web.telegram.org.example.invalid','https://web.telegram.org@fake.invalid','https://t.me/','https://web-telegram.org/','https://fake.web.telegram.org/','https://web.telegram.org./']
  })) for(const u of urls){
    const url=new URL(u); url.username=url.password=url.hash=''
    const hits=rules.filter(r=>r.condition.resourceTypes.includes(type)&&new RegExp(r.condition.regexFilter,'i').test(url.href))
    assert.equal(hits.sort((a,b)=>b.priority-a.priority)[0]?.action.type,expect,u)
  }
}
console.log('24 policy checks passed')
