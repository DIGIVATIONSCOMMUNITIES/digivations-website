const test=require("node:test"),assert=require("node:assert/strict");
const {tracks,fields,worksheet,csv}=require("../professional-pathways.js");
const notes=()=>Array.from({length:6},()=>["","",""]);
test("each of six professional or creative tracks exports individual profile",()=>{assert.equal(Object.keys(tracks).length,6);assert.equal(fields.length,10);for(const key of Object.keys(tracks)){const n=notes();n[0]=["Explore","Research","Spring"];const result=worksheet({stage:"Student",skills:"Composition and coding"},key,n);assert.equal(result.length,17);assert.match(csv(result),/Composition and coding/);assert.equal(result[11][2],"Explore");}});
test("invalid choices, unknown profile fields and oversized notes fail closed",()=>{assert.throws(()=>worksheet({name:"Private"},"career",notes()));assert.throws(()=>worksheet({},"__proto__",notes()));const n=notes();n[0][0]="x".repeat(2001);assert.throws(()=>worksheet({},"music",n));});
test("CSV neutralizes formulas and quotes embedded text",()=>{assert.match(csv([["=1+1"," +x","@x","-2",'a,"b"']]),/"'=1\+1","' \+x","'@x","'-2","a,""b"""/);});
