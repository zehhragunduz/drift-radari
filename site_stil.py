"""Tanıtım sitesinin (landing page) teması: kaydırmayla beliren bölümler, sayaçlar, radar, kayan gündem şeridi."""

SITE_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;600;700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500&display=swap');
@property --n { syntax:'<integer>'; initial-value:0; inherits:false; }
[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"], [data-testid="stSidebarCollapseButton"] { display:none !important; }
[data-testid="stMainBlockContainer"], .block-container { max-width:1240px !important; padding-top:3.2rem !important; padding-bottom:0 !important; }
[data-testid="stHeaderActionElements"], .site h1 a, .site h2 a { display:none !important; }
.site h1, .site h2 { padding:0 !important; }
[data-testid="stMarkdownContainer"] p { margin:0; }
.site { font-family:'Inter',sans-serif; color:#E6EDF5; }
.site h1, .site h2, .site h3 { font-family:'Rubik',sans-serif !important; margin:0; letter-spacing:-.02em; color:#F2F7FC; }
.site a { text-decoration:none; }

/* ---------- üst menü ---------- */
.nav { position:relative; z-index:50; display:flex; align-items:center; justify-content:space-between; padding:16px 22px; margin:8px 0 0;
  border-radius:18px; background:rgba(8,19,31,.72); backdrop-filter:blur(14px); border:1px solid rgba(79,179,232,.16); }
.logo { display:flex; align-items:center; gap:10px; font-family:'Rubik',sans-serif; font-weight:700; font-size:1.25rem; color:#F2F7FC; }
.logo-radar { width:30px; height:30px; border-radius:50%; border:2px solid #38E1C6; position:relative; overflow:hidden; box-shadow:0 0 14px rgba(56,225,198,.4); }
.logo-radar::before { content:""; position:absolute; inset:0; background:conic-gradient(rgba(56,225,198,.8), transparent 80deg); animation:tara 2.4s linear infinite; }
.menu { display:flex; gap:28px; }
.menu a { color:#A9BCD0; font-weight:500; font-size:.98rem; transition:color .2s; }
.menu a:hover { color:#38E1C6; }
.btn { display:inline-flex; align-items:center; gap:8px; padding:13px 24px; border-radius:999px; font-weight:700; font-size:1rem; transition:transform .2s, box-shadow .2s, background .2s; }
.btn-ana { background:linear-gradient(90deg,#2A8BC4,#38E1C6); color:#06121E !important; box-shadow:0 10px 34px rgba(56,225,198,.28); }
.btn-ana:hover { transform:translateY(-2px); box-shadow:0 14px 44px rgba(56,225,198,.5); }
.btn-ikinci { color:#E6EDF5 !important; border:1px solid rgba(230,237,245,.25); background:rgba(255,255,255,.03); }
.btn-ikinci:hover { border-color:#38E1C6; color:#38E1C6 !important; }
.btn-kucuk { padding:10px 18px; font-size:.92rem; }

/* ---------- giriş ---------- */
.hero { display:grid; grid-template-columns:1.15fr .85fr; gap:40px; align-items:center; min-height:600px; padding:56px 8px 36px; }
.ust-etiket { display:inline-flex; align-items:center; gap:10px; padding:7px 14px; border-radius:999px; font-size:.86rem; font-weight:600; color:#38E1C6;
  background:rgba(56,225,198,.08); border:1px solid rgba(56,225,198,.3); margin-bottom:24px; animation:yuksel .8s ease-out both; }
.ust-etiket i { width:8px; height:8px; border-radius:50%; background:#38E1C6; box-shadow:0 0 10px #38E1C6; animation:nabiz 1.6s infinite; }
.hero h1 { font-size:4.6rem !important; line-height:1.02 !important; font-weight:800 !important; animation:yuksel .9s .1s ease-out both; }
.parlak { background:linear-gradient(90deg,#4FB3E8,#38E1C6,#FF9F43,#4FB3E8); background-size:300% 100%; -webkit-background-clip:text; background-clip:text; color:transparent; animation:akis 7s ease-in-out infinite; }
.hero-metin { font-size:1.25rem; line-height:1.6; color:#A9BCD0; margin:26px 0 34px !important; max-width:600px; animation:yuksel .9s .25s ease-out both; }
.hero-btn { display:flex; gap:14px; flex-wrap:wrap; animation:yuksel .9s .4s ease-out both; }
.sahne { position:relative; height:500px; display:grid; place-items:center; animation:belir 1.2s .2s ease-out both; }
.buyuk-radar { position:relative; width:440px; height:440px; border-radius:50%;
  background:radial-gradient(circle, rgba(56,225,198,.08) 0 25%, transparent 26%), repeating-radial-gradient(circle, transparent 0 54px, rgba(56,225,198,.22) 55px 56px);
  border:2px solid rgba(56,225,198,.45); box-shadow:0 0 90px rgba(56,225,198,.18), inset 0 0 70px rgba(56,225,198,.1); overflow:hidden; }
.buyuk-radar::before { content:""; position:absolute; inset:0; border-radius:50%; background:conic-gradient(from 0deg, rgba(56,225,198,.5), rgba(56,225,198,0) 75deg, transparent 360deg); animation:tara 4s linear infinite; }
.buyuk-radar .h, .buyuk-radar .v { position:absolute; background:rgba(56,225,198,.2); }
.buyuk-radar .h { left:0; right:0; top:50%; height:1px; } .buyuk-radar .v { top:0; bottom:0; left:50%; width:1px; }
.hedef { position:absolute; width:12px; height:12px; border-radius:50%; background:#FF9F43; box-shadow:0 0 16px #FF9F43; animation:nabiz 2s ease-in-out infinite; }
.hedef.mavi { background:#38E1C6; box-shadow:0 0 16px #38E1C6; }
.kelime-hedef { position:absolute; font-family:'JetBrains Mono',monospace; font-size:.85rem; color:#FFD2A6; opacity:.9; animation:nabiz 2s ease-in-out infinite; }
.yuzen { position:absolute; padding:16px 20px; border-radius:18px; background:rgba(16,34,56,.88); backdrop-filter:blur(10px); border:1px solid rgba(255,159,67,.45);
  box-shadow:0 20px 50px rgba(0,0,0,.45); animation:yuz 5s ease-in-out infinite; }
.yuzen.alt { border-color:rgba(61,220,132,.45); animation-delay:-2.5s; }
.yuzen b { font-family:'Rubik',sans-serif; font-size:1.35rem; }
.yuzen small { display:block; color:#8FA6BD; font-size:.82rem; margin-top:2px; }
.serit { display:grid; grid-template-columns:repeat(4,1fr); gap:16px; padding:8px 0 30px; }
.serit div { padding:18px 20px; border-radius:16px; background:rgba(16,34,56,.55); border:1px solid rgba(79,179,232,.14); animation:yuksel .8s ease-out both; }
.serit b { display:block; font-family:'Rubik',sans-serif; font-size:1.7rem; color:#F2F7FC; }
.serit span { color:#8FA6BD; font-size:.9rem; }

/* ---------- bölümler ---------- */
.bolum { padding:96px 8px 30px; }
.bolum-etiket { font-size:.85rem; font-weight:700; letter-spacing:.14em; text-transform:uppercase; color:#38E1C6; margin-bottom:14px; }
.bolum h2 { font-size:3rem !important; line-height:1.1 !important; font-weight:700 !important; max-width:900px; }
.bolum-metin { font-size:1.2rem; color:#A9BCD0; line-height:1.6; margin-top:16px !important; max-width:760px; }
.goster { animation:goster linear both; animation-timeline:view(); animation-range:entry 0% cover 28%; }
.izgara-2 { display:grid; grid-template-columns:1fr 1fr; gap:22px; margin-top:44px; }
.izgara-3 { display:grid; grid-template-columns:repeat(3,1fr); gap:22px; margin-top:44px; }
.izgara-4 { display:grid; grid-template-columns:repeat(4,1fr); gap:18px; margin-top:44px; }
.kutu { position:relative; padding:30px; border-radius:24px; background:linear-gradient(160deg, rgba(20,40,64,.85), rgba(12,26,42,.85));
  border:1px solid rgba(79,179,232,.16); transition:transform .3s, border-color .3s, box-shadow .3s; overflow:hidden; }
.kutu:hover { transform:translateY(-6px); border-color:rgba(56,225,198,.45); box-shadow:0 24px 60px rgba(0,0,0,.4); }
.kutu h3 { font-size:1.35rem !important; margin-bottom:10px !important; }
.kutu p { color:#A9BCD0; line-height:1.6; font-size:1rem; }
.kutu-ikon { width:52px; height:52px; border-radius:16px; display:grid; place-items:center; font-size:1.5rem; margin-bottom:18px;
  background:linear-gradient(135deg, rgba(79,179,232,.25), rgba(56,225,198,.15)); border:1px solid rgba(56,225,198,.3); }

/* ---------- sayaçlar ---------- */
.sayac { font-family:'Rubik',sans-serif; font-weight:800; line-height:1; font-variant-numeric:tabular-nums;
  animation:say 2.2s cubic-bezier(.2,.8,.2,1) both; animation-timeline:view(); animation-range:entry 10% cover 40%; counter-reset:n var(--n); }
.sayac::after { content:counter(n); }
.sayac.ondalik::before { content:"0,"; }
.sayac.arti::before { content:"+"; }
.sayac.eksi::before { content:"−"; }
.sayac.ondalik-arti::before { content:"+"; }
.sayac.ondalik-arti::after { content:counter(n); }
.sayi-dev { font-size:6rem; }
.problem { display:grid; grid-template-columns:1fr auto 1fr auto 1fr; gap:22px; align-items:stretch; margin-top:48px; }
.problem .kutu { text-align:center; padding:40px 24px; }
.ok { align-self:center; font-size:2.4rem; color:#4FB3E8; animation:kay 1.6s ease-in-out infinite; }
.altyazi { color:#8FA6BD; margin-top:12px !important; font-size:1rem; }

/* ---------- gündem şeridi ---------- */
.serit-dis { margin-top:44px; overflow:hidden; border-radius:22px; border:1px solid rgba(79,179,232,.16); background:rgba(12,26,42,.6);
  mask-image:linear-gradient(90deg, transparent, #000 8%, #000 92%, transparent); -webkit-mask-image:linear-gradient(90deg, transparent, #000 8%, #000 92%, transparent); }
.serit-ic { display:flex; gap:18px; width:max-content; padding:26px 0; animation:akan 38s linear infinite; }
.serit-dis:hover .serit-ic { animation-play-state:paused; }
.olay { display:flex; align-items:center; gap:14px; padding:14px 20px; border-radius:16px; background:rgba(20,40,64,.85); border:1px solid rgba(79,179,232,.18); white-space:nowrap; }
.olay b { font-family:'Rubik',sans-serif; color:#4FB3E8; font-size:1.1rem; }
.olay code { font-family:'JetBrains Mono',monospace; color:#FFD2A6; background:rgba(255,159,67,.1); border:1px solid rgba(255,159,67,.3); padding:4px 10px; border-radius:999px; font-size:.9rem; }

/* ---------- nasıl çalışır ---------- */
.adim-no { font-family:'Rubik',sans-serif; font-size:3.2rem; font-weight:800; line-height:1; background:linear-gradient(180deg,#4FB3E8,rgba(79,179,232,.15)); -webkit-background-clip:text; background-clip:text; color:transparent; margin-bottom:10px; }
.sonuc-bant { margin-top:22px; display:flex; align-items:center; justify-content:space-between; gap:20px; flex-wrap:wrap; padding:24px 30px; border-radius:22px;
  background:linear-gradient(90deg, rgba(56,225,198,.14), rgba(79,179,232,.08)); border:1px solid rgba(56,225,198,.35); }
.sonuc-bant h3 { font-size:1.4rem !important; }
.seviyeler { display:flex; gap:12px; flex-wrap:wrap; }
.seviye { padding:10px 16px; border-radius:999px; font-weight:700; font-size:.95rem; border:1px solid var(--r); color:var(--r); background:color-mix(in srgb, var(--r) 12%, transparent); }

/* ---------- kanıtlar ---------- */
.kiyas { margin-top:22px; display:flex; flex-direction:column; gap:14px; }
.kiyas-satir { display:grid; grid-template-columns:150px 1fr 60px; gap:12px; align-items:center; font-size:.95rem; color:#A9BCD0; }
.kiyas-iz { height:16px; border-radius:999px; background:rgba(143,166,189,.12); overflow:hidden; }
.kiyas-dolu { height:100%; width:var(--w); border-radius:999px; background:var(--c); transform-origin:left; animation:buyu 1.6s cubic-bezier(.2,.8,.2,1) both; animation-timeline:view(); animation-range:entry 0% cover 35%; }
.kiyas-satir b { color:#F2F7FC; font-family:'Rubik',sans-serif; }
.vurgu { margin-top:20px !important; padding:14px 18px; border-radius:14px; background:rgba(255,159,67,.08); border-left:3px solid #FF9F43; color:#FFD9B5 !important; }
.vurgu.yesil { background:rgba(56,225,198,.08); border-left-color:#38E1C6; color:#BDF5EA !important; }
.yillar { display:grid; grid-template-columns:repeat(4,1fr); gap:8px; margin-top:20px; }
.yil { text-align:center; padding:10px 4px; border-radius:12px; border:1px solid var(--r); background:color-mix(in srgb, var(--r) 10%, transparent); }
.yil b { display:block; font-family:'Rubik',sans-serif; color:#F2F7FC; } .yil span { color:var(--r); font-weight:700; font-size:.9rem; }

/* ---------- şeffaflık ve pilot ---------- */
.liste { list-style:none; padding:0; margin:18px 0 0; display:flex; flex-direction:column; gap:12px; }
.liste li { display:flex; gap:12px; color:#C3D0DC; line-height:1.5; font-size:1rem; }
.liste li::before { content:"◆"; color:#4FB3E8; font-size:.8rem; margin-top:5px; }
.pilot { margin:96px 0 40px; padding:64px 56px; border-radius:32px; text-align:center; position:relative; overflow:hidden;
  background:radial-gradient(600px 300px at 20% 0%, rgba(56,225,198,.25), transparent 70%), radial-gradient(600px 300px at 90% 100%, rgba(79,179,232,.25), transparent 70%), #0E2036;
  border:1px solid rgba(56,225,198,.35); }
.pilot h2 { font-size:3rem !important; max-width:820px; margin:0 auto !important; }
.pilot .bolum-metin { margin:18px auto 34px !important; }
.pilot-adim { display:flex; justify-content:center; gap:14px; flex-wrap:wrap; margin-bottom:36px; }
.pilot-adim span { padding:10px 18px; border-radius:999px; background:rgba(8,19,31,.6); border:1px solid rgba(79,179,232,.25); color:#CFE6F5; font-weight:600; }
.alt-bilgi { display:flex; justify-content:space-between; gap:20px; flex-wrap:wrap; padding:26px 8px 40px; border-top:1px solid rgba(79,179,232,.14); color:#6F8399; font-size:.88rem; }

@keyframes tara { to { transform:rotate(360deg); } }
@keyframes nabiz { 0%,100% { transform:scale(.75); opacity:.55; } 50% { transform:scale(1.2); opacity:1; } }
@keyframes akis { 0%,100% { background-position:0% 50%; } 50% { background-position:100% 50%; } }
@keyframes yuksel { from { opacity:0; transform:translateY(24px); } to { opacity:1; transform:none; } }
@keyframes belir { from { opacity:0; transform:scale(.92); } to { opacity:1; transform:none; } }
@keyframes goster { from { opacity:0; transform:translateY(60px); } to { opacity:1; transform:none; } }
@keyframes say { from { --n:0; } to { --n:var(--hedef); } }
@keyframes buyu { from { transform:scaleX(0); } to { transform:scaleX(1); } }
@keyframes yuz { 0%,100% { transform:translateY(0); } 50% { transform:translateY(-14px); } }
@keyframes kay { 0%,100% { transform:translateX(0); opacity:.6; } 50% { transform:translateX(8px); opacity:1; } }
@keyframes akan { to { transform:translateX(-50%); } }
@media (max-width: 900px) {
  .hero, .izgara-2, .izgara-3, .problem { grid-template-columns:1fr; } .izgara-4, .serit { grid-template-columns:1fr 1fr; }
  .menu, .sahne, .ok { display:none; } .hero h1 { font-size:3rem !important; }
}
@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation:none !important; transition:none !important; opacity:1 !important; --n:var(--hedef); } }
</style>
"""
