"""Drift Radarı arayüzü: tema, animasyonlar ve HTML bileşenleri."""
import html as _html

MAVI, CAMGOBEGI, TURUNCU, KIRMIZI, YESIL = "#4FB3E8", "#38E1C6", "#FF9F43", "#FF5D5D", "#3DDC84"
SEVIYE_RENK = {"DÜŞÜK": YESIL, "ORTA": TURUNCU, "YÜKSEK": KIRMIZI}


def tr(x, d=3):
    return f"{x:.{d}f}".replace(".", ",")


def tek_satir(s):
    """Markdown'ın girintiyi kod bloğu sanmaması için HTML'i tek satıra indirir."""
    return "".join(l.strip() for l in s.splitlines())


CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@500&display=swap');
:root { --mavi:#4FB3E8; --camgobegi:#38E1C6; --turuncu:#FF9F43; --kirmizi:#FF5D5D; --yesil:#3DDC84; --kart:rgba(16,34,56,.72); --cizgi:rgba(79,179,232,.18); }
html, body, [data-testid="stAppViewContainer"] { font-family:'Inter', sans-serif; }
[data-testid="stAppViewContainer"] {
  background:
    radial-gradient(1200px 600px at 85% -10%, rgba(79,179,232,.16), transparent 60%),
    radial-gradient(900px 500px at -10% 110%, rgba(56,225,198,.10), transparent 60%),
    linear-gradient(rgba(79,179,232,.045) 1px, transparent 1px) 0 0/44px 44px,
    linear-gradient(90deg, rgba(79,179,232,.045) 1px, transparent 1px) 0 0/44px 44px,
    #08131F;
}
[data-testid="stHeader"] { background:transparent; }
[data-testid="stSidebar"] { background:linear-gradient(180deg,#0C1C2F,#08131F); border-right:1px solid var(--cizgi); }
h1, h2, h3, h4 { font-family:'Rubik', sans-serif !important; letter-spacing:-.01em; }

/* ---------- kahraman alanı ---------- */
.hero { display:flex; align-items:center; gap:34px; padding:26px 32px; margin:-8px 0 22px; border-radius:22px;
  background:linear-gradient(135deg, rgba(16,34,56,.92), rgba(10,24,40,.75)); border:1px solid var(--cizgi);
  box-shadow:0 20px 60px rgba(0,0,0,.35), inset 0 1px 0 rgba(255,255,255,.04); animation:yuksel .8s cubic-bezier(.2,.8,.2,1) both; }
.radar { position:relative; width:132px; height:132px; flex:none; border-radius:50%;
  background:radial-gradient(circle, rgba(56,225,198,.10) 0 30%, transparent 31%),
    repeating-radial-gradient(circle, transparent 0 21px, rgba(56,225,198,.28) 22px 23px);
  border:2px solid rgba(56,225,198,.5); box-shadow:0 0 40px rgba(56,225,198,.25), inset 0 0 30px rgba(56,225,198,.12); overflow:hidden; }
.radar::before { content:""; position:absolute; inset:0; border-radius:50%;
  background:conic-gradient(from 0deg, rgba(56,225,198,.55), rgba(56,225,198,0) 70deg, transparent 360deg);
  animation:tara 3.2s linear infinite; }
.radar::after { content:""; position:absolute; left:50%; top:0; bottom:0; width:1px; background:rgba(56,225,198,.25); box-shadow:0 0 0 0 transparent; }
.radar .eksen { position:absolute; top:50%; left:0; right:0; height:1px; background:rgba(56,225,198,.25); }
.radar .nokta { position:absolute; width:9px; height:9px; border-radius:50%; background:var(--turuncu); box-shadow:0 0 12px var(--turuncu); animation:nabiz 1.6s ease-in-out infinite; }
.hero-baslik { font-family:'Rubik',sans-serif !important; font-size:3.4rem !important; font-weight:700; line-height:1.05; margin:0;
  background:linear-gradient(90deg,#E6EDF5,#4FB3E8,#38E1C6,#E6EDF5); background-size:300% 100%;
  -webkit-background-clip:text; background-clip:text; color:transparent; animation:akis 8s ease-in-out infinite; }
.hero-alt { font-size:1.2rem; color:#A9BCD0; margin:8px 0 14px; }
.rozetler { display:flex; gap:10px; flex-wrap:wrap; }
.rozet { font-size:.82rem; font-weight:600; padding:6px 12px; border-radius:999px; color:#CFE6F5; background:rgba(79,179,232,.12); border:1px solid rgba(79,179,232,.28); }
.rozet b { color:var(--camgobegi); }

/* ---------- sekmeler ve düğmeler ---------- */
.stTabs [data-baseweb="tab-list"] { gap:8px; background:rgba(16,34,56,.6); padding:6px; border-radius:14px; border:1px solid var(--cizgi); }
.stTabs [data-baseweb="tab"] { border-radius:10px; padding:10px 18px; font-weight:600; transition:background .25s, transform .25s; }
.stTabs [data-baseweb="tab"]:hover { background:rgba(79,179,232,.12); transform:translateY(-1px); }
.stTabs [aria-selected="true"] { color:#FFFFFF !important; box-shadow:0 0 24px rgba(56,225,198,.25); background:linear-gradient(135deg, rgba(79,179,232,.35), rgba(56,225,198,.25)) !important; }
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"] { display:none; }
.stButton > button[kind="primary"], .stButton > button[data-testid="stBaseButton-primary"] {
  background:linear-gradient(90deg,#2A8BC4,#38E1C6); color:#06121E; font-weight:700; font-size:1.05rem; border:0; border-radius:14px; padding:.75rem 1rem;
  box-shadow:0 8px 30px rgba(56,225,198,.25); transition:transform .2s, box-shadow .2s; }
.stButton > button[kind="primary"]:hover, .stButton > button[data-testid="stBaseButton-primary"]:hover { transform:translateY(-2px); box-shadow:0 12px 40px rgba(56,225,198,.45); color:#06121E; }

/* ---------- kartlar ---------- */
.kart { background:var(--kart); border:1px solid var(--cizgi); border-radius:18px; padding:20px 22px; backdrop-filter:blur(6px);
  transition:transform .25s, box-shadow .25s, border-color .25s; animation:yuksel .7s cubic-bezier(.2,.8,.2,1) both; }
.kart:hover { transform:translateY(-4px); box-shadow:0 16px 40px rgba(0,0,0,.35); border-color:rgba(79,179,232,.45); }
.kart-baslik { font-size:.85rem; letter-spacing:.08em; text-transform:uppercase; color:#8FA6BD; font-weight:600; margin-bottom:6px; }
.kpi-izgara { display:grid; grid-template-columns:repeat(4,1fr); gap:16px; margin:8px 0 18px; }
.kpi-deger { font-family:'Rubik',sans-serif; font-size:2.4rem; font-weight:700; color:#F2F7FC; line-height:1.1; }
.kpi-not { font-size:.85rem; color:#8FA6BD; margin-top:4px; }

/* ---------- alarm kutusu ---------- */
.alarm { position:relative; overflow:hidden; display:flex; align-items:center; gap:26px; padding:26px 30px; margin:14px 0 18px; border-radius:20px;
  background:linear-gradient(135deg, color-mix(in srgb, var(--r) 22%, #0C1C2F), #0C1C2F 70%); border:1px solid color-mix(in srgb, var(--r) 55%, transparent);
  animation:yuksel .6s cubic-bezier(.2,.8,.2,1) both, parla 2.4s ease-in-out .6s infinite; }
.alarm::after { content:""; position:absolute; inset:0; background:linear-gradient(110deg, transparent 30%, rgba(255,255,255,.08) 50%, transparent 70%); transform:translateX(-100%); animation:isik 2.8s ease-in-out .4s infinite; }
.alarm-isik { width:64px; height:64px; flex:none; border-radius:50%; background:var(--r); box-shadow:0 0 0 0 var(--r); animation:dalga 1.8s ease-out infinite; }
.alarm-ust { font-size:.85rem; letter-spacing:.12em; font-weight:700; color:color-mix(in srgb, var(--r) 70%, white); }
.alarm-seviye { font-family:'Rubik',sans-serif; font-size:2.6rem; font-weight:700; color:#FFFFFF; line-height:1.1; }
.alarm-oneri { font-size:1.15rem; color:#D7E3EE; margin-top:4px; }

/* ---------- animasyonlu çubuklar ---------- */
.cubuk-liste { display:flex; flex-direction:column; gap:9px; }
.cubuk-satir { display:grid; grid-template-columns:130px 1fr 64px; align-items:center; gap:12px; font-size:.95rem;
  opacity:0; animation:belir .5s ease-out forwards; }
.cubuk-ad { color:#D7E3EE; text-align:right; font-family:'JetBrains Mono',monospace; font-size:.9rem; overflow:hidden; text-overflow:ellipsis; white-space:nowrap; }
.cubuk-iz { height:14px; border-radius:999px; background:rgba(143,166,189,.12); overflow:hidden; }
.cubuk { height:100%; border-radius:999px; width:var(--w); transform-origin:left; animation:buyu 1s cubic-bezier(.2,.8,.2,1) both; }
.cubuk-deger { color:#A9BCD0; font-size:.88rem; font-variant-numeric:tabular-nums; }
.lejant { display:flex; gap:16px; font-size:.85rem; color:#A9BCD0; margin:2px 0 12px; }
.lejant span::before { content:""; display:inline-block; width:10px; height:10px; border-radius:3px; margin-right:6px; background:var(--c); vertical-align:-1px; }
.cift { display:flex; flex-direction:column; gap:4px; }

/* ---------- yıl kartları ---------- */
.yil-izgara { display:grid; grid-template-columns:repeat(7,1fr); gap:12px; margin:6px 0 20px; }
.yil-kart { text-align:center; padding:14px 8px; border-radius:16px; background:var(--kart); border:1px solid color-mix(in srgb, var(--r) 50%, transparent);
  opacity:0; animation:pat .55s cubic-bezier(.2,1.4,.4,1) forwards; transition:transform .25s; }
.yil-kart:hover { transform:translateY(-4px) scale(1.03); }
.yil-yil { font-family:'Rubik',sans-serif; font-size:1.3rem; font-weight:700; }
.yil-oran { font-size:1.6rem; font-weight:700; color:var(--r); font-family:'Rubik',sans-serif; }
.yil-f1 { font-size:.8rem; color:#8FA6BD; }

/* ---------- tek haber ---------- */
.cip { display:inline-block; margin:4px 6px 4px 0; padding:6px 12px; border-radius:999px; font-family:'JetBrains Mono',monospace; font-size:.9rem;
  background:rgba(79,179,232,.14); border:1px solid rgba(79,179,232,.35); color:#CFE6F5; opacity:0; animation:pat .45s cubic-bezier(.2,1.4,.4,1) forwards; }
.cip.yeni { background:rgba(255,159,67,.14); border-color:rgba(255,159,67,.5); color:#FFD2A6; }
.cip.yeni { animation:pat .45s cubic-bezier(.2,1.4,.4,1) forwards, nabizcip 1.8s ease-in-out .6s infinite; }
.tahmin-kart { text-align:center; padding:26px 18px; }
.tahmin-ad { font-family:'Rubik',sans-serif; font-size:2.3rem; font-weight:700; background:linear-gradient(90deg,#4FB3E8,#38E1C6); -webkit-background-clip:text; background-clip:text; color:transparent; }
.halka { width:120px; height:120px; border-radius:50%; margin:12px auto 6px; display:grid; place-items:center;
  background:conic-gradient(var(--camgobegi) calc(var(--p) * 1%), rgba(143,166,189,.15) 0); animation:dondur 1s cubic-bezier(.2,.8,.2,1) both; }
.halka span { width:92px; height:92px; border-radius:50%; background:#0C1C2F; display:grid; place-items:center; font-family:'Rubik',sans-serif; font-size:1.5rem; font-weight:700; }

/* ---------- değer ---------- */
.dev-sayi { font-family:'Rubik',sans-serif; font-size:3.2rem; font-weight:700; line-height:1; }
.mesaj { margin-top:18px; padding:20px 24px; border-radius:18px; font-size:1.15rem; color:#E6EDF5;
  background:linear-gradient(135deg, rgba(56,225,198,.18), rgba(79,179,232,.10)); border:1px solid rgba(56,225,198,.35); animation:yuksel .8s ease-out .3s both; }

@keyframes tara { to { transform:rotate(360deg); } }
@keyframes nabiz { 0%,100% { transform:scale(.7); opacity:.4; } 50% { transform:scale(1.25); opacity:1; } }
@keyframes akis { 0%,100% { background-position:0% 50%; } 50% { background-position:100% 50%; } }
@keyframes yuksel { from { opacity:0; transform:translateY(18px); } to { opacity:1; transform:none; } }
@keyframes belir { from { opacity:0; transform:translateX(-10px); } to { opacity:1; transform:none; } }
@keyframes buyu { from { transform:scaleX(0); } to { transform:scaleX(1); } }
@keyframes pat { from { opacity:0; transform:scale(.6); } to { opacity:1; transform:none; } }
@keyframes parla { 0%,100% { box-shadow:0 0 0 0 transparent; } 50% { box-shadow:0 0 38px -6px var(--r); } }
@keyframes dalga { 0% { box-shadow:0 0 0 0 color-mix(in srgb, var(--r) 70%, transparent); } 100% { box-shadow:0 0 0 22px transparent; } }
@keyframes isik { 0% { transform:translateX(-100%); } 60%,100% { transform:translateX(100%); } }
@keyframes dondur { from { transform:rotate(-90deg) scale(.7); opacity:0; } to { transform:none; opacity:1; } }
@keyframes nabizcip { 0%,100% { box-shadow:0 0 0 0 transparent; } 50% { box-shadow:0 0 16px rgba(255,159,67,.45); } }
@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation:none !important; transition:none !important; opacity:1 !important; } }
</style>
"""


def hero(n_egitim, egitim_f1):
    n = f"{n_egitim:,}".replace(",", ".")
    return tek_satir(f"""
    <div class="hero">
      <div class="radar"><div class="eksen"></div>
        <div class="nokta" style="left:72%;top:30%"></div>
        <div class="nokta" style="left:30%;top:64%;animation-delay:.6s;background:#38E1C6;box-shadow:0 0 12px #38E1C6"></div>
        <div class="nokta" style="left:58%;top:76%;animation-delay:1.1s"></div></div>
      <div>
        <div class="hero-baslik">Drift Radarı</div>
        <div class="hero-alt">Modeliniz eskimeye başladığında, müşterileriniz fark etmeden önce siz bilin.</div>
        <div class="rozetler">
          <span class="rozet">İzlenen model: <b>TF-IDF + Logistic Regression</b></span>
          <span class="rozet">Eğitim: <b>2014–2015 · {n} haber</b></span>
          <span class="rozet">Eğitim içi başarı: <b>{tr(egitim_f1)}</b></span>
          <span class="rozet">Etiket gerektirmez</span>
        </div>
      </div>
    </div>""")


def alarm(seviye, oran, oneri, baslik):
    r = SEVIYE_RENK[seviye]
    return tek_satir(f"""
    <div class="alarm" style="--r:{r}">
      <div class="alarm-isik"></div>
      <div><div class="alarm-ust">DRIFT SEVİYESİ · {_html.escape(baslik.upper())}</div>
        <div class="alarm-seviye">{seviye} · {tr(oran, 2)}×</div>
        <div class="alarm-oneri">Öneri: {_html.escape(oneri)}</div></div>
    </div>""")


def kpi_kartlari(kartlar):
    """kartlar: [(başlık, değer metni, not)]"""
    ic = "".join(f'<div class="kart" style="animation-delay:{i * .08:.2f}s"><div lang="tr" class="kart-baslik">{b}</div>'
                 f'<div class="kpi-deger">{d}</div><div class="kpi-not">{n}</div></div>' for i, (b, d, n) in enumerate(kartlar))
    return f'<div class="kpi-izgara">{ic}</div>'


def cubuklar(satirlar, renk, en_buyuk=None, bicim=lambda v: tr(v, 1), gecikme=0.0, ad_genislik=130):
    """satirlar: [(etiket, değer)] → animasyonlu yatay çubuklar."""
    en_buyuk = en_buyuk or max(abs(v) for _, v in satirlar) or 1
    ic = "".join(
        f'<div class="cubuk-satir" style="grid-template-columns:{ad_genislik}px 1fr 72px;animation-delay:{gecikme + i * .06:.2f}s">'
        f'<div class="cubuk-ad" title="{_html.escape(str(e))}">{_html.escape(str(e))}</div>'
        f'<div class="cubuk-iz"><div class="cubuk" style="--w:{max(abs(v) / en_buyuk * 100, 2):.1f}%;background:{renk};animation-delay:{gecikme + i * .06:.2f}s"></div></div>'
        f'<div class="cubuk-deger">{bicim(v)}</div></div>'
        for i, (e, v) in enumerate(satirlar))
    return f'<div class="cubuk-liste">{ic}</div>'


def cift_cubuklar(satirlar, renk1, renk2):
    """satirlar: [(etiket, değer1, değer2)] oranlar 0–1."""
    m = max(max(a, b) for _, a, b in satirlar) or 1
    ic = ""
    for i, (e, a, b) in enumerate(satirlar):
        g = i * .08
        ic += (f'<div class="cubuk-satir" style="grid-template-columns:130px 1fr 112px;animation-delay:{g:.2f}s"><div class="cubuk-ad">{_html.escape(e)}</div><div class="cift">'
               f'<div class="cubuk-iz"><div class="cubuk" style="--w:{max(a / m * 100, 1.5):.1f}%;background:{renk1};animation-delay:{g:.2f}s"></div></div>'
               f'<div class="cubuk-iz"><div class="cubuk" style="--w:{max(b / m * 100, 1.5):.1f}%;background:{renk2};animation-delay:{g + .1:.2f}s"></div></div></div>'
               f'<div class="cubuk-deger">%{tr(a * 100, 0)} → %{tr(b * 100, 0)}</div></div>')
    return f'<div class="cubuk-liste">{ic}</div>'


def yil_kartlari(df):
    ic = "".join(
        f'<div class="yil-kart" style="--r:{SEVIYE_RENK[r.seviye]};animation-delay:{i * .12:.2f}s">'
        f'<div class="yil-yil">{r.yil}</div><div class="yil-oran">{tr(r.oran, 2)}×</div>'
        f'<div class="yil-f1">{r.seviye} · F1 {tr(r.macro_f1)}</div></div>'
        for i, r in enumerate(df.itertuples()))
    return f'<div class="yil-izgara">{ic}</div>'


def cipler(kelimeler, yeni=False):
    return "".join(f'<span class="cip{" yeni" if yeni else ""}" style="animation-delay:{i * .07:.2f}s">{_html.escape(k)}</span>'
                   for i, k in enumerate(kelimeler))


def halka(kategori, olasilik):
    return tek_satir(f"""
    <div class="kart tahmin-kart"><div lang="tr" class="kart-baslik">Modelin tahmini</div>
      <div class="tahmin-ad">{_html.escape(kategori)}</div>
      <div class="halka" style="--p:{olasilik * 100:.1f}"><span>%{tr(olasilik * 100, 0)}</span></div>
      <div class="kpi-not">emin</div></div>""")


# ---------------------------------------------------------------- panel (demo sayfası) bileşenleri
PANEL_CSS = """
<style>
.birim-notu{font-size:.74rem;color:#7F93A8;margin:-4px 0 10px;letter-spacing:.01em}

[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"], [data-testid="stSidebarCollapseButton"] { display:none !important; }
[data-testid="stMainBlockContainer"], .block-container { max-width:1320px !important; padding-top:2.6rem !important; }
/* üst çubuk */
.ust-cubuk { display:flex; align-items:center; justify-content:space-between; gap:18px; padding:14px 20px; border-radius:18px; margin-bottom:18px;
  background:rgba(12,28,47,.8); border:1px solid var(--cizgi); backdrop-filter:blur(10px); animation:yuksel .6s ease-out both; }
.ust-sol { display:flex; align-items:center; gap:14px; }
.mini-radar { width:42px; height:42px; border-radius:50%; border:2px solid rgba(56,225,198,.6); position:relative; overflow:hidden; box-shadow:0 0 18px rgba(56,225,198,.35); }
.mini-radar::before { content:""; position:absolute; inset:0; background:conic-gradient(rgba(56,225,198,.75), transparent 80deg); animation:tara 2.4s linear infinite; }
.ust-baslik { font-family:'Rubik',sans-serif; font-size:1.35rem; font-weight:700; color:#F2F7FC; line-height:1.1; }
.ust-alt { font-size:.85rem; color:#8FA6BD; }
.durum { display:flex; gap:10px; flex-wrap:wrap; justify-content:flex-end; }
.durum span { font-size:.8rem; font-weight:600; padding:6px 12px; border-radius:999px; background:rgba(79,179,232,.1); border:1px solid rgba(79,179,232,.25); color:#CFE6F5; }
.durum .canli { color:#3DDC84; border-color:rgba(61,220,132,.4); background:rgba(61,220,132,.08); }
.durum .canli::before { content:"●"; margin-right:6px; animation:nabiz 1.4s infinite; display:inline-block; }
/* ayar kartı */
.ayar-baslik { font-family:'Rubik',sans-serif; font-size:1.05rem; font-weight:600; color:#F2F7FC; margin:2px 0 2px; }
.ayar-alt { font-size:.85rem; color:#8FA6BD; margin-bottom:6px; }
[data-testid="stVerticalBlockBorderWrapper"]:has(.ayar-isaret) { background:rgba(12,28,47,.75) !important; border:1px solid var(--cizgi) !important; border-radius:20px !important; }
/* hap seçiciler */
[data-testid="stButtonGroup"] button { border-radius:999px !important; border:1px solid rgba(79,179,232,.28) !important; background:rgba(16,34,56,.7) !important;
  color:#CFE6F5 !important; font-weight:600 !important; transition:all .2s !important; }
[data-testid="stButtonGroup"] button:hover { border-color:#38E1C6 !important; transform:translateY(-1px); }
[data-testid="stButtonGroup"] button[aria-checked="true"], [data-testid="stButtonGroup"] button[kind$="Active"], [data-testid="stButtonGroup"] button[data-testid$="Active"] {
  background:linear-gradient(90deg,#2A8BC4,#38E1C6) !important; color:#06121E !important; border-color:transparent !important; box-shadow:0 6px 20px rgba(56,225,198,.3) !important; }
/* tarama animasyonu ve boş durum */
.tarama, .bos { display:flex; flex-direction:column; align-items:center; justify-content:center; gap:22px; min-height:420px; border-radius:22px;
  background:radial-gradient(500px 260px at 50% 30%, rgba(56,225,198,.10), transparent 70%), rgba(12,28,47,.6); border:1px solid var(--cizgi); animation:yuksel .4s ease-out both; }
.tarama-radar { width:190px; height:190px; border-radius:50%; position:relative; overflow:hidden;
  background:repeating-radial-gradient(circle, transparent 0 28px, rgba(56,225,198,.25) 29px 30px); border:2px solid rgba(56,225,198,.55); box-shadow:0 0 60px rgba(56,225,198,.25); }
.tarama-radar::before { content:""; position:absolute; inset:0; background:conic-gradient(rgba(56,225,198,.7), transparent 70deg); animation:tara 1.2s linear infinite; }
.bos .tarama-radar::before { animation-duration:4s; opacity:.6; }
.tarama-radar i { position:absolute; width:10px; height:10px; border-radius:50%; background:#FF9F43; box-shadow:0 0 14px #FF9F43; opacity:0; animation:blip 1.2s ease-out infinite; }
.adimlar { display:flex; flex-direction:column; gap:8px; min-width:340px; }
.adimlar div { font-size:.95rem; color:#8FA6BD; opacity:0; animation:adim .4s ease-out forwards; }
.adimlar div::before { content:"✓"; color:#38E1C6; font-weight:700; margin-right:10px; }
.ilerleme { width:340px; height:6px; border-radius:999px; background:rgba(143,166,189,.15); overflow:hidden; }
.ilerleme div { height:100%; width:100%; border-radius:999px; background:linear-gradient(90deg,#2A8BC4,#38E1C6); transform-origin:left; animation:buyu 1.8s ease-in-out both; }
.bos-baslik { font-family:'Rubik',sans-serif; font-size:1.4rem; font-weight:600; color:#F2F7FC; }
.bos-alt { color:#8FA6BD; text-align:center; max-width:420px; }
@keyframes blip { 0% { opacity:0; transform:scale(.4); } 30% { opacity:1; transform:scale(1.2); } 100% { opacity:0; transform:scale(.8); } }
@keyframes adim { from { opacity:0; transform:translateX(-8px); } to { opacity:1; transform:none; } }
</style>
"""


def ust_cubuk(n_egitim, egitim_f1):
    n = f"{n_egitim:,}".replace(",", ".")
    return tek_satir(f"""
    <div class="ust-cubuk">
      <div class="ust-sol"><div class="mini-radar"></div>
        <div><div class="ust-baslik">Drift Radarı · Kontrol paneli</div><div class="ust-alt">İzlenen model: TF-IDF + Logistic Regression · 2014–2015 ile eğitildi</div></div></div>
      <div class="durum"><span class="canli">Sistem aktif</span><span>{n} eğitim haberi</span><span>Eğitim içi başarı {tr(egitim_f1)}</span><span>Etiket gerektirmez</span></div>
    </div>""")


def tarama_animasyonu(n_yeni):
    n = f"{n_yeni:,}".replace(",", ".")
    adimlar = [f"{n} yeni metin okunuyor", "Kelime dağılımı çıkarılıyor", "Aynı boyutta gürültü tabanı hesaplanıyor",
               "Yükselen kelimeler bulunuyor (log-odds)", "Modelin tahmin dağılımı karşılaştırılıyor"]
    ic = "".join(f'<div style="animation-delay:{.25 + i * .3:.2f}s">{a}</div>' for i, a in enumerate(adimlar))
    return tek_satir(f"""
    <div class="tarama">
      <div class="tarama-radar"><i style="left:65%;top:28%"></i><i style="left:30%;top:60%;animation-delay:.4s"></i><i style="left:55%;top:75%;animation-delay:.8s"></i></div>
      <div class="adimlar">{ic}</div>
      <div class="ilerleme"><div></div></div>
    </div>""")


def bos_durum():
    return tek_satir("""
    <div class="bos"><div class="tarama-radar"></div>
      <div class="bos-baslik">Taramaya hazır</div>
      <div class="bos-alt">Soldan izlemek istediğiniz veriyi seçin ve <b>Radarı çalıştır</b>’a basın. Sonuç birkaç saniye içinde burada görünecek.</div></div>""")
