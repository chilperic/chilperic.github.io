// Draws the tree, moves the camera, opens the leaves.
'use strict';
{
const $=s=>document.querySelector(s),stage=$('#stage'),svg=$('#world'),labels=$('#labels'),card=$('#card'),crumbs=$('#crumbs');
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
let seed=7;const rnd=()=>((seed=(seed*16807)%2147483647)/2147483647),jit=a=>(rnd()-.5)*2*a;
const f=n=>n.toFixed(1),INK='#192c3a';

// ---------- shapes ----------
const CURVE={ // four control points, thickness at the start and at the end
 roots:[[500,815],[490,880],[430,905],[300,985],30,5],
 places:[[494,665],[400,645],[250,665],[60,465],20,4],
 hobbies:[[494,615],[390,540],[230,500],[105,265],20,4],
 maths:[[496,570],[440,460],[320,330],[248,95],19,4],
 society:[[500,500],[470,380],[420,170],[388,-55],19,4],
 vision:[[511,470],[525,350],[575,150],[628,-15],19,4],
 cells:[[504,560],[570,450],[710,325],[785,125],19,4],
 plants:[[505,612],[610,540],[770,480],[895,262],20,4],
 sharing:[[506,665],[620,645],[770,660],[945,465],20,4]};
// a wide window gets a wider crown
const SPREAD=stage.clientWidth>760?1.6:1,wideX=x=>500+(x-500)*SPREAD;
for(const k in CURVE)if(k!=='roots')CURVE[k]=CURVE[k].map((p,i)=>i<4?[wideX(p[0]),p[1]]:p);
// where the first leaf sits, and on which side
const FIRST={places:[.34,-1],hobbies:[.42,1],vision:[.34,1],society:[.3,-1],maths:[.4,-1],cells:[.5,1],plants:[.42,-1],sharing:[.36,1]};
const TINT={places:'#cfe3f1',hobbies:'#f6dfb4',vision:'#cde7ea',society:'#f0d3dc',maths:'#e3d2e8',cells:'#f3cfc0',plants:'#cbe5cf',sharing:'#f8eeb0',roots:'#e6d3b8'};
const DEEP={places:'#2f7fb5',hobbies:'#b9781c',vision:'#1f7f8c',society:'#a8456a',maths:'#8d4a94',cells:'#bd5528',plants:'#2f8a63',sharing:'#a58a12',roots:'#8a6234'};
const at=(c,t)=>{const u=1-t,k=[u*u*u,3*u*u*t,3*u*t*t,t*t*t];return[0,1].map(i=>k[0]*c[0][i]+k[1]*c[1][i]+k[2]*c[2][i]+k[3]*c[3][i])};
const dir=(c,t)=>{const a=at(c,Math.max(0,t-.01)),b=at(c,Math.min(1,t+.01)),l=Math.hypot(b[0]-a[0],b[1]-a[1])||1;return[(b[0]-a[0])/l,(b[1]-a[1])/l]};
const smooth=p=>{let d='M'+p[0].map(f);for(let i=1;i<p.length-1;i++)d+='Q'+p[i].map(f)+' '+f((p[i][0]+p[i+1][0])/2)+','+f((p[i][1]+p[i+1][1])/2);return d+'L'+p[p.length-1].map(f)};
function limb(c,w0,w1,n=18,wob=1.1){const L=[],R=[];for(let i=0;i<=n;i++){const t=i/n,p=at(c,t),d=dir(c,t),w=(w0+(w1-w0)*Math.pow(t,.8))/2;L.push([p[0]-d[1]*(w+jit(wob)),p[1]+d[0]*(w+jit(wob))]);R.push([p[0]+d[1]*(w+jit(wob)),p[1]-d[0]*(w+jit(wob))])}
 const a=smooth(L),b=smooth(R);return `<path d="${a}${smooth(R.reverse()).replace('M','L')}Z" fill="#e8d6ba"/><path d="${a}${b}" fill="none" stroke="${INK}" stroke-width="1.5" stroke-linecap="round"/>`}
const LEAF='M-40 1C-24 -27 14 -29 40 -2C20 25 -20 29 -40 1Z';
const small=(x,y,a,l,c)=>`<path transform="translate(${f(x)} ${f(y)}) rotate(${f(a)}) scale(${f(l)})" d="M0 0C2.4 -3.4 7 -3.4 10 0C7 3.2 2.6 3.2 0 0Z" fill="${c}" stroke="${INK}" stroke-width="${f(1/l*.7)}" stroke-opacity=".6"/>`;

// ---------- places of the leaves ----------
const byId={},perBranch=Object.fromEntries(BRANCHES.map(b=>[b.id,[]]));
LEAVES.forEach(l=>{byId[l.id]=l;l.kind='leaf';perBranch[l.on].push(l)});
const TAPS=[];{const R=perBranch.roots,n=R.length-1;R.forEach((l,i)=>{l.x=295+425*i/n;l.y=962+(i%2?18:-10);l.a=0;l.stem=null;const s=(l.x-500)/215;TAPS.push([[500+4*s,815],[500+20*s,885],[l.x-34*s,905],[l.x,l.y]])})}
for(const b of BRANCHES){if(b.id==='roots')continue;const L=perBranch[b.id],c=CURVE[b.id];
 L.forEach((l,i)=>{const last=i===L.length-1,[t0,s0]=FIRST[b.id],t=last?1:t0+(.94-t0)*i/(L.length-1),p=at(c,t),d=dir(c,t),s=i%2?-s0:s0,q=last?[d[0]*46,d[1]*46]:[-d[1]*s*52+d[0]*16,d[0]*s*52+d[1]*16];
  l.x=p[0]+q[0];l.y=p[1]+q[1];l.stem=[p,[p[0]+q[0]*.45,p[1]+q[1]*.45]];l.a=Math.atan2(q[1],q[0])*180/Math.PI;if(l.a>90)l.a-=180;if(l.a<-90)l.a+=180;l.a=Math.max(-40,Math.min(40,l.a))})}
MEETS.forEach(m=>{m.kind='meet';byId[m.id]=m;const p=at(CURVE[m.a],m.ta),q=at(CURVE[m.b],m.tb);m.c=[p,[p[0]+(q[0]-p[0])*.3,p[1]-34],[p[0]+(q[0]-p[0])*.7,q[1]-34],q];[m.x,m.y]=at(m.c,.5)});
BUD.kind='bud';byId.bud=BUD;BUD.x=556;BUD.y=722;
const order=STORY.map(id=>byId[id]);

// ---------- small things to try ----------
const P=(d,c=INK,w=2,x='')=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${x}/>`,T=(x,y,s,a='start')=>`<text x="${x}" y="${y}" text-anchor="${a}">${s}</text>`,D=(x,y,r,c)=>`<circle cx="${f(x)}" cy="${f(y)}" r="${r}" fill="${c}" stroke="${INK}" stroke-width="1.4"/>`;
const line=(g,n=90)=>{let d='';for(let i=0;i<=n;i++){const p=g(i/n);d+=(i?'L':'M')+f(p[0])+' '+f(p[1])}return d};
const lucky=k=>{let s=k*7919+13;for(let i=0;i<3;i++)s=(s*16807)%2147483647;return()=>((s=(s*16807)%2147483647)/2147483647)};
// one family of cells, fixed chances: 62 of 100 cells divide, the others die
const FAMILY=(()=>{const r=lucky(23);let g=[{p:null,y:100}],all=[g];for(let n=1;n<7;n++){const next=[];g.forEach((c,i)=>{c.divides=n===1||r()<.62;if(c.divides)next.push({p:i},{p:i})});next.forEach((c,i)=>c.y=100+(i-(next.length-1)/2)*Math.min(44,180/Math.max(1,next.length)));all.push(g=next)}return all})();
const FATES=Array.from({length:14},(_,k)=>{const r=lucky(k+3);let n=8,p=[8];for(let i=0;i<60;i++){let d=0;for(let j=0;j<n;j++){const u=r();d+=u<.075?1:u<.115?-1:0}n=Math.max(0,n+d);p.push(n)}return p});
const DIG=['31415926','27182818','14142135','57721566','16180339','69314718','20205690','91596559'];
// places with their true distances: longitude, latitude, name
const WEST=[[10.41,5.35,'Bandjoun'],[10.90,5.73,'Foumban'],[10.42,5.48,'Bafoussam'],[9.70,4.05,'Douala'],[11.52,3.87,'Yaoundé']],FAR=[[11,5,'Cameroon'],[-1.2,6.5,'Ghana'],[30,-2,'Rwanda'],[24.5,-30,'South Africa'],[6.8,51.2,'Düsseldorf']];
const way=(W,u,X,Y)=>{const k=Math.round(u*(W.length-1)),q=W.map(w=>[X(w[0]),Y(w[1])]);return P('M'+q.map(p=>p.map(f)).join('L'),'#a9bccb',4,'stroke-dasharray="3 6"')+(k?P('M'+q.slice(0,k+1).map(p=>p.map(f)).join('L'),'#b13e06',8):'')+q.map((p,i)=>D(p[0],p[1],i===k?19:9,i===k?'#ffef9f':i<k?'#f3b49b':'#fcfdfe')).join('')};
// drawings of the places, 320 by 210
const box=(x,y,w,h,c,r=0)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${c}" stroke="${INK}" stroke-width="1.6"/>`,area=(d,c,w=1.6)=>`<path d="${d}" fill="${c}" stroke="${INK}" stroke-width="${w}" stroke-linejoin="round"/>`,sky=c=>`<rect width="320" height="210" fill="${c}"/>`;
const hut=(x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})">${box(-26,-30,52,34,'#a98458')}${P('M-16 -28V2M-6 -28V3M5 -28V3M15 -28V2',INK,1)}${area('M-38 -26C-28 -44 -14 -78 0 -92C14 -78 28 -44 38 -26C20 -18 -20 -18 -38 -26Z','#8f7355',1.8)}${P('M-22 -30L-6 -74M-6 -26L0 -80M10 -26L5 -72M24 -30L10 -66',INK,1)}</g>`;
const tree=(x,y,s,c='#5fa777')=>`<g transform="translate(${x} ${y}) scale(${s})">${P('M0 0V-26',"#8a6234",4)}${area('M-20 -28C-26 -44 -8 -58 2 -52C18 -56 26 -38 18 -28C10 -20 -12 -20 -20 -28Z',c)}</g>`;
const palm=(x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})">${P('M0 0C4 -30 2 -50 10 -72','#8a6234',5)}${[-60,-28,0,28,62,120,-110].map(a=>`<path transform="translate(10 -72) rotate(${a})" d="M0 0C10 -16 26 -20 40 -8C26 -10 12 -6 0 0Z" fill="#5fa777" stroke="${INK}" stroke-width="1.3"/>`).join('')}</g>`;
const waves=(y,n,c)=>Array.from({length:n},(_,i)=>P(`M${14+(i*53)%280} ${y+(i*17)%44}q7 -5 14 0t14 0`,c,1.8)).join('');
const ART={
 bandjoun:()=>sky('#e6f1f7')+tree(110,96,.8)+tree(214,94,.7)+area('M0 98H320V210H0Z','#8fc09a')+area('M142 98H178L300 210H10Z','#d98a5e')+hut(118,112,.55)+hut(202,112,.55)+hut(82,132,.85)+hut(240,132,.85)+hut(32,172,1.3)+hut(290,172,1.3)+P('M150 112L120 200M170 112L196 200','#b13e06',1.2,'stroke-dasharray="4 8"'),
 foumban:()=>sky('#f6ecd8')+area('M0 168H320V210H0Z','#d9b48a')+box(60,78,200,92,'#c9825c')+box(128,50,64,120,'#d4906a')+area('M120 50L160 24L200 50Z','#8f5b43')+area('M52 78L76 58H128V78ZM192 78V58H244L268 78Z','#8f5b43')+[72,96,206,230].map(x=>area(`M${x} 168V134a9 9 0 0 1 18 0V168Z`,'#5b3a2d')+area(`M${x+2} 116V100a7 7 0 0 1 14 0V116Z`,'#5b3a2d')).join('')+area('M146 168V126a14 14 0 0 1 28 0V168Z','#5b3a2d')+area('M138 108V88a7 7 0 0 1 14 0V108ZM168 108V88a7 7 0 0 1 14 0V108Z','#5b3a2d')+tree(28,172,1)+tree(292,172,1.1),
 bafoussam:()=>sky('#e6f1f7')+area('M0 100C40 62 80 60 120 88C160 52 220 50 320 96V210H0Z','#a5cfab')+area('M0 132C60 104 120 112 170 124C230 106 280 112 320 128V210H0Z','#8fc09a')+area('M150 210L158 116H172L196 210Z','#d98a5e')+area('M0 158C90 140 230 140 320 162V182C230 160 90 160 0 180Z','#d98a5e')+[[44,150,'#f8d889'],[84,142,'#e58a5e'],[236,142,'#9cc7e0'],[278,152,'#f3b49b']].map(([x,y,c])=>P(`M${x} ${y}v32`,INK,2)+area(`M${x-22} ${y}q22 -24 44 0Z`,c)+box(x-15,y+22,30,11,'#e8d6ba')).join('')+tree(120,126,.6)+tree(212,126,.6),
 douala:()=>sky('#fbe9d3')+`<circle cx="244" cy="62" r="22" fill="#ffcf7a" stroke="${INK}" stroke-width="1.6"/>`+area('M0 96C60 84 120 92 320 88V130H0Z','#8fc09a')+area('M0 118H320V210H0Z','#9cc7e0')+box(-6,96,332,10,'#e8d6ba')+[20,76,132,188,244,300].map(x=>box(x-5,106,10,34,'#d8c3a0')).join('')+waves(150,12,'#fcfdfe')+area('M112 172H214L200 194H128Z','#b13e06')+box(128,156,18,16,'#f8d889')+box(148,156,18,16,'#9cc7e0')+box(168,156,18,16,'#cbe5cf')+area('M190 172V146H206V172Z','#fcfdfe')+palm(26,206,1),
 yaounde:()=>sky('#e6f1f7')+[[30,60],[80,46],[132,58],[186,42],[238,56],[288,48]].map(([x,y],i)=>area(`M${x-62} 150Q${x} ${2*y-150+44} ${x+62} 150Z`,i%2?'#a5cfab':'#8fc09a')).join('')+area('M0 140C80 122 230 122 320 142V210H0Z','#7db58c')+[[24,150],[52,158],[246,152],[276,160],[84,150]].map(([x,y],i)=>box(x,y,22,20,['#f8d889','#fcfdfe','#f3b49b'][i%3])+area(`M${x-4} ${y}l15 -11l15 11Z`,'#b13e06')).join('')+area('M128 196L160 62L192 196Z','#fcfdfe')+[0,1,2,3,4,5].map(i=>{const w=30-i*4.6,y=184-i*21;return P(`M${160-w} ${y}C${160-w/2} ${y+11} ${160+w/2} ${y+7} ${160+w-3} ${y-12}`,INK,3)}).join(''),
 ghana:()=>sky('#e6f1f7')+area('M176 96H320V74H306V84H292V74H278V84H264V74H250V84H236V74H222V84H208V74H176Z','#fcfdfe')+[190,216,242,268,294].map(x=>box(x,86,9,8,'#51626f')).join('')+area('M0 96H320V150H0Z','#7fb6d6')+area('M0 146C90 134 210 154 320 140V210H0Z','#f1dcae')+waves(102,7,'#fcfdfe')+[[34,150,'#b13e06','#f8d889'],[132,166,'#005a9d','#f3b49b'],[226,156,'#2f8a63','#ffef9f']].map(([x,y,c,d])=>area(`M${x-14} ${y}C${x+12} ${y+22} ${x+58} ${y+22} ${x+84} ${y-4}L${x+72} ${y+22}H${x+4}Z`,c)+P(`M${x+4} ${y+15}H${x+72}`,d,4)+P(`M${x+36} ${y+12}V${y-28}`,INK,2)+area(`M${x+36} ${y-28}l22 7l-22 8Z`,d)).join('')+palm(18,152,.95),
 rwanda:()=>sky('#eef3f1')+[['M0 92C50 48 90 50 130 84C170 40 230 42 320 88V210H0Z','#cfe3dc'],['M0 120C40 84 100 82 150 116C200 78 260 80 320 112V210H0Z','#a9d3b2'],['M0 152C70 104 130 112 180 146C230 118 280 120 320 144V210H0Z','#7db58c']].map(a=>area(...a)).join('')+[0,1,2,3].map(i=>P(`M${4+i*8} ${168+i*10}C80 ${128+i*14} 130 ${134+i*14} ${176+i*4} ${164+i*11}M${206+i*4} ${156+i*12}C240 ${138+i*14} 280 ${138+i*14} 316 ${156+i*12}`,'#2f8a63',2)).join('')+tree(62,146,.7)+tree(258,140,.7)+box(150,122,18,14,'#fcfdfe')+area('M146 122l13 -10l13 10Z','#b13e06'),
 south:()=>sky('#e6f1f7')+area('M0 142L38 118L70 62L92 56H226L246 66L276 116L320 140V160H0Z','#a7b6a5')+P('M92 58L98 108M126 58L122 118M160 58L164 112M196 58L190 116M222 60L230 106',INK,1.2)+area('M82 60C110 40 200 38 238 60C200 56 120 54 82 60Z','#fcfdfe')+area('M0 142C80 128 240 130 320 142V156H0Z','#8fc09a')+area('M0 154H160V210H0Z','#5d9fc6')+area('M160 154H320V210H160Z','#8ccbc9')+waves(166,10,'#fcfdfe')+[70,110,150,190,230].map((x,i)=>box(x,136+(i%2)*4,14,12,['#fcfdfe','#f8d889','#f3b49b'][i%3])).join(''),
 rhine:()=>sky('#eaf3f8')+box(226,40,8,104,'#d8dee3')+area('M212 48L218 34H242L248 48L238 58H222Z','#fcfdfe')+P('M230 34V12',INK,2.4)+[[20,40],[56,28],[86,46],[262,38],[290,26]].map(([x,h],i)=>box(x,144-h,26,h,['#f3cfc0','#fcfdfe','#f8eeb0'][i%3])).join('')+area('M0 142H320V210H0Z','#9cc7e0')+P('M0 128H320',INK,5)+P('M132 128V56M132 60L52 128M132 78L84 128M132 60L200 128M132 78L176 128',INK,1.8)+waves(154,11,'#fcfdfe'),
 field:()=>sky('#eaf3f8')+area('M0 156H320V210H0Z','#b98a5c')+[40,120,200,280].map((x,i)=>P(`M${x} 166C${x+3} 120 ${x-3} 80 ${x} 40`,'#2f8a63',5)+[[140,1],[118,-1],[96,1],[74,-1]].map(([y,s])=>area(`M${x} ${y}C${x+s*14} ${y-28} ${x+s*34} ${y-22} ${x+s*42} ${y-2}C${x+s*28} ${y-12} ${x+s*14} ${y-8} ${x} ${y}Z`,'#8fc09a')).join('')+area(`M${x+2} 108C${x+16} 100 ${x+16} 74 ${x+10} 66C${x} 72 ${x-2} 96 ${x+2} 108Z`,'#f8d889')+P(`M${x} 40l-8 -14M${x} 40v-18M${x} 40l8 -14`,'#b9781c',2.4)).join('')+[80,160,240].map(x=>P(`M${x} 170C${x-14} 150 ${x+14} 136 ${x} 118`,'#2f8a63',2.4)+[[-12,150],[12,138],[-8,124]].map(([d,y])=>area(`M${x} ${y}q${d} -14 ${d*1.8} 0q${-d*.8} 10 ${-d*1.8} 0Z`,'#5fa777')).join('')+P(`M${x+8} 146q8 10 2 20`,'#b13e06',4)).join(''),
 talk:()=>sky('#fbf6e6')+box(70,16,180,96,'#fcfdfe',6)+P('M88 98V30M88 98H234')+P('M90 92C130 88 140 40 230 36','#b13e06',3.4)+[[40,1.05],[100,.95],[160,1.05],[220,.95],[280,1.05]].map(([x,s],i)=>`<g transform="translate(${x} 176) scale(${s})">${area('M-28 40C-28 8 28 8 28 40Z',['#cfe3f1','#f3cfc0','#cbe5cf','#f8eeb0','#e3d2e8'][i])}${D(0,-8,17,['#6b4630','#e6c3a5','#8a5a3c','#d9ab86','#5b3a2d'][i])}</g>`).join('')};
