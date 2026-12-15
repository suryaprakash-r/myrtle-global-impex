document.addEventListener("DOMContentLoaded",()=>{
  const year=document.getElementById("year");
  if(year) year.textContent=new Date().getFullYear();
  const backtop=document.getElementById("backtop");
  if(backtop){
    window.addEventListener("scroll",()=>backtop.classList.toggle("show",window.scrollY>450));
    backtop.addEventListener("click",()=>window.scrollTo({top:0,behavior:"smooth"}));
  }
  document.querySelectorAll(".navbar-nav .nav-link").forEach(link=>{
    link.addEventListener("click",()=>{
      const nav=document.getElementById("mainNav");
      if(nav && window.innerWidth<992 && nav.classList.contains("show")){
        bootstrap.Collapse.getOrCreateInstance(nav).hide();
      }
    });
  });
  const form=document.getElementById("enquiryForm");
  const feedback=document.getElementById("formFeedback");
  if(form && feedback){
    form.addEventListener("submit",async event=>{
      event.preventDefault();
      if(!form.reportValidity()) return;
      const button=form.querySelector('button[type="submit"]');
      const original=button ? button.innerHTML : "";
      if(button){button.disabled=true;button.textContent="Submitting...";}
      feedback.hidden=true;
      feedback.classList.remove("is-error");
      try{
        const response=await fetch(form.action,{
          method:"POST",body:new FormData(form),
          headers:{"X-Requested-With":"XMLHttpRequest","Accept":"application/json"},
          credentials:"same-origin"
        });
        const result=await response.json();
        if(!response.ok || !result.ok) throw new Error(result.message || "Please try again.");
        feedback.innerHTML='<span class="feedback-mark" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m5 12.5 4.2 4.2L19 7"/></svg></span><span class="feedback-copy"><strong>Enquiry received successfully</strong><span></span></span>';
        feedback.querySelector(".feedback-copy span").textContent=result.message || "Thank you for contacting Myrtle Global Impex. Our team will be in touch.";
        feedback.hidden=false;
        form.reset();
        feedback.scrollIntoView({behavior:"smooth",block:"nearest"});
      }catch(error){
        feedback.classList.add("is-error");
        feedback.innerHTML='<span class="feedback-mark" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 8v5m0 4h.01"/><circle cx="12" cy="12" r="9"/></svg></span><span class="feedback-copy"><strong>We couldn\'t send your enquiry</strong><span></span></span>';
        feedback.querySelector(".feedback-copy span").textContent=error.message;
        feedback.hidden=false;
      }finally{
        if(button){button.disabled=false;button.innerHTML=original;}
      }
    });
  }
});
