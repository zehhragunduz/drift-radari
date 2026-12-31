"""Drift Radarı — canlı ürün paneli (demo sayfası)."""
import re
import time
from pathlib import Path

import altair as alt
import duckdb
import joblib
import pandas as pd
import streamlit as st
from sklearn.metrics import f1_score

import stil
from drift_radari import ESIK_ORTA, ESIK_YUKSEK, drift_radari, neden_kelimeler
from stil import CAMGOBEGI, MAVI, TURUNCU, tr

PROJE = Path(__file__).resolve().parent.parent
TAB = PROJE / "outputs" / "tables"

st.markdown(stil.CSS, unsafe_allow_html=True)
st.markdown(stil.PANEL_CSS, unsafe_allow_html=True)


def html(s):
    st.markdown(s, unsafe_allow_html=True)


def koyu(grafik):
    """Altair grafiklerini koyu temaya uydurur."""
    return (grafik.configure(background="transparent", font="Inter")
            .configure_axis(labelColor="#A9BCD0", titleColor="#A9BCD0", gridColor="#1C3350", domainColor="#2C4566", tickColor="#2C4566")
            .configure_view(stroke=None).configure_legend(labelColor="#A9BCD0", titleColor="#A9BCD0"))


# ------------------------------------------------------------------ veri ve model
@st.cache_resource(show_spinner="Model yükleniyor…")
def model_yukle():
    return joblib.load(PROJE / "outputs" / "models" / "model_LR.joblib")


@st.cache_data(show_spinner="Arşiv yükleniyor…")
def arsiv_yukle():
    con = duckdb.connect(str(PROJE / "data" / "ddi37.duckdb"), read_only=True)
    df = con.sql("""
        SELECT d.yil, c.birlesik_kategori AS kategori,
               trim(coalesce(f.baslik, '') || ' ' || coalesce(f.ozet, '')) AS metin
        FROM fact_article f
        JOIN dim_date d     ON f.date_key = d.date_key
        JOIN dim_category c ON f.category_id = c.category_id
        WHERE c.is_stable AND d.yil >= 2014
    """).df()
    con.close()
    return df


@st.cache_data(show_spinner=False)
def tablo(ad):
    return pd.read_csv(TAB / f"{ad}.csv")


@st.cache_data(show_spinner=False)
def tara(anahtar, eski, yeni):
    return drift_radari(eski, yeni, model_yukle())


model = model_yukle()
df = arsiv_yukle()
egitim = df[df["yil"] <= 2015]
EGITIM_F1 = tablo("model_yillara_gore_f1").query("yil == 'egitim_ici_valid' and model == 'LR'")["macro_f1"].iloc[0]

# ------------------------------------------------------------------ üst çubuk ve sekmeler
st.page_link("sayfalar/tanitim.py", label="Ana sayfa", icon=":material/arrow_back:")
html(stil.ust_cubuk(len(egitim), EGITIM_F1))

sekme_izle, sekme_zaman, sekme_haber, sekme_deger = st.tabs(
    [":material/radar: Canlı izleme", ":material/timeline: Zaman çizelgesi",
     ":material/manage_search: Tek haber analizi", ":material/trending_up: Yeniden eğitimin değeri"])