const PICS=[['bandjoun','foumban','bafoussam','douala','yaounde'],['bandjoun','ghana','rwanda','south','rhine']];
const stop=(W,u)=>{const k=Math.round(u*(W.length-1));return ART[PICS[W===WEST?0:1][k]]()+`<g class="tag">${box(8,180,W[k][2].length*8.4+20,24,'#fcfdfe',8)}${T(18,197,W[k][2])}</g>`};
const inset=(k,s)=>`<g class="map" transform="translate(${f(314-320*k)} 6) scale(${k})"><rect x="40" width="280" height="196" rx="18" fill="#fcfdfe" stroke="${INK}" stroke-width="4"/>${s}</g>`;
const PLAY={
 west:[0,u=>stop(WEST,u)+inset(.4,way(WEST,u,v=>70+(v-9.7)*84,v=>172-(v-3.87)*84))],
 far:[0,u=>{const Y=v=>126-v*2.15;return stop(FAR,u)+inset(.36,way(FAR,u,v=>90+v*2.15,Y))}],
 field:[0,()=>ART.field()],
 talk:[0,()=>ART.talk()],
 why:[.5,u=>{const n=1+Math.round(u*4),L=['The model is right.','Why? It fits the data.','Who chose the data?','Who decides what counts as a fit?','What can any model know?'];let s=area('M0 0H320V18C240 26 90 12 0 22Z','#cbe5cf');for(let i=0;i<n;i++)s+=box(12+i*17,28+i*35,i>2?232:200,28,['#fcfdfe','#fbeef2','#f5dfe6','#f0d3dc','#e9bccb'][i],8)+T(22+i*17,47+i*35,L[i]);return s}],
 trust:[.4,u=>{const n=1+Math.round(u*7),H=2*n,k=9;return P('M60 180H290')+box(84,180-3*k,66,3*k,'#f3b49b')+box(196,180-H*k,66,H*k,'#cbe5cf')+T(117,200,'always take','middle')+T(229,200,'help in kind','middle')+T(117,174-3*k,'3','middle')+T(229,174-H*k,H,'middle')+T(12,22,n===1?'We meet once.':`We meet ${n} times.`)}],
 vote:[0,u=>{const k=Math.round(u*2),N=['the park','the school','the road'],C=['#cbe5cf','#cfe3f1','#f8d889'],V=[[0,1,2],[1,2,0],[2,0,1]],p=[[0,1,2],[1,2,0],[2,0,1]][k];let s='';V.forEach((v,i)=>{s+=D(24+i*104,20,10,'#8a5a3c');v.forEach((w,j)=>s+=box(40+i*104,6+j*21,64,18,C[w],5)+`<text x="${72+i*104}" y="${20+j*21}" text-anchor="middle" style="font-size:13px">${N[w].slice(4)}</text>`)});return s+P('M10 80H310',INK,1,'stroke-dasharray="3 6"')+T(12,108,`First ${N[p[0]]} against ${N[p[1]]}: 2 to 1.`)+T(12,134,`Then ${N[p[0]]} against ${N[p[2]]}: 1 to 2.`)+box(12,150,296,40,C[p[2]],10)+T(160,176,`${N[p[2]][0].toUpperCase()+N[p[2]].slice(1)} wins.`.replace('T','T'),'middle')}],
 thales:[.35,u=>{const a=Math.PI*(.06+.88*u),x=160+90*Math.cos(a),y=120-90*Math.sin(a),e=Math.atan2(120-y,70-x),g=Math.atan2(120-y,250-x),q=v=>[x+13*Math.cos(v),y+13*Math.sin(v)],m=[x+13*(Math.cos(e)+Math.cos(g)),y+13*(Math.sin(e)+Math.sin(g))];return`<circle cx="160" cy="120" r="90" fill="#cfe3f1" fill-opacity=".5" stroke="${INK}" stroke-width="2"/>`+P(`M70 120L250 120L${f(x)} ${f(y)}Z`,'#005a9d',3)+P(`M${q(e).map(f)}L${m.map(f)}L${q(g).map(f)}`,'#b13e06',2)+D(x,y,6,'#ffef9f')}],
 fates:[.35,u=>{const n=1+Math.round(u*13),X=i=>30+i*4.4,Y=v=>186-Math.min(178,v*1.75);return P('M30 10V186H304')+FATES.slice(0,n).map(p=>P('M'+p.map((v,i)=>f(X(i))+' '+f(Y(v))).join('L'),'#8a6234',1.7,'opacity=".6"')).join('')+P(line(t=>[30+264*t,Y(8*Math.pow(1.035,60*t))]),'#b13e06',3.4)+T(40,26,'the law')+P('M84 20h18','#b13e06',3.4)+T(300,204,'time','end')}],
 cantor:[.4,u=>{const k=Math.round(u*8);let s='';DIG.forEach((r,i)=>[...r].forEach((c,j)=>{if(i===j&&i<k)s+=`<rect x="${61+j*25}" y="${5+i*19}" width="22" height="19" rx="6" fill="#ffef9f" stroke="${INK}"/>`;s+=T(72+j*25,20+i*19,c,'middle')}));s+=P('M56 162H266',INK,1.6);for(let j=0;j<8;j++)s+=j<k?`<g fill="#b13e06">${T(72+j*25,184,DIG[j][j]==='5'?'4':'5','middle')}</g>`:T(72+j*25,184,'.','middle');return s+T(160,203,k===8?'This number is not in the list.':'the new number','middle')}],
 goedel:[.25,u=>{const n=Math.round(u*6),r=34+n*7.5,a=-.7+n*.45,x=160+(r+13)*1.35*Math.cos(a),y=98+(r+13)*Math.sin(a)*.95;return`<ellipse cx="160" cy="98" rx="148" ry="94" fill="#e3d2e8" fill-opacity=".55" stroke="${INK}" stroke-width="2"/><ellipse cx="160" cy="98" rx="${f(r*1.35)}" ry="${f(r*.95)}" fill="#fcfdfe" stroke="${INK}" stroke-width="2"/>`+T(160,103,'can be proved','middle')+T(160,24,'is true','middle')+D(x,y,7,'#ffd54a')}],
 stop:[.3,u=>{const g=t=>1-Math.exp(-4.2*t)-.62*t,b=Math.log(4.2/.62)/4.2,X=t=>30+270*t,Y=v=>168-200*v;return P('M30 10V168H304')+P(line(t=>[X(t),Y(g(t))]),'#8d4a94',3.4)+P(`M${f(X(b))} ${f(Y(g(b)))}V168`,INK,1.6,'stroke-dasharray="3 6"')+D(X(u),Y(g(u)),8,'#ffef9f')+T(40,24,'what it is worth')+T(300,188,'time spent thinking','end')+T(X(u),Y(g(u))-14,Math.abs(u-b)<.05?'stop here':u<b?'':'too long','middle')}],
 family:[.65,u=>{const n=Math.round(u*6),X=i=>22+i*46;let s='',c='';for(let i=0;i<=n;i++)FAMILY[i].forEach(o=>{if(i){const q=FAMILY[i-1][o.p];s+=P(`M${X(i-1)} ${f(q.y)}C${X(i)-22} ${f(q.y)} ${X(i)-24} ${f(o.y)} ${X(i)} ${f(o.y)}`,'#bd5528',1.6)}const dead=i<n&&!o.divides;c+=D(X(i),o.y,dead?4:6.5,dead?'#fcfdfe':'#f3b49b')});return s+c+T(300,200,FAMILY[n].length+(FAMILY[n].length===1?' cell':' cells'),'end')}],
 chain:[.3,u=>{const n=2+2*Math.round(u*7),X=i=>26+i*16.5,Y=i=>i%2?88:112,free=n===16;let s='';if(!free)s+=`<path d="M${f(X(n)-6)} 60q34 -14 44 24t-22 58q-34 6 -30 -18t4 -30z" fill="#f3cfc0" stroke="${INK}" stroke-width="1.8"/>`;s+=P('M'+Array.from({length:n},(_,i)=>f(X(i))+' '+Y(i)).join('L'),INK,2.4);for(let i=0;i<n;i++)s+=D(X(i),Y(i),5.5,(i>>1)%2?'#f8d889':'#e58a5e');return s+T(160,176,n+' carbons'+(free?'. The enzyme lets go.':''),'middle')}],
 swing:[.2,u=>{const r=u-.45;let a=.35,ph=0,d='';for(let i=0;i<=520;i++){a+=.02*(6*r*a-3.2*a*a*a);ph+=.085;d+=(i?'L':'M')+f(26+i*.53)+' '+f(98-90*a*Math.cos(ph))}return P('M26 10V186H304')+P('M26 98H304',INK,1,'stroke-dasharray="3 6"')+P(d,'#bd5528',3)+T(300,204,'time','end')+T(300,24,r<0?'calm':'rhythm','end')}],
 pore:[.3,u=>{const o=4+26*u;let s=`<path d="M100 98C108 40 212 40 220 98C212 156 108 156 100 98Z" fill="#cbe5cf" stroke="${INK}" stroke-width="2"/><ellipse cx="160" cy="98" rx="42" ry="${f(o)}" fill="#fcfdfe" stroke="${INK}" stroke-width="2"/>`;const k=1+Math.round(4*u);for(let i=0;i<k;i++){const x=160+(i-(k-1)/2)*15;s+=P(`M${f(x-5)} 16V${f(94-o)}m-4 -7l4 7l4 -7`,'#2f8a63',2.4)+P(`M${f(x+5)} ${f(104+o*.4)}V180m-4 -7l4 7l4 -7`,'#2f7fb5',2.4)}return s+T(236,34,'carbon in')+T(236,172,'water out')}],
 dry:[.2,u=>{const w=1-u,b=70*u,top=[160+b*.5,34+b*.35];let s=`<path d="M10 132H310V196H10Z" fill="#f1e4cf"/><path d="M10 ${f(196-60*w)}H310V196H10Z" fill="#cfe3f1"/>`+P('M10 132H310')+P(`M160 132C160 100 160 70 ${top.map(f)}`,'#2f8a63',4)+P('M160 132C150 150 130 160 118 186M160 132C166 156 164 170 162 192M160 132C172 150 190 158 204 182','#8a6234',2.2);[[100,-1],[76,1],[52,-1]].forEach(([y,k])=>{const x=160+(132-y)/98*b*.3,l=54*k;s+=`<path d="M${f(x)} ${y}Q${f(x+l*.5)} ${f(y-26*w+4)} ${f(x+l*(.72+.28*w))} ${f(y-10*w+34*u)}Q${f(x+l*.45)} ${f(y+8*w+16*u)} ${f(x)} ${y}Z" fill="${u>.75?'#e6d9a0':'#cbe5cf'}" stroke="${INK}" stroke-width="1.8"/>`});return s+T(304,152,u<.35?'wet soil':u<.75?'drying':'dry soil','end')}],
 hours:[1,u=>{let s='';const n=Math.round(200*u);for(let i=0;i<n;i++){const g=Math.floor(i/5),x=20+(g%10)*29,y=16+Math.floor(g/10)*44,k=i%5;s+=k<4?P(`M${x+k*5} ${y}l${(i*7%3)-1} 28`,INK,1.8):P(`M${x-4} ${y+22}L${x+20} ${y+5}`,'#b13e06',1.8)}return s+T(300,200,n+(n===1?' hour':' hours'),'end')}],
 scales:[0,u=>{const N=[['a molecule','#f3cfc0'],['a cell','#f6dfb4'],['a leaf','#cbe5cf'],['a person','#cfe3f1'],['a society','#e3d2e8'],['the living Earth','#cde7ea']],z=u*5;let s='<defs><clipPath id="pz"><rect width="320" height="196"/></clipPath></defs><g clip-path="url(#pz)">';for(let i=5;i>=0;i--){const R=84*Math.pow(2.6,i-z);if(R<4||R>900)continue;s+=`<circle cx="160" cy="98" r="${f(R)}" fill="${N[i][1]}" stroke="${INK}" stroke-width="2"/>`}const k=Math.round(z);return s+'</g>'+T(160,104,N[k][0],'middle')}],
 swarm:[.05,u=>{const r=lucky(5),n=46,B=Array.from({length:n},()=>({x:24+r()*272,y:16+r()*160,a:r()*6.283}));for(let k=0;k<40;k++){const A=B.map(b=>{let c=0,d=0;for(const o of B)if(Math.hypot(o.x-b.x,o.y-b.y)<75){c+=Math.cos(o.a);d+=Math.sin(o.a)}const m=Math.atan2(d,c),e=Math.atan2(Math.sin(m-b.a),Math.cos(m-b.a));return b.a+u*e+(1-u)*(r()-.5)*2.4});B.forEach((b,i)=>b.a=A[i])}return B.map(b=>`<path transform="translate(${f(b.x)} ${f(b.y)}) rotate(${f(b.a*57.3)})" d="M9 0L-6 5L-2 0L-6 -5Z" fill="#cde7ea" stroke="${INK}" stroke-width="1.4" stroke-linejoin="round"/>`).join('')}],
 opposites:[.4,u=>{let x=1.9,y=1,A=[],B=[];for(let i=0;i<=900;i++){if(i%6===0){A.push([26+i*.31,182-46*x]);B.push([26+i*.31,182-46*y])}const h=.02,dx=v=>v[0]*(1-v[1]),dy=v=>v[1]*(v[0]-1),m=[x+h/2*dx([x,y]),y+h/2*dy([x,y])];x+=h*dx(m);y+=h*dy(m)}const k=Math.max(2,Math.round(u*150)+1),L=(P0)=>'M'+P0.slice(0,k).map(p=>p.map(f)).join('L'),a=A[k-1],b=B[k-1];return P('M26 10V186H308')+P(L(A),'#1f7f8c',3)+P(L(B),'#b13e06',3)+D(a[0],a[1],6,'#cde7ea')+D(b[0],b[1],6,'#f3b49b')+T(300,204,'time','end')}],
 sides:[.3,u=>{const a=u*Math.PI/2,c=Math.cos(a),n=Math.sin(a),R=34,H=68,h=H*c,ry=R*n;return`<path d="M${108-R} ${f(98-h/2)}V${f(98+h/2)}A${R} ${f(ry)} 0 0 0 ${108+R} ${f(98+h/2)}V${f(98-h/2)}Z" fill="#cde7ea" stroke="${INK}" stroke-width="2"/><ellipse cx="108" cy="${f(98-h/2)}" rx="${R}" ry="${f(ry)}" fill="#e8f5f6" stroke="${INK}" stroke-width="2"/><path d="M${246-R} ${f(98-h/2)}V${f(98+h/2)}A${R} ${f(ry)} 0 0 0 ${246+R} ${f(98+h/2)}V${f(98-h/2)}A${R} ${f(ry)} 0 0 0 ${246-R} ${f(98-h/2)}Z" fill="#51626f"/>`+T(108,190,'the thing','middle')+T(246,190,u<.04?'I say: a square':u>.96?'I say: a circle':'its shadow','middle')}],
 table:[.15,u=>{const n=1+Math.round(u*8);let s=`<ellipse cx="160" cy="100" rx="82" ry="44" fill="#e8d6ba" stroke="${INK}" stroke-width="2.4"/>`;for(let i=0;i<9;i++){const a=-Math.PI/2+i*4*Math.PI*2/9,x=160+118*Math.cos(a),y=98+74*Math.sin(a);s+=i<n?D(x,y,13,['#cfe3f1','#f3cfc0','#cbe5cf','#f8eeb0','#e3d2e8'][i%5])+P(`M${f(x-5)} ${f(y+3)}q5 5 10 0`,INK,1.6):`<circle cx="${f(x)}" cy="${f(y)}" r="13" fill="none" stroke="#51626f" stroke-width="1.4" stroke-dasharray="3 5"/>`}return s+T(160,105,n===1?'I decide':n===9?'we decide':'who is missing?','middle')}],
 open:[.35,u=>{const n=1+Math.round(u*6);let s='';for(let i=0;i<n;i++){const k=Math.pow(.72,i),x=50+168*(1-k)*1.45,y=150-22*(1-k);s+=`<g transform="translate(${f(x)} ${f(y)}) scale(${f(k*1.25)})">${P('M-22 -72C-22 -104 26 -106 24 -74C22 -52 0 -52 0 -26','#1f7f8c',7)}<circle cy="-4" r="5.5" fill="#1f7f8c"/></g>`}return s}],
 cup:[.25,u=>{const m=u*40,W=v=>22+62*Math.exp(-.055*v),X=v=>30+v*6.8,Y=v=>186-(v-15)*2.35;return`<rect x="30" y="${f(Y(65))}" width="272" height="${f(Y(55)-Y(65))}" fill="#ffef9f"/>`+P('M30 10V186H304')+P(line(q=>[X(40*q),Y(W(40*q))]),'#b9781c',3.4)+D(X(m),Y(W(m)),8,'#f6dfb4')+T(300,Y(60)+6,'just right','end')+T(300,204,'minutes','end')+T(X(m)+14,Y(W(m))-10,W(m)>65?'too hot':W(m)>=55?'now!':'too late')}],
 salt:[.2,u=>{const g=v=>Math.exp(-Math.pow((v-.42)/.2,2)),X=v=>30+v*272,Y=v=>180-v*140;return P('M30 10V186H304')+P(line(v=>[X(v),Y(g(v))]),'#b9781c',3.4)+D(X(u),Y(g(u)),8,'#f6dfb4')+T(300,204,'salt','end')+T(40,24,'taste')+T(X(u),Y(g(u))-14,u<.3?'something is missing':u<.55?'stop here':'too late',u>.7?'end':u<.2?'start':'middle')}],
 grip:[.3,u=>{const X=v=>30+v*272,left=v=>.2+.8*Math.exp(-1.9*v),Y=v=>186-v*165,b=.42,end=Math.log(.8/(b-.2))/1.9;return P('M30 10V186H304')+P(`M30 ${f(Y(b))}H302`,INK,2,'stroke-dasharray="5 6"')+P(line(v=>[X(v),Y(left(v))]),'#b9781c',3.4)+D(X(u),Y(left(u)),8,u>end?'#f3b49b':'#f6dfb4')+T(300,Y(b)-8,'what my weight asks','end')+T(300,204,'time','end')+T(X(u)+4,Y(left(u))-14,u>end?'I let go':'what is left',u>.6?'end':'start')}],
 steps:[.2,u=>{const n=Math.round(u*5),p=[[24,150],[120,70],[200,130],[298,40]];let q=p;const r=lucky(9);for(let k=0;k<n;k++){const o=[q[0]];for(let i=0;i<q.length-1;i++){const a=q[i],b=q[i+1],s=(r()<.5?-1:1)*(.2+.12*r());o.push([(a[0]+b[0])/2-(b[1]-a[1])*s,(a[1]+b[1])/2+(b[0]-a[0])*s],b)}q=o}let d=0;for(let i=1;i<q.length;i++)d+=Math.hypot(q[i][0]-q[i-1][0],q[i][1]-q[i-1][1]);return P('M'+q.map(v=>v.map(f).join(' ')).join('L'),'#2f8a63',n>3?2:3)+D(24,150,6,'#f6dfb4')+D(298,40,6,'#f3b49b')+T(160,202,(q.length-1)+' steps, '+(d/33).toFixed(1)+' km','middle')}],
 pace:[.35,u=>{const S=v=>3.9+v*2.6,H=v=>200/(S(v)-3.6),X=v=>40+v*262,Y=m=>184-Math.min(170,m*.25);return P('M40 10V186H304')+P(line(v=>[X(v),Y(H(v))]),'#b9781c',3.4)+D(X(u),Y(H(u)),8,'#f6dfb4')+T(48,24,'')+T(300,204,'speed','end')+T(u>.6?X(u):X(u)+16,Y(H(u))-14,H(u)>=90?'it lasts '+Math.round(H(u)/60)+' minutes':'it lasts '+Math.round(H(u))+' seconds',u>.6?'end':'start')}],
 book:[0,()=>`<path d="M160 50C130 30 80 28 40 40V160C80 148 130 150 160 170C190 150 240 148 280 160V40C240 28 190 30 160 50Z" fill="#fcfdfe" stroke="${INK}" stroke-width="2.4" stroke-linejoin="round"/>`+P('M160 50V170')+P('M60 66q36 -6 78 8M60 86q36 -6 78 8M60 106q36 -6 78 8M60 126q30 -5 50 2','#51626f',1.8)+P('M184 140V70M184 140H262','#192c3a',2)+P('M186 134C206 130 214 88 258 84','#b13e06',3)]};

