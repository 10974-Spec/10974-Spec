#!/usr/bin/env python3
"""Build docs/index.html — interactive companion page (GitHub Pages)."""
import json, os
ROOT = os.path.expanduser("~/workspace/github-profile")
dots = json.load(open("/tmp/portrait-dots.json"))
pet_data = json.load(open("/tmp/pets.json"))
compact = [[x, y, g] for x, y, g in dots["dots"]]  # foreground B/W pixels only, transparent bg

html = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Emmanuel Nyakoe — Interactive Pixel Profile</title>
<meta name="description" content="Interactive pixel-dot portrait and pixel pet sanctuary of Emmanuel Nyakoe, software developer in Nakuru, Kenya.">
<style>
:root{--bg:#000;--panel:#0a0a0a;--ink:#fff;--muted:#9a9a9a}
*{box-sizing:border-box;border-radius:0!important}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:"Segoe UI",system-ui,-apple-system,Helvetica,Arial,sans-serif;overflow-x:hidden}
.wrap{max-width:1120px;margin:0 auto;padding:28px 20px 70px}
.hero{text-align:center;padding:34px 0 8px}
.kicker{letter-spacing:.35em;color:#9a9a9a;font-size:13px;font-weight:700}
h1{font-size:clamp(38px,7vw,72px);margin:10px 0 6px;line-height:1.05;color:#fff}
.sub{color:var(--muted);font-size:clamp(16px,2.6vw,21px)}
#roles{height:34px;font-size:clamp(17px,3vw,24px);font-weight:700;color:#fff;font-family:ui-monospace,Menlo,Consolas,monospace;margin-top:10px}
#roles span{border-right:3px solid #fff;padding-right:4px;animation:blink 1s steps(1) infinite}
@keyframes blink{50%{border-color:transparent}}
.grid{display:grid;grid-template-columns:minmax(300px,460px) 1fr;gap:26px;align-items:start;margin-top:26px}
@media(max-width:820px){.grid{grid-template-columns:1fr}}
.card{background:var(--panel);border:1px solid #2a2a2a;padding:22px}
.card h2{margin:0 0 12px;font-size:26px}
.card p{color:#d6d6d6;line-height:1.65}
#portrait{display:block;width:100%;height:auto;background:#000;cursor:crosshair;touch-action:none}
.hint{text-align:center;color:var(--muted);font-size:14px;margin:12px 0 0}
.btns{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}
.btn{display:inline-block;padding:10px 16px;text-decoration:none;font-weight:700;color:#000;background:#fff}
.btn.ghost{background:transparent;color:#fff;border:1.5px solid #fff}
.pills{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.pill{border:1px solid #444;padding:6px 12px;font-size:13px;color:#ddd}
section{margin-top:44px}
section>h2{font-size:32px;text-align:center;margin:0 0 6px;color:#fff;letter-spacing:.08em}
section>.lede{text-align:center;color:var(--muted);margin:0 auto 20px;max-width:680px;line-height:1.6}
#pets{display:grid;grid-template-columns:repeat(auto-fill,minmax(128px,1fr));gap:14px}
.pet{background:transparent;border:none;padding:14px 8px 10px;text-align:center;cursor:pointer;transition:transform .18s,border-color .18s}
.pet:hover{transform:translateY(-5px) scale(1.06)}
.pet canvas{image-rendering:pixelated;width:84px;height:60px}
.pet div{font-weight:600;margin-top:6px}
.projects{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}
.proj h3{margin:0 0 8px}.proj h3 a{color:#fff;text-decoration:none}.proj h3 a:hover{color:#bbb}
.proj p{margin:0;color:#d6d6d6;line-height:1.6;font-size:15px}
.tag{display:inline-block;margin:12px 6px 0 0;padding:4px 10px;background:#222;color:#eee;font-size:12px;font-weight:700}
footer{text-align:center;color:var(--muted);margin-top:56px;line-height:1.7}
#follower{position:fixed;left:0;top:0;pointer-events:none;z-index:50;image-rendering:pixelated}
.heart{position:fixed;pointer-events:none;z-index:60;font-size:20px;animation:rise 1.1s ease-out forwards}
@keyframes rise{to{transform:translateY(-90px) rotate(18deg) scale(1.5);opacity:0}}
</style>
</head>
<body>
<canvas id="follower" width="70" height="50"></canvas>
<div class="wrap">
 <header class="hero">
  <div class="kicker">♥ INTERACTIVE PIXEL PROFILE ♥</div>
  <h1>Emmanuel Nyakoe</h1>
  <div class="sub">Software Developer @ Nemtel Systems · Nakuru, Kenya</div>
  <div id="roles"><span id="roleText"></span></div>
 </header>

 <div class="grid">
  <div class="card">
   <canvas id="portrait" width="624" height="816" aria-label="Interactive black-and-white pixel portrait of Emmanuel"></canvas>
   <p class="hint">Hover / touch the pixels — they scatter, glow and spring back.<br><strong>Click</strong> for a burst.</p>
  </div>
  <div class="card">
   <h2>About me</h2>
   <p>I'm a software developer in <strong>Nakuru, Kenya</strong>, currently building web products with a
   two-developer team at <strong>Nemtel Systems</strong> — including the Dukani merchant-store platform and the
   Nairobi Water Sacco website.</p>
   <p>My favourite problems live where money meets unreliable networks: <strong>M-Pesa Daraja</strong> payments,
   <strong>USSD gateways</strong> (Africa's Talking), double-entry ledgers, idempotent transfers and webhook
   systems that survive duplicates, delays and bad signatures.</p>
   <p>Self-taught since 2021, PLP Academy software-engineering graduate (2025). Currently learning
   <strong>Ruby on Rails</strong> through The Odin Project and building an event-management system.</p>
   <p><strong>Open to:</strong> paid internships, junior roles and trial projects.</p>
   <div class="pills">
     <span class="pill">TypeScript</span><span class="pill">Node.js</span><span class="pill">Fastify</span>
     <span class="pill">PostgreSQL</span><span class="pill">Redis · BullMQ</span><span class="pill">React / React Native</span>
     <span class="pill">M-Pesa Daraja</span><span class="pill">USSD</span><span class="pill">Docker</span>
     <span class="pill">OpenTelemetry</span>
   </div>
   <div class="btns">
     <a class="btn" href="https://github.com/10974-Spec">GitHub profile</a>
     <a class="btn ghost" href="https://emmanuel-portfolio-vert.vercel.app">Portfolio</a>
     <a class="btn ghost" href="https://www.linkedin.com/in/web-dev-507569292">LinkedIn</a>
     <a class="btn ghost" href="mailto:emmanuelnyakoe13@gmail.com">Email me</a>
   </div>
  </div>
 </div>

 <section>
  <h2>♥ Pixel Pet Sanctuary ♥</h2>
  <p class="lede">Thirty-four original kawaii pixel pets, hand-drawn in code. Click one to say hello —
  Mochi the kitty will also follow your cursor around the page.</p>
  <div id="pets"></div>
 </section>

 <section>
  <h2>Featured projects</h2>
  <p class="lede">Fintech infrastructure, payment tooling and a few joyful detours.</p>
  <div class="projects" id="projects"></div>
 </section>

 <footer>
  <p>Built with canvas physics, pixel maps and an unreasonable number of tiny cats.<br>
  <a href="https://github.com/10974-Spec" style="color:#fff">github.com/10974-Spec</a> · Nakuru, Kenya</p>
 </footer>
</div>

<script>
const DOTS = __DOTS__;
const PETS = __PETS__;
const PROJECTS = [
 ["USSD Banking Gateway","Private · available on request","Bilingual English/Kiswahili USSD menu engine with a double-entry ledger, idempotent transfers, argon2id PINs, circuit breakers, BullMQ queues, a hash-chained audit log and OpenTelemetry tracing.",["TypeScript","Fastify","PostgreSQL","Redis"]],
 ["Payment Timeline & Webhook Replay Lab","https://github.com/10974-Spec/intasend","Unofficial proposal demo (synthetic data): a merchant-facing timeline for every payment plus a sandbox that replays duplicate, late, failed and badly-signed webhooks.",["TypeScript","Fastify","BullMQ","Vitest"]],
 ["Payout Reconciler","https://github.com/10974-Spec/pesapal","Unofficial proposal demo: upload payout and bank CSVs, exact + fuzzy matching, aging buckets, explain-why mismatches and a dispute-pack PDF.",["TypeScript","PostgreSQL","CSV","PDF"]],
 ["Alien OS","https://github.com/10974-Spec/alien-linux-os","A Debian 13 LXQt Linux distribution (v0.1.0, amd64) built with a live-build pipeline.",["Debian","live-build","LXQt"]],
 ["Ryde","https://github.com/10974-Spec/ryde","Ride-hailing mobile app with maps, auth and card payments.",["React Native","Expo","Clerk","Stripe"]],
 ["Real-time Interview Platform","https://github.com/10974-Spec/interview-platform-","Video interview rooms with live collaborative coding.",["React","WebRTC","Sockets"]],
 ["Subscription Management API","https://github.com/10974-Spec/Subscription-Tracker-","Subscription tracking API with JWT auth and rate limiting.",["Node","Express","MongoDB","Arcjet"]]
];

/* ---- typing roles ---- */
const roles=["Fintech & payments engineer","USSD gateway builder","TypeScript · Node · Fastify","M-Pesa Daraja integrator","Pixel-pet collector"];
const rt=document.getElementById('roleText');let ri=0,ci=0,del=false;
(function type(){const word=roles[ri];rt.textContent=word.slice(0,ci);
 if(!del&&ci<word.length){ci++;setTimeout(type,55)}
 else if(!del){del=true;setTimeout(type,1500)}
 else if(ci>0){ci--;setTimeout(type,26)}
 else{del=false;ri=(ri+1)%roles.length;setTimeout(type,320)}})();

/* ---- dot portrait physics ---- */
const cv=document.getElementById('portrait'),ctx=cv.getContext('2d');
const GW=__GW__,GH=__GH__,SX=cv.width/GW,SY=cv.height/GH;
const pts=DOTS.map(d=>({hx:(d[0]+.5)*SX,hy:(d[1]+.5)*SY,x:(d[0]+.5)*SX,y:(d[1]+.5)*SY,vx:0,vy:0,c:'rgb('+d[2]+','+d[2]+','+d[2]+')'}));
let mouse={x:-999,y:-999};
function pos(e){const r=cv.getBoundingClientRect(),t=e.touches?e.touches[0]:e;
 return{x:(t.clientX-r.left)*cv.width/r.width,y:(t.clientY-r.top)*cv.height/r.height}}
cv.addEventListener('pointermove',e=>mouse=pos(e));
cv.addEventListener('pointerleave',()=>mouse={x:-999,y:-999});
cv.addEventListener('pointerdown',e=>{const m=pos(e);burst(m.x,m.y,9)});
function burst(x,y,power){for(const p of pts){const dx=p.x-x,dy=p.y-y,d=Math.hypot(dx,dy)||1;
 if(d<260){p.vx+=dx/d*power*(1-d/260)*3;p.vy+=dy/d*power*(1-d/260)*3}}}
let t0=0;
function frame(ts){const t=ts/1000;ctx.clearRect(0,0,cv.width,cv.height);
 for(let i=0;i<70;i++){const sx=(i*97)%cv.width,sy=(i*57)%cv.height;
  ctx.globalAlpha=.25+.55*Math.abs(Math.sin(t*1.4+i));ctx.fillStyle='#888';ctx.fillRect(sx,sy,3,3)}
 ctx.globalAlpha=1;
 for(const p of pts){
  const dx=p.x-mouse.x,dy=p.y-mouse.y,d2=dx*dx+dy*dy;
  if(d2<12100){const d=Math.sqrt(d2)||1,f=(110-d)/110*2.6;p.vx+=dx/d*f;p.vy+=dy/d*f}
  p.vx+=(p.hx-p.x)*.045;p.vy+=(p.hy-p.y)*.045;p.vx*=.86;p.vy*=.86;p.x+=p.vx;p.y+=p.vy;
  const near=Math.max(0,1-Math.sqrt(d2)/130);
  const wave=1+.16*Math.sin(t*2.6+(p.hx+p.hy)*.02);
  ctx.fillStyle=p.c;ctx.shadowBlur=near*18;ctx.shadowColor='#fff';
  const sz=(SX-2+near*5)*wave;ctx.fillRect(p.x-sz/2,p.y-sz/2,sz,sz)}
 ctx.shadowBlur=0;requestAnimationFrame(frame)}
requestAnimationFrame(frame);

/* ---- pixel pets ---- */
function drawPet(canvas,pet,px){const c=canvas.getContext('2d');c.clearRect(0,0,canvas.width,canvas.height);
 pet.grid.forEach((row,y)=>{[...row].forEach((ch,x)=>{if(ch==='.')return;
  c.fillStyle=pet.pal[ch]||'#ff6ec7';c.fillRect(x*px,y*px,px,px)})})}
const petBox=document.getElementById('pets');
PETS.forEach((pet,i)=>{const d=document.createElement('div');d.className='pet';
 const c=document.createElement('canvas');c.width=84;c.height=60;drawPet(c,pet,6);
 const label=document.createElement('div');label.textContent=pet.name;
 d.append(c,label);d.title='Say hello to '+pet.name;
 d.onclick=e=>{for(let k=0;k<7;k++){const h=document.createElement('div');h.className='heart';
   h.textContent=['♥','✿','★'][k%3];h.style.color=['#fff','#bbb','#888'][k%3];
   h.style.left=(e.clientX-10+Math.random()*40-20)+'px';h.style.top=(e.clientY-10)+'px';
   document.body.append(h);setTimeout(()=>h.remove(),1150)}
  d.animate([{transform:'translateY(0)'},{transform:'translateY(-16px) rotate(-4deg)'},{transform:'translateY(0)'}],{duration:450})};
 petBox.append(d)});

/* ---- projects ---- */
const projBox=document.getElementById('projects');
PROJECTS.forEach(p=>{const d=document.createElement('div');d.className='card proj';
 const link=p[1].startsWith('http')?`<a href="${p[1]}">${p[0]}</a>`:p[0];
 d.innerHTML=`<h3>${link}</h3><p>${p[2]}</p>`+(p[1].startsWith('http')?'':`<span class="tag">${p[1]}</span>`)
   +p[3].map(t=>`<span class="tag">${t}</span>`).join('');
 projBox.append(d)});

/* ---- cursor follower kitty ---- */
const fol=document.getElementById('follower');drawPet(fol,PETS[0],5);
let fx=innerWidth/2,fy=innerHeight/2,tx=fx,ty=fy;
addEventListener('pointermove',e=>{tx=e.clientX+18;ty=e.clientY+22});
(function follow(t){fx+=(tx-fx)*.07;fy+=(ty-fy)*.07;
 const bob=Math.sin((t||0)/180)*4;
 fol.style.transform=`translate(${fx}px,${fy+bob}px)`;
 requestAnimationFrame(follow)})();
</script>
</body>
</html>
"""

html = html.replace("__DOTS__", json.dumps(compact, separators=(",", ":")))
html = html.replace("__GW__", str(dots["w"])).replace("__GH__", str(dots["h"]))
html = html.replace("__PETS__", json.dumps(pet_data, separators=(",", ":")))
os.makedirs(f"{ROOT}/docs", exist_ok=True)
open(f"{ROOT}/docs/index.html", "w").write(html)
print("docs/index.html", len(html), "dots", len(compact), "pets", len(pet_data))
