#!/usr/bin/env python3
"""Builds docs/web/index.html (Vynk Web) from the app's index.html. Run after every release."""
import re,sys
src=open('app/src/main/assets/index.html',encoding='utf-8').read()
shim='''<script>
window.__WEB=true;
(function(){var K='vkw_state',N='vkw_net',g=function(k){try{return localStorage.getItem(k)||''}catch(e){return''}},st=function(k,v){try{localStorage.setItem(k,v)}catch(e){}};
var t={buildNo:function(){return 999},load:function(){return g(K)},save:function(v){st(K,v)},netGet:function(){return g(N)},netSession:function(v){st(N,v||'')},
openUrl:function(u){window.open(u,'_blank')},checkKey:function(){return false},otaOk:function(){return false},bioOk:function(){return false},sttOk:function(){return false},locOk:function(){return false},camOk:function(){return true},micOk:function(){return true},lastCrash:function(){return''}};
window.Android=new Proxy(t,{get:function(o,k){return k in o?o[k]:function(){return''}}});})();
</script>'''
m=re.search(r'<head[^>]*>',src)
out=src[:m.end()]+shim+src[m.end():]
out=out.replace('</head>','<meta name="robots" content="noindex"><title>Vynk Web</title></head>',1)
open('docs/web/index.html','w',encoding='utf-8').write(out)
print('ok',len(out))
