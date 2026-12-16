{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
// header turns solid after the hero; floating call button appears
const top=$('.top'),fab=$('.fab'),solidAlways=document.body.dataset.solid==='1';
const onScroll=()=>{const y=scrollY;top.classList.toggle('solid',solidAlways||y>60);fab&&fab.classList.toggle('show',y>500)};
addEventListener('scroll',onScroll,{passive:true});onScroll();
$('.menu')?.addEventListener('click',()=>{$('nav').classList.toggle('open');top.classList.add('solid')});
// buy/sell tabs
$$('.tabs button').forEach(b=>b.addEventListener('click',()=>{$$('.tabs button').forEach(x=>x.setAttribute('aria-selected',x===b));$$('.pane').forEach(p=>p.hidden=p.id!==b.dataset.pane)}));
// reveal + count-up
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
// Temporary hero video: skip it for reduced motion or data saver, so the photo shows instead.
{const v=document.querySelector('.hero-video');const save=navigator.connection&&navigator.connection.saveData;if(v&&(reduce||save)){v.pause();v.remove();}}
const countUp=el=>{const end=+el.dataset.count,suf=el.dataset.suffix||'';if(reduce){el.textContent=end+suf;return}let t0;const step=t=>{t0??=t;const k=Math.min(1,(t-t0)/1200);el.textContent=Math.round(end*(1-Math.pow(1-k,3)))+suf;if(k<1)requestAnimationFrame(step)};requestAnimationFrame(step)};
const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;e.target.classList.add('in');$$('[data-count]',e.target).forEach(countUp);io.unobserve(e.target)}),{threshold:.15});
$$('.reveal').forEach(el=>io.observe(el));
// stories carousel
const track=$('.track');if(track){const go=d=>{const w=track.firstElementChild.getBoundingClientRect().width+20;track.scrollBy({left:d*w,behavior:reduce?'auto':'smooth'})};
$('.prev').addEventListener('click',()=>go(-1));$('.next').addEventListener('click',()=>go(1));
track.addEventListener('keydown',e=>{if(e.key==='ArrowRight')go(1);if(e.key==='ArrowLeft')go(-1)})}
// town finder
const towns=$('.towns'),count=$('.count');
$$('.chips .chip').forEach(c=>c.addEventListener('click',()=>{c.setAttribute('aria-pressed',c.getAttribute('aria-pressed')!=='true');
 const on=$$('.chips .chip[aria-pressed=true]').map(x=>x.dataset.tag);towns.classList.toggle('filtering',on.length>0);let n=0;
 $$('a',towns).forEach(a=>{const tags=a.dataset.tags.split(' ');const hit=on.length&&on.every(t=>tags.includes(t));a.classList.toggle('hit',!!hit);if(hit)n++});
 count.textContent=on.length?(n?`${n} ${n===1?'town fits':'towns fit'}. Tap one to see homes for sale.`:'No single town has all of those. Try fewer, or ask Josh.'):''}));
// payment estimator
const f=$('#calc');if(f){const money=v=>'$'+Math.round(v).toLocaleString('en-US');
 const run=()=>{const P=+f.price.value||0,dp=+f.down.value/100,r=(+f.rate.value||0)/100/12,n=(+f.term.value)*12,ins=+f.ins.value||0;
  $('#downOut').textContent=f.down.value+'% · '+money(P*dp);
  const L=P*(1-dp);const pi=r?L*r/(1-Math.pow(1+r,-n)):L/n;const tax=P*0.0055/12;const pmi=dp<.2?L*0.005/12:0;const tot=pi+tax+ins+pmi;
  $('#total').innerHTML=money(tot)+' <small>/ month</small>';
  const parts=[['Principal & interest',pi,'#142C72'],['Property tax',tax,'#4a6bd1'],['Insurance',ins,'#09B526'],['Mortgage insurance',pmi,'#9aa6c7']];
  $('.bar').innerHTML=parts.map(p=>`<i style="width:${tot?p[1]/tot*100:0}%;background:${p[2]}"></i>`).join('');
  $('.legend').innerHTML=parts.filter(p=>p[1]>0).map(p=>`<li style="--c:${p[2]}"><span>${p[0]}</span><b>${money(p[1])}</b></li>`).join('');
  try{localStorage.setItem('gwj-calc',JSON.stringify({p:f.price.value,d:f.down.value,r:f.rate.value,t:f.term.value,i:f.ins.value}))}catch(e){}};
 try{const s=JSON.parse(localStorage.getItem('gwj-calc'));if(s){f.price.value=s.p;f.down.value=s.d;f.rate.value=s.r;f.term.value=s.t;f.ins.value=s.i}}catch(e){}
 f.addEventListener('input',run);run()}
// contact form: interest chips + friendly send
const form=$('form.c');if(form){$$('.seg .chip',form).forEach(c=>c.addEventListener('click',()=>{$$('.seg .chip',form).forEach(x=>x.setAttribute('aria-pressed',x===c));form.interest.value=c.textContent;
 form.message.placeholder={'Buy a home':'Where are you hoping to live, and when?','Sell my home':'What\'s the address, and when are you thinking of selling?','Buy and sell':'Tell me a little about both moves.','Ask a question':'Ask away.'}[c.textContent]||''}));
 if(form.dataset.preview)form.addEventListener('submit',e=>{e.preventDefault();form.innerHTML='<div class="sent"><b>Thanks! That would go straight to Josh.</b><p>This is a preview, so nothing was sent.</p></div>'})}
}
