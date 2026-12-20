const test=require("node:test"),assert=require("node:assert/strict");
const {pathways,rows,csv}=require("../education-pathways.js");
test("all distinct pathways, each six planning topics",()=>{assert.deepEqual(Object.keys(pathways),["college", "homeschool", "modelun", "middle", "high", "trades", "premed", "preveterinary", "nursing-education", "engineering-education", "prelaw", "finance-education", "civic-law-education", "environment-community-education"]);for(const p of Object.values(pathways))assert.equal(p[1].length,6);});
test("custom notes and next steps exported without changing other pathways",()=>{const n=Array.from({length:6},()=>["","",""]);n[0]=["Compare public and private","Meet counselor","Spring"];const r=rows("high",n);assert.deepEqual(r[1].slice(2),n[0]);assert.match(csv(r),/Meet counselor/);assert.equal(rows("trades",Array.from({length:6},()=>["","",""]))[1][2],"");});
test("formula-safe Excel CSV",()=>{assert.match(csv([["=1+1"," +1","@X","-4"]]),/"'=1\+1","' \+1","'@X","'-4"/);assert.match(csv([['a,"b"']]),/"a,""b"""/);});
test("invalid pathway, notes, size rejected",()=>{assert.throws(()=>rows("__proto__",[]));assert.throws(()=>rows("college",[]));assert.throws(()=>rows("college",Array.from({length:6},()=>["x".repeat(2001),"",""])));});
test("all pathways have topic coverage",()=>{assert.match(pathways.middle[1].join(" "),/Public, private/);assert.match(pathways.trades[1].join(" "),/apprenticeships/);assert.match(pathways.modelun[1].join(" "),/Position paper/);assert.match(pathways.homeschool[1].join(" "),/requirements to verify/);});
const {profileFields,profileRows,combinedRows}=require("../education-pathways.js");
test("common student profile captures creative, athletic, entrepreneurial and experiential strengths",()=>{
 assert.equal(profileFields.length,10);const profile={interests:"Environmental design",sports:"soccer",creative:"Writing and composing",invention:"Prototype",enterprise:"Founded a club",experience:"Internship"};
 const result=profileRows(profile);assert.equal(result.length,11);assert.match(csv(result),/Writing and composing/);assert.match(csv(result),/Founded a club/);
});
test("common student profile is included in each of six pathways",()=>{
 const profile={goals:"Explore design and entrepreneurship"};for(const key of Object.keys(pathways)){const result=combinedRows(profile,key,Array.from({length:6},()=>["","",""]));assert.equal(result.length,17);assert.match(csv(result),/Explore design and entrepreneurship/);assert.equal(result[11][0],pathways[key][0]);}
});
test("profile rejects unknown keys, invalid values, oversize and handles blank optional fields",()=>{assert.throws(()=>profileRows({name:"private"}));assert.throws(()=>profileRows({sports:1}));assert.throws(()=>profileRows({goals:"x".repeat(2001)}));assert.equal(profileRows({}).length,11);assert.match(csv(profileRows({skills:"=1+1"})),/"'=1\+1"/);});
