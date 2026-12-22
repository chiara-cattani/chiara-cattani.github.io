const NS='http://www.w3.org/2000/svg';
function el(p,n,a,t){const e=document.createElementNS(NS,n);for(const k in a)e.setAttribute(k,a[k]);if(t!=null)e.textContent=t;p.appendChild(e);return e}
function table(box,head,rows){const d=document.createElement('details'),s=document.createElement('summary');s.textContent='Show the numbers';d.appendChild(s);const w=document.createElement('div');w.className='scroll';w.tabIndex=0;const t=document.createElement('table');
 [head,...rows].forEach((r,i)=>{const tr=document.createElement('tr');r.forEach(v=>{const c=document.createElement(i?'td':'th');c.textContent=v;tr.appendChild(c)});t.appendChild(tr)});w.appendChild(t);d.appendChild(w);box.after(d)}
function lines(id,o){const box=document.getElementById(id),W=innerWidth<620?380:720,H=W<720?300:330,L=36,R=o.right||64,T=12,B=28;
 const x=v=>L+(v-o.x0)/(o.x1-o.x0)*(W-L-R),y=v=>T+(o.y1-v)/(o.y1-o.y0)*(H-T-B);
 const s=el(box,'svg',{viewBox:`0 0 ${W} ${H}`,role:'img','aria-label':o.label});
 o.yt.forEach(v=>{el(s,'line',{x1:L,x2:W-R,y1:y(v),y2:y(v),stroke:'#e8e5de'});el(s,'text',{x:L-8,y:y(v)+4,'text-anchor':'end'},v)});
 o.xt.forEach(v=>el(s,'text',{x:x(v),y:H-6,'text-anchor':'middle'},v));
 if(o.ref){el(s,'line',{x1:L,x2:W-R,y1:y(o.ref),y2:y(o.ref),stroke:'#5b6068','stroke-width':1.5,'stroke-dasharray':'6 4'});el(s,'text',{x:W-R,y:y(o.ref)-7,'text-anchor':'end'},'Replacement level 2.1')}
 if(o.band){const b=o.band;el(s,'path',{d:'M'+b.x.map((v,i)=>x(v)+','+y(b.hi[i])).join('L')+'L'+b.x.map((v,i)=>x(v)+','+y(b.lo[i])).reverse().join('L')+'Z',fill:'#2f6db5','fill-opacity':.13})}
 o.s.forEach(q=>{el(s,'path',{d:'M'+q.x.map((v,i)=>x(v).toFixed(1)+','+y(q.y[i]).toFixed(1)).join('L'),fill:'none',stroke:q.c,'stroke-width':2,'stroke-linejoin':'round','stroke-linecap':'round',...(q.dash?{'stroke-dasharray':'2 5'}:{})});
  if(q.end){const n=q.x.length-1;el(s,'circle',{cx:x(q.x[n]),cy:y(q.y[n]),r:4.5,fill:q.c,stroke:'#fff','stroke-width':2});el(s,'text',{x:x(q.x[n])+10,y:y(q.y[n])+5},q.end)}});
 const h=el(s,'line',{y1:T,y2:H-B,stroke:'#8b9098',visibility:'hidden'}),tip=document.createElement('div');tip.className='tip';tip.hidden=true;box.appendChild(tip);
 let cur=o.x1;const show=v=>{cur=Math.max(o.x0,Math.min(o.x1,Math.round(v)));h.setAttribute('x1',x(cur));h.setAttribute('x2',x(cur));h.setAttribute('visibility','visible');tip.replaceChildren();const add=(a,b)=>{const p=document.createElement('div'),z=document.createElement('b');z.textContent=a;p.append(z,' '+b);tip.appendChild(p)};add(cur,'');
  o.s.forEach(q=>{const i=q.x.indexOf(cur);if(i>-1&&!(q.dash&&i==0))add(q.y[i].toFixed(o.dec),q.n)});if(o.band){const i=o.band.x.indexOf(cur);if(i>0)add(o.band.lo[i].toFixed(1)+' to '+o.band.hi[i].toFixed(1),'80% interval')}
  tip.hidden=false;const px=x(cur)/W*box.clientWidth;tip.style.left=(px>box.clientWidth*.6?px-tip.offsetWidth-10:px+10)+'px'},hide=()=>{tip.hidden=true;h.setAttribute('visibility','hidden')};
 s.tabIndex=0;s.addEventListener('pointermove',e=>{const r=s.getBoundingClientRect();show(o.x0+((e.clientX-r.left)/r.width*W-L)/(W-L-R)*(o.x1-o.x0))});s.addEventListener('pointerleave',hide);s.addEventListener('blur',hide);s.addEventListener('focus',()=>show(cur));s.addEventListener('keydown',e=>{if(e.key=='ArrowLeft'||e.key=='ArrowRight'){show(cur+(e.key=='ArrowLeft'?-1:1));e.preventDefault()}});
 return box}
