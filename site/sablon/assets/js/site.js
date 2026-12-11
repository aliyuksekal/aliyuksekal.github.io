(function(){
  var kok=document.documentElement;
  function kaydet(v){try{localStorage.setItem('matali-tema',v)}catch(e){}}
  var dug=document.querySelector('.tema-dug');
  if(dug)dug.addEventListener('click',function(){
    var yeni=kok.getAttribute('data-tema')==='acik'?'koyu':'acik';
    kok.setAttribute('data-tema',yeni);kaydet(yeni);
    var m=document.querySelector('meta[name="theme-color"]');if(m)m.content=yeni==='acik'?'#F5F4EF':'#07080C';
  });
  var md=document.querySelector('.menu-dug');
  if(md)md.addEventListener('click',function(){var a=document.body.classList.toggle('menu-acik');md.setAttribute('aria-expanded',a)});
  document.querySelectorAll('.nav a').forEach(function(a){a.addEventListener('click',function(){document.body.classList.remove('menu-acik')})});

  var bar=document.querySelector('.bar');
  function kay(){if(bar)bar.classList.toggle('kaydi',scrollY>8)}
  addEventListener('scroll',kay,{passive:true});kay();


  function icerikBaslat(){
  // belirme
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('gor');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
    document.querySelectorAll('.bel').forEach(function(el){io.observe(el)});
  }else document.querySelectorAll('.bel').forEach(function(el){el.classList.add('gor')});

  // kart parlaması
  document.querySelectorAll('.kart').forEach(function(k){
    k.addEventListener('pointermove',function(e){var r=k.getBoundingClientRect();k.style.setProperty('--mx',(e.clientX-r.left)+'px');k.style.setProperty('--my',(e.clientY-r.top)+'px')});
  });

  // sayaç
  document.querySelectorAll('[data-say]').forEach(function(el){
    var hedef=+el.getAttribute('data-say'),ek=el.getAttribute('data-ek')||'',b=false;
    var o=new IntersectionObserver(function(es){if(es[0].isIntersecting&&!b){b=true;var t0=performance.now();(function f(t){var p=Math.min(1,(t-t0)/1200);el.textContent=Math.round(hedef*(1-Math.pow(1-p,3)))+ek;if(p<1)requestAnimationFrame(f)})(t0)}});
    o.observe(el);
  });

  // terminal
  var term=document.querySelector('[data-terminal]');
  if(term){
    var satirlar=JSON.parse(term.getAttribute('data-terminal')),i=0;
    var esc=function(s){return s.replace(/[&<>]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;'}[c]})};
    function oynat(){
      var s=satirlar[i%satirlar.length],k=0,yaz='';
      (function harf(){
        if(!term.isConnected)return;if(k<=s.k.length){term.innerHTML='<span class="p">$</span> <span class="k">'+esc(s.k.slice(0,k))+'</span><span class="cur"></span>';k++;setTimeout(harf,38+Math.random()*40)}
        else{setTimeout(function(){var ek=new Array(Math.max(0,3-s.c.length)+1).join('\n');term.innerHTML='<span class="p">$</span> <span class="k">'+esc(s.k)+'</span>\n'+s.c.slice(0,3).map(function(c){return'<span class="ok">✓</span> '+esc(c)}).join('\n')+ek+'\n<span class="p">$</span> <span class="cur"></span>';i++;setTimeout(oynat,3200)},350)}
      })();
    }
    if(matchMedia('(prefers-reduced-motion: reduce)').matches){var s=satirlar[0];term.innerHTML='<span class="p">$</span> <span class="k">'+esc(s.k)+'</span>\n'+s.c.map(function(c){return'<span class="ok">✓</span> '+esc(c)}).join('\n')}
    else oynat();
  }

  // filtre + arama
  var filtre=document.querySelector('[data-filtre]');
  if(filtre){
    var kartlar=[].slice.call(filtre.parentElement.querySelectorAll('[data-tur]')),aktif='hepsi',q='';
    var bos=document.querySelector('[data-bos]');
    function uygula(){
      var n=0;
      kartlar.forEach(function(k){
        var ok=(aktif==='hepsi'||k.getAttribute('data-tur').split(' ').indexOf(aktif)>-1)&&(!q||k.getAttribute('data-ara').indexOf(q)>-1);
        k.classList.toggle('gizli',!ok);if(ok)n++;
      });
      if(bos)bos.classList.toggle('gizli',n>0);
    }
    filtre.querySelectorAll('.cip').forEach(function(c){c.addEventListener('click',function(){
      filtre.querySelectorAll('.cip').forEach(function(x){x.setAttribute('aria-pressed','false')});
      c.setAttribute('aria-pressed','true');aktif=c.getAttribute('data-deger');uygula();
    })});
    var inp=filtre.querySelector('input');
    if(inp)inp.addEventListener('input',function(){q=inp.value.toLocaleLowerCase('tr').trim();uygula()});
  }

  // ışık kutusu
  var isik=document.querySelector('.isik');
  if(isik){
    var resimler=[].slice.call(document.querySelectorAll('.ekranlar button')),idx=0,img=isik.querySelector('img');
    function goster(n){idx=(n+resimler.length)%resimler.length;img.src=resimler[idx].getAttribute('data-buyuk');img.alt=resimler[idx].querySelector('img').alt;isik.classList.add('acik');document.body.style.overflow='hidden'}
    function kapat(){isik.classList.remove('acik');document.body.style.overflow=''}
    resimler.forEach(function(b,n){b.addEventListener('click',function(){goster(n)})});
    isik.querySelector('.kapat').addEventListener('click',kapat);
    isik.querySelector('.onc').addEventListener('click',function(e){e.stopPropagation();goster(idx-1)});
    isik.querySelector('.snr').addEventListener('click',function(e){e.stopPropagation();goster(idx+1)});
    isik.addEventListener('click',function(e){if(e.target===isik)kapat()});
    if(window.__isikTus)removeEventListener('keydown',window.__isikTus);window.__isikTus=function(e){if(!isik.classList.contains('acik'))return;if(e.key==='Escape')kapat();if(e.key==='ArrowLeft')goster(idx-1);if(e.key==='ArrowRight')goster(idx+1)};addEventListener('keydown',window.__isikTus);
    var x0=null;isik.addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});
    isik.addEventListener('touchend',function(e){if(x0===null)return;var d=e.changedTouches[0].clientX-x0;if(Math.abs(d)>50)goster(idx+(d<0?1:-1));x0=null});
  }
  }
  icerikBaslat();

  // Google Play'den her gün güncellenen kopya: aliyuksekal.github.io/site-canli
  // Bu sayfanın sürümü eskiyse içerik oradan yenilenir; hosting'e tekrar dosya yüklemek gerekmez.
  var CANLI=window.MATALI_CANLI||'https://aliyuksekal.github.io/site-canli/', M=window.MATALI;
  function canliYenile(){
    if(!M||!window.fetch||!window.DOMParser||location.href.indexOf(CANLI)===0)return;
    fetch(CANLI+'surum.json',{cache:'no-store'}).then(function(r){return r.ok?r.json():null}).then(function(v){
      if(!v||!v.surum||v.surum===M.surum)return;
      if((v.sayfalar||[]).indexOf(M.sayfa)<0)return;
      return fetch(CANLI+M.sayfa,{cache:'no-store'}).then(function(r){return r.ok?r.text():null}).then(function(h){
        if(!h)return;
        var d=new DOMParser().parseFromString(h,'text/html'),taban=CANLI+M.sayfa,burasi=location.href;
        var bilinen={};(M.sayfalar||[]).forEach(function(p){bilinen[p]=1});
        ['main','footer'].forEach(function(etiket){
          var yeni=d.querySelector(etiket),eski=document.querySelector(etiket);if(!yeni||!eski)return;
          yeni.querySelectorAll('[src],[href],[data-buyuk]').forEach(function(el){
            ['src','href','data-buyuk'].forEach(function(a){
              var x=el.getAttribute(a);if(!x||/^(#|mailto:|tel:|https?:|data:)/.test(x))return;
              var mutlak=new URL(x,taban).href;
              if(a==='href'&&/\.html(#.*)?$/.test(mutlak)&&mutlak.indexOf(CANLI)===0){
                var yol=mutlak.slice(CANLI.length).split('#')[0];
                if(bilinen[yol]){el.setAttribute(a,new URL(M.kok+mutlak.slice(CANLI.length),burasi).href);return}
              }
              el.setAttribute(a,mutlak);
            });
          });
          yeni.querySelectorAll('.bel').forEach(function(e){e.classList.add('gor')});
          eski.innerHTML=yeni.innerHTML;
        });
        icerikBaslat();
      });
    }).catch(function(){});
  }
  canliYenile();
})();