// one small picture for each leaf that has no place of its own
const S=(d,c='none',w=1.9)=>`<path d="${d}" fill="${c}" stroke="${INK}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`,O=(x,y,r,c='#fcfdfe',w=1.9)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" stroke="${INK}" stroke-width="${w}"/>`;
const RED='#e58a5e',YEL='#ffef9f',GRN='#8fc09a',BLU='#9cc7e0',W='#fcfdfe';
const ICON={
 coffee:S('M-11 -3H8V5Q8 13 -1.500 13Q-11 13 -11 5Z',W)+S('M8 0Q15 0 14 5Q13 9 7 8')+S('M-5 -7q-3 -3 0 -6M2 -7q-3 -3 0 -6'),
 cooking:S('M-13 -2H13V7Q13 12 8 12H-8Q-13 12 -13 7Z',RED)+S('M-17 0H-13M13 0H17M-13 -5H13M0 -5V-9'),
 ring:S('M-7 -16V-4M7 -16V-4')+O(-7,3,6.5,YEL)+O(7,3,6.5,YEL),
 trail:S('M-18 11L-6 -11L1 1L6 -6L17 11Z',GRN)+S('M-10 -4L-6 -11L-2 -4L-5 -6Z',W,1.4),
 run:O(0,2,11)+S('M0 2L5 -4M0 -9V-14M-4 -14H4M8 -7L11 -10'),
 geometry:O(0,0,13)+S('M-13 0H13L-4 -12.400Z',BLU),
 chance:`<g transform="rotate(-12)">${S('M-10 -10H10V10H-10Z',W)}${[[-5,-5],[5,5],[0,0],[5,-5],[-5,5]].map(p=>`<circle cx="${p[0]}" cy="${p[1]}" r="1.9" fill="${INK}"/>`).join('')}</g>`,
 cantor:S('M0 0C5 -10 16 -9 16 0C16 9 5 10 0 0C-5 -10 -16 -9 -16 0C-16 9 -5 10 0 0Z','none',3),
 goedel:O(-3,1,11)+O(14,-7,3.4,RED)+S('M-8 1L-4 5L3 -4'),
 stopping:S('M-5 -12H5L12 -5V5L5 12H-5L-12 5V-5Z',RED)+S('M-6 0H6','none',3.4),
 philosophy:S('M-14 -12H14V7H1L-6 14V7H-14Z',W)+S('M-4 -5C-4 -10 5 -10 4.500 -5C4 -2 0 -2 0 1','none',2.4)+`<circle cy="4.200" r="1.500" fill="${INK}"/>`,
 opposites:S('M-11 -3A11 11 0 0 1 9 -7M9 -7l0 -6M9 -7l-6 0','none',2.6)+`<g transform="rotate(180)">${S('M-11 -3A11 11 0 0 1 9 -7M9 -7l0 -6M9 -7l-6 0','none',2.6).replace(INK,'#b13e06')}</g>`,
 vote:S('M-12 -1H12V13H-12Z',BLU)+S('M-6 -1V-13H5V-1Z',W)+S('M-3 -8l2 3l4 -6M-8 -1H8'),
 trust:O(-5,0,9,'none',2.6)+O(5,0,9,'none',2.6).replace(INK,'#b13e06')+S('M-1.500 -8.200A9 9 0 0 1 3.900 1.500','none',2.6),
 table:`<ellipse rx="10" ry="6" fill="#e8d6ba" stroke="${INK}" stroke-width="1.900"/>`+[[-14,-5],[0,-12],[14,-5],[-10,9],[10,9]].map((p,i)=>O(p[0],p[1],3.4,[RED,BLU,GRN,YEL,'#e3d2e8'][i],1.5)).join(''),
 scales:O(0,0,14,BLU)+O(0,3,9.5,GRN)+O(0,6,5,YEL),
 together:[[-10,-5],[1,-9],[11,-2],[-3,2],[7,8],[-13,8]].map(([x,y])=>S(`M${x-5} ${y-3}Q${x-2} ${y-4} ${x} ${y}Q${x+2} ${y-4} ${x+5} ${y-3}`,'none',2)).join(''),
 sides:S('M-8 -8V8A8 3.500 0 0 0 8 8V-8',BLU)+`<ellipse cy="-8" rx="8" ry="3.500" fill="${W}" stroke="${INK}" stroke-width="1.900"/>`,
 open:S('M-8 -13H8V13H-8Z',YEL)+S('M-8 -13L2 -9V16L-8 13Z',RED)+`<circle cx="-1" cy="3" r="1.300" fill="${INK}"/>`,
 dividing:S('M0 -5C5 -14 17 -10 16 0C17 10 5 14 0 5C-5 14 -17 10 -16 0C-17 -10 -5 -14 0 -5Z',W)+O(-8,0,3.4,RED,1.4)+O(8,0,3.4,RED,1.4),
 fat:S('M-18 4L-11 -4L-4 4L3 -4L10 4L17 -4')+[[-18,4],[-11,-4],[-4,4],[3,-4],[10,4],[17,-4]].map((p,i)=>O(p[0],p[1],2.9,i>3?YEL:RED,1.4)).join(''),
 rhythm:S('M-18 0C-14 -4 -12 -4 -9 0S-5 8 -1 0S4 -15 8 0S14 14 18 0','none',2.8),
 pore:S('M-16 0C-12 -14 12 -14 16 0C12 14 -12 14 -16 0Z',GRN)+`<ellipse rx="8" ry="4.500" fill="${W}" stroke="${INK}" stroke-width="1.900"/>`,
 dry:S('M0 -14C8 -4 10 0 10 4A10 9.500 0 0 1 -10 4C-10 0 -8 -4 0 -14Z',W)+S('M-9.500 6A10 9.500 0 0 0 9.500 6Q5 3 0 6T-9.500 6Z',BLU,1.4),
 teaching:S('M-15 -11H15V8H-15Z',GRN)+S('M-10 3L-4 -5L2 1L9 -6M-8 8L-11 14M8 8L11 14'),
 talk:S('M-15 -10H6V3H-5L-10 8V3H-15Z',W)+S('M10 -3H16V9H12L8 13V9H-1V6',YEL),
 book:S('M0 -7C-5 -11 -12 -11 -16 -9V9C-12 7 -5 7 0 11C5 7 12 7 16 9V-9C12 -11 5 -11 0 -7Z',W)+S('M0 -7V11')};
