(()=>{const d=document,w=window,RM=w.matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,r=d)=>r.querySelector(s),$$=(s,r=d)=>[...r.querySelectorAll(s)];
// intro (home, once per session)
const intro=$('.intro');
if(intro){let seen=false;try{seen=sessionStorage.getItem('ftIntro')}catch(e){}
 const done=()=>{intro.classList.add('done');setTimeout(()=>intro.remove(),700)};
 if(seen||RM){intro.remove()}else{try{sessionStorage.setItem('ftIntro',1)}catch(e){}setTimeout(done,1900);intro.addEventListener('click',done);d.addEventListener('keydown',e=>{if(e.key==='Escape')done()},{once:true})}}
// header / progress / parallax vars
const hdr=$('.hdr'),prog=$('.prog'),mbar=$('.mbar');
const giants=$$('.giant');
function onScroll(){const y=w.scrollY,H=d.documentElement.scrollHeight-innerHeight;
 hdr&&hdr.classList.toggle('scr',y>40);prog&&prog.style.setProperty('--sp',H>0?(y/H).toFixed(4):0);
 mbar&&mbar.classList.toggle('show',y>innerHeight*.5);
 if(!RM){d.documentElement.style.setProperty('--hp',Math.min(1,y/innerHeight).toFixed(3));
  giants.forEach(g=>{const r=g.parentElement.getBoundingClientRect();const p=1-(r.bottom/(innerHeight+r.height));g.style.setProperty('--p',Math.max(0,Math.min(1,p)).toFixed(3))})}
 road();}
w.addEventListener('scroll',onScroll,{passive:true});w.addEventListener('resize',onScroll);
// burger
const bg=$('.burger');if(bg){bg.addEventListener('click',()=>{const o=d.body.classList.toggle('menu-open');bg.setAttribute('aria-expanded',o)});
 $$('.mmenu a').forEach(a=>a.addEventListener('click',()=>{d.body.classList.remove('menu-open');bg.setAttribute('aria-expanded',false)}));
 d.addEventListener('keydown',e=>{if(e.key==='Escape'&&d.body.classList.contains('menu-open')){d.body.classList.remove('menu-open');bg.setAttribute('aria-expanded',false);bg.focus()}})}
// split text
$$('.split').forEach(el=>{if(el.dataset.done)return;el.dataset.done=1;
 const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const f=d.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(t=>{if(!t)return;if(/^\s+$/.test(t)){f.appendChild(d.createTextNode(t));return}const s=d.createElement('span');s.className='w';const i=d.createElement('span');i.textContent=t;s.appendChild(i);f.appendChild(s)});c.replaceWith(f)}else if(c.nodeType===1&&!c.classList.contains('w'))walk(c)})};walk(el);
 $$('.w>span',el).forEach((s,i)=>s.style.transitionDelay=(i*.06)+'s')});
// reveals
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('shown');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('.rv,.split').forEach(e=>RM?e.classList.add('shown'):io.observe(e));
// live status (America/New_York) Mon-Sat 9:30-17:00
const OPEN=570,CLOSE=1020,DAYS=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
function nyNow(){const p=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short',hour:'numeric',minute:'numeric',hour12:false}).formatToParts(new Date());const g=t=>p.find(x=>x.type===t).value;const wd=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(g('weekday'));return{wd,m:(+g('hour')%24)*60+(+g('minute'))}}
function status(){const {wd,m}=nyNow();const open=wd>0&&m>=OPEN&&m<CLOSE;let txt;
 if(open)txt=`Open now · until 5 PM today`;else{let nd=wd,label;if(wd>0&&m<OPEN)label='today';else{nd=(wd+1)%7;if(nd===0)nd=1;label=(nd===(wd+1)%7)?'tomorrow':DAYS[nd]}txt=`Closed now · opens ${label} at 9:30 AM`}
 $$('.status').forEach(s=>{s.classList.toggle('open',open);s.classList.toggle('closed',!open);const t=$('.st',s);if(t)t.textContent=txt});
 $$('.hours tr').forEach(tr=>tr.classList.toggle('today',+tr.dataset.d===wd))}
status();setInterval(status,60000);
// rig selector
$$('.rigs').forEach(r=>{const tabs=$$('[role=tab]',r);const sel=t=>{tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;const p=d.getElementById(x.getAttribute('aria-controls'));p.classList.toggle('on',on);p.hidden=false;p.setAttribute('aria-hidden',!on);if(on){$$('img[loading=lazy]',p).forEach(i=>i.loading='eager')}})};
 tabs.forEach((t,i)=>{t.addEventListener('click',()=>sel(t));t.addEventListener('keydown',e=>{let k=null;if(e.key==='ArrowDown'||e.key==='ArrowRight')k=(i+1)%tabs.length;if(e.key==='ArrowUp'||e.key==='ArrowLeft')k=(i-1+tabs.length)%tabs.length;if(e.key==='Home')k=0;if(e.key==='End')k=tabs.length-1;if(k!==null){e.preventDefault();tabs[k].focus();sel(tabs[k])}})})});
