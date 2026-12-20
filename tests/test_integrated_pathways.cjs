const {test}=require('node:test'),a=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const p=require('../professional-pathways.js'),e=require('../education-pathways.js');
const personal=['human-medicine','veterinary','nursing','allied-health','health-industry','materials','engineering','engineering-leadership','law-general','law-ip','law-entertainment','law-corporate','law-finance','law-sports','law-public','law-operations','finance-business','constitutional-law','environmental','nonprofit','real-estate','human-rights'];
const organizational=['health-systems','animal-health','health-tech','eng-industry','legal-industry','finance-industry','creative-sport-law','environmental-organizations','nonprofit-organizations','real-estate-organizations','rights-organizations'];
const education=['premed','preveterinary','nursing-education','engineering-education','prelaw','finance-education','civic-law-education','environment-community-education'];
for(const [file,id,keys,newKeys] of [['career-development.html','professional-pathway-choice',p.tracks,personal],['innovation-consulting.html','professional-pathway-choice',p.organizationTracks,organizational],['college-guidance.html','pathway-choice',e.pathways,education]])test(file+' pathway menu matches its relevant tracks',()=>{
const html=fs.readFileSync(path.join(__dirname,'..',file),'utf8'),match=html.match(new RegExp('<select id="'+id+'"[^>]*>(.*?)</select>','s'));
a.ok(match,file);
const options=[...match[1].matchAll(/<option value="([^"]+)"/g)].map(x=>x[1]);a.equal(new Set(options).size,options.length);for(const k of options)a.ok(Object.hasOwn(keys,k),k);for(const k of newKeys)a.ok(options.includes(k),k);
});
const notes=Array.from({length:6},()=>['Synthetic notes','Next step','Milestone']);
test('all personal worksheets and CSV output',()=>{for(const k of Object.keys(p.tracks)){const r=p.worksheet({},k,notes);a.ok(r.length>6);a.ok(p.csv(r).includes('Synthetic notes'))}});
test('all institutional worksheets and CSV output',()=>{for(const k of Object.keys(p.organizationTracks)){const r=p.organizationWorksheet({},k,notes);a.ok(r.length>6);a.ok(p.csv(r).includes('Synthetic notes'))}});
test('all education tracks retain six planning areas',()=>{for(const [k,[label,topics]] of Object.entries(e.pathways)){a.equal(topics.length,6);a.ok(label)}});