# ------------------------------------------------------------------ 1) canlı izleme
with sekme_izle:
    ayar, sonuc_alani = st.columns([1, 2.3], gap="large")
    gercek = None
    with ayar:
        with st.container(border=True):
            html('<span class="ayar-isaret"></span><div class="ayar-baslik">Tarama ayarları</div><div class="ayar-alt">Hangi veriyi izlemek istiyorsunuz?</div>')
            kaynak = st.segmented_control("Veri kaynağı", ["Arşiv", "Kendi verim"], default="Arşiv",
                                          label_visibility="collapsed", width="stretch") or "Arşiv"
            if kaynak == "Arşiv":
                html('<div class="ayar-alt" style="margin-top:10px">Dönem</div>')
                secenek = st.pills("Dönem", ["Kontrol"] + [str(y) for y in range(2016, 2023)], default="2020",
                                   label_visibility="collapsed") or "2020"
                if secenek == "Kontrol":
                    yari = egitim.sample(frac=0.5, random_state=42)
                    eski_m, yeni_m = yari["metin"], egitim.drop(yari.index)["metin"]
                    st.caption("Eğitim verisi kendi içinde ikiye bölünür: drift **olmamalı**.")
                    anahtar = "kontrol (eğitim verisi)"
                else:
                    g = df[df["yil"] == int(secenek)]
                    eski_m, yeni_m, gercek = egitim["metin"], g["metin"], g["kategori"]
                    st.caption(f"{len(g):,} haber · 6 kategori".replace(",", "."))
                    anahtar = f"{secenek} haberleri"
            else:
                ornek = ("Biden signs pandemic relief bill as Senate Republicans object\n"
                         "Coronavirus vaccine rollout slows in rural counties\n"
                         "TikTok star announces new reality show with Netflix\n"
                         "Ukraine war enters second month as Russia shells Kyiv\n"
                         "Lakers win NBA title in bubble season")
                metin = st.text_area("Her satıra bir haber", ornek, height=150)
                yuklenen = st.file_uploader("ya da CSV (`metin`, isteğe bağlı `kategori`)", type="csv")
                st.download_button("Örnek CSV: 2022 haberleri", icon=":material/download:",
                                   data=df[df["yil"] == 2022][["metin", "kategori"]].to_csv(index=False).encode("utf-8"),
                                   file_name="ornek_2022_haberleri.csv", mime="text/csv", width="stretch")
                if yuklenen is not None:
                    u = pd.read_csv(yuklenen)
                    yeni_m = u["metin"].dropna().astype(str)
                    gercek = u.loc[yeni_m.index, "kategori"] if "kategori" in u else None
                    anahtar = yuklenen.name
                else:
                    yeni_m = pd.Series([s for s in metin.splitlines() if s.strip()])
                    anahtar = "yapıştırılan haberler"
                eski_m = egitim["metin"]
                if len(yeni_m) < 30:
                    st.caption(f":orange[{len(yeni_m)} haber az: radar temkinli davranır. En az 30 önerilir.]")
            calistir = st.button("Radarı çalıştır", icon=":material/radar:", type="primary", width="stretch")

    with sonuc_alani:
        if calistir:
            yer = st.empty()
            yer.markdown(stil.tarama_animasyonu(len(yeni_m)), unsafe_allow_html=True)
            bas = time.time()
            r = tara(anahtar + str(hash(tuple(yeni_m))), tuple(eski_m), tuple(yeni_m))
            time.sleep(max(0.0, 1.9 - (time.time() - bas)))      # tarama animasyonu tamamlansın
            yer.empty()
            st.session_state["sonuc"] = (anahtar, r, None if gercek is None else tuple(gercek), tuple(yeni_m))
        if "sonuc" not in st.session_state:
            html(stil.bos_durum())
        else:
            anahtar, r, gercek_s, yeni_s = st.session_state["sonuc"]
            html(stil.alarm(r["seviye"], r["oran"], r["oneri"], anahtar))
            html(stil.kpi_kartlari([
                ("Kelime drift’i", tr(r["js_kelime"]), "Jensen–Shannon"),
                ("Gürültü tabanı", tr(r["gurultu"]), "aynı boyutta örnek"),
                ("Drift ÷ gürültü", tr(r["oran"], 2) + "×", "alarm ölçütü"),
                ("Tahmin kayması", tr(r["js_tahmin"]), "etiketsiz"),
            ]))
            sol, sag = st.columns(2, gap="large")
            with sol:
                html('<div lang="tr" class="kart-baslik">Değişimi yapan kelimeler</div>'
                     f'<div class="lejant"><span style="--c:{TURUNCU}">Yeni veride daha sık</span><span style="--c:{MAVI}">Eğitimde daha sık</span></div>'
                     '<div class="birim-notu">Değerler log-odds z-puanı · |z| &gt; 2 anlamlı fark</div>')
                yuk = list(zip(r["yukselen"]["kelime"], r["yukselen"]["z"]))[:8]
                dus = list(zip(r["dusen"]["kelime"], r["dusen"]["z"]))[:6]
                m = max(abs(v) for _, v in yuk + dus)
                html(stil.cubuklar(yuk, f"linear-gradient(90deg,#B8641F,{TURUNCU})", m, ad_genislik=110))
                html('<div style="height:12px"></div>' + stil.cubuklar(dus, f"linear-gradient(90deg,#2A6F97,{MAVI})", m, gecikme=.5, ad_genislik=110))
            with sag:
                html('<div lang="tr" class="kart-baslik">Modelin tahmin dağılımı</div>'
                     f'<div class="lejant"><span style="--c:#5D7186">Eğitim dönemi</span><span style="--c:{CAMGOBEGI}">Yeni veri</span></div>')
                t = r["tahmin_dagilimi"]
                html(stil.cift_cubuklar(list(zip(t["kategori"], t["egitim_donemi"], t["yeni_veri"])), "#5D7186",
                                        f"linear-gradient(90deg,#2A8BC4,{CAMGOBEGI})"))
            if gercek_s is not None:
                f1 = f1_score(list(gercek_s), model.predict(list(yeni_s)), average="macro")
                fark = (f1 - EGITIM_F1) * 100
                html(f'<div class="mesaj"><b>Kontrol (etiketli veri):</b> gerçek macro-F1 <b>{tr(f1)}</b>, eğitim döneminde <b>{tr(EGITIM_F1)}</b> → '
                     f'fark <b>{"+" if fark >= 0 else "−"}{tr(abs(fark), 1)} puan</b>. Radar bu sonucu <b>etiket görmeden</b> tahmin etti.</div>')

