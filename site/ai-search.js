// "Ask about Upstate homes" AI helper. Sends one question to /api/ask and shows the answer.
// Nothing is stored in the browser or on the site.
(()=>{
const form=document.getElementById('askForm');if(!form)return;
const q=form.querySelector('input[name=question]'),btn=form.querySelector('button'),out=document.getElementById('askOut');
const ans=out.querySelector('.ans'),srcWrap=out.querySelector('.srcs'),list=out.querySelector('ol');
const MSG={not_configured:"The AI helper isn't switched on yet. Call or text Josh at (864) 752-7547 and he'll answer you himself.",
 daily_limit:"The AI helper has answered all it can for today. Call or text Josh at (864) 752-7547, or try again tomorrow.",
 slow_down:"That's a lot of questions in a short time. Give it a few minutes, or call or text Josh at (864) 752-7547.",
 too_short:"Type a little more about what you're looking for.",
 failed:"Sorry, the AI helper couldn't answer that just now. Try again, or call or text Josh at (864) 752-7547.",
 refused:"The AI helper can't help with that one. Josh can: call or text (864) 752-7547."};
document.querySelectorAll('.ask-eg').forEach(b=>b.addEventListener('click',()=>{q.value=b.textContent;form.requestSubmit()}));
const done=()=>{btn.disabled=false;btn.textContent='Ask'};
form.addEventListener('submit',async e=>{
 e.preventDefault();const question=q.value.trim();if(question.length<3){q.focus();return}
 btn.disabled=true;btn.textContent='Searching…';out.hidden=false;srcWrap.hidden=true;list.textContent='';
 ans.className='ans wait';ans.textContent='Looking that up. This can take up to half a minute…';
 let text='';
 try{
  const r=await fetch('/api/ask',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({question,website:form.website.value})});
  if(!r.ok||!r.body){let k='failed';try{k=(await r.json()).error||k}catch{}ans.className='ans';ans.textContent=MSG[k]||MSG.failed;return done()}
  const rd=r.body.getReader(),dec=new TextDecoder();let buf='';
  for(;;){const {value,done:end}=await rd.read();if(end)break;buf+=dec.decode(value,{stream:true});
   let i;while((i=buf.indexOf('\n'))>=0){const line=buf.slice(0,i);buf=buf.slice(i+1);if(!line)continue;let ev;try{ev=JSON.parse(line)}catch{continue}
    if(ev.t==='text'){text+=ev.v;ans.className='ans';ans.textContent=text}
    else if(ev.t==='sources'&&ev.v.length){ev.v.forEach(s=>{const li=document.createElement('li'),a=document.createElement('a');a.href=s.url;a.textContent=s.title;a.target='_blank';a.rel='noopener nofollow';li.append(a);list.append(li)});srcWrap.hidden=false}
    else if(ev.t==='error'){ans.className='ans';ans.textContent=(text?text+'\n\n':'')+(MSG[ev.v]||MSG.failed)}}}
  if(!text&&ans.classList.contains('wait')){ans.className='ans';ans.textContent=MSG.failed}
 }catch{ans.className='ans';ans.textContent=MSG.failed}
 done();
});
})();
