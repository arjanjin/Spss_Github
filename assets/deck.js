// SPSS 1020106 slide engine: ←/→ Space PgUp/PgDn Home/End, F fullscreen, O overview, P print
(function(){
  const deck=document.getElementById('deck');
  const slides=[...deck.querySelectorAll('.slide')];
  const bar=document.getElementById('bar');
  const N=slides.length; let i=0;
  slides.forEach((s,k)=>{const f=s.querySelector('.pg'); if(f) f.textContent=(k+1)+' / '+N;});
  function fit(){
    if(document.body.classList.contains('overview')) return;
    const sc=Math.min(window.innerWidth/1280,window.innerHeight/720)*0.98;
    deck.style.transform='scale('+sc+')';
  }
  function go(n,push){
    i=Math.max(0,Math.min(N-1,n));
    slides.forEach((s,k)=>s.classList.toggle('active',k===i));
    bar.style.width=((i+1)/N*100)+'%';
    if(push!==false) history.replaceState(null,'','#'+(i+1));
  }
  function overview(on){
    document.body.classList.toggle('overview',on);
    if(on){deck.style.transform='none';slides.forEach(s=>{if(!s.parentElement.classList.contains('ovwrap')){const w=document.createElement('div');w.className='ovwrap';s.before(w);w.appendChild(s);}});
      slides[i].scrollIntoView({block:'center'});}
    else{slides.forEach(s=>{const w=s.parentElement;if(w.classList.contains('ovwrap')){w.before(s);w.remove();}});fit();}
  }
  slides.forEach((s,k)=>s.addEventListener('click',e=>{if(document.body.classList.contains('overview')){go(k);overview(false);}}));
  document.addEventListener('keydown',e=>{
    if(e.ctrlKey||e.metaKey||e.altKey) return;
    const k=e.key;
    if(['ArrowRight','PageDown',' ','ArrowDown','Enter'].includes(k)){e.preventDefault();go(i+1);}
    else if(['ArrowLeft','PageUp','ArrowUp','Backspace'].includes(k)){e.preventDefault();go(i-1);}
    else if(k==='Home') go(0); else if(k==='End') go(N-1);
    else if(k==='f'||k==='F'){document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen();}
    else if(k==='o'||k==='O'||k==='Escape'){overview(!document.body.classList.contains('overview')&&k!=='Escape');}
    else if(k==='p'||k==='P'){window.print();}
  });
  let tx=null;
  document.addEventListener('touchstart',e=>{tx=e.touches[0].clientX},{passive:true});
  document.addEventListener('touchend',e=>{if(tx===null)return;const d=e.changedTouches[0].clientX-tx;if(Math.abs(d)>50)go(i+(d<0?1:-1));tx=null;});
  document.getElementById('stage').addEventListener('click',e=>{
    if(document.body.classList.contains('overview')||e.target.closest('a,button')) return;
    go(i+(e.clientX>window.innerWidth*0.35?1:-1));
  });
  const hb=id=>document.getElementById(id);
  hb('bPrev').onclick=()=>go(i-1); hb('bNext').onclick=()=>go(i+1);
  hb('bOv').onclick=()=>overview(!document.body.classList.contains('overview'));
  hb('bFs').onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen();
  hb('bPr').onclick=()=>window.print();
  window.addEventListener('resize',fit);
  window.addEventListener('hashchange',()=>{const h=parseInt(location.hash.slice(1));if(!isNaN(h)&&h-1!==i)go(h-1,false);});
  window.addEventListener('beforeprint',()=>{if(document.body.classList.contains('overview'))overview(false);deck.style.transform='none'});
  window.addEventListener('afterprint',fit);
  const h=parseInt(location.hash.slice(1)); go(isNaN(h)?0:h-1,false); fit();
})();