# ------------------------------------------------------------------ 2) zaman çizelgesi
with sekme_zaman:
    z = tablo("drift_radari_yillik")
    html('<div lang="tr" class="kart-baslik">2014–2015 ile eğitilen model, sonraki her yıl için ne zaman alarm verirdi?</div>')
    html(stil.yil_kartlari(z))
    taban = alt.Chart(z).encode(x=alt.X("yil:O", title="Yıl", axis=alt.Axis(labelAngle=0)))
    f1c = taban.mark_bar(color=MAVI, opacity=0.35, size=44, cornerRadiusTopLeft=6, cornerRadiusTopRight=6).encode(
        y=alt.Y("macro_f1:Q", title="Gerçek macro-F1 (sütunlar)", scale=alt.Scale(domain=[0, 1])),
        tooltip=["yil", alt.Tooltip("macro_f1:Q", format=".3f", title="macro-F1")])
    esik = alt.Chart(pd.DataFrame({"y": [ESIK_ORTA, ESIK_YUKSEK]})).mark_rule(strokeDash=[6, 4], color="#8FA6BD").encode(y="y:Q")
    cizgi = taban.mark_line(color=TURUNCU, strokeWidth=4, point=alt.OverlayMarkDef(size=140, color=TURUNCU, filled=True)).encode(
        y=alt.Y("oran:Q", title="Drift ÷ gürültü (çizgi, ×)", scale=alt.Scale(domain=[0, 3.2])),
        tooltip=["yil", alt.Tooltip("oran:Q", format=".2f", title="oran"), "seviye"])
    st.altair_chart(koyu(alt.layer(f1c, alt.layer(esik, cizgi)).resolve_scale(y="independent").properties(height=360)), width="stretch")
    st.caption("Turuncu çizgi: radar oranı (sağ eksen; kesikli çizgiler ORTA ve YÜKSEK eşikleri) · mavi sütunlar: modelin gerçek başarısı (sol eksen). "
               "Kontrol dışındaki bütün yıllarda alarm verilmiş; o yılların hepsinde başarı eğitim içi değerin (0,753) altında.")