// ---------- drawing ----------
const wobbly=(x0,y0,x1,y1,n,a)=>{const p=[];for(let i=0;i<=n;i++)p.push([x0+(x1-x0)*i/n,y0+(y1-y0)*i/n+jit(a)]);return smooth(p)};
let out='<defs>';
LEAVES.forEach(l=>out+=`<clipPath id="c-${l.id}">${l.on==='roots'?'<circle r="30"/>':`<path transform="rotate(${f(l.a)})" d="${LEAF}"/>`}</clipPath>`);
out+='</defs>';
// far hills, sun, ground
out+=`<circle cx="${wideX(930)}" cy="10" r="34" fill="#ffef9f" stroke="${INK}" stroke-width="1.6"/>`;
for(let i=0;i<10;i++){const a=i*36*Math.PI/180;out+=`<path d="M${f(wideX(930)+44*Math.cos(a))} ${f(10+44*Math.sin(a))}L${f(wideX(930)+56*Math.cos(a+.05))} ${f(10+56*Math.sin(a+.05))}" stroke="${INK}" stroke-width="1.6" stroke-linecap="round"/>`}
out+=`<path d="M-900 800C-700 700 -500 740 -330 700C-170 660 -60 610 40 690C130 745 230 770 330 800Z" fill="#dcebe6"/><path d="M660 800C800 745 900 700 1010 722C1200 760 1300 690 1500 720C1700 740 1800 780 1900 800Z" fill="#dfeaf3"/>`;
out+=`<path d="${wobbly(-2400,802,3400,806,124,4)}L3400 1500L-2400 1500Z" fill="#f1e4cf" stroke="${INK}" stroke-width="1.8"/>`;
for(let i=0;i<130;i++){const x=-500+rnd()*2000,y=830+rnd()*230;if(Math.hypot(x-500,(y-960)*2)<150)continue;out+=`<path d="M${f(x)} ${f(y)}l${f(3+rnd()*5)} ${f(jit(2))}" stroke="#b9925c" stroke-width="1.8" stroke-linecap="round"/>`}
for(let i=0;i<90;i++){const x=-450+rnd()*1900,h=7+rnd()*12;out+=`<path d="M${f(x)} 804q${f(jit(3))} ${f(-h/2)} ${f(jit(7))} ${f(-h)}" fill="none" stroke="#2f8a63" stroke-width="1.6" stroke-linecap="round"/>`}
// soft colour behind each branch
for(const b of BRANCHES){if(b.id==='roots')continue;const c=CURVE[b.id];out+=`<g opacity=".42" class="on-${b.id}">`;for(let i=0;i<9;i++){const p=at(c,.36+.085*i);out+=`<ellipse cx="${f(p[0]+jit(14))}" cy="${f(p[1]+jit(14))}" rx="${f(60+jit(12))}" ry="${f(54+jit(10))}" fill="${TINT[b.id]}"/>`}out+='</g>'}
// roots
out+='<g class="roots">'+TAPS.map(c=>limb(c,20,5)).join('');
for(const c of TAPS)for(let i=0;i<6;i++){const t=.25+rnd()*.7,p=at(c,t),a=Math.PI*(.12+rnd()*.76),l=18+rnd()*34;out+=`<path d="M${p.map(f)}q${f(Math.cos(a)*l*.5+jit(8))} ${f(Math.sin(a)*l*.5)} ${f(Math.cos(a)*l)} ${f(Math.sin(a)*l)}" fill="none" stroke="#8a6234" stroke-width="1.3" stroke-linecap="round"/>`}
out+='</g>';
// branches that meet again
MEETS.forEach(m=>out+=`<g class="meet" data-go="${m.id}">${limb(m.c,8,8,12,.6)}<circle cx="${f(m.x)}" cy="${f(m.y)}" r="9" fill="#ffef9f" stroke="${INK}" stroke-width="1.6"/></g>`);
// limbs and trunk
for(const b of BRANCHES)if(b.id!=='roots'){const c=CURVE[b.id];out+=`<g data-go="${b.id}" class="on-${b.id}"><path d="M${c[0]}C${c[1]} ${c[2]} ${c[3]}" fill="none" stroke="#fff" stroke-opacity="0" stroke-width="70"/>${limb(c,c[4],c[5])}`;
 for(let i=0;i<44;i++){const t=.3+.7*rnd(),p=at(c,t),d=dir(c,t),s=rnd()<.5?1:-1,l=12+rnd()*30,q=[p[0]-d[1]*s*l+d[0]*l*.6,p[1]+d[0]*s*l+d[1]*l*.6];out+=`<path d="M${p.map(f)}Q${f((p[0]+q[0])/2+jit(4))},${f((p[1]+q[1])/2+jit(4))} ${q.map(f)}" fill="none" stroke="${INK}" stroke-width="1" stroke-opacity=".7"/>`+small(q[0],q[1],Math.atan2(q[1]-p[1],q[0]-p[0])*180/Math.PI+jit(25),1.4+rnd()*1.1,i%3?TINT[b.id]:'#cbe5cf')}
 out+='</g>'}
