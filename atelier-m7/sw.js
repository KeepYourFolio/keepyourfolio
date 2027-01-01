/* Keep Your Folio Mobile 1.19 : fonctionnement hors ligne. 
   Ne met en cache que les fichiers de cette appli (même adresse). Les téléchargements vers
   d’autres sites (base publique) et tout le reste ne passent jamais par ce cache. */
var CACHE="kyflab-3.117.4.47";
var FICHIERS=["./","index.html","manifest.webmanifest","icon-192.png","icon-512.png","icon-512-maskable.png","apple-touch-icon.png","icon-dark-192.png","icon-mono-512.png","jsqr.js","avf.js","qr.js","countries.json","ds/finary.jpg","ds/tr.jpg","ds/bourso.jpg","ds/fortuneo.jpg"].concat(["logos/amundi.png","logos/bourso.png","logos/boursedirect.png","logos/eurazeo.png","logos/ishares.png","logos/bnp.png","logos/vanguard.png","logos/xtrackers.png","logos/wisdomtree.png","logos/berkshire.png","logos/elbit.png","logos/aave.png","logos/ada.png","logos/algo.png","logos/atom.png","logos/avax.png","logos/bch.png","logos/bnb.png","logos/btc.png","logos/dai.png","logos/dash.png","logos/doge.png","logos/dot.png","logos/etc.png","logos/eth.png","logos/fil.png","logos/icp.png","logos/leo.png","logos/link.png","logos/ltc.png","logos/paxg.png","logos/sol.png","logos/trx.png","logos/uni.png","logos/usdc.png","logos/usdt.png","logos/vet.png","logos/wbtc.png","logos/xlm.png","logos/xmr.png","logos/xrp.png","logos/zec.png"]);
/* Installation rapide : seul le noyau est téléchargé avant l’activation (la bannière « Relancer » arrive plus vite).
   Le reste (logos, bibliothèques) est mis en cache ensuite, en arrière-plan ; au pire il l’est à la première utilisation. */
var NOYAU=["./","index.html","manifest.webmanifest","icon-192.png","icon-512.png","apple-touch-icon.png"];
self.addEventListener("install",function(e){e.waitUntil(caches.open(CACHE).then(function(c){return c.addAll(NOYAU)}).then(function(){return self.skipWaiting()}))});
function cacheReste(){return caches.open(CACHE).then(function(c){return Promise.all(FICHIERS.filter(function(u){return NOYAU.indexOf(u)<0}).map(function(u){return c.match(u).then(function(h){return h||c.add(u)}).catch(function(){})}))})}
self.addEventListener("activate",function(e){e.waitUntil(caches.keys().then(function(ks){return Promise.all(ks.filter(function(k){return k.indexOf("kyflab-")===0&&k!==CACHE&&k!=="kyflab-lourd"}).map(function(k){return caches.delete(k)}))}).then(function(){return self.clients.claim()}).then(function(){cacheReste()}))});
/* Partage entrant (Android) : le texte et les images partagés restent en mémoire du service worker, jamais dans un cache,
   jamais dans un journal, jamais envoyé au réseau. La page le réclame une seule fois, puis il est effacé. */
var ATTENTE=null,DUREE_MAX=120000;
self.addEventListener("message",function(e){
  if(!e.data||e.data.type!=="RECLAMER_PARTAGE"||!e.ports||!e.ports[0])return;
  var p=ATTENTE;ATTENTE=null;
  if(p&&Date.now()-p.t>DUREE_MAX)p=null;
  e.ports[0].postMessage(p?{ok:true,title:p.title,text:p.text,files:p.files}:{ok:false})});
var LENT=0;
self.addEventListener("fetch",function(e){
  var r=e.request,u=new URL(r.url);
  if(r.method==="POST"&&u.origin===self.location.origin&&/\/partage-recu$/.test(u.pathname)){
    var sf=(r.headers.get("sec-fetch-site")||"").toLowerCase(),og=r.headers.get("origin");
    if(sf==="cross-site"||(og&&og!=="null"&&og!==self.location.origin)){e.respondWith(Response.redirect(new URL("./",self.registration.scope).href,303));return}
    e.respondWith((async function(){
      try{var fd=await r.formData();ATTENTE={t:Date.now(),title:String(fd.get("title")||""),text:String(fd.get("text")||""),files:fd.getAll("images").filter(function(f){return f&&typeof f==="object"&&f.size>0&&/^image\//.test(f.type||"")}).slice(0,3)}}
      catch(err){ATTENTE=null}
      return Response.redirect(new URL("./?partage=1",self.registration.scope).href,303)})());
    return}
  if(r.method!=="GET"||u.origin!==self.location.origin)return;
  /* lecteur de relevés : réseau d'abord pour recevoir les nouvelles banques, cache si hors ligne */
  if(/\/kyf-pdf\.js$/.test(u.pathname)){e.respondWith(caches.open("kyflab-lourd").then(function(c){return fetch(r,{cache:"no-cache"}).then(function(rep){if(rep&&rep.ok){c.put(r,rep.clone());return rep}return c.match(r).then(function(h){return h||rep})}).catch(function(){return c.match(r)})}));return}
  if(/\/(ocr\/|pdf\/)/.test(u.pathname)){e.respondWith(caches.open("kyflab-lourd").then(function(c){return c.match(r).then(function(h){return (r.cache!=="reload"&&h)||fetch(r).then(function(rep){if(rep&&rep.ok)c.put(r,rep.clone());return rep})})}));return}
  if(u.search.indexOf("partage=")>-1){e.respondWith(fetch(r).catch(function(){return caches.match("index.html")}));return}
  /* logos de l'appli : servis depuis le cache d'abord (le cache change à chaque version), pour s'afficher tout de suite */
  if(/\/logos\/[a-z0-9]+\.png$/.test(u.pathname)){e.respondWith(caches.open(CACHE).then(function(c){return c.match(r).then(function(h){return h||fetch(r).then(function(rep){if(rep&&rep.ok)c.put(r,rep.clone());return rep})})}));return}
  var reseau=fetch(r,(r.mode==="navigate"||/\/(index\.html|sw\.js)?$/.test(u.pathname))?{cache:"no-store"}:undefined).then(function(rep){
    if(rep&&rep.ok){var copie=rep.clone();caches.open(CACHE).then(function(c){c.put(r,copie)})}
    return rep
  });
  function garde(){return caches.match(r).then(function(m){return m||caches.match("index.html")})}
  /* réseau très lent : au bout de 4 secondes, le fichier gardé dans le téléphone est utilisé (le téléchargement continue derrière). Pas pour sw.js, qui sert à repérer les nouvelles versions. */
  if(/\/sw\.js$/.test(u.pathname)){e.respondWith(reseau.catch(garde));return}
  e.waitUntil(reseau.catch(function(){}));
  /* dès qu'un fichier a dépassé le délai, les suivants sont pris tout de suite dans le téléphone pendant une minute (sinon 4 secondes chacun, à la suite) */
  var attente=Date.now()-LENT<60000?0:4000;
  e.respondWith(Promise.race([reseau,new Promise(function(ok){setTimeout(function(){(r.mode==="navigate"?garde():caches.match(r)).then(function(m){if(m){if(attente)LENT=Date.now();ok(m)}})},attente)})]).catch(garde));
});
