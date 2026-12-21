const test=require('node:test'),assert=require('node:assert/strict'),vm=require('node:vm'),fs=require('node:fs'),path=require('node:path');
const code=fs.readFileSync(path.join(__dirname,'website-metrics.js'),'utf8');
class El {
 constructor(tag){this.tag=tag;this.children=[];this.listeners={};this.dataset={};}
 append(...x){this.children.push(...x)}
 addEventListener(k,fn){this.listeners[k]=fn}
 setAttribute(){}
 closest(){return this}
}
function fixture({saved,search='',gpc=false,dnt=false,pathname='/index.html',endpoint='https://metrics.example.test/v1/event'}={}){
 const calls=[],docEvents={}, footer=new El('footer'), elems=[];
 const cache=new Map(saved===undefined?[]:[['digivations-aggregate-consent-v1',saved]]);
 const context={
  URL,URLSearchParams,Element:El,Set,JSON,
  location:{hostname:'digivationsacademies.org',origin:'https://digivationsacademies.org',pathname,search},
  navigator:{globalPrivacyControl:gpc,doNotTrack:dnt?'1':'0'},
  localStorage:{getItem:k=>cache.get(k),setItem:(k,v)=>cache.set(k,v)},
  fetch:(url,options)=>{calls.push({url,options,body:JSON.parse(options.body)});return Promise.resolve()},
  document:{currentScript:{dataset:{endpoint}},referrer:'https://private.example.test/?email=secret',
    createElement:(tag)=>{let a=new El(tag);elems.push(a);return a},createTextNode:s=>s,
    querySelector:()=>footer,addEventListener:(e,f)=>docEvents[e]=f,body:footer},
 };
 vm.runInNewContext(code,context);
 const box=elems.find(e=>e.tag==='input');
 return {box,calls,cache,docEvents,change(v){box.checked=v;box.listeners.change()},link(type){
  const a=new El('a');a.dataset.metricsEvent=type;a.protocol='https:';a.origin='https://other.test';a.pathname='/';
  docEvents.click({target:a});
 }};
}
test('no transmission before explicit consent',()=>{const f=fixture();assert.equal(f.calls.length,0);assert.equal(f.box.checked,false);f.change(true);assert.equal(f.calls.length,1);assert.deepEqual(f.calls[0].body,{event:'page_view',page:'index.html',source:'referral',campaign:'none'});assert.equal(f.calls[0].options.credentials,'omit');assert.equal(f.calls[0].options.referrerPolicy,'no-referrer');});
test('approved choice persists only boolean; withdrawal stops clicks',()=>{const f=fixture({saved:'yes'});assert.equal(f.calls.length,1);f.link('newsletter_link_click');assert.equal(f.calls.length,2);f.change(false);f.link('payment_link_click');assert.equal(f.calls.length,2);assert.equal(f.cache.get('digivations-aggregate-consent-v1'),'no');});
test('GPC and DNT override persisted acceptance',()=>{for (const flag of [{gpc:true},{dnt:true}]){const f=fixture({saved:'yes',...flag});assert.equal(f.calls.length,0);assert.equal(f.box.disabled,true);f.change(true);assert.equal(f.calls.length,0);}});
test('unknown path or unsafe endpoint cannot load analytics',()=>{for(const config of [{pathname:'/staff.html'},{endpoint:'http://metrics.example.test/v1/event'}]){const f=fixture(config);assert.equal(f.calls.length,0);assert.equal(f.box,undefined);}});
test('query is filtered, no arbitrary source/campaign, no completion claim',()=>{const f=fixture({saved:'yes',search:'?utm_campaign=someone%40example.test&utm_medium=private'});assert.equal(f.calls[0].body.campaign,'none');assert.equal(f.calls[0].body.source,'referral');f.link('payment_completed');assert.equal(f.calls.length,1);});
test('only approved campaign survives',()=>{const f=fixture({saved:'yes',search:'?utm_campaign=summer-2027&utm_medium=qr'});assert.equal(f.calls[0].body.campaign,'summer-2027');assert.equal(f.calls[0].body.source,'qr');});

test('discovery index alias maps to approved page category',()=>{const f=fixture({saved:'yes',pathname:'/discovery/index.html'});assert.equal(f.calls[0].body.page,'discovery/');});
