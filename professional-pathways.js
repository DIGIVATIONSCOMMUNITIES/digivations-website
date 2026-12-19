(function(){
"use strict";
const tracks={
 career:["Career direction and transition",["Career interests and transferable strengths","Education, credentials and skill development","Potential roles and organizations","Portfolio, résumé and professional narrative","Networking and mentoring opportunities","Next steps and milestones"]],
 innovation:["Innovation, invention and entrepreneurship",["Problems and opportunities to explore","Technical or creative capabilities","Market and stakeholder research","Prototype and validation milestones","IP, licensing and professional advice questions","Venture and collaboration strategy"]],
 leadership:["Leadership, consulting and institutional development",["Leadership interests and experience","Institutional challenges and objectives","Consulting scope and expertise","Potential partners and collaboration","Professional development and mentoring","Implementation milestones"]],
 music:["Music composition and performance",["Musical interests and training","Composition, repertoire and performance","Portfolio and recordings to develop","Teachers, ensembles and collaborators","Auditions, programs and opportunities to verify","Practice and project milestones"]],
 production:["Creative production and interdisciplinary projects",["Creative interests and disciplines","Project concept and desired outcomes","Skills, tools and production needs","Collaborators, venues and audiences","Rights, permissions and funding questions","Production milestones"]],
 opportunity:["Arts education, portfolios and professional opportunities",["Educational goals and training","Portfolio and professional narrative","Programs, roles and institutions to research","Residencies, grants, fellowships and deadlines to verify","Mentorship, networking and collaboration","Application and development milestones"]]
};
const fields=[["stage","Education and career stage"],["interests","Interests and disciplines"],["skills","Skills, strengths and talents"],["experience","Employment, projects, internships and volunteering"],["education","Training, education and credentials"],["creative","Creative, artistic, musical and technical experience"],["enterprise","Leadership, enterprise and collaboration"],["portfolio","General portfolio and achievements (no private materials)"],["goals","Goals, interests and future opportunities"],["support","Support, resources and learning needs"]];
function valid(v){return typeof v==="string"&&v.length<=2000&&!v.includes("\0");}
function worksheet(profile,key,notes){
 if(!profile||typeof profile!=="object"||Array.isArray(profile)||Object.keys(profile).some(k=>!fields.some(f=>f[0]===k))||!Object.hasOwn(tracks,key)||!Array.isArray(notes)||notes.length!==6||notes.some(r=>!Array.isArray(r)||r.length!==3||r.some(v=>!valid(v))))throw Error("Invalid worksheet.");
 return [["Section","Topic","Notes / options","Next step","Milestone"],...fields.map(([k,label])=>{const v=Object.hasOwn(profile,k)?profile[k]:"";if(!valid(v))throw Error("Invalid profile.");return ["Profile",label,v,"",""];}),...tracks[key][1].map((topic,i)=>[tracks[key][0],topic,...notes[i]])];
}
function csv(rows){return "\uFEFF"+rows.map(r=>r.map(v=>{let s=String(v);if(/^\s*[=+\-@]/.test(s)||/^[\t\r\n]/.test(s))s="'"+s;return '"'+s.replace(/"/g,'""')+'"';}).join(",")).join("\r\n")+"\r\n";}
if(typeof module!=="undefined"&&module.exports){module.exports={tracks,fields,worksheet,csv};return;}
const choice=document.getElementById("professional-pathway-choice"), box=document.getElementById("professional-pathway-rows"), profileBox=document.getElementById("professional-profile-fields"),status=document.getElementById("professional-status");
if(!choice||!box||!profileBox||!status)return;
function field(parent,id,label,tag="textarea"){const div=document.createElement("div");div.className="f";const lab=document.createElement("label");lab.htmlFor=id;lab.textContent=label;const input=document.createElement(tag);input.id=id;input.maxLength=2000;div.append(lab,input);parent.append(div);return input;}
const profile=Object.fromEntries(fields.map(([k,label])=>[k,field(profileBox,"professional-profile-"+k,label)]));
const drafts=Object.create(null);let active=choice.value,controls=[];
function capture(){drafts[active]=controls.map(r=>r.map(input=>input.value));}
function render(){box.replaceChildren();controls=[];tracks[active][1].forEach((topic,i)=>{const fs=document.createElement("fieldset");fs.className="planner-fieldset";const title=document.createElement("legend");title.textContent=topic;const grid=document.createElement("div");grid.className="planner-form-grid";fs.append(title,grid);box.append(fs);controls.push(["Notes / options","Next step","Target date or milestone"].map((label,j)=>{const input=field(grid,"professional-row-"+i+"-"+j,label,j===2?"input":"textarea");input.value=drafts[active]?.[i]?.[j]||"";return input;}));});}
choice.addEventListener("change",()=>{capture();active=choice.value;render();status.textContent="Pathway changed. Other drafts remain in this tab."});
document.getElementById("professional-clear").addEventListener("click",()=>{if(window.confirm("Clear the current pathway worksheet? Your profile and other pathways remain.")){delete drafts[active];render();status.textContent="Worksheet cleared."}});
document.getElementById("professional-export").addEventListener("click",()=>{capture();try{const data=worksheet(Object.fromEntries(fields.map(([k])=>[k,profile[k].value])),active,drafts[active]);const url=URL.createObjectURL(new Blob([csv(data)],{type:"text/csv;charset=utf-8"}));const a=document.createElement("a");a.href=url;a.download="digivations-"+active+"-professional-worksheet.csv";a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);status.textContent="Profile and worksheet exported. Nothing was sent.";}catch(e){status.textContent="Unable to export: "+e.message;}});
render();
})();
