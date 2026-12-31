/* DIGIVATIONS visit totals. Sends one page name, one kind of source and one action, such as "homeschool, search, view".
   No cookie, visitor number, name, form entry or full address is read or sent. The only thing kept in this browser is a
   visitor's choice not to be counted. A visit is a page opened, not a person. Pages where children take part do not load this. */
(function(){
  "use strict";
  const to="https://knowledgedomains.digivationsacademies.org/count", key="digivations-do-not-count";
  if(!/^(www\.)?digivationsacademies\.org$/.test(location.hostname))return;
  const pages=["index","communities","college-guidance","graduate-planner","career-development","innovation-consulting","creative-production","media-center","giving-center","institute","academies-and-camps","summer-stem-arts-ithaca","xgens","schools","homeschool","about","playing-field","online-courses","resource-store","discovery"];
  const name=path=>path.replace(/^\//,"").replace(/\/?(index)?(\.html)?$/,"")||"index";
  const page=location.pathname==="/"?"index":name(location.pathname).replace(/\.html$/,"");
  if(!pages.includes(page))return;
  let source="direct";
  const medium=new URLSearchParams(location.search).get("utm_medium");
  if(["search","social","email","qr","referral"].includes(medium))source=medium;
  else if(document.referrer){
    try{
      const h=new URL(document.referrer).hostname.toLowerCase();
      source=/^(www\.)?digivationsacademies\.org$/.test(h)?"internal"
        :/(^|\.)(mail\.google|mail\.yahoo|outlook\.(live|office)|substack)\.com$/.test(h)?"email"
        :/(^|\.)(google\.[a-z.]{2,6}|bing\.com|duckduckgo\.com|ecosia\.org|search\.(yahoo|brave)\.com)$/.test(h)?"search"
        :/(^|\.)(facebook|instagram|linkedin|youtube|x|twitter|pinterest|tiktok|reddit|threads)\.(com|net)$|^(t\.co|lnkd\.in|youtu\.be)$/.test(h)?"social":"referral";
    }catch(_){}
  }
  let off=false;
  try{off=localStorage.getItem(key)==="yes";}catch(_){}
  const refused=navigator.globalPrivacyControl===true||navigator.doNotTrack==="1";
  function send(event){
    if(off||refused||navigator.webdriver)return;
    fetch(to,{method:"POST",mode:"no-cors",credentials:"include",cache:"no-store",referrerPolicy:"no-referrer",keepalive:true,body:JSON.stringify({page,source,event})}).catch(()=>{});
  }
  const note=document.createElement("p"), words=document.createElement("span"), choice=document.createElement("button");
  note.setAttribute("aria-live","polite");
  choice.type="button";choice.style.cssText="background:none;border:0;padding:6px 0;font:inherit;color:inherit;text-decoration:underline;cursor:pointer;text-align:left";
  function show(){
    words.textContent=refused?"Your browser asks not to be tracked, so your visits are not counted. ":off?"Your visits on this device are not counted. ":"We count page visits to improve this site. The count uses no cookies, keeps no names and does not follow you around the web, and we never sell or share it. ";
    choice.textContent=off?"Count my visits again":"Prefer not to be counted? Tap here.";choice.hidden=refused;
  }
  choice.addEventListener("click",()=>{off=!off;try{off?localStorage.setItem(key,"yes"):localStorage.removeItem(key);}catch(_){}show();});
  note.append(words,choice);show();
  (document.querySelector("footer .wrap")||document.querySelector("footer")||document.body).append(note);
  send("view");
  document.addEventListener("click",e=>{
    const link=e.target instanceof Element&&e.target.closest("a[href]");
    if(!link)return;
    const known={camp_registration_link_click:"camp",inquiry_link_click:"inquiry",giving_link_click:"giving",newsletter_link_click:"newsletter",payment_link_click:"payment"}[link.dataset.metricsEvent];
    if(known)send(known);
    else if(link.protocol==="mailto:")send("inquiry");
    else if(link.hostname==="knowledgedomains.digivationsacademies.org")send("store");
    else if(/^(www\.)?digivationsacademiesandcamps\.org$/.test(link.hostname)&&/register/i.test(link.textContent||""))send("camp");
  });
})();
