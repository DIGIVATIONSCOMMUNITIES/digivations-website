/* DIGIVATIONS explicit opt-in aggregate metrics. No IDs, cookies, form inputs,
   full URLs, IP storage by this script, or third-party analytics pixels.
   The only persisted browser state is the visitor's yes/no preference.
   A recorded page_view is a count, not a unique user/session. */
(function(){
  "use strict";
  const element=document.currentScript, endpoint=element?.dataset.endpoint;
  const pageList=new Set(["index.html","communities.html","college-guidance.html","graduate-planner.html",
    "career-development.html","innovation-consulting.html","creative-production.html","media-center.html",
    "giving-center.html","institute.html","academies-and-camps.html","xgens.html","schools.html",
    "about.html","playing-field.html","discovery/"]);
  if(!endpoint) return;
  let destination;
  try {destination=new URL(endpoint); } catch(_) {return;}
  // Local-only preview or explicitly configured first-party owner-operated HTTPS endpoint.
  if(destination.username||destination.password||destination.search||destination.hash||
     destination.pathname!=="/v1/event" || !(destination.protocol==="https:" ||
       (location.hostname==="127.0.0.1"&&destination.origin==="http://127.0.0.1:8790"))) return;
  function canonicalPage(path){return path==="/"||path==="/index.html"?"index.html":path==="/discovery/"||path==="/discovery/index.html"?"discovery/":path.slice(1);}
  const p=canonicalPage(location.pathname);
  if(!pageList.has(p))return;
  const campaignAllow=new Set(["summer-2027","architecture-of-discovery"]);
  const sourceAllow=new Set(["direct","internal","search","social","email","qr","referral"]);
  const params=new URLSearchParams(location.search);
  const campaign=campaignAllow.has(params.get("utm_campaign"))?params.get("utm_campaign"):"none";
  // Never transmit the referrer or arbitrary query strings.
  let source="direct";
  if(sourceAllow.has(params.get("utm_medium")))source=params.get("utm_medium");
  else if(document.referrer){
    try{
      const ref=new URL(document.referrer);
      if(ref.origin===location.origin)source="internal";
      else if(/(^|\.)(google\.com|bing\.com|duckduckgo\.com|search\.yahoo\.com)$/.test(ref.hostname))source="search";
      else if(/(^|\.)(facebook\.com|instagram\.com|linkedin\.com|youtube\.com|x\.com|twitter\.com)$/.test(ref.hostname))source="social";
      else source="referral";
    }catch(_){}
  }
  const key="digivations-aggregate-consent-v1";
  let consent=false, viewRecorded=false;
  try{consent=localStorage.getItem(key)==="yes";}catch(_){}
  if(navigator.globalPrivacyControl===true || navigator.doNotTrack==="1")consent=false;
  function transmit(event){
    if(!consent||navigator.globalPrivacyControl===true||navigator.doNotTrack==="1")return;
    fetch(destination.href,{method:"POST",mode:"cors",credentials:"omit",cache:"no-store",referrerPolicy:"no-referrer",
      headers:{"Content-Type":"application/json"},body:JSON.stringify({event,page:p,source,campaign}),keepalive:true}).catch(()=>{});
  }
  function recordView(){if(consent&&!viewRecorded){viewRecorded=true;transmit("page_view");}}
  function setConsent(yes){
    consent=yes && navigator.globalPrivacyControl!==true && navigator.doNotTrack!=="1";
    try{localStorage.setItem(key,consent?"yes":"no");}catch(_){}
    sync();recordView();
  }
  const section=document.createElement("section");
  section.setAttribute("aria-label","Traffic measurement preferences");
  const explanation=document.createElement("p");
  explanation.textContent="Optional website traffic measurement counts page visits and link clicks, not unique visitors or completed purchases. This feature sends no names, email addresses, visitor IDs or form contents; hosting providers may process network information to deliver requests. You can change your choice at any time.";
  const label=document.createElement("label"), box=document.createElement("input");
  box.type="checkbox"; label.append(box,document.createTextNode(" Allow optional aggregate traffic measurement"));
  const state=document.createElement("p");state.setAttribute("aria-live","polite");
  function sync(){box.checked=consent;box.disabled=navigator.globalPrivacyControl===true||navigator.doNotTrack==="1";state.textContent=consent?"Measurement on.":"Measurement off.";}
  box.addEventListener("change",()=>setConsent(box.checked));
  section.append(explanation,label,state);
  const footer=document.querySelector("footer .wrap")||document.querySelector("footer")||document.body;
  footer.append(section);sync();recordView();
  if(typeof window!=="undefined")window.addEventListener("storage",event=>{
    if(event.key===key){consent=event.newValue==="yes" && navigator.globalPrivacyControl!==true && navigator.doNotTrack!=="1";sync();recordView();}
  });
  document.addEventListener("click",event=>{
    if(!consent || !(event.target instanceof Element))return;
    const link=event.target.closest("a[href]");
    if(!link)return;
    const known=link.dataset.metricsEvent;
    if(new Set(["service_link_click","camp_registration_link_click","inquiry_link_click","media_link_click","giving_link_click","newsletter_link_click","payment_link_click"]).has(known))transmit(known);
    else if(link.protocol==="mailto:")transmit("inquiry_link_click");
    else if(link.protocol==="https:" && (link.hostname==="digivationsacademiesandcamps.org"||link.hostname==="www.digivationsacademiesandcamps.org") && link.pathname==="/" && /register/i.test(link.textContent||""))transmit("camp_registration_link_click");
    else if(link.origin===location.origin && pageList.has(canonicalPage(link.pathname)))transmit("service_link_click");
  });
})();
