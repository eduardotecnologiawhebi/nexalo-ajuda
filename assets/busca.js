(function(){var q=document.getElementById('q'),r=document.getElementById('res');if(!q)return;var D=null;
function n(s){return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'')}
function esc(s){return s.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function run(){var t=n(q.value).split(/\s+/).filter(Boolean);if(!t.length){r.hidden=true;return}
var o=D.map(function(a){var h=n(a.t),b=n(a.d+' '+a.c+' '+a.x),s=0;for(var i=0;i<t.length;i++){if(h.indexOf(t[i])>-1)s+=5;else if(b.indexOf(t[i])>-1)s+=1;else return null}return{a:a,s:s}}).filter(Boolean).sort(function(x,y){return y.s-x.s}).slice(0,8);
r.hidden=false;r.innerHTML=o.length?o.map(function(m){return '<a href="'+m.a.u+'"><b>'+esc(m.a.t)+'</b><span>'+esc(m.a.d)+'</span></a>'}).join(''):'<p>Nenhum resultado. Tente outra palavra ou escreva para suporte@nexalo.com.br.</p>'}
q.addEventListener('input',function(){if(D)return run();fetch('/busca.json').then(function(x){return x.json()}).then(function(j){D=j;run()})})})();