// road timeline car
const tl=$('.roadtl');function road(){if(!tl)return;const r=tl.getBoundingClientRect();const car=$('.rcar',tl);const H=r.height-60;let p=(innerHeight*.55-r.top)/r.height;p=Math.max(0,Math.min(1,p));if(RM)p=1;tl.style.setProperty('--tp',p.toFixed(3));car.style.setProperty('--tpx',(p*H).toFixed(1)+'px');
 $$('.rstep',tl).forEach(s=>{const b=s.getBoundingClientRect();if(b.top<innerHeight*.62)s.classList.add('lit')})}
// consign list lit
const lio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('lit');lio.unobserve(e.target)}}),{rootMargin:'0px 0px -30% 0px'});$$('.ctl li').forEach(l=>RM?l.classList.add('lit'):lio.observe(l));
// odometers
const oio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){$$('.col',e.target).forEach((c,i)=>{const v=+c.dataset.v;setTimeout(()=>{$('span',c).style.transform=`translateY(-${v*1.1}em)`},i*140)});oio.unobserve(e.target)}}),{threshold:.3});
$$('.odo').forEach(o=>{$$('.col',o).forEach(c=>{const v=+c.dataset.v;const s=$('span',c);if(RM){s.style.transform=`translateY(-${v*1.1}em)`}});RM||oio.observe(o)});
// reviews carousel
$$('.revs').forEach(rv=>{const tr=$('.revtrack',rv),n=tr.children.length,dots=$$('.revdots button',rv);let i=0,t;const go=k=>{i=(k+n)%n;tr.style.transform=`translateX(-${i*100}%)`;dots.forEach((b,j)=>b.setAttribute('aria-current',j===i));[...tr.children].forEach((c,j)=>c.setAttribute('aria-hidden',j!==i))};
 const play=()=>{if(RM)return;clearInterval(t);t=setInterval(()=>go(i+1),7000)};dots.forEach((b,j)=>b.addEventListener('click',()=>{go(j);play()}));
 rv.addEventListener('mouseenter',()=>clearInterval(t));rv.addEventListener('mouseleave',play);rv.addEventListener('focusin',()=>clearInterval(t));rv.addEventListener('focusout',play);
 let sx=null;rv.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});rv.addEventListener('touchend',e=>{if(sx===null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40){go(i+(dx<0?1:-1));play()}sx=null});go(0);play()});
// tilt cards
if(!RM&&w.matchMedia('(hover:hover)').matches)$$('.tilt').forEach(c=>{c.addEventListener('mousemove',e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.transform=`perspective(800px) rotateY(${x*8}deg) rotateX(${-y*8}deg) translateY(-4px)`});c.addEventListener('mouseleave',()=>c.style.transform='')});
// magnetic buttons
if(!RM&&w.matchMedia('(hover:hover)').matches)$$('.mag').forEach(b=>{b.addEventListener('mousemove',e=>{const r=b.getBoundingClientRect();b.style.transform=`translate(${(e.clientX-r.left-r.width/2)*.18}px,${(e.clientY-r.top-r.height/2)*.25}px)`});b.addEventListener('mouseleave',()=>b.style.transform='')});
// gallery drag + nav
$$('.gal').forEach(g=>{let down=false,sx,sl,moved=false;g.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse')return;down=true;moved=false;sx=e.clientX;sl=g.scrollLeft});w.addEventListener('pointermove',e=>{if(!down)return;const dx=e.clientX-sx;if(Math.abs(dx)>5){moved=true;g.style.scrollSnapType='none'}g.scrollLeft=sl-dx});w.addEventListener('pointerup',()=>{if(down){down=false;g.style.scrollSnapType=''}});g.addEventListener('click',e=>{if(moved){e.stopPropagation();e.preventDefault();moved=false}},true);
 const nav=g.parentElement.querySelector('.galnav');if(nav){$('.p',nav).onclick=()=>g.scrollBy({left:-g.clientWidth*.8,behavior:'smooth'});$('.n',nav).onclick=()=>g.scrollBy({left:g.clientWidth*.8,behavior:'smooth'})}});
