const fs=require('fs')
for(const p of fs.readdirSync('.',{recursive:true})){
 if(!/\.(?:m?js|html|css)$/.test(p)||p.startsWith('docs/'))continue
 let s=fs.readFileSync(p,'utf8')
 s=s.replace(/(["'\x60(])\/(assets|wonder|my-planet|icons)\//g,'$1/spacepip-lab/$2/')
 .replace(/https:\/\/[\w-]+\.netlify\.app\/assets\/audio\//g,'/spacepip-lab/assets/audio/')
 if(p==='index.html')s=s.replace('async function loadJplMoonAtlas(id,existingTexture){','async function loadJplMoonAtlas(id,existingTexture){ if(window.PIP_LAB_MODE)return;').replace('<head>','<head><meta http-equiv="Content-Security-Policy" content="connect-src \'self\' data: blob:">').replace(/(<script[^>]+src="[^"]+?\.m?js)(?:\?[^"]*)?"/g,'$1?lab=flight01"')
 fs.writeFileSync(p,s)
}
fs.writeFileSync('sw.js',"self.oninstall=e=>e.waitUntil(self.skipWaiting());self.onactivate=e=>e.waitUntil(self.clients.claim());")
fs.copyFileSync('little-moons.js','little-moons-wonder-v2.js')