# ------------------------------------------------------------------ 3) tek haber
with sekme_haber:
    baslik = st.text_input("Bir haber başlığı yazın (İngilizce): model hangi kategoriyi söylüyor ve neden?",
                           "Lakers star scores 40 points as team clinches playoff spot")
    if baslik.strip():
        olas = pd.DataFrame({"kategori": model.classes_, "olasilik": model.predict_proba([baslik])[0]}).sort_values("olasilik", ascending=False)
        tahmin = olas.iloc[0]
        c1, c2 = st.columns([1, 2], gap="large")
        with c1:
            html(stil.halka(tahmin["kategori"], tahmin["olasilik"]))
        with c2:
            html('<div lang="tr" class="kart-baslik">Kategori olasılıkları</div>')
            html(stil.cubuklar(list(zip(olas["kategori"], olas["olasilik"])), f"linear-gradient(90deg,#2A8BC4,{CAMGOBEGI})",
                               1.0, bicim=lambda v: f"%{tr(v * 100, 1)}"))
            nedenler = [k for k, _ in neden_kelimeler(model, baslik, tahmin["kategori"])]
            html('<div style="height:16px"></div><div lang="tr" class="kart-baslik">Tahmini yapan kelimeler</div>'
                 + (stil.cipler(nedenler) or '<span class="kpi-not">Model bu metinde tanıdık kelime bulamadı.</span>'))
            sozluk = set(model.named_steps["tfidf"].vocabulary_)
            gormedigi = [k for k in re.findall(r"[a-z]{3,}", baslik.lower()) if k not in sozluk]
            if gormedigi:
                html('<div style="height:12px"></div><div lang="tr" class="kart-baslik">Modelin eğitimde hiç görmediği kelimeler</div>'
                     + stil.cipler(gormedigi, yeni=True))
        st.caption("Deneyin: “Fauci warns of new coronavirus wave”: 2014–2015’te ‘coronavirus’ ve ‘fauci’ hiç görülmedi.")

# ------------------------------------------------------------------ 4) değer
with sekme_deger:
    y = tablo("model_yeniden_egitim")
    zengin = tablo("model_zengin_ozellik")
    a, b = y.iloc[0], y.iloc[1]
    kazanc_veri = (b["macro_f1"] - a["macro_f1"]) * 100
    kazanc_model = (zengin["macro_f1"].iloc[1] - zengin["macro_f1"].iloc[0]) * 100
    kazanc_acc = (y["accuracy"].iloc[-1] - a["accuracy"]) * 100
    k1, k2, k3 = st.columns(3)
    for kol, (ust, sayi, renk, alt_yazi, gec) in zip([k1, k2, k3], [
            ("Güncel veriyle yeniden eğitim", f"+{tr(kazanc_veri, 1)}", CAMGOBEGI, "puan macro-F1 · aynı veri miktarı", 0),
            ("Daha karmaşık özellikler", f"+{tr(kazanc_model, 1)}", "#8FA6BD", "puan macro-F1 · aynı eski veri", .1),
            ("Birikimli veriyle accuracy", f"+{tr(kazanc_acc, 1)}", MAVI, f"puan · {tr(a['accuracy'])} → {tr(y['accuracy'].iloc[-1])}", .2)]):
        with kol:
            html(f'<div class="kart" style="animation-delay:{gec}s"><div lang="tr" class="kart-baslik">{ust}</div>'
                 f'<div class="dev-sayi" style="color:{renk}">{sayi}</div><div class="kpi-not">{alt_yazi}</div></div>')
    html('<div style="height:20px"></div><div lang="tr" class="kart-baslik">2019–2022 macro-F1 · eğitim senaryoları</div>')
    html(stil.cubuklar(list(zip(y["senaryo"], y["macro_f1"])), f"linear-gradient(90deg,#2A8BC4,{CAMGOBEGI})", 0.8,
                       bicim=lambda v: tr(v), ad_genislik=330))
    html(f'<div class="mesaj">💡 <b>Sonuç:</b> Aynı miktarda ama güncel veriyle yeniden eğitim, daha karmaşık bir modelden '
         f'<b>{tr(kazanc_veri / kazanc_model, 0)} kat</b> fazla kazandırıyor. Pahalı bir algoritmaya değil, doğru zamanı bilmeye ihtiyacınız var. '
         'Drift Radarı o zamanı söylüyor.</div>')
