"""Trilingual page (EN/PT/ES)."""

PAGINA_HTML = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1362 Regional Culinary Archive</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:Georgia,serif;background:#07170d;color:#f0fdf4;background-image:repeating-linear-gradient(0deg,rgba(34,197,94,.07) 0 2px,transparent 2px 34px)}
.wrap{max-width:1080px;margin:auto;padding:28px 18px 60px}
header{display:flex;flex-wrap:wrap;gap:16px;align-items:flex-end;justify-content:space-between}
h1{font-size:clamp(32px,6vw,52px);margin:0;line-height:1.04}h1 span{color:#4ade80}
.slogan{color:#86efac;font-size:18px;max-width:580px}
.lang{display:flex;gap:6px;flex-wrap:wrap}.lang button{border:1px solid #15803d;background:rgba(255,255,255,.06);color:#dcfce7;padding:8px 16px;border-radius:999px;cursor:pointer;font-weight:700}
.lang button.on{background:#22c55e;color:#052e16}
.tabs{display:flex;flex-wrap:wrap;gap:6px;margin-top:24px}
.tab{background:rgba(34,197,94,.25);border:1px solid rgba(74,222,128,.5);border-bottom:0;border-radius:14px 14px 0 0;padding:8px 18px;font-weight:700}
.card{background:rgba(255,255,255,.06);backdrop-filter:blur(12px);border:1px solid rgba(74,222,128,.4);border-radius:0 24px 24px 24px;padding:22px}
.big{font-size:58px;font-weight:800;color:#a3e635;line-height:1}
textarea{width:100%;min-height:140px;border-radius:16px;border:1px solid #166534;background:#0a2413;color:#f0fdf4;padding:14px;font-family:ui-monospace,monospace}
.btn{background:linear-gradient(90deg,#22c55e,#a3e635);border:0;color:#052e16;font-weight:800;padding:13px 22px;border-radius:999px;cursor:pointer;margin:12px 8px 0 0}
.btn.ghost{background:rgba(255,255,255,.08);color:#f0fdf4}
.ficha{background:rgba(240,253,244,.07);border-left:5px solid #22c55e;border-radius:0 16px 16px 0;padding:12px 16px;margin:12px 0;overflow-wrap:anywhere}
.pill{display:inline-block;background:rgba(163,230,53,.16);color:#d9f99d;border-radius:999px;padding:4px 12px;margin:3px;font-weight:700}
.note{color:#7fb98e}
</style></head><body><div class="wrap">
<header><div><h1>ARA 1362 <span data-i18n="title"></span></h1><p class="slogan" data-i18n="slogan"></p></div>
<nav class="lang" aria-label="language"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<div class="tabs"><span class="tab" data-i18n="tabRecords"></span><span class="tab" data-i18n="tabMeta"></span><span class="tab" data-i18n="tabDecades"></span></div>
<section class="card"><label for="inp" data-i18n="input"></label>
<textarea id="inp">[{"id":"RC-001","title":"Tacacá card","region":"North","year":1974,"source":"market notebook","ingredients":["tucupi","jambu"],"preservation":"digitized card","notes":"Cuia bowl."}]</textarea>
<button class="btn" id="run" data-i18n="run"></button><button class="btn ghost" id="demo" data-i18n="demo"></button>
<div class="big" id="avg">–</div><p data-i18n="avg"></p>
<p class="note" id="dups"></p><div id="decades"></div>
<h2 data-i18n="records"></h2><div id="out"></div>
<p class="note" data-i18n="note"></p><p class="note" id="health"></p></section>
</div>
<script>
const I18N={
en:{
"title":"Regional Culinary Archive",
"slogan":"Old recipe cards, preserved with honest metadata, drawer by drawer.",
"tabRecords":"Records",
"tabMeta":"Metadata",
"tabDecades":"Decades",
"input":"Your culinary records (JSON)",
"run":"File the records",
"demo":"Load demo",
"avg":"average metadata completeness",
"records":"Filed records",
"duplicates":"Duplicate ids",
"none":"none",
"complete":"complete",
"missing":"missing",
"note":"Local and private: everything runs on 127.0.0.1, nothing leaves this machine.",
"error":"Could not file: check the JSON and try again.",
"ready":"Local server ready"
},
pt:{
"title":"Arquivo de Culinária Regional",
"slogan":"Fichas de receitas antigas, preservadas com metadados honestos, gaveta a gaveta.",
"tabRecords":"Registros",
"tabMeta":"Metadados",
"tabDecades":"Décadas",
"input":"Seus registros culinários (JSON)",
"run":"Arquivar os registros",
"demo":"Carregar demo",
"avg":"completude média dos metadados",
"records":"Registros arquivados",
"duplicates":"Ids duplicados",
"none":"nenhum",
"complete":"completo",
"missing":"faltando",
"note":"Local e privado: tudo roda em 127.0.0.1, nada sai desta máquina.",
"error":"Não deu para arquivar: confira o JSON e tente de novo.",
"ready":"Servidor local pronto"
},
es:{
"title":"Archivo de Cocina Regional",
"slogan":"Fichas de recetas antiguas, preservadas con metadatos honestos, cajón a cajón.",
"tabRecords":"Registros",
"tabMeta":"Metadatos",
"tabDecades":"Décadas",
"input":"Tus registros culinarios (JSON)",
"run":"Archivar los registros",
"demo":"Cargar demo",
"avg":"completitud media de los metadatos",
"records":"Registros archivados",
"duplicates":"Ids duplicados",
"none":"ninguno",
"complete":"completo",
"missing":"faltan",
"note":"Local y privado: todo funciona en 127.0.0.1, nada sale de esta máquina.",
"error":"No se pudo archivar: revisa el JSON e inténtalo de nuevo.",
"ready":"Servidor local listo"
}};
let lang=localStorage.getItem("ara1362-lang")||"en"; if(!I18N[lang])lang="en";
function t(k){return I18N[lang][k]||k}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=t(e.dataset.i18n));
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1362-lang",lang);apply();});
function render(d){document.getElementById("avg").textContent=d.average_completeness+"%";
 document.getElementById("dups").textContent=t("duplicates")+": "+(d.duplicates.length?d.duplicates.join(", "):t("none"));
 document.getElementById("decades").innerHTML=d.decades.map(x=>'<span class="pill">'+x.decade+" ×"+x.count+"</span>").join("");
 document.getElementById("out").innerHTML=d.items.map(i=>'<div class="ficha"><strong>'+i.id+" · "+i.title+"</strong> ("+i.region+", "+i.year+")<br>"+i.completeness+"% · "+(i.missing.length?t("missing")+" "+i.missing.join(", "):t("complete"))+"</div>").join("");}
async function load(url,opts){try{const r=await fetch(url,opts);if(!r.ok)throw 0;render(await r.json());}
 catch(e){document.getElementById("out").textContent=t("error");}}
document.getElementById("demo").onclick=()=>load("/api/demo");
document.getElementById("run").onclick=()=>load("/api/archive",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("inp").value});
apply();load("/api/demo");
fetch("/api/health").then(r=>r.json()).then(h=>document.getElementById("health").textContent=t("ready")+" · "+h.agente+":"+h.porta);
</script></body></html>
'''
