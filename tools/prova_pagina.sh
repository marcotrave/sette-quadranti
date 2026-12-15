#!/usr/bin/env bash
# Screenshot della pagina con i dati veri, per provare una modifica prima di pubblicarla (solo manutenzione, non per le
# sessioni automatiche). Nel cloud la rete blocca Google Fonts e cdnjs: lo script scarica d3, topojson e i caratteri
# da npm in una cartella temporanea e li serve al browser al loro posto.
# Uso:  bash tools/prova_pagina.sh [pagina.html] [cartella_uscita]
#   pagina: file nella radice del repository (predefinito index.html; per una prova: copia in prova.html,
#   NON pubblicarla). Uscita: predefinito /tmp/prova-pagina. Produce computer.png, computer-intera.png,
#   telefono.png, telefono-intera.png, evidenza.png, cerca.png ed elenca gli errori del browser.
set -euo pipefail
cd "$(dirname "$0")/.."
PAGINA="${1:-index.html}"; OUT="${2:-/tmp/prova-pagina}"; NP=/tmp/prova-pagina-npm
mkdir -p "$OUT" "$NP"
if [ ! -f "$NP/node_modules/d3/dist/d3.min.js" ]; then
  (cd "$NP" && npm init -y >/dev/null && npm i d3@7.8.5 topojson-client@3 @fontsource/playfair-display \
    @fontsource/libre-franklin @fontsource/source-serif-4 >/dev/null 2>&1)
fi
python3 - "$NP" <<'PY'
import sys; np=sys.argv[1]; out=[]
for pkg,ws in [('playfair-display',['700','900']),('libre-franklin',['400','600','700']),('source-serif-4',['400','600','400-italic'])]:
    for w in ws:
        out.append(open(f'{np}/node_modules/@fontsource/{pkg}/{w}.css').read().replace('./files/',f'https://fontfiles.local/node_modules/@fontsource/{pkg}/files/'))
open(f'{np}/fonts.css','w').write('\n'.join(out))
PY
PORTA=8799
python3 -m http.server $PORTA >/dev/null 2>&1 & SRV=$!
trap 'kill $SRV 2>/dev/null' EXIT
sleep 1
NP="$NP" OUT="$OUT" PAGINA="$PAGINA" PORTA="$PORTA" node -e '
const {chromium}=require("playwright");const fs=require("fs");const NP=process.env.NP+"/",OUT=process.env.OUT,INDIRIZZO=`http://localhost:${process.env.PORTA}/${process.env.PAGINA}`;
(async()=>{const b=await chromium.launch();
for(const [nome,vp,hash,intera,prima] of [["computer",{width:1366,height:900},"",true],["telefono",{width:390,height:844},"",true],["evidenza",{width:1366,height:900},"#evidenza",false],["cerca",{width:1366,height:900},"#cerca",false,"Hormuz"]]){
 const ctx=await b.newContext({viewport:vp,deviceScaleFactor:1});const p=await ctx.newPage();
 await p.route("**/*",r=>{const u=r.request().url();
  if(u.includes("fonts.googleapis.com/css2"))return r.fulfill({contentType:"text/css",body:fs.readFileSync(NP+"fonts.css","utf8")});
  if(u.includes("d3.min.js"))return r.fulfill({contentType:"application/javascript",body:fs.readFileSync(NP+"node_modules/d3/dist/d3.min.js","utf8")});
  if(u.includes("topojson.min.js"))return r.fulfill({contentType:"application/javascript",body:fs.readFileSync(NP+"node_modules/topojson-client/dist/topojson-client.min.js","utf8")});
  if(u.startsWith("https://fontfiles.local/"))return r.fulfill({headers:{"access-control-allow-origin":"*","content-type":"font/woff2"},body:fs.readFileSync(NP+u.slice(24))});
  if(u.startsWith("http://localhost"))return r.continue();return r.abort();});
 const err=[];p.on("console",m=>{if(m.type()==="error")err.push(m.text())});p.on("pageerror",e=>err.push("ERRORE JS: "+e.message));
 await p.goto(INDIRIZZO+hash,{waitUntil:"networkidle",timeout:30000});await p.waitForTimeout(2500);
 if(prima){await p.fill("#qa",prima);await p.waitForTimeout(3000)}
 await p.screenshot({path:`${OUT}/${nome}.png`});if(intera)await p.screenshot({path:`${OUT}/${nome}-intera.png`,fullPage:true});
 const sez=await p.$$eval("h2.sez",h=>h.map(x=>x.textContent.trim().split("\n")[0]));
 console.log(`${nome}: sezioni [${sez.join(" | ")}]; carte ${await p.$$eval(".carta svg",x=>x.length)}; errori ${err.length?err.join(" / "):"nessuno"}`);
 await ctx.close()}
await b.close()})();'
echo "Screenshot in $OUT"
