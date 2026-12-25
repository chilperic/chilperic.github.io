// The start page as a world: the camera flies from the meadow into a leaf, a cell or an enzyme, and the visitor moves something there.
'use strict';
{
const $=s=>document.querySelector(s),box=$('#world'),svg=$('#w-svg'),names=$('#w-names'),card=$('#w-card'),bar=$('#w-bar');
const INK='#192c3a',f=n=>n.toFixed(2),LEAF=JSON.parse($('#w-data').textContent);
const calm=matchMedia('(prefers-reduced-motion: reduce)');
const S={},links=[...names.children];
links.forEach(a=>S[a.dataset.stop]={id:a.dataset.stop,x:+a.dataset.x,y:+a.dataset.y,r:+a.dataset.r,bar:+a.dataset.bar,href:a.getAttribute('href'),name:a.textContent});
const P=(d,c=INK,w=3,x='')=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const C=(x,y,r,fill,c=INK,w=2,x2='')=>`<circle cx="${f(x)}" cy="${f(y)}" r="${f(r)}" fill="${fill}" stroke="${c}" stroke-width="${w}" ${x2}/>`;
const inside=id=>svg.querySelector('#w-'+id+' g');

// ---------- what the visitor can move ----------
const bundle=(x,c,rings)=>{let s=C(x,0,12,'#cfe3f5','#005a9d',2.4);for(let k=0;k<8;k++){const a=k*Math.PI/4;s+=C(x+22*Math.cos(a),22*Math.sin(a),rings?8.4:6,rings?'#8cbfa9':'#eaf5ef','#1f6a57',1.8)}for(let k=0;k<12;k++){const a=k*Math.PI/6;s+=C(x+38*Math.cos(a),38*Math.sin(a),8.2,rings?'#d3e9de':'#a9cdbf','#1f6a57',1.6)}return s};
const DO={
 'fatty-acid':{ask:'How does the liver build fat, and what makes it stop?',say:'One enzyme adds two carbons at a time. Let it build.',lab:'Carbons in the chain',min:2,max:16,step:2,val:6,guess:'liver-lipids',more:'My doctoral work',
  draw(n){const g=n===16,X=i=>-86+i*(g?11.4:9.4),Y=i=>(i%2?-7:7)+(g?46:4);let s='';const ex=g?20:X(n-1)+22;
   s+=`<path d="M${ex-6} -34C${ex+34} -52 ${ex+58} -14 ${ex+46} 12C${ex+40} 40 ${ex+4} 42 ${ex-10} 24C${ex+10} 16 ${ex+16} 2 ${ex-2} -8C${ex-16} -16 ${ex-14} -28 ${ex-6} -34Z" transform="translate(${g?0:-4} ${g?-22:0})" fill="#f0b79f" stroke="#b13e06" stroke-width="3"/>`;
   s+=P('M'+Array.from({length:n},(_,i)=>f(X(i))+' '+f(Y(i))).join('L'),INK,3);for(let i=0;i<n;i++)s+=C(X(i),Y(i),4,(i>>1)%2?'#ffd54a':'#e58a5e',INK,1.4);return s},
  tell:n=>n===16?'Sixteen. The enzyme mostly lets go here. What tells it that this is enough?':`${n} carbons. It holds on.`},
 'tcell':{ask:'How can you count the divisions of a cell you cannot see?',say:'Give one cell a dye. At each division the two daughters share it.',lab:'Divisions',min:0,max:5,step:1,val:2,guess:'tcell-generations',more:'My work on T cells',
  draw(n){const N=2**n,R=[40,31,24,17.5,13.2,10][n];let s='';for(let i=0;i<N;i++){const a=i*2.39996+.4,d=N===1?0:N===2?34:76*Math.sqrt((i+.5)/N),x=d*Math.cos(N===2?i*Math.PI:a),y=d*Math.sin(N===2?i*Math.PI:a);s+=C(x,y,R,`rgba(130,46,136,${f(.92*Math.pow(.62,n)+.05)})`,'#822e88',2)+C(x-R*.12,y+R*.08,R*.42,'rgba(255,255,255,.55)','#822e88',1.3)}return s},
  tell:n=>n===0?'One cell, full of dye.':`${2**n} cells, each with 1/${2**n} of the dye. The glow counts for me. But what if some of them died?`},
 'leaf-model':{ask:'When does a leaf profit from being C₄?',say:'Two ways to build a leaf. Warm the air and see which one takes up more carbon.',lab:'Air temperature, °C',min:5,max:45,step:1,val:12,guess:'leaf',more:'My leaf model',
  draw(t){const k=LEAF.x.indexOf(t),a=LEAF.c3[k],b=LEAF.c4[k],T=(x,s)=>`<text x="${x}" y="76" text-anchor="middle" font-size="19" font-family="Caveat,cursive" font-weight="700" fill="${INK}">${s}</text>`,air=(x,v)=>{let s='';const n=Math.max(0,Math.round(v/3));for(let i=0;i<n;i++){const u=(i+.5)/n*Math.PI*2;s+=C(x+(i%2?51:57)*Math.cos(u)*.8,(i%2?51:57)*Math.sin(u)*.98-4,2.5,'#192c3a',INK,0)}return s};
   return `<g transform="translate(0 -6)">${bundle(-45,1,0)}${bundle(45,1,1)}</g><g transform="translate(0 -4)">${air(-45,a)}${air(45,b)}</g>`+T(-42,'C₃')+T(42,'C₄')+(a>b?P('M-56 84H-28','#b13e06',3.5):P('M28 84H56','#b13e06',3.5))},
  tell(t){const k=LEAF.x.indexOf(t),a=LEAF.c3[k],b=LEAF.c4[k];return `At ${t} °C the ${a>b?'C₃':'C₄'} leaf takes up more: ${f(Math.max(a,b)).slice(0,-1)} against ${f(Math.min(a,b)).slice(0,-1)} µmol per m² and second. Computed with my model.`}},
 'plant-logic':{ask:'Which traits help a plant when water, nitrogen and cool air run short?',say:'A plant cannot walk to the river. Take the water away.',lab:'Water in the soil, %',min:0,max:100,step:5,val:70,more:'What I work on now',
  draw(){},tell:w=>w>55?'Plenty. Almost any plant does well.':w>20?'Less. Now it matters what the plant spent on roots.':'Dry. Which plant would you have chosen in spring? This is still open.'},
 'fokolab':{ask:'Can anyone question a model without installing anything?',say:'Yes, in FokoLab. Change one number, and the model answers.',lab:'Food for the foxes’ prey',min:0,max:100,step:1,val:30,more:'About FokoLab',open:1,
  draw(){},tell:v=>v<38?'Hares and foxes settle down.':v<58?'They hesitate. Near a border, everything takes longer.':'Now they chase each other for ever. Did you expect that from more food?'}};

// hares and foxes: Rosenzweig–MacArthur, so that more food can turn rest into a cycle
function foxes(v){const K=1.4+v/100*3.2,h=.02;let x=.9,y=.5,A='',B='';for(let i=0;i<=6000;i++){if(i%20===0){const X=8+i/6000*304;A+=(i?'L':'M')+f(X)+' '+f(128-x*26);B+=(i?'L':'M')+f(X)+' '+f(128-y*52)}const g=(a,b)=>[a*(1-a/K)-1.6*a*b/(1+a),b*(1.1*a/(1+a)-.55)],k1=g(x,y),k2=g(x+h*k1[0]/2,y+h*k1[1]/2);x+=h*k2[0];y+=h*k2[1]}
 return `<svg viewBox="0 0 320 150" role="img" aria-label="Hares and foxes over time">${P('M8 4V134H314',INK,1.8)}${P(A,'#1f6a57',3)}${P(B,'#b13e06',3)}<text x="312" y="149" text-anchor="end" font-size="14" fill="${INK}">time</text></svg><p class="w-key"><i style="background:#1f6a57"></i>hares <i style="background:#b13e06"></i>foxes</p>`}

// ---------- water that climbs through the plant ----------
let water=70;const ROOT=[[960,690],[1020,740],[1075,770],[1130,735],[1190,690]],drops=Array.from({length:22},(_,i)=>({r:ROOT[i%5],o:i/22}));
const wet=$('#w-drops');wet.innerHTML=drops.map(()=>'<circle r="4" fill="#2f7fb5" stroke="#fcfdfe" stroke-width="1"/>').join('');
const rise=c=>drops.forEach((d,i)=>{const u=(c*(.35+water/150)+d.o)%1,e=wet.children[i],on=i<drops.length*water/100,k=Math.min(1,u/.45),v=Math.max(0,(u-.45)/.55),x=u<.45?d.r[0]+(1075-d.r[0])*k*k:1075+7*Math.sin(v*7),y=u<.45?d.r[1]+(566-d.r[1])*k:566-330*v;e.setAttribute('cx',f(x));e.setAttribute('cy',f(y));e.style.opacity=on?Math.min(1,(1-u)*6):0});
function thirst(w){water=w;const u=Math.max(0,1-w/55);const p=$('#w-plant');p.style.transform=`translate(1075px,560px) skewX(${f(-9*u)}deg) scale(1,${f(1-.13*u)}) translate(-1075px,-560px)`;p.style.filter=u?`sepia(${f(.75*u)}) saturate(${f(1-.25*u)})`:''}

// ---------- camera ----------
let cam,at=null,fly=0,was='';
const size=()=>[box.clientWidth,box.clientHeight],narrow=()=>box.clientWidth<760;
function look(id){const [w,h]=size();
 if(!id){const n=narrow(),b=n?[430,50,820,740]:[190,22,1240,775],k=n?Math.min(w/b[2],h/b[3]):Math.max(w/1600,Math.min(w/b[2],h/b[3]));return{x:b[0]+b[2]/2,y:n?795-h/2/k:b[1]+b[3]/2,k,b:1}}
 const s=S[id],n=narrow(),aw=n?w:w-430,ah=n?h*.47:h,k=.47*Math.min(aw,ah)/s.r*(s.r>50?.98:.94);return{x:s.x+(w/2-aw/2)/k,y:s.y+(h/2-ah/2)/k,k,b:s.bar||.1}}
function put(){const [w,h]=size();svg.setAttribute('viewBox',`${cam.x-w/2/cam.k} ${cam.y-h/2/cam.k} ${w/cam.k} ${h/cam.k}`);
 const u=Math.floor(Math.log10(cam.b)*3+.5),m=10**Math.floor(u/3)*[1,2,5][((u%3)+3)%3],t=m>=.995?[m,'m']:m>=.0095?[m*100,'cm']:m>=.00095?[m*1e3,'mm']:m>=.95e-6?[m*1e6,'µm']:[m*1e9,'nm'];bar.lastChild.textContent=Math.round(t[0])+' '+t[1]}
function go(to,done){const my=++fly;if(!cam||calm.matches){cam=to;put();done();return}
 const a=cam,t0=performance.now(),far=Math.abs(Math.log(to.k/a.k)),T=Math.min(2600,700+far*420);
 (function step(now){if(my!==fly)return;const u=Math.min(1,Math.max(0,(now-t0)/T)),e=u*u*(3-2*u),k=Math.exp(Math.log(a.k)+Math.log(to.k/a.k)*e),g=Math.abs(to.k/a.k-1)<1e-4?e:(1/k-1/a.k)/(1/to.k-1/a.k);
  cam={k,x:a.x+(to.x-a.x)*g,y:a.y+(to.y-a.y)*g,b:Math.exp(Math.log(a.b)+Math.log(to.b/a.b)*e)};put();if(u<1)requestAnimationFrame(step);else{cam=to;put();done()}})(t0)}
function tags(){const [w,h]=size(),B=links.map(a=>{const s=S[a.dataset.stop];return{a,W:a.offsetWidth,H:a.offsetHeight,x:(s.x-cam.x)*cam.k+w/2,y:(s.y-cam.y)*cam.k+h/2,s}});
 const off={'fatty-acid':[-1,.45],tcell:[-1,-.4],'leaf-model':[-.25,-1.25],fokolab:[0,1.6],'plant-logic':[.35,3.1]};
 if(narrow())Object.assign(off,{tcell:[.12,-3],'fatty-acid':[1,.3]});
 B.forEach(b=>{const o=off[b.s.id];b.x+=o[0]*(b.W/2+24*Math.max(.7,cam.k));b.y+=o[1]*(b.s.r>50?46*cam.k+14:24)});
 for(let r=0;r<60;r++){let m=0;for(const p of B)for(const q of B)if(p!==q){const ox=(p.W+q.W)/2+6-Math.abs(p.x-q.x),oy=(p.H+q.H)/2+4-Math.abs(p.y-q.y);if(ox>0&&oy>0){m=1;const s=(p.y<q.y?-1:1)*oy/3;p.y+=s;q.y-=s}}for(const p of B){p.x=Math.max(p.W/2+4,Math.min(w-p.W/2-4,p.x));p.y=Math.max(p.H/2+4,Math.min(h-p.H/2-4,p.y))}if(!m)break}
 B.forEach(b=>b.a.style.transform=`translate(${f(b.x-b.W/2)}px,${f(b.y-b.H/2)}px)`)}

const ORDER=['plant-logic','leaf-model','tcell','fatty-acid','fokolab'];
function visit(id,back){const old=at;at=id;box.classList.toggle('in',!!id);was=size().join();if(id&&narrow())box.scrollIntoView({block:'start',behavior:calm.matches?'auto':'smooth'});card.hidden=true;names.classList.add('off');bar.hidden=false;if(old==='plant-logic')thirst(70);
 if(id&&S[id].r<50)inside(id).innerHTML=DO[id].draw(DO[id].val);
 const arrive=()=>{if(at!==id)return;if(!id){bar.hidden=true;names.classList.remove('off');tags();if(old&&back)links.find(a=>a.dataset.stop===old).focus({preventScroll:true});return}open(id)};
 // from one lens to another the way leads over the meadow
 if(old&&id&&!calm.matches)go(look(null),()=>{if(at===id)go(look(id),arrive)});else go(look(id),arrive);
 const hash=id?'#'+id:location.pathname;if((location.hash.slice(1)||null)!==(id||null))history.pushState(null,'',hash)}
function open(id){const d=DO[id],s=S[id],next=ORDER[(ORDER.indexOf(id)+1)%5];
 card.innerHTML=`<h2 id="w-ask">${d.ask}</h2><p>${d.say}</p><div id="w-plot"></div><label>${d.lab}: <output id="w-v"></output><input id="w-u" type="range" min="${d.min}" max="${d.max}" step="${d.step}" value="${d.val}"></label><p id="w-tell" aria-live="polite"></p><p class="w-go"><a href="${s.href}">${d.more}</a>${d.open?`<a href="${box.dataset.foko}">Open FokoLab</a>`:d.guess?`<a href="${box.dataset.foko}#${d.guess}">Guess first, then see</a>`:''}</p><div class="w-turn"><button type="button" data-do="out">Step back</button><button type="button" data-do="${next}">Next: ${S[next].name}</button></div>`;
 const u=$('#w-u'),show=()=>{const v=+u.value;$('#w-v').textContent=v;$('#w-tell').textContent=d.tell(v);if(s.r<50)inside(id).innerHTML=d.draw(v);else if(id==='plant-logic')thirst(v);else $('#w-plot').innerHTML=foxes(v)};
 u.oninput=show;show();card.hidden=false;card.scrollTop=0;card.focus({preventScroll:true})}
box.addEventListener('click',e=>{const b=e.target.closest('[data-do]'),a=e.target.closest('[data-stop]');
 if(b)return visit(b.dataset.do==='out'?null:b.dataset.do,b.dataset.do==='out');
 if(a&&!(e.metaKey||e.ctrlKey||e.shiftKey)){e.preventDefault();if(!at)visit(a.dataset.stop);else if(e.target.closest('#w-svg')&&a.dataset.stop!==at)visit(null,true);return}
 if(at&&e.target.closest('#w-svg'))visit(null,true)});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&at)visit(null,true)});
const wanted=()=>{const h=location.hash.slice(1);return S[h]?h:null};
addEventListener('popstate',()=>{if(wanted()!==at)visit(wanted(),true)});
new ResizeObserver(()=>{const s=size().join();if(s===was||!cam)return;was=s;fly++;cam=look(at);put();if(!at)tags();else if(card.hidden)open(at)}).observe(box);
box.classList.add('live');links.forEach(a=>{a.setAttribute('role','button')});
let clock=0,last=0,seen=true;new IntersectionObserver(e=>seen=e[0].isIntersecting).observe(box);
function tick(now){if(last&&seen&&!document.hidden)clock+=Math.min(60,now-last)/9000;last=now;if(seen&&(!at||at==='plant-logic'))rise(clock);if(!calm.matches)requestAnimationFrame(tick)}
rise(.3);if(!calm.matches)requestAnimationFrame(tick);
Object.keys(DO).forEach(id=>{if(S[id].r<50)inside(id).innerHTML=DO[id].draw(DO[id].val)});
cam=look(null);put();bar.hidden=true;tags();document.fonts&&document.fonts.ready.then(()=>{if(!at)tags()});if(wanted())visit(wanted());
}