out+='<g class="trunk">'+limb([[500,818],[484,700],[512,580],[507,462]],64,20,24,1.6);
for(let i=0;i<16;i++){const y=560+rnd()*240,x=500+jit(12);out+=`<path d="M${f(x)} ${f(y)}q${f(jit(3))} 12 ${f(jit(3))} ${f(20+rnd()*12)}" fill="none" stroke="#a5814f" stroke-width="1.2" stroke-linecap="round"/>`}
out+='</g>';out+=`<g data-go="bud"><circle cx="556" cy="722" r="24" fill="#fff" fill-opacity="0"/><path d="M514 752Q540 752 552 734" fill="none" stroke="${INK}" stroke-width="3" stroke-linecap="round"/><path d="M549 736C542 720 551 708 559 700C567 711 570 724 561 737Z" fill="#a9d3b2" stroke="${INK}" stroke-width="1.5"/><path d="M555 735C553 724 555 713 559 703" fill="none" stroke="${INK}" stroke-width="1"/></g>`;
out+=`<path id="trail" d="" fill="none" stroke="#b13e06" stroke-width="2.6" stroke-dasharray="7 7" stroke-linecap="round" opacity=".75"/><g id="ties"></g><g id="sap"></g>`;
// cells: only seen from inside a leaf
const cellsIn=()=>{let s='';for(let r=-5;r<=5;r++)for(let k=-6;k<=6;k++){const x=k*7.4+(r&1?3.7:0),y=r*6.4;s+=`<path d="M${[0,1,2,3,4,5].map(i=>{const a=Math.PI/6+i*Math.PI/3;return f(x+3.9*Math.cos(a)+jit(.25))+' '+f(y+3.9*Math.sin(a)+jit(.25))}).join('L')}Z"/>`;for(let i=0;i<4;i++)s+=`<circle cx="${f(x+jit(2.2))}" cy="${f(y+jit(2.2))}" r=".55" fill="#2f8a63" stroke="none" opacity=".6"/>`}return s};
const n0=l=>l.play&&PLAY[l.play];
LEAVES.forEach(l=>{const root=l.on==='roots',c=TINT[l.on],shape=root?'<circle r="30"/>':`<path transform="rotate(${f(l.a)})" d="${LEAF}"/>`;
 out+=`<g class="on-${l.on}" data-leaf="${l.id}">`;if(l.stem)out+=`<path d="M${l.stem[0].map(f)}L${l.stem[1].map(f)}" stroke="${INK}" stroke-width="2.6" stroke-linecap="round"/>`;
 out+=`<g transform="translate(${f(l.x)} ${f(l.y)})" data-go="${l.id}"><g${root?'':` class="sway" style="animation-delay:-${f(rnd()*5)}s"`}><g fill="${c}">${shape}</g>`;
 if(l.img)out+=`<image href="assets/img/${l.img}.webp" x="-41" y="-41" width="82" height="82" preserveAspectRatio="xMidYMid slice" clip-path="url(#c-${l.id})"/>`;
 else if(ICON[l.id])out+=ICON[l.id];
 else if(n0(l))out+=`<g clip-path="url(#c-${l.id})"><rect x="-41" y="-41" width="82" height="82" fill="#fcfdfe"/><svg class="pic" x="-41" y="${root?-31:-29}" width="82" height="${root?62:58}" viewBox="0 0 320 210" preserveAspectRatio="xMidYMid slice">${PLAY[l.play][1](l.at??PLAY[l.play][0])}</svg></g>`;
 else if(!root)out+=`<g transform="rotate(${f(l.a)})" fill="none" stroke="${DEEP[l.on]}" stroke-width="1.3" stroke-linecap="round"><path d="M-38 1Q0 -4 34 -1"/>${[-22,-8,6,19].map(x=>`<path d="M${x} -1q5 -8 11 -${f(13-Math.abs(x)*.25)}M${x} -1q6 7 11 ${f(12-Math.abs(x)*.25)}"/>`).join('')}</g>`;
 else out+=`<g fill="none" stroke="${DEEP.roots}" stroke-width="1.3">${[8,15,22].map(r=>`<circle r="${r}" cx="${f(jit(1.5))}" cy="${f(jit(1.5))}"/>`).join('')}</g>`;
 out+=`<g class="tissue" clip-path="url(#c-${l.id})" opacity="0"><rect x="-50" y="-50" width="100" height="100" fill="${c}"/></g><g fill="none" stroke="${INK}" stroke-width="1.8">${shape}</g></g></g></g>`});
