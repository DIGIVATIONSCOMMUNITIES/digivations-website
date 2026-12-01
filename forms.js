/* DIGIVATIONS website forms.
   To have enquiries delivered automatically (no visitor email program needed):
   1. Go to https://web3forms.com, enter Dr.Steve@DIGIVATIONSXGENS.org, and copy the access key they email you.
   2. Paste it between the quotes below and save (commit) this file. That is the only change needed. */
var DIGI_FORM_KEY = "fd1e4bd1-ca7a-4016-bbb2-2c0b0d17cbbc";
var DIGI_TO = "Dr.Steve@DIGIVATIONSXGENS.org";

(function(){
  var LABELS = {name:"Name",role:"Role",organisation:"Organisation",email:"Email",location:"Location",interest:"Interested in",message:"Message",
    q1:"What they do now",q2:"Next 90 days",q3:"Something difficult finished",q4:"What they bring to a cohort",format:"Preferred format",
    scholarship:"Scholarship requested",research:"May share anonymised results",source:"Heard about us",adult:"Confirmed 18 or older"};
  function block(form, title){
    var d = new FormData(form), seen = {}, order = [];
    d.forEach(function(v, k){
      if (k === "botcheck") return;
      v = String(v).replace(/\r?\n/g, " ").trim();
      if (v === "on") v = "yes";
      if (!(k in seen)) { seen[k] = []; order.push(k); }
      if (v) seen[k].push(v);
    });
    var lines = ["=== DIGIVATIONS ENQUIRY ===", "Form: " + title, "Date: " + new Date().toISOString().slice(0, 10)];
    order.forEach(function(k){ if (seen[k].length) lines.push((LABELS[k] || k) + ": " + seen[k].join("; ")); });
    lines.push("=== END ===");
    return {text: lines.join("\n"), data: d};
  }
  function wire(form){
    var title = form.getAttribute("data-digi-form") || "Website enquiry";
    var out = form.querySelector("[data-digi-status]");
    form.addEventListener("submit", function(e){
      e.preventDefault();
      if (form.botcheck && form.botcheck.checked) return;
      var b = block(form, title), d = b.data, who = d.get("name") || "", org = d.get("organisation") || "";
      var subject = "DIGIVATIONS website: " + title + (who ? " from " + who : "") + (org ? " (" + org + ")" : "");
      function mail(){
        window.location.href = "mailto:" + DIGI_TO + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(b.text);
        if (out) out.textContent = "Your email program should open with your message ready to send. If nothing opens, please email " + DIGI_TO + ".";
      }
      if (!DIGI_FORM_KEY) { mail(); return; }
      var btn = form.querySelector("button[type=submit]");
      if (btn) btn.disabled = true;
      if (out) out.textContent = "Sending…";
      fetch("https://api.web3forms.com/submit", {
        method: "POST",
        headers: {"Content-Type": "application/json", "Accept": "application/json"},
        body: JSON.stringify({access_key: DIGI_FORM_KEY, subject: subject, from_name: "DIGIVATIONS website", replyto: d.get("email") || "", message: b.text})
      }).then(function(r){ return r.json(); }).then(function(j){
        if (!j || !j.success) throw new Error("not sent");
        form.reset();
        if (out) out.textContent = "Thank you. Your message has been received, and we will be in touch soon.";
      }).catch(function(){
        if (btn) btn.disabled = false;
        mail();
      });
    });
  }
  document.querySelectorAll("form[data-digi-form]").forEach(wire);
})();
