(function(){
"use strict";
const pathways={
 college:["College advising",["Academic interests and possible majors","College options and fit","Coursework and admission preparation","Activities, portfolio and essays","Costs, scholarships and aid questions","Application timeline and decision criteria"]],
 homeschool:["Homeschool services",["Learning goals and interdisciplinary curriculum","Learning environment and schedule","Instructional resources and community learning","Progress assessment and portfolio","Local requirements to verify with authoritative sources","Transition to school, college or career"]],
 modelun:["Model UN and XGENS preparation",["Conference, committee and assigned delegation","Country and topic research using primary sources","Position paper and proposed solutions","Speech, negotiation and parliamentary procedure practice","Resolution drafting and collaboration","Preparation milestones and reflection"]],
 middle:["Middle school trajectory",["Strengths, interests and learning preferences","Course exploration across STEM, arts, humanities and kinesthetics","Public, private, independent and homeschool options","Enrichment, clubs, camps and mentorship","School environment, access and support questions","High school transition and next steps"]],
 high:["High school trajectory",["Graduation and course requirements to verify","Public, private, independent and homeschool options","Advanced, dual-enrollment or career-technical coursework","Extracurricular, projects and leadership","College, apprenticeship, trade or employment pathways","Milestones and affordability"]],
 trades:["Trades and career-technical pathways",["Trades and technical fields of interest","CTE, apprenticeships, certificates and community colleges","Provider entry requirements and credentials to verify","Practical experience and mentorship","Costs, funding and earning questions","Training-to-employment and later college pathways"]],
 "premed":["Pre-medicine and human health professions", ["Medical and healthcare interests and strengths", "High school or college science and interdisciplinary preparation", "MD, DO, dentistry, pharmacy, PA and allied health programs to research", "Supervised experience, service and admissions requirements to verify", "Costs, funding and academic milestones", "College and professional-school application plan"]],
 "preveterinary":["Pre-veterinary medicine and animal science", ["Animal health, veterinary and research interests", "Science preparation and pre-veterinary undergraduate options", "DVM/VMD, veterinary technology and animal science programs", "Supervised animal experience, mentorship and prerequisites to verify", "Costs, funding and program selection", "Education and application milestones"]],
 "nursing-education":["Nursing, advanced practice and allied health education", ["Healthcare interests and role exploration", "Nursing, RN, LPN/LVN and allied health education options", "Undergraduate, bridge and advanced practice pathways", "Program prerequisites, accreditation and credentials to verify", "Clinical learning, service and funding questions", "Education and career milestones"]],
 "engineering-education":["Engineering and materials science education", ["Engineering and scientific interests, strengths and projects", "Math, physics, chemistry, computing and interdisciplinary preparation", "Materials science, engineering disciplines and related undergraduate programs", "Laboratory, design, maker and supervised internship experience", "Accreditation, prerequisites and funding options to verify", "College, graduate study and technical career milestones"]],
 "prelaw":["Pre-law, legal education and law school planning", ["Legal interests, writing, research, advocacy and interdisciplinary strengths", "Undergraduate preparation and law school, JD and related legal education options", "Admissions, LSAT or other accepted requirements, financing and scholarships to verify", "Practice areas including IP, corporate, finance, entertainment, sports, public interest and litigation", "Internships, clinics, moot court, mentoring and application strategy", "Application milestones and professional credential pathways to verify"]],
 "finance-education":["Finance, business and corporate development education", ["Business, finance, economics, accounting and quantitative interests", "Undergraduate, graduate, MBA and related professional education options", "Banking, investment, enterprise, M&A, risk and compliance roles", "Internships, research, experiential learning and mentorship", "Program, credential and funding requirements to verify", "Education and professional development milestones"]],
 "civic-law-education":["Constitutional law, human rights and civic education", ["Constitutional law, rights, governance and public affairs interests", "History, political science, philosophy, law and international studies", "Research, writing, civic engagement and supervised experiential learning", "Law school, policy and related pathways and published requirements", "Financial aid, mentorship and institutional opportunities", "Education and career milestones"]],
 "environment-community-education":["Environment, nonprofit leadership and real estate education", ["Environmental science, conservation, philanthropy and built environment interests", "Sustainability, planning, real estate, nonprofit management and law programs", "Research, service, design, fieldwork and practical learning", "Professional credentials and educational requirements to verify", "Funding, mentorship and institutional opportunities", "College, graduate and career milestones"]]

};
const profileFields=[
 ["stage","Educational background and current stage"],
 ["interests","Interests and subjects you enjoy"],
 ["skills","Skills, talents and strengths"],
 ["experience","Experiences, jobs, internships and volunteering"],
 ["activities","Extracurriculars, clubs, Model UN and leadership"],
 ["sports","Sports, movement and outdoor activities"],
 ["creative","Creative work, writing, music composition, performing and visual arts"],
 ["invention","Inventing, designing, building, coding, research and sustainability projects (including composting)"],
 ["enterprise","Entrepreneurship, founding organizations, initiatives and community projects"],
 ["goals","Goals, questions and future possibilities"]
];
function profileRows(profile){
 if(!profile||typeof profile!=="object"||Array.isArray(profile)||Object.keys(profile).some(k=>!profileFields.some(f=>f[0]===k)))throw Error("Invalid profile.");
 return [["Section","Topic","Notes","Next step","Milestone"],...profileFields.map(([key,label])=>{
 const value=Object.hasOwn(profile,key)?profile[key]:"";
 if(typeof value!=="string"||value.length>2000||value.includes("\0"))throw Error("Invalid profile entry.");
 return ["Student profile",label,value.trim(),"",""];
 })];
}
function combinedRows(profile,key,notes){
 return [...profileRows(profile),...rows(key,notes).slice(1)];
}
function rows(key,notes){
 if(!Object.hasOwn(pathways,key))throw Error("Choose a supported pathway.");
 if(!Array.isArray(notes)||notes.length!==pathways[key][1].length||notes.some(r=>!Array.isArray(r)||r.length!==3||r.some(v=>typeof v!=="string"||v.length>2000)))throw Error("Invalid worksheet.");
 return [["Pathway","Planning topic","Notes / options","Next step","Target date or milestone"],...pathways[key][1].map((topic,i)=>[pathways[key][0],topic,...notes[i]])];
}
function csv(data){return "\uFEFF"+data.map(row=>row.map(cell=>{let s=String(cell);if(/^\s*[=+\-@]/.test(s)||/^[\t\r\n]/.test(s))s="'"+s;return '"'+s.replace(/"/g,'""')+'"';}).join(",")).join("\r\n")+"\r\n";}
if(typeof module!=="undefined"&&module.exports){module.exports={pathways,rows,csv,profileFields,profileRows,combinedRows};return;}
const choice=document.getElementById("pathway-choice"),content=document.getElementById("pathway-rows"),status=document.getElementById("pathway-status");
if(!choice||!content||!status)return;
const profileContainer=document.getElementById("education-profile-fields"),profileStatus=document.getElementById("education-profile-status");
const profileControls=Object.create(null);
profileFields.forEach(([key,label])=>{
 const item=document.createElement("div");item.className="f";
 const lab=document.createElement("label");lab.htmlFor="education-profile-"+key;lab.textContent=label;
 const input=document.createElement("textarea");input.id=lab.htmlFor;input.maxLength=2000;item.append(lab,input);profileContainer.appendChild(item);profileControls[key]=input;
});
function currentProfile(){return Object.fromEntries(profileFields.map(([key])=>[key,profileControls[key].value]));}
function download(name,data){
 const blob=new Blob([csv(data)],{type:"text/csv;charset=utf-8"}),url=URL.createObjectURL(blob),a=document.createElement("a");
 a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
}
document.getElementById("education-profile-export").addEventListener("click",()=>{
 download("digivations-student-profile.csv",profileRows(currentProfile()));profileStatus.textContent="Profile exported to your device. Nothing was sent.";
});
document.getElementById("education-profile-clear").addEventListener("click",()=>{
 if(window.confirm("Clear the common student profile?")){Object.values(profileControls).forEach(input=>input.value="");profileStatus.textContent="Student profile cleared. Pathway worksheets remain unchanged.";}
});
const drafts=Object.create(null);
let active=choice.value,controls=[];
function capture(){drafts[active]=controls.map(row=>row.map(input=>input.value));}
function render(){
 content.replaceChildren();controls=[];
 pathways[active][1].forEach((topic,i)=>{
 const box=document.createElement("fieldset");box.className="planner-fieldset";
 const legend=document.createElement("legend");legend.textContent=topic;box.appendChild(legend);
 const grid=document.createElement("div");grid.className="planner-form-grid";
 const row=["Notes / options","Next step","Target date or milestone"].map((name,j)=>{
 const item=document.createElement("div");item.className="f";const label=document.createElement("label");label.textContent=name;label.htmlFor="pathway-"+i+"-"+j;
 const input=document.createElement(j===2?"input":"textarea");input.id=label.htmlFor;input.maxLength=2000;input.value=drafts[active]?.[i]?.[j]||"";
 item.append(label,input);grid.appendChild(item);return input;
 });controls.push(row);box.appendChild(grid);content.appendChild(box);
 });
}
choice.addEventListener("change",()=>{capture();active=choice.value;render();status.textContent="Worksheet changed. Other pathway drafts remain in this tab.";});
document.getElementById("pathway-export").addEventListener("click",()=>{
 capture();download("digivations-"+active+"-worksheet.csv",combinedRows(currentProfile(),active,drafts[active]));status.textContent="Profile and worksheet exported together to your device. Nothing was sent.";
});
document.getElementById("pathway-clear").addEventListener("click",()=>{if(window.confirm("Clear the current worksheet?")){delete drafts[active];render();status.textContent="Current worksheet cleared.";}});
render();
})();