svg.innerHTML=out;
const tissue=l=>svg.querySelector(`[data-go="${l.id}"] .tissue`);

// ---------- camera ----------
const panel=$('#panel');let mode='',missing='';
let first=null,cam=null,goal=null,from=null,t0=0,view={level:0},walking=false,meeting=false;
const calm=matchMedia('(prefers-reduced-motion: reduce)');let held=calm.matches;
const size=()=>[stage.clientWidth,stage.clientHeight];
function boxFor(v){
 if(v.level===0)return[wideX(8),-190,984*SPREAD,1250];
 if(v.level===2){const n=byId[v.id],r=n.kind==='leaf'?25:75;return[n.x-r,n.y-r,2*r,2*r]}
 const L=perBranch[v.id],m=60,xs=L.map(l=>l.x),ys=L.map(l=>l.y);return[Math.min(...xs)-m,Math.min(...ys)-m,Math.max(...xs)-Math.min(...xs)+2*m,Math.max(...ys)-Math.min(...ys)+2*m]}
function camFor(v){const [w,h]=size(),b=boxFor(v);if(v.level===2){const k=Math.max(w,h)/b[2];return{x:b[0]+b[2]/2,y:b[1]+b[3]/2,k}}
 if(v.level===0&&mode){const low=w<700&&mode==='without'?250:150,H=h-low,k=Math.min((w-8)/b[2],H/1055);return{x:b[0]+b[2]/2,y:-190+1055-H/k+h/2/k,k}}
 const pad=v.level?26:4,k=Math.min((w-2*pad)/b[2],(h-2*pad)/b[3]);return{x:b[0]+b[2]/2,y:b[1]+b[3]/2,k}}
function place(){const [w,h]=size();svg.setAttribute('viewBox',`${cam.x-w/2/cam.k} ${cam.y-h/2/cam.k} ${w/cam.k} ${h/cam.k}`)}
const toPx=(x,y)=>{const [w,h]=size();return[(x-cam.x)*cam.k+w/2,(y-cam.y)*cam.k+h/2]};
function fly(done){goal=camFor(view);if(!cam||held){cam=goal;place();done();return}
 from=cam;t0=performance.now();labels.classList.add('moving');const my=goal;
 (function step(now){if(goal!==my)return;const u=Math.min(1,Math.max(0,(now-t0)/850)),e=u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2,k=Math.exp(Math.log(from.k)+(Math.log(goal.k)-Math.log(from.k))*e),g=Math.abs(goal.k-from.k)<1e-6?e:(1/k-1/from.k)/(1/goal.k-1/from.k);
  cam={k,x:from.x+(goal.x-from.x)*g,y:from.y+(goal.y-from.y)*g};place();if(u<1)requestAnimationFrame(step);else{cam=goal;place();labels.classList.remove('moving');done()}})(t0)}

