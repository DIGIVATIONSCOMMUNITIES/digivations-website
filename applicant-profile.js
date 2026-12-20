(function () {
  "use strict";
  const fields = [
    ["institution", "College / university and prior institutions"],
    ["degree", "Degree, major and graduation year"],
    ["gpa", "GPA, grading scale and source (official or estimated)"],
    ["testType", "Admission test (LSAT, GRE, GMAT, MCAT, DAT, OAT, other or none)"],
    ["testStatus", "Test status (official, diagnostic, planned or not applicable)"],
    ["testScore", "Score, scale and test date"],
    ["target", "Target degree and intended entry term"],
    ["interests", "Academic, research and professional interests"],
    ["goals", "Career, research or public-service goals"],
    ["experience", "Experience, leadership, research and publications"],
    ["preferences", "Preferred locations, program features and constraints"],
    ["funding", "Scholarship, assistantship and affordability priorities"],
    ["references", "Recommender and evidence readiness (no names or private details)"],
    ["schools", "Schools or programs already under consideration"]
  ];
  const keys = fields.map(([key]) => key);
  const maxLength = 2000;
  function normalize(profile) {
    if (!profile || typeof profile !== "object" || Array.isArray(profile)) throw Error("Invalid profile.");
    if (Object.keys(profile).some(k => !keys.includes(k))) throw Error("Unexpected profile field.");
    return Object.fromEntries(keys.map(k => {
      const value = Object.hasOwn(profile,k) ? profile[k] : "";
      if (typeof value !== "string" || value.length > maxLength || value.includes("\0")) throw Error("Invalid profile field.");
      return [k,value.trim()];
    }));
  }
  function requireBasics(profile) {
    if (!profile.institution || !profile.target || !profile.goals) throw Error("Enter your institution, target program and goals before exporting a profile or strategy.");
  }
  function csvCell(value) {
    let s = String(value);
    if (/^[\s\uFEFF]*[=+\-@]|^[\t\r\n]/u.test(s)) s = "'" + s;
    return '"' + s.replace(/"/g,'""') + '"';
  }
  function csv(rows) { return "\uFEFF" + rows.map(row => row.map(csvCell).join(",")).join("\r\n")+"\r\n"; }
  function profileRows(profile) { return [["field","response"], ...keys.map(k=>[k,profile[k]])]; }
  function parseCSV(text) {
    text = text.replace(/^\uFEFF/,"");
    let rows=[], row=[], cell="", quoted=false, afterQuote=false;
    function pushCell(){ row.push(cell); cell=""; afterQuote=false; }
    function pushRow(){ pushCell(); rows.push(row); row=[]; }
    for(let i=0;i<text.length;i++){
      const c=text[i];
      if(quoted){
        if(c==='"' && text[i+1]==='"'){cell+='"'; i++;}
        else if(c==='"'){quoted=false;afterQuote=true;}
        else cell+=c;
      } else if(c===',' ){pushCell();}
      else if(c==='\r'||c==='\n'){if(c==='\r'&&text[i+1]==='\n')i++;pushRow();}
      else if(c==='"'&&!cell&&!afterQuote){quoted=true;}
      else if(c==='"'||afterQuote){throw Error("Malformed CSV.");}
      else cell+=c;
    }
    if(quoted)throw Error("Unclosed CSV quote.");
    if(cell||row.length||afterQuote)pushRow();
    return rows;
  }
  function importProfile(text, filename) {
    if (filename.toLowerCase().endsWith(".json")) {
      const data=JSON.parse(text);
      if(!data||data.schema!=="digivations-applicant-profile-v1")throw Error("Choose a profile backup, not an application plan.");
      return normalize(data.profile);
    }
    if(!filename.toLowerCase().endsWith(".csv"))throw Error("Use the provided CSV template or JSON profile backup.");
    const rows=parseCSV(text);
    if(rows.length!==keys.length+1||rows[0].length!==2||rows[0][0]!=="field"||rows[0][1]!=="response")throw Error("Use the DIGIVATIONS profile template; save it as UTF-8 CSV.");
    const map=Object.create(null);
    for(const r of rows.slice(1)){
      if(r.length!==2||!keys.includes(r[0])||Object.hasOwn(map,r[0]))throw Error("Unexpected or duplicate CSV field.");
      map[r[0]]=r[1];
    }
    return normalize(map);
  }
  function strategyRows(p) {
    requireBasics(p);
    return [
      ["Planning area","Applicant input","Research / next action","Evidence or source","Deadline","Status"],
      ["Academic preparation",[p.institution,p.degree,p.gpa].filter(Boolean).join(" | "),"Verify official academic record and each program's prerequisites","","","To research"],
      ["Testing",[p.testType,p.testStatus,p.testScore].filter(Boolean).join(" | "),"Confirm required tests, score validity, reporting rules and dates","","","To research"],
      ["Program fit",[p.target,p.interests,p.goals].filter(Boolean).join(" | "),"Compare curricula, faculty, clinical or technical training, laboratories, research, accreditation and career outcomes using official sources","","","To research"],
      ["School shortlist",p.schools,"Build a balanced list; verify program fit and entry requirements without predicting admission","","","To research"],
      ["Experience and narrative",p.experience,"Document evidence and prepare applicant-authored essays within each school's rules","","","To prepare"],
      ["Location and constraints",p.preferences,"Check location, modality, cost and practical feasibility","","","To research"],
      ["Funding",p.funding,"Verify tuition, aid, scholarships and assistantship deadlines separately","","","To research"],
      ["Recommendations",p.references,"Confirm recommenders and assemble evidence briefs with consent","","","To prepare"],
      ["Submission plan",p.target,"Record official deadlines and application materials in the application planner","","","To prepare"]
    ];
  }
  if(typeof module==="object"&&module.exports){module.exports={fields,normalize,requireBasics,csv,profileRows,importProfile,strategyRows};return;}
  const root=document.getElementById("applicant-profile");
  if(!root)return;
  const inputs=document.getElementById("profile-fields");
  const status=document.getElementById("profile-status");
  const controls={};
  for(const [key,label] of fields){
    const box=document.createElement("div");box.className="f";
    const lab=document.createElement("label");lab.htmlFor="profile-"+key;lab.textContent=label;
    const el=document.createElement("textarea");el.id=lab.htmlFor;el.maxLength=maxLength;el.rows=2;
    box.append(lab,el);inputs.append(box);controls[key]=el;
  }
  function announce(message){status.textContent=message;}
  function current(){return normalize(Object.fromEntries(keys.map(k=>[k,controls[k].value])));}
  function download(name,content,type){
    const url=URL.createObjectURL(new Blob([content],{type}));
    const a=document.createElement("a");a.href=url;a.download=name;a.click();
    setTimeout(()=>URL.revokeObjectURL(url),1000);
  }
  function action(id,fn){document.getElementById(id).addEventListener("click",()=>{try{fn();}catch(e){announce(e.message);}});}
  action("profile-template",()=>{download("digivations-applicant-template.csv",csv(profileRows(normalize({}))),"text/csv;charset=utf-8");announce("Blank Excel-compatible template downloaded.");});
  action("profile-export",()=>{const p=current();requireBasics(p);download("digivations-applicant-profile.csv",csv(profileRows(p)),"text/csv;charset=utf-8");announce("Profile exported to your device. Nothing has been sent.");});
  action("profile-json",()=>{const p=current();requireBasics(p);download("digivations-applicant-profile.json",JSON.stringify({schema:"digivations-applicant-profile-v1",profile:p},null,2),"application/json");announce("Profile backup exported. Nothing has been sent.");});
  action("profile-strategy",()=>{download("digivations-strategy-starter.csv",csv(strategyRows(current())),"text/csv;charset=utf-8");announce("Personalized research workplan downloaded; actual school research is still required.");});
  action("profile-clear",()=>{if(window.confirm("Clear this profile? Export it first if needed.")){keys.forEach(k=>controls[k].value="");announce("Profile cleared.");}});
  const fileInput=document.getElementById("profile-file");
  fileInput.addEventListener("change",async()=>{
    const file=fileInput.files&&fileInput.files[0];
    if(!file)return;
    try{
      if(file.size>200000)throw Error("Profile file exceeds 200 KB.");
      const p=importProfile(await file.text(),file.name);
      if(keys.some(k=>controls[k].value.trim())&&!window.confirm("Replace current profile with the imported file?"))return;
      keys.forEach(k=>controls[k].value=p[k]);
      announce("Profile imported into this tab only. Review before exporting.");
    }catch(e){announce("Import failed: "+e.message);}
    finally{fileInput.value="";}
  });
})();
