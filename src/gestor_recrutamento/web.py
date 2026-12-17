"""Trilingual page (EN default / PT / ES, localStorage)."""
PAGE = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1270 — Recruitment Manager</title>
<style>
*{box-sizing:border-box}:root{--ac:#38bdf8;--ac2:#0ea5e9}
body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;color:#f1f5f9;background:radial-gradient(900px 500px at 15% -10%,#38bdf833,transparent),radial-gradient(800px 500px at 110% 110%,#0ea5e92e,transparent),#04141f;min-height:100vh}
.wrap{max-width:1080px;margin:0 auto;padding:28px 20px 48px}
header{display:flex;flex-wrap:wrap;gap:16px;align-items:center;justify-content:space-between}
.brand{display:flex;gap:14px;align-items:center;flex-wrap:wrap}
.logo{width:52px;height:52px;border-radius:16px;background:linear-gradient(135deg,var(--ac),var(--ac2));display:grid;place-items:center;font-weight:900;color:#111827;font-size:19px}
h1{margin:0;font-size:clamp(26px,4vw,40px)}.sub{margin:2px 0 0;color:#cbd5e1}
.langs{display:flex;gap:8px}.langs button,.pillbtn{border:1px solid rgba(255,255,255,.3);background:rgba(255,255,255,.07);color:#f1f5f9;border-radius:999px;padding:9px 16px;cursor:pointer;font-weight:700}
.langs button.on{background:var(--ac);color:#111827;border-color:var(--ac)}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px;margin:26px 0}
.kpi,.card{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:22px;padding:20px;backdrop-filter:blur(10px)}
.kpi span{color:var(--ac);font-weight:700;text-transform:uppercase;font-size:13px;letter-spacing:.06em}
.kpi b{display:block;font-size:clamp(30px,5vw,44px);margin-top:6px;overflow-wrap:anywhere}
h2{font-size:clamp(20px,3vw,28px)}.row{display:flex;justify-content:space-between;align-items:baseline;gap:12px;flex-wrap:wrap}
.bar{height:14px;border-radius:999px;background:rgba(255,255,255,.12);overflow:hidden;margin:12px 0}
.bar i{display:block;height:100%;border-radius:999px;background:linear-gradient(90deg,var(--ac2),var(--ac))}
.pillbtn{margin-top:18px}p{color:#cbd5e1}footer{margin-top:30px;color:#94a3b8;font-size:14px}
.funnel{display:flex;flex-direction:column;align-items:center;gap:10px}.stage{border:1px solid rgba(255,255,255,.25);cursor:pointer;color:#fff;border-radius:16px;padding:14px 20px;display:flex;justify-content:space-between;gap:16px;background:linear-gradient(90deg,var(--ac2),var(--ac));font-size:17px;min-width:min(320px,90%)}.stage.sel{outline:3px solid #fff}.hint{text-align:center;color:#cbd5e1}
</style></head><body><div class="wrap">
<header><div class="brand"><div class="logo">1270</div><div><h1 data-i18n="k_title"></h1><p class="sub" data-i18n="k_sub"></p></div></div>
<nav class="langs"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<section class="kpis"><div class="kpi"><span data-i18n="k_kpi1"></span><b>—</b></div><div class="kpi"><span data-i18n="k_kpi2"></span><b>—</b></div><div class="kpi"><span data-i18n="k_kpi3"></span><b>—</b></div></section>
<h2 data-i18n="k_hero"></h2>
<div class="funnel" id="items"></div><p class="hint" id="detail" data-i18n="k_click"></p>
<p id="msg"></p><footer data-i18n="k_note"></footer></div>
<script>
const I18N={"en": {k_title: "Recruitment Manager", k_sub: "Candidate funnel and indicators", k_hero: "Candidates by stage", k_kpi1: "Applicants", k_kpi2: "Hire rate", k_kpi3: "Bottleneck", k_ok: "Demo data loaded locally.", k_err: "Could not load local demo data.", k_note: "Local and private · 127.0.0.1 only · no cloud", k_conv: "conversion from previous stage", k_days: "avg days", k_click: "Select a stage to inspect it."}, "pt": {k_title: "Gestor de Recrutamento", k_sub: "Funil de candidatos e indicadores", k_hero: "Candidatos por etapa", k_kpi1: "Candidatos", k_kpi2: "Taxa de contratação", k_kpi3: "Gargalo", k_ok: "Dados de demonstração carregados localmente.", k_err: "Não foi possível carregar a demonstração local.", k_note: "Local e privado · só 127.0.0.1 · sem nuvem", k_conv: "conversão da etapa anterior", k_days: "dias médios", k_click: "Selecione uma etapa para inspecionar."}, "es": {k_title: "Gestor de Reclutamiento", k_sub: "Embudo de candidatos e indicadores", k_hero: "Candidatos por etapa", k_kpi1: "Candidatos", k_kpi2: "Tasa de contratación", k_kpi3: "Cuello de botella", k_ok: "Datos de demostración cargados localmente.", k_err: "No se pudo cargar la demostración local.", k_note: "Local y privado · solo 127.0.0.1 · sin nube", k_conv: "conversión de la etapa anterior", k_days: "días medios", k_click: "Selecciona una etapa para inspeccionarla."}};
let lang=localStorage.getItem("ara1270-lang")||"en"; if(!I18N[lang])lang="en";
let data=null;
function kpis(){document.querySelectorAll(".kpi b").forEach((e,i)=>e.textContent=data.kpis[i]);}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const t=I18N[lang];kpis();
 document.getElementById("items").innerHTML=data.items.map((i,x)=>`<button class="stage" data-x="${x}" style="width:${Math.max(i.pct,18)}%"><b>${i.label}</b><span>${i.value}</span></button>`).join("");
 document.querySelectorAll(".stage").forEach(b=>b.onclick=()=>{const i=data.items[+b.dataset.x];
  document.querySelectorAll(".stage").forEach(s=>s.classList.remove("sel"));b.classList.add("sel");
  document.getElementById("detail").textContent=i.label+": "+i.value+" · "+i.conv.toFixed(1)+"% "+t.k_conv+" · "+i.days+" "+t.k_days;});}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1270-lang",lang);apply();});
apply();
(async()=>{try{const r=await fetch("/api/demo");if(!r.ok)throw 0;data=await r.json();render();
 document.getElementById("msg").textContent=I18N[lang].k_ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].k_err;}})();
</script></body></html>
'''