// ---------- labels: placed next to their object, then pushed apart ----------
function setLabels(){
 if(mode){labels.innerHTML='';return}
 const items=view.level===0?(meeting?MEETS:[...BRANCHES.map(b=>{const L=perBranch[b.id],e=L[L.length-1],root=b.id==='roots';return{id:b.id,name:b.name,x:root?500:e.x,y:root?1034:e.y-46,up:!root}})]):view.level===1?perBranch[view.id]:[];
 labels.innerHTML=items.map(i=>`<button type="button" class="${i.kind==='leaf'?'leaf':''}" data-go="${i.id}">${esc(i.name)}</button>`).join('');
 const [w,h]=size(),B=[...labels.children].map((e,i)=>{const n=items[i],[x,y]=toPx(n.x,n.y),W=e.offsetWidth,H=e.offsetHeight,off=n.kind==='leaf'?30*cam.k+H/2-4:n.kind==='meet'?14*cam.k+H/2:n.up?-H/2:H/2;return{e,x,y:y+off,W,H}});
 for(let r=0;r<80;r++){let moved=false;for(const a of B)for(const b of B)if(a!==b){const ox=(a.W+b.W)/2+4-Math.abs(a.x-b.x),oy=(a.H+b.H)/2+2-Math.abs(a.y-b.y);if(ox>0&&oy>0){moved=true;if(oy<ox){const s=(a.y<b.y?-1:1)*oy/4;a.y+=s;b.y-=s}else{const s=(a.x<b.x?-1:1)*ox/4;a.x+=s;b.x-=s}}}
  for(const a of B){a.x=Math.max(a.W/2+4,Math.min(w-a.W/2-4,a.x));a.y=Math.max(a.H/2+2,Math.min(h-a.H/2-2,a.y))}if(!moved)break}
 B.forEach(b=>b.e.style.transform=`translate(${f(b.x-b.W/2)}px,${f(b.y-b.H/2)}px)`)}

// ---------- how long a moment lasts, from a second to a life ----------
const TICKS=[[1,'second'],[3600,'hour'],[86400*30,'month'],[2.5e9,'life']],onRule=v=>14+292*Math.log(v)/Math.log(2.5e9);
const ruler=n=>n.sec?`<svg class="rule" viewBox="0 0 320 44" role="img" aria-label="How long it lasts: ${esc(n.scale)}">${P('M14 16H306',INK,1.6)}${TICKS.map(([v,w],i)=>P(`M${f(onRule(v))} 11v10`,INK,1.6)+T(f(onRule(v)),38,w,i===0?'start':i===3?'end':'middle')).join('')}${D(onRule(n.sec),16,6.5,'#ffef9f')}</svg>`:'';
// ---------- card ----------
const chip=id=>`<button type="button" class="chip" data-go="${id}">${esc(byId[id].name)}</button>`;
function openCard(n){
 const leaf=n.kind==='leaf',i=walking?order.indexOf(n):-1,row=leaf?LEAVES:[],j=row.indexOf(n),prev=i>=0?order[i-1]:row[(j-1+row.length)%row.length],nxt=i>=0?order[i+1]:row[(j+1)%row.length];
 const p=n.play&&PLAY[n.play],pic=n.img?`<img src="assets/img/${n.img}.webp" alt="${esc(n.alt||n.name)}"${n.tall?' class="tall"':''}>`:p?`<div><svg viewBox="0 0 320 210" role="img" aria-label="${esc(n.hint||n.name)}"></svg>${n.hint?`<label for="u">${esc(n.hint)}</label><input id="u" type="range" min="0" max="1000" value="${(n.at??p[0])*1000}">`:''}</div>`:'';
 const came=(n.from||[]).map(id=>chip(id)).join(' '),led=LEAVES.filter(l=>(l.from||[]).includes(n.id)).slice(0,3).map(l=>chip(l.id)).join(' ');
 const more=leaf&&i<0&&(came||led||n.sec)?`<details><summary>How it connects</summary>${came?`<p>It grew from ${came}</p>`:''}${led?`<p>It led to ${led}</p><button type="button" class="chip" data-act="without">What if this had not happened?</button>`:''}${ruler(n)}</details>`:'';
 const step=(o,w,act)=>o?`<button type="button" class="${w}" ${i>=0?`data-act="${act}"`:`data-go="${o.id}"`}><span class="sr">${w==='on'?'Next: ':'Back: '}</span>${w==='on'?'':'<span aria-hidden="true">‹ </span>'}<span class="${w}-name">${esc(o.name)}</span>${w==='on'?'<span aria-hidden="true"> ›</span>':''}</button>`:'<span></span>';
 card.className=pic?'wide':'';
 card.innerHTML=`<button type="button" class="shut" data-act="out" aria-label="Close this leaf"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5L19 19M19 5L5 19" fill="none" stroke="${INK}" stroke-width="2.6" stroke-linecap="round"/></svg></button>${pic}<div class="words">${i>=0?`<p class="when">Stop ${i+1} of ${order.length}</p>`:''}${n.when?`<p class="when">${esc(n.when)}</p>`:''}<h2 id="say">${esc(n.say)}</h2>${n.text?`<p>${esc(n.text)}</p>`:''}${n.link?`<a href="${esc(n.link[1])}">${esc(n.link[0])}</a>`:''}${more}</div>${leaf?`<div class="turn">${step(prev,'off','prev')}${i===order.length-1?'<button type="button" class="on" data-act="next">See the whole path</button>':step(nxt,'on','next')}</div>`:''}${i>=0?`<div class="way" aria-hidden="true">${order.map((_,k)=>`<i${k<=i?' class="been"':''}></i>`).join('')}</div>`:''}`;
 if(p){const s=card.querySelector('svg[role]'),r=card.querySelector('input'),draw=()=>s.innerHTML=p[1](r?r.value/1000:0);if(r)r.oninput=draw;draw()}
 card.hidden=false;card.scrollTop=0;card.focus({preventScroll:true})}
function trail(){const n=walking?order.indexOf(byId[view.id])+1||(view.done?order.length:0):0,p=order.slice(0,n);let d='';p.forEach((l,i)=>{if(!i)d=`M${f(l.x)} ${f(l.y)}`;else{const a=p[i-1],mx=(a.x+l.x)/2,my=(a.y+l.y)/2;d+=`Q${f(mx+(500-mx)*.25)} ${f(my+(560-my)*.25)} ${f(l.x)} ${f(l.y)}`}});$('#trail').setAttribute('d',view.level===2?'':d)}

// ---------- what if ----------
const after=id=>{const S=new Set([id]);for(let m=1;m;){m=0;for(const l of LEAVES)if(l.from&&!S.has(l.id)&&l.from.some(x=>S.has(x))){S.add(l.id);m=1}}S.delete(id);return[...S]};
function showWithout(id){const A=after(id),S=new Set([id,...A]);
 svg.querySelectorAll('[data-leaf]').forEach(e=>e.classList.toggle('far',S.has(e.dataset.leaf)));
 let d='';for(const l of LEAVES)if(S.has(l.id)&&l.from)for(const x of l.from)if(S.has(x)){const a=byId[x],mx=(a.x+l.x)/2,my=(a.y+l.y)/2;d+=`M${f(a.x)} ${f(a.y)}Q${f(mx+(500-mx)*.4)} ${f(my+(520-my)*.3)} ${f(l.x)} ${f(l.y)}`}
 const n=byId[id];$('#ties').innerHTML=P(d,'#b13e06',2.4,'stroke-dasharray="2 8"')+`<circle cx="${f(n.x)}" cy="${f(n.y)}" r="47" fill="none" stroke="#b13e06" stroke-width="3.5"/>`;
 panel.innerHTML=`<p><b>Without “${esc(n.name)}”</b> ${A.length===1?'one more leaf':A.length+' more leaves'} would look different: ${A.map(x=>esc(byId[x].name)).join(', ')}.</p><p class="small">This is my guess. Nobody can live the same life twice to check it.</p><button type="button" data-act="back">Put it back</button>`;
 panel.hidden=false;panel.querySelector('button').focus({preventScroll:true})}
// ---------- the tree grows ----------
const BIRTH={places:2015.5,hobbies:2009,maths:2009,vision:2009,society:2009,cells:2015.6,plants:2022.8,sharing:2017.8},Y0=2009,Y1=2027;
const dated=LEAVES.filter(l=>l.year).sort((a,b)=>a.year-b.year);
function growTo(Y){
 const full=Y>=Y1,S=full?1:.3+.7*Math.pow((Y-Y0)/(Y1-Y0),.8),near=(x,y,k)=>`translate(${f(x*(1-k))} ${f(y*(1-k))}) scale(${k.toFixed(4)})`,whole=full?'':near(500,806,S);
 const set=(e,v,o)=>{if(v)e.setAttribute('transform',v);else e.removeAttribute('transform');e.style.opacity=o?'':'0';e.style.pointerEvents=o?'':'none'};
 svg.querySelectorAll('.trunk,.roots').forEach(e=>set(e,whole,1));
 for(const b of BRANCHES){const root=b.id==='roots',c=CURVE[b.id],on=root||Y>=BIRTH[b.id],g=full||root?1:.22+.78*Math.pow(Math.max(0,(Y-BIRTH[b.id])/(Y1-BIRTH[b.id])),.55),tr=full?'':root?whole:whole+' '+near(c[0][0],c[0][1],g);
  svg.querySelectorAll('.on-'+b.id).forEach(e=>{const l=byId[e.dataset.leaf];set(e,tr,on&&(!l||Y>=(l.year||l.grow||(b.id==='maths'||b.id==='society'?Y0:2026.8))))})}
 svg.querySelectorAll('.meet,[data-go="bud"]').forEach(e=>set(e,'',full));$('#sap').style.opacity=full?'':'0'}
let growing=0,wide=0;const narrow=matchMedia('(max-width:700px)');
function grow(){const my=++growing;panel.innerHTML='<div class="top"><p id="year"><b></b> <span></span></p><button type="button" data-act="back">Done</button></div><input id="yr" type="range" min="2009" max="2027" step="0.05" value="2009" aria-label="Year">';panel.hidden=false;
 const r=$('#yr'),show=()=>{const Y=+r.value,l=dated.filter(x=>x.year<=Y&&Y-x.year<1.6).pop(),y=Math.min(2026,Math.floor(Y));$('#year b').textContent=y;$('#year span').textContent=Y>=2026.9?'Today':l?l.name:'';r.setAttribute('aria-valuetext',y+(l?', '+l.name:''));growTo(Y)};
 r.oninput=()=>{growing++;show()};
 if(held){r.value=2020;show();return}
 show();const t1=performance.now();(function step(now){if(growing!==my||panel.hidden)return;const u=Math.min(1,Math.max(0,(now-t1)/20000));r.value=2009+18*u;show();if(u<1)requestAnimationFrame(step)})(t1)}