// lightbox
const lb=$('.tlb');if(lb){const im=$('img',lb),cap=$('figcaption',lb);let list=[],k=0,last;
 const show=()=>{const it=list[k];im.src=it.dataset.full;im.alt=it.dataset.alt||'';cap.textContent=it.dataset.cap||it.dataset.alt||''};
 const open=(it)=>{const scope=it.closest('[data-lbscope]')||d;list=$$('[data-full]',scope).filter(x=>x.offsetParent!==null);k=list.indexOf(it);last=it;show();lb.classList.add('on');lb.setAttribute('aria-hidden','false');$('.x',lb).focus()};
 const close=()=>{lb.classList.remove('on');lb.setAttribute('aria-hidden','true');last&&last.focus()};
 $$('[data-full]').forEach(it=>it.addEventListener('click',()=>open(it)));
 $('.x',lb).onclick=close;$('.pv',lb).onclick=()=>{k=(k-1+list.length)%list.length;show()};$('.nx',lb).onclick=()=>{k=(k+1)%list.length;show()};
 lb.addEventListener('click',e=>{if(e.target===lb)close()});
 d.addEventListener('keydown',e=>{if(!lb.classList.contains('on'))return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')$('.pv',lb).click();if(e.key==='ArrowRight')$('.nx',lb).click();if(e.key==='Tab'){const f=$$('button',lb);const i=f.indexOf(d.activeElement);e.preventDefault();f[(i+(e.shiftKey?-1:1)+f.length)%f.length].focus()}});
 let sx=null;lb.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});lb.addEventListener('touchend',e=>{if(sx===null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40)(dx<0?$('.nx',lb):$('.pv',lb)).click();sx=null})}
// hotspots
const hs=$$('.hsp');function fitHs(){hs.forEach(h=>{h.classList.remove('rev');const fr=h.closest('.hsfr').getBoundingClientRect();const r=h.getBoundingClientRect();const l=$('.hl',h);if(r.left+26+l.offsetWidth>fr.right-8)h.classList.add('rev')})}
hs.forEach(h=>{$('button',h).addEventListener('click',()=>{const o=h.classList.contains('open');hs.forEach(x=>x.classList.remove('open'));if(!o)h.classList.add('open')})});
fitHs();w.addEventListener('resize',fitHs);w.addEventListener('load',fitHs);
// CTA shimmer canvas (sun on water)
$$('.ctaband canvas').forEach(cv=>{const ctx=cv.getContext('2d');let W,H,vis=false,raf;const dpr=Math.min(2,w.devicePixelRatio||1);
 const size=()=>{W=cv.clientWidth;H=cv.clientHeight;cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0)};size();w.addEventListener('resize',()=>{size();draw(performance.now())});
 const lines=Array.from({length:46},(_,i)=>({y:i/46,ph:Math.random()*6.28,sp:.6+Math.random()*1.2}));
 function draw(t){ctx.clearRect(0,0,W,H);const hz=H*.62;ctx.globalCompositeOperation='lighter';
  lines.forEach(l=>{const y=hz+8+l.y*(H-hz);const k=(y-hz)/(H-hz);const half=(W*.08+k*W*.22)*(.6+.4*Math.sin(t/900*l.sp+l.ph));const a=(1-k)*.55;
   ctx.fillStyle=`rgba(255,${200+Math.round(30*(1-k))},140,${a.toFixed(3)})`;const off=Math.sin(t/1300+l.ph)*W*.02;ctx.fillRect(W/2-half+off,y,half*2,1.5+k*2.5)});ctx.globalCompositeOperation='source-over'}
 const loop=t=>{draw(t);if(vis)raf=requestAnimationFrame(loop)};
 if(RM){draw(0);return}new IntersectionObserver(es=>{vis=es[0].isIntersecting;cancelAnimationFrame(raf);if(vis)raf=requestAnimationFrame(loop)}).observe(cv)});
// consign form -> sms / mailto
const f=$('#consignForm');if(f){const PH=f.dataset.phone,EM=f.dataset.email;const body=()=>{const v=n=>(f.elements[n]&&f.elements[n].value.trim())||'';const lines=['Hi Fun Time! I\'d like to ask about consigning / selling my '+(v('kind')||'RV or boat')+'.',v('ymm')&&('Year/make/model: '+v('ymm')),v('len')&&('Length: '+v('len')),v('cond')&&('Condition / notes: '+v('cond')),v('name')&&('Name: '+v('name')),v('phone')&&('Call me back at: '+v('phone'))].filter(Boolean);return lines.join('\n')};
 const ios=/iPad|iPhone|iPod|Macintosh/.test(navigator.userAgent)&&'ontouchend' in d;
 $('#sendSms').addEventListener('click',e=>{e.preventDefault();if(!f.reportValidity())return;location.href='sms:'+PH+(ios?'&':'?')+'body='+encodeURIComponent(body())});
 const em=$('#sendMail');em&&em.addEventListener('click',e=>{e.preventDefault();if(!f.reportValidity())return;location.href='mailto:'+EM+'?subject='+encodeURIComponent('Consignment question: '+(f.elements.ymm.value||'my rig'))+'&body='+encodeURIComponent(body())})}
// demo pill
const dm=$('.demo');if(dm){try{if(sessionStorage.getItem('ftDemo'))dm.remove()}catch(e){}const b=$('button',dm);b&&b.addEventListener('click',()=>{dm.remove();try{sessionStorage.setItem('ftDemo',1)}catch(e){}})}
onScroll();
})();