// ---------- going somewhere ----------
const special=(m,id='')=>{meeting=false;mode=m;missing=id;go('','mode')};
function go(id,keep){
 const old=view.id,b=BRANCHES.find(x=>x.id===id),n=byId[id];
 if(n&&n.kind)view={level:2,id};else if(b)view={level:1,id};else view={level:0,done:keep==='done'};
 if(!keep)walking=false;if(keep!=='mode')mode='';growing++;growTo(Y1);$('#ties').innerHTML='';panel.hidden=true;panel.innerHTML='';stage.classList.toggle('grow',!!mode);$('#grow').setAttribute('aria-pressed',String(mode==='grow'));
 tip.hidden=true;card.hidden=true;card.innerHTML='';labels.innerHTML='';svg.querySelectorAll('.tissue[opacity="1"]').forEach(e=>{e.setAttribute('opacity','0');e.lastChild.innerHTML=''});
 document.body.classList.toggle('deep',view.level>0);document.body.classList.toggle('leafy',view.level===2);if(cam)wide=size().join();
 stage.classList.toggle('inside',view.level===2);stage.classList.toggle('knot',!!n&&n.kind!=='leaf');stage.classList.toggle('one',view.level===1);
 const up=n&&n.on?BRANCHES.find(x=>x.id===n.on):b,parts=[['','My life']];if(up)parts.push([up.id,up.name]);if(n&&n.kind)parts.push([id,n.name]);
 const focus=up?up.id:'';svg.querySelectorAll('[class^="on-"]').forEach(e=>e.classList.toggle('far',!!focus&&!e.classList.contains('on-'+focus)));
 crumbs.innerHTML=parts.map((q,i)=>i===parts.length-1?`<b aria-current="page">${esc(q[1])}</b>`:`<button type="button" data-go="${q[0]}">${esc(q[1])}</button><i aria-hidden="true">›</i>`).join('');
 $('#lead').textContent=view.level===0?(mode==='grow'?'From the first proof to today.':mode==='without'?'One missing leaf can change many others.':view.done?'My path was never a straight line.':meeting?'Pick a place where two branches meet.':'Follow my path in ten stops, or pick any branch.'):b?b.lead:up?up.lead:'';
 $('#scale b').textContent=view.level===0?'a life':b?b.span:'';trail();
 $('#meet').setAttribute('aria-pressed',String(meeting&&view.level===0));
 if(cam&&narrow.matches&&(view.level||old))(view.level?crumbs:stage).scrollIntoView({block:'start'});
 const mine=view;if(mode==='grow')growTo(Y0);fly(()=>{if(view!==mine)return;setLabels();if(mode==='grow')return grow();if(view.done){panel.innerHTML='<div class="top"><p class="end">My path was never a straight line.</p><button type="button" data-act="back">Explore the tree</button></div>';panel.hidden=false;panel.querySelector('button').focus({preventScroll:true});return}if(mode==='without')return showWithout(missing);if(view.level===2){if(n.kind==='leaf'){const g=tissue(n);let c=g.querySelector('g');if(!c){c=document.createElementNS('http://www.w3.org/2000/svg','g');g.append(c)}c.setAttribute('fill','#ffffff');c.setAttribute('fill-opacity','.45');c.setAttribute('stroke',DEEP[n.on]);c.setAttribute('stroke-width','.16');c.innerHTML=cellsIn();g.setAttribute('opacity','1')}openCard(n)}
  else if(old&&!keep){const e=labels.querySelector(`[data-go="${old}"]`);if(e)e.focus({preventScroll:true})}});
 const hash='#'+(id||'tree');if(location.hash!==hash&&(location.hash||id))history[first===null||!old&&!id?'replaceState':'pushState'](null,'',hash)}
const out1=()=>{const n=byId[view.id];go(view.level===2&&n.on?n.on:'')};
function next(d=1){const i=order.indexOf(byId[view.id])+d;if(i<0)return;if(i<order.length)go(order[i].id,'walk');else go('','done')}
document.addEventListener('click',e=>{const g=e.target.closest('[data-go]'),a=e.target.closest('[data-act]');
 if(a){const w=a.dataset.act;return w==='next'?next():w==='prev'?next(-1):w==='without'?special('without',view.id):w==='back'?(missing&&mode==='without'?go(missing):go('')):out1()}
 if(mode&&e.target.closest('#world'))return;
 if(!g){if(e.target.closest('#world')&&view.level)out1();return}
 if(view.level===2&&g.closest('#world'))return out1();
 let id=g.dataset.go;if(view.level===0&&byId[id]&&byId[id].kind==='leaf'&&!mouse.matches)id=byId[id].on;if(id===view.id)return;go(id)});
// arrow keys and swipes turn the leaves; a mouse sees the name of a leaf before the click
const mouse=matchMedia('(hover:hover) and (pointer:fine)'),turn=d=>{const b=card.hidden?null:card.querySelector(d>0?'.turn .on':'.turn .off');if(b)b.click()};
let down=null;card.addEventListener('pointerdown',e=>down=e.target.closest('input,a,button,summary')?null:[e.clientX,e.clientY]);
card.addEventListener('touchend',e=>{if(!down)return;const q=e.changedTouches[0],dx=q.clientX-down[0],dy=q.clientY-down[1];down=null;if(Math.abs(dx)>60&&Math.abs(dx)>2*Math.abs(dy))turn(dx<0?1:-1)});
const tip=$('#tip'),lit=id=>svg.querySelectorAll('[class^="on-"]').forEach(e=>e.classList.toggle('far',!!id&&!e.classList.contains('on-'+id)));
svg.addEventListener('pointermove',e=>{const l=mouse.matches&&view.level<2&&!mode&&e.target.closest('[data-leaf]'),n=l&&byId[l.dataset.leaf];tip.hidden=!n;if(n){const r=stage.getBoundingClientRect();tip.textContent=n.name;tip.style.transform=`translate(${Math.min(r.width-tip.offsetWidth-6,e.clientX-r.left+16)}px,${Math.max(4,e.clientY-r.top-40)}px)`}});
svg.addEventListener('pointerleave',()=>tip.hidden=true);
labels.addEventListener('pointerover',e=>{const b=e.target.closest('button');if(b&&mouse.matches&&view.level===0&&!mode&&!meeting)lit(b.dataset.go)});
labels.addEventListener('pointerout',()=>{if(view.level===0&&!mode)lit('')});
document.addEventListener('keydown',e=>{if((e.key==='ArrowRight'||e.key==='ArrowLeft')&&!e.target.closest('input')&&!e.altKey&&!e.metaKey)turn(e.key==='ArrowRight'?1:-1);if(e.key!=='Escape')return;if(mode)go('');else if(view.level)out1()});
$('#grow').onclick=()=>mode==='grow'?go(''):special('grow');
$('#walk').onclick=()=>{meeting=false;walking=true;go(order[0].id,'walk');if(!narrow.matches)stage.scrollIntoView({block:'nearest'})};
$('#meet').onclick=()=>{meeting=!(meeting&&view.level===0);go('')};
const holdUp=()=>{stage.classList.toggle('held',held);$('#hold').setAttribute('aria-pressed',String(held));$('#hold path').setAttribute('d',held?'M8 5L19 12L8 19Z':'M8 5V19M16 5V19')};
$('#hold').onclick=()=>{held=!held;holdUp();if(!held)requestAnimationFrame(flow)};
addEventListener('hashchange',()=>{const id=location.hash.slice(1);if(id!==(view.id||'tree')){walking=false;go(byId[id]||BRANCHES.some(b=>b.id===id)?id:'')}});
new ResizeObserver(()=>{const s=size().join();if(s===wide||!cam)return;wide=s;goal=cam=camFor(view);place();labels.classList.remove('moving');setLabels()}).observe(stage);

// ---------- sap: water up, sugar down ----------
const ways=BRANCHES.filter(b=>b.id!=='roots').map((b,i)=>{const root=TAPS[i%TAPS.length],c=CURVE[b.id],p=[];for(let t=1;t>=0;t-=.1)p.push(at(root,t));const y1=c[0][1];for(let y=800;y>y1;y-=20)p.push([500,y]);for(let t=0;t<=1;t+=.05)p.push(at(c,t));return p});
const drops=[];ways.forEach((w,i)=>{for(let k=0;k<4;k++)drops.push({w,o:k/4+i*.07,up:k%2===0})});
const sap=$('#sap');sap.innerHTML=drops.map(d=>`<circle r="3.4" fill="${d.up?'#2f7fb5':'#e0a526'}" stroke="#fcfdfe" stroke-width=".8"/>`).join('');
let clock=0,last=0;
function flow(now){if(held&&now!==1){last=0;return}if(last)clock+=Math.min(60,now-last)/16000;last=now;
 if(view.level<2)drops.forEach((d,i)=>{let u=(clock+d.o)%1;if(!d.up)u=1-u;const x=u*(d.w.length-1),j=Math.min(d.w.length-2,Math.floor(x)),q=x-j,a=d.w[j],b=d.w[j+1],s=d.up?-3:3,e=sap.children[i];e.setAttribute('cx',f(a[0]+(b[0]-a[0])*q+s));e.setAttribute('cy',f(a[1]+(b[1]-a[1])*q))});
 if(!held)requestAnimationFrame(flow)}
flow(1);holdUp();
$('#every').innerHTML=BRANCHES.map(b=>`<div><h2>${esc(b.name)}</h2><ul>${perBranch[b.id].map(l=>`<li><a href="#${l.id}">${esc(l.name)}</a></li>`).join('')}</ul></div>`).join('');
$('#every').addEventListener('click',e=>{if(e.target.closest('a'))crumbs.scrollIntoView({block:'start'})});
history.scrollRestoration='manual';first=location.hash.slice(1);go(byId[first]||BRANCHES.some(b=>b.id===first)?first:'');
document.fonts&&document.fonts.ready.then(()=>{if(!labels.classList.contains('moving')&&cam)setLabels()});
}
